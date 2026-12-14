# Full-run-11_Dec - deluxe_ebt (BR66 BUYPASS ATL105 Deluxe EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/deluxe_ebt](<../../../Full-run-11_Dec/deluxe_ebt>) - BR `deluxe_ebt` (BR66 BUYPASS ATL105 Deluxe EBT, build `full-atl105-fe519e3f21`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-018930**<br>**Test case IDs:** TC-018930..TC-018931, TC-018933..TC-018935, TC-018937..TC-018938, TC-018942..TC-018946, TC-018948..TC-018960, TC-018963, TC-018965..TC-018972, TC-018974..TC-018976, TC-018978..TC-018979, TC-018983..TC-018986, TC-018988..TC-018998, TC-019000..TC-019001, TC-019003..TC-019005, TC-019007..TC-019009, TC-019011..TC-019012, TC-019016..TC-019019, TC-019021..TC-019032, TC-019034..TC-019035, TC-019037..TC-019039, TC-019041..TC-019043, TC-019045..TC-019046, TC-019050..TC-019053, TC-019055..TC-019066, TC-019068..TC-019069, TC-019071..TC-019076, TC-019078..TC-019098, TC-019100..TC-019111<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-018930** (BR66_TS1_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-018931 (BR66_TS1_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-018933 (BR66_TS1_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-018934 (BR66_TS1_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018935 (BR66_TS1_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-018937 (BR66_TS1_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018938 (BR66_TS1_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-018942 (BR66_TS1_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-018943 (BR66_TS1_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018944 (BR66_TS1_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-018945 (BR66_TS1_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-018946 (BR66_TS1_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-018948 (BR66_TS1_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-018949 (BR66_TS1_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-018950 (BR66_TS1_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018951 (BR66_TS1_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-018952 (BR66_TS1_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018953 (BR66_TS1_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-018954 (BR66_TS1_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018955 (BR66_TS1_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-018956 (BR66_TS1_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-018957 (BR66_TS1_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-018958 (BR66_TS1_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018959 (BR66_TS1_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018960 (BR66_TS1_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018963 (BR66_TS1_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018965 (BR66_TS1_TC27) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018966 (BR66_TS1_TC28) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018967 (BR66_TS1_TC29) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018968 (BR66_TS1_TC30) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018969 (BR66_TS1_TC31) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018970 (BR66_TS1_TC32) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-018971 (BR66_TS2_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018972 (BR66_TS2_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-018974 (BR66_TS2_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018975 (BR66_TS2_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018976 (BR66_TS2_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018978 (BR66_TS2_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018979 (BR66_TS2_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018983 (BR66_TS2_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018984 (BR66_TS2_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018985 (BR66_TS2_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018986 (BR66_TS2_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-018988 (BR66_TS2_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018989 (BR66_TS2_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-018990 (BR66_TS2_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018991 (BR66_TS2_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-018992 (BR66_TS2_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018993 (BR66_TS2_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-018994 (BR66_TS2_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-018995 (BR66_TS2_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-018996 (BR66_TS2_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018997 (BR66_TS2_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018998 (BR66_TS2_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019000 (BR66_TS2_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019001 (BR66_TS2_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019003 (BR66_TS2_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019004 (BR66_TS3_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019005 (BR66_TS3_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019007 (BR66_TS3_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019008 (BR66_TS3_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019009 (BR66_TS3_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019011 (BR66_TS3_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019012 (BR66_TS3_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019016 (BR66_TS3_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019017 (BR66_TS3_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019018 (BR66_TS3_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019019 (BR66_TS3_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019021 (BR66_TS3_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019022 (BR66_TS3_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019023 (BR66_TS3_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019024 (BR66_TS3_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019025 (BR66_TS3_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019026 (BR66_TS3_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019027 (BR66_TS3_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019028 (BR66_TS3_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019029 (BR66_TS3_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019030 (BR66_TS3_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019031 (BR66_TS3_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019032 (BR66_TS3_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019034 (BR66_TS3_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019035 (BR66_TS3_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019037 (BR66_TS3_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019038 (BR66_TS4_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019039 (BR66_TS4_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019041 (BR66_TS4_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019042 (BR66_TS4_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019043 (BR66_TS4_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019045 (BR66_TS4_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019046 (BR66_TS4_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019050 (BR66_TS4_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019051 (BR66_TS4_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019052 (BR66_TS4_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019053 (BR66_TS4_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019055 (BR66_TS4_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019056 (BR66_TS4_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019057 (BR66_TS4_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019058 (BR66_TS4_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019059 (BR66_TS4_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019060 (BR66_TS4_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019061 (BR66_TS4_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019062 (BR66_TS4_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019063 (BR66_TS4_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019064 (BR66_TS4_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019065 (BR66_TS4_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019066 (BR66_TS4_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019068 (BR66_TS4_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019069 (BR66_TS4_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019071 (BR66_TS4_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019072 (BR66_TS5_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019073 (BR66_TS5_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019074 (BR66_TS5_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019075 (BR66_TS5_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019076 (BR66_TS5_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019078 (BR66_TS6_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019079 (BR66_TS6_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019080 (BR66_TS6_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019081 (BR66_TS6_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019082 (BR66_TS6_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019083 (BR66_TS6_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019084 (BR66_TS7_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019085 (BR66_TS7_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019086 (BR66_TS7_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019087 (BR66_TS7_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019088 (BR66_TS7_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019089 (BR66_TS7_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019090 (BR66_TS8_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019091 (BR66_TS8_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019092 (BR66_TS8_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019093 (BR66_TS8_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019094 (BR66_TS8_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019095 (BR66_TS8_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019096 (BR66_TS9_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019097 (BR66_TS9_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019098 (BR66_TS9_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019100 (BR66_TS10_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019101 (BR66_TS10_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019102 (BR66_TS10_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019103 (BR66_TS10_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019104 (BR66_TS11_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-019105 (BR66_TS11_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019106 (BR66_TS11_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019107 (BR66_TS11_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019108 (BR66_TS12_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019109 (BR66_TS12_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019110 (BR66_TS12_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019111 (BR66_TS12_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-018930** (BR66_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018930.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018930.json>))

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
      "AccountNumber": "695046077612739111981229",
      "CardDiscretionaryBlockData": "101541406344644368963465026971048028631991798821660",
      "EncryptedPINBlockData": "C1C8A22E0ADAC2A3CB2ED2A36CC504FD776E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189301",
      "ApprovalNumber": "Q44CSU",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-018930.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018930.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-019026 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-019104, TC-019105, TC-019106, TC-019107</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-019024 (step 2), TC-019025 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-019004, TC-019005, TC-019007, TC-019008, TC-019009, TC-019011, TC-019012, TC-019016, TC-019017, TC-019018, TC-019019, TC-019021, TC-019022, TC-019022 (step 2), TC-019023, TC-019023 (step 2), TC-019024, TC-019025, TC-019026, TC-019027, TC-019027 (step 2), TC-019027 (step 3), TC-019028, TC-019028 (step 2), TC-019029, TC-019029 (step 2), TC-019029 (step 3), TC-019029 (step 4), TC-019030, TC-019030 (step 2), TC-019031, TC-019031 (step 2), TC-019032, TC-019034, TC-019035, TC-019037, TC-019084, TC-019085, TC-019086, TC-019086 (step 2), TC-019087, TC-019087 (step 2), TC-019088, TC-019089</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-018954 (step 2), TC-018992 (step 2), TC-019060 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-019096, TC-019097, TC-019098, TC-019100, TC-019101, TC-019102, TC-019103, TC-019108, TC-019109, TC-019110, TC-019111</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-018952 (step 2), TC-018953 (step 2), TC-018990 (step 2), TC-018991 (step 2), TC-019058 (step 2), TC-019059 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-018930, TC-018931, TC-018933, TC-018934, TC-018935, TC-018937, TC-018938, TC-018942, TC-018943, TC-018944, TC-018945, TC-018946, TC-018948, TC-018949, TC-018950, TC-018950 (step 2), TC-018951, TC-018951 (step 2), TC-018952, TC-018953, TC-018954, TC-018955, TC-018955 (step 2), TC-018955 (step 3), TC-018956, TC-018956 (step 2), TC-018957, TC-018957 (step 2), TC-018957 (step 3), TC-018957 (step 4), TC-018958, TC-018958 (step 2), TC-018959, TC-018959 (step 2), TC-018960, TC-018963, TC-018965, TC-018966, TC-018967, TC-018968, TC-018969, TC-018970, TC-018971, TC-018972, TC-018974, TC-018975, TC-018976, TC-018978, TC-018979, TC-018983, TC-018984, TC-018985, TC-018986, TC-018988, TC-018988 (step 2), TC-018989, TC-018989 (step 2), TC-018990, TC-018991, TC-018992, TC-018993, TC-018993 (step 2), TC-018993 (step 3), TC-018994, TC-018994 (step 2), TC-018995, TC-018995 (step 2), TC-018995 (step 3), TC-018995 (step 4), TC-018996, TC-018996 (step 2), TC-018997, TC-018997 (step 2), TC-018998, TC-019000, TC-019001, TC-019003, TC-019038, TC-019039, TC-019041, TC-019042, TC-019043, TC-019045, TC-019046, TC-019050, TC-019051, TC-019052, TC-019053, TC-019055, TC-019056, TC-019056 (step 2), TC-019057, TC-019057 (step 2), TC-019058, TC-019059, TC-019060, TC-019061, TC-019061 (step 2), TC-019061 (step 3), TC-019062, TC-019062 (step 2), TC-019063, TC-019063 (step 2), TC-019063 (step 3), TC-019063 (step 4), TC-019064, TC-019064 (step 2), TC-019065, TC-019065 (step 2), TC-019066, TC-019068, TC-019069, TC-019071, TC-019072, TC-019073, TC-019074, TC-019074 (step 2), TC-019075, TC-019075 (step 2), TC-019076, TC-019078, TC-019079, TC-019080, TC-019080 (step 2), TC-019081, TC-019081 (step 2), TC-019082, TC-019083, TC-019090, TC-019091, TC-019092, TC-019092 (step 2), TC-019093, TC-019093 (step 2), TC-019094, TC-019095</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-018930**<br>**Test case IDs:** TC-018930..TC-018931, TC-018933..TC-018935, TC-018937..TC-018938, TC-018942..TC-018946, TC-018948..TC-018960, TC-018963, TC-018965..TC-018966, TC-018971..TC-018972, TC-018974..TC-018976, TC-018978..TC-018979, TC-018983..TC-018986, TC-018988..TC-018998, TC-019000..TC-019001, TC-019003..TC-019005, TC-019007..TC-019009, TC-019011..TC-019012, TC-019016..TC-019019, TC-019021..TC-019032, TC-019034..TC-019035, TC-019037..TC-019039, TC-019041..TC-019043, TC-019045..TC-019046, TC-019050..TC-019053, TC-019055..TC-019066, TC-019068..TC-019069, TC-019071<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-018930** (BR66_TS1_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-018931 (BR66_TS1_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-018933 (BR66_TS1_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-018934 (BR66_TS1_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018935 (BR66_TS1_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-018937 (BR66_TS1_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018938 (BR66_TS1_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-018942 (BR66_TS1_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-018943 (BR66_TS1_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018944 (BR66_TS1_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-018945 (BR66_TS1_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-018946 (BR66_TS1_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-018948 (BR66_TS1_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-018949 (BR66_TS1_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-018950 (BR66_TS1_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018951 (BR66_TS1_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-018952 (BR66_TS1_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018953 (BR66_TS1_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-018954 (BR66_TS1_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018955 (BR66_TS1_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-018956 (BR66_TS1_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-018957 (BR66_TS1_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-018958 (BR66_TS1_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018959 (BR66_TS1_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018960 (BR66_TS1_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018963 (BR66_TS1_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018965 (BR66_TS1_TC27) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018966 (BR66_TS1_TC28) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018971 (BR66_TS2_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018972 (BR66_TS2_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-018974 (BR66_TS2_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018975 (BR66_TS2_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018976 (BR66_TS2_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018978 (BR66_TS2_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018979 (BR66_TS2_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018983 (BR66_TS2_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018984 (BR66_TS2_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018985 (BR66_TS2_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018986 (BR66_TS2_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-018988 (BR66_TS2_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018989 (BR66_TS2_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-018990 (BR66_TS2_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018991 (BR66_TS2_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-018992 (BR66_TS2_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018993 (BR66_TS2_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-018994 (BR66_TS2_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-018995 (BR66_TS2_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-018996 (BR66_TS2_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018997 (BR66_TS2_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018998 (BR66_TS2_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019000 (BR66_TS2_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019001 (BR66_TS2_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019003 (BR66_TS2_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019004 (BR66_TS3_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019005 (BR66_TS3_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019007 (BR66_TS3_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019008 (BR66_TS3_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019009 (BR66_TS3_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019011 (BR66_TS3_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019012 (BR66_TS3_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019016 (BR66_TS3_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019017 (BR66_TS3_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019018 (BR66_TS3_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019019 (BR66_TS3_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019021 (BR66_TS3_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019022 (BR66_TS3_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019023 (BR66_TS3_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019024 (BR66_TS3_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019025 (BR66_TS3_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019026 (BR66_TS3_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019027 (BR66_TS3_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019028 (BR66_TS3_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019029 (BR66_TS3_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019030 (BR66_TS3_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019031 (BR66_TS3_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019032 (BR66_TS3_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019034 (BR66_TS3_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019035 (BR66_TS3_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019037 (BR66_TS3_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019038 (BR66_TS4_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019039 (BR66_TS4_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019041 (BR66_TS4_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019042 (BR66_TS4_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019043 (BR66_TS4_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019045 (BR66_TS4_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019046 (BR66_TS4_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019050 (BR66_TS4_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019051 (BR66_TS4_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019052 (BR66_TS4_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019053 (BR66_TS4_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019055 (BR66_TS4_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019056 (BR66_TS4_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019057 (BR66_TS4_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019058 (BR66_TS4_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019059 (BR66_TS4_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019060 (BR66_TS4_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019061 (BR66_TS4_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019062 (BR66_TS4_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019063 (BR66_TS4_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019064 (BR66_TS4_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019065 (BR66_TS4_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019066 (BR66_TS4_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019068 (BR66_TS4_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019069 (BR66_TS4_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019071 (BR66_TS4_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-018930** (BR66_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018930.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018930.json>))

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
      "AccountNumber": "695046077612739111981229",
      "CardDiscretionaryBlockData": "101541406344644368963465026971048028631991798821660",
      "EncryptedPINBlockData": "C1C8A22E0ADAC2A3CB2ED2A36CC504FD776E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189301",
      "ApprovalNumber": "Q44CSU",  // ❌ ACTUAL "Q44CSU" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `Q44CSU` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-018930.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018930.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2SCD4G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018989</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3FWQRZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019028</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3GHV2A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019058</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4TVEXD</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-018971, TC-018972, TC-018974, TC-018975, TC-018976, TC-018978, TC-018979, TC-018983, TC-018984, TC-018985, TC-018986, TC-019000, TC-019001, TC-019003</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>537OHK</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-019038, TC-019039, TC-019041, TC-019042, TC-019043, TC-019045, TC-019046, TC-019050, TC-019051, TC-019052, TC-019053, TC-019055, TC-019068, TC-019069, TC-019071</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5K05HM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018988</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5WU2AB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019031</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6IMO9D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018955</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6VN9V0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018953</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7AP79N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018959</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7JR81S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019032</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7K2ZWX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018956</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7XL5S4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018997</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8D7B6J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019030</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9H0D63</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019024</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AMD31P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019026</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BITVQE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019063</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C5ZDA5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019065</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E82W47</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018954</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EBW614</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-019004, TC-019005, TC-019007, TC-019008, TC-019009, TC-019011, TC-019012, TC-019016, TC-019017, TC-019018, TC-019019, TC-019021, TC-019034, TC-019035, TC-019037</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EH5K93</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019057</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ENSN4D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018955 (step 3)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FUVWHK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019062</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GJAC5P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019023</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GWBWY8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019066</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H79N9P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018996</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JL13GA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018995</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JRJDOA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019059</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K8CHT4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018998</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KQ8UJX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019060</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KRNZCL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018991</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LY46KI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018992</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M0DLE2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019027</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MP2MBW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018993</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N7R08Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018994</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NFDAM5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019029</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O4DK5N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018960</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OLK9H9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019025</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OSV63Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019022</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OWG86Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019061 (step 3)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q44CSU</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-018930, TC-018931, TC-018933, TC-018934, TC-018935, TC-018937, TC-018938, TC-018942, TC-018943, TC-018944, TC-018945, TC-018946, TC-018948, TC-018949, TC-018963, TC-018965, TC-018966</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RRIDVX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018958</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SDJPTJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019056</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SFYS2F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018952</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SW5GU7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018990</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T0HV84</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019061</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VVK4WR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018950</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W2B0NC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019064</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W6W5UP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018957</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WDKAF8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019027 (step 3)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WSXK55</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018951</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WWXJM6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-018993 (step 3)</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-018930**<br>**Test case IDs:** TC-018930..TC-018931, TC-018933..TC-018935, TC-018937..TC-018938, TC-018942..TC-018946, TC-018948..TC-018960, TC-018963, TC-018965..TC-018972, TC-018974..TC-018976, TC-018978..TC-018979, TC-018983..TC-018986, TC-018988..TC-018998, TC-019000..TC-019001, TC-019003, TC-019072..TC-019076, TC-019078..TC-019083, TC-019096..TC-019098, TC-019100..TC-019103<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-018930** (BR66_TS1_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-018931 (BR66_TS1_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-018933 (BR66_TS1_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-018934 (BR66_TS1_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018935 (BR66_TS1_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-018937 (BR66_TS1_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018938 (BR66_TS1_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-018942 (BR66_TS1_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-018943 (BR66_TS1_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018944 (BR66_TS1_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-018945 (BR66_TS1_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-018946 (BR66_TS1_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-018948 (BR66_TS1_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-018949 (BR66_TS1_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-018950 (BR66_TS1_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018951 (BR66_TS1_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-018952 (BR66_TS1_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018953 (BR66_TS1_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-018954 (BR66_TS1_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018955 (BR66_TS1_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-018956 (BR66_TS1_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-018957 (BR66_TS1_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-018958 (BR66_TS1_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018959 (BR66_TS1_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018960 (BR66_TS1_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018963 (BR66_TS1_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018965 (BR66_TS1_TC27) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018966 (BR66_TS1_TC28) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018967 (BR66_TS1_TC29) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018968 (BR66_TS1_TC30) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018969 (BR66_TS1_TC31) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018970 (BR66_TS1_TC32) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-018971 (BR66_TS2_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018972 (BR66_TS2_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-018974 (BR66_TS2_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018975 (BR66_TS2_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018976 (BR66_TS2_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018978 (BR66_TS2_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018979 (BR66_TS2_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018983 (BR66_TS2_TC8) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018984 (BR66_TS2_TC9) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018985 (BR66_TS2_TC10) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018986 (BR66_TS2_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-018988 (BR66_TS2_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018989 (BR66_TS2_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-018990 (BR66_TS2_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018991 (BR66_TS2_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-018992 (BR66_TS2_TC16) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018993 (BR66_TS2_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-018994 (BR66_TS2_TC18) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-018995 (BR66_TS2_TC19) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-018996 (BR66_TS2_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018997 (BR66_TS2_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018998 (BR66_TS2_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019000 (BR66_TS2_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019001 (BR66_TS2_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019003 (BR66_TS2_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019072 (BR66_TS5_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019073 (BR66_TS5_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019074 (BR66_TS5_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019075 (BR66_TS5_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019076 (BR66_TS5_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019078 (BR66_TS6_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019079 (BR66_TS6_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019080 (BR66_TS6_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019081 (BR66_TS6_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019082 (BR66_TS6_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019083 (BR66_TS6_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019096 (BR66_TS9_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019097 (BR66_TS9_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019098 (BR66_TS9_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019100 (BR66_TS10_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019101 (BR66_TS10_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019102 (BR66_TS10_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019103 (BR66_TS10_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-018930** (BR66_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018930.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018930.json>))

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
      "AccountNumber": "695046077612739111981229",
      "CardDiscretionaryBlockData": "101541406344644368963465026971048028631991798821660",  // ❌ ACTUAL "101541406344644368963465026971048028631991798821660" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "C1C8A22E0ADAC2A3CB2ED2A36CC504FD776E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189301",
      "ApprovalNumber": "Q44CSU",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `101541406344644368963465026971048028631991798821660` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-018930.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018930.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>008472997739926390803223532626686910315829501947846</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019080, TC-019080 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>037499181719002636175968380738554016653989843836910</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018990, TC-018990 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>060841594804327841829439842760299709157448250924066</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018989, TC-018989 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>062002095303953067825890024856598926945055850933993</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019101</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>096105429498916525176286750382382453337131243671506</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018946</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>101541406344644368963465026971048028631991798821660</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-018930, TC-018933, TC-018934, TC-018935, TC-018937, TC-018938, TC-018942, TC-018943, TC-018944, TC-018945, TC-018948, TC-018949, TC-018963, TC-018965</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>115848737650504181132291010488990238935662180194237</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019074, TC-019074 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>201533029165499326906983163764083803838175241990516</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019082</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>223650635662034329009881721628830226515132264917728</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019098</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>233752332581298460798684900999047826313843550041690</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019096</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>245456381642786311889404574162496024674099402282847</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018954 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>300511632839672966418276172926075500094576131192000</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018992</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>308007404148249117447630019302552067346586687775119</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019079</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>308503701759998344253681305944021371870012277751969</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018997, TC-018997 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>341469354071655276080927989764939382517618056656462</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018988, TC-018988 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>411955041199784866917450772728225814280797020788262</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018996, TC-018996 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>413874257166032012530138626740007428716944270250682</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018950, TC-018950 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>448248257936924090439696296802402984098801941955595</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018972</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>456145664387189617212875821957601579208857785529234</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018968</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>477678908764941547654036731452631085563696424505410</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019097</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>479114565728069119260290293387073007550045020164263</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018969</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>494780585929116773635192767940089570668495396093609</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018992 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>501331004721128559757834436751884112880430119344628</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018994, TC-018994 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>512446084645924230799952001554909386289366559519848</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018998</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>524132462565032933782031093142470498119432601529013</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-018993, TC-018993 (step 2), TC-018993 (step 3)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>532683140852695302637382364786351842840591132507747</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018956, TC-018956 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>542309146513383130265839764077755292796773751405098</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018931</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>554431714610429822403397982459015638134644679302590</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019100, TC-019103</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>563713004795132165949805198632965832254089185587735</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019076</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>567771373876819477591265720760754361687245828688424</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-018957, TC-018957 (step 2), TC-018957 (step 3), TC-018957 (step 4)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>577661526286333552866982918303560021000338019900831</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-018971, TC-018974, TC-018975, TC-018976, TC-018978, TC-018979, TC-018983, TC-018984, TC-018985, TC-019000, TC-019001, TC-019003</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>596466818866456797530796022684178957267801285703264</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019102</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>614897281196471418237591742680240261163159152931626</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018960</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>637466024771159020504698436782380576125802991508420</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-018955, TC-018955 (step 2), TC-018955 (step 3)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>646860724901212766127337212092010575592276555330594</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019072</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>687690228830314211954618770464903291083426878295096</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018991, TC-018991 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>698083404142629799698722671410273122041409778819358</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018952, TC-018952 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>726786083035471481317070353093770283414459128590787</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018958, TC-018958 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>764353005149227809457112135873285749641699403484730</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019081, TC-019081 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>775744197841376187353983716732768856455704102996911</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018953, TC-018953 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>792134836410157446289818494143974478334316862944537</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-018995, TC-018995 (step 2), TC-018995 (step 3), TC-018995 (step 4)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>861364550916303784068425770164503334943372533464665</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018954</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>869688596774607936391250036392683874937857377346341</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018966</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>874920279885912085696960199308038952539120314345488</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018970</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>915186777574606531969758127619050519450685689716392</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018986</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>915222393521128479302880432179178722095239884289504</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019075, TC-019075 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>916289152456204435109486319846780584961977746231024</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018951, TC-018951 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>922156515627834454733916797326683694833868247022025</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019073</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>973602941803422060720228697979488323618332197425189</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019078, TC-019083</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>994138398599966847628423515991919199118976742950808</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-018959, TC-018959 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>997861832252719298983101780210130453450571159829745</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-018967</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-018958**<br>**Test case IDs:** TC-018958..TC-018960, TC-018996..TC-018998, TC-019030..TC-019032, TC-019064..TC-019066, TC-019075..TC-019076, TC-019081..TC-019082, TC-019087..TC-019088, TC-019093..TC-019094, TC-019098, TC-019102, TC-019106, TC-019110<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-018958** (BR66_TS1_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018959 (BR66_TS1_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018960 (BR66_TS1_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018996 (BR66_TS2_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018997 (BR66_TS2_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018998 (BR66_TS2_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019030 (BR66_TS3_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019031 (BR66_TS3_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019032 (BR66_TS3_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019064 (BR66_TS4_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019065 (BR66_TS4_TC22) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019066 (BR66_TS4_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019075 (BR66_TS5_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019076 (BR66_TS5_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019081 (BR66_TS6_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019082 (BR66_TS6_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019087 (BR66_TS7_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019088 (BR66_TS7_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019093 (BR66_TS8_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019094 (BR66_TS8_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019098 (BR66_TS9_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019102 (BR66_TS10_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019106 (BR66_TS11_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019110 (BR66_TS12_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-018958** (BR66_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018958.step1.purchase.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018958.step1.purchase.json>))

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
      "AccountNumber": "199264370014244906675535",
      "CardDiscretionaryBlockData": "726786083035471481317070353093770283414459128590787",
      "EncryptedPINBlockData": "F81908D4A12782A6143EFDC0DD0239C4BD0B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189581",
      "ApprovalNumber": "RRIDVX",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-018958.step2.reversal.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018958.step2.reversal.json>))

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
      "AccountNumber": "199264370014244906675535",
      "CardDiscretionaryBlockData": "726786083035471481317070353093770283414459128590787",
      "EncryptedPINBlockData": "3390C84C7DAD15FB95401D67366A663F0A06",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189581",
      "ApprovalNumber": "HV6IPP",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-018958.step3.totals.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018958.step3.totals.json>))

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
      "HardwareVersion": "NB8H23TM",
      "SoftwareVersion": "W11NM8TT",
      "FirmwareVersion": "U8C78ON7",
      "SequenceNumber": "189582",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-018958.step3.totals.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018958.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-018958 (step 3), TC-018959 (step 3), TC-018960 (step 2), TC-018996 (step 3), TC-018997 (step 3), TC-018998 (step 2), TC-019030 (step 3), TC-019031 (step 3), TC-019032 (step 2), TC-019064 (step 3), TC-019065 (step 3), TC-019066 (step 2), TC-019075 (step 3), TC-019076 (step 2), TC-019081 (step 3), TC-019082 (step 2), TC-019087 (step 3), TC-019088 (step 2), TC-019093 (step 3), TC-019094 (step 2), TC-019098 (step 2), TC-019102 (step 2), TC-019106 (step 2), TC-019110 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-018946**<br>**Test case IDs:** TC-018946, TC-018986, TC-019019, TC-019053<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-018946** (BR66_TS1_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-018986 (BR66_TS2_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019019 (BR66_TS3_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019053 (BR66_TS4_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-018946** (BR66_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018946.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018946.json>))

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
      "AccountNumber": "816232143017457223487527",
      "CardDiscretionaryBlockData": "096105429498916525176286750382382453337131243671506",
      "EncryptedPINBlockData": "2B6186363E25B204ACC4387643827A84E066",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189461",
      "ApprovalNumber": "Q44CSU",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "5881604417",
      "WICDiscountAmount": "0000000000000000000000000000000084921076",  // ❌ ACTUAL "0000000000000000000000000000000084921076" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "74YIJG5BKVVABCSUL0KEYU0IY12P7DFJ1U30M8HE89V4JGS04MUGWTTH1663PFAWJI6A8NS98Y4KUDNX28ANHYTRUX2VDTXNIHVMCNKI1DQELESSYDBRB07M39CY8HUN8K4K11DTMC0BV1FLO6FM4Z2AUVT3KWF82C5K7TJCWMD8KGF8D9KZAQ06B8QW3K8R9ZAUVZYBO40LMY93XPYZOKH1W6NZ1G59430EJIMI6GOI2ZLLXCNEF975PEHSW7OBQW71ADUA87GNFVZ5P7HWXCOLA9KFPI9TPKOWJF5CKMRYH4AQ003E1AZ6V3300LI0MQI49NMMOPXUOX49DCJ8IWKN4BKRST4I2B0OM8MA2QFNHLVE7J4690BA9JP4MQAGDYHEDESXMEAI5YA42TZI1VREY4TD3GR2VNUANEWG0VJU7IXB4VW1P37MGGUQGVNCHLH0SI8WS4M9AOE45KFITI3LSSU512164QJXB2PV0PYAIODCR6KLTSSHTFYKY151X4V87CGZXZKOVHBL7NIAVTC8ZGIYTHIK9DGT2UONU3CH9QRU8SWN1VB6ZLB1HN0L6WY8MPTWP2H7TOLSJXSQH8RJXNZRLII3B4WJ69231PJAZYUGOU5FFQFDY7AXBZEACRVX9JBEQN7CQV5RCEM5LU6VJF1Q4B0E32PNNPHZJ96G41QEB9KLKMNVSIN0APNS0YVGXTS898BZFY8XKIXZE3TE58UYDBBLZ1UXE1FGJHSDU62K6Z1O8HNDYS31JD3B5MVUJGLL28SAXTGCKN5TDSPUXXQBSCYS5QECAMR9UMQNLBGCIHVFGTZ5QJUBZ28D5CA4UQ40Z5LHEZFH2SZOVDFH2GN8PGYW1HMXB8D8V6BHC55PV7E57SSPVX071AWQE9DT1XMELV889ZVAI77GK7LYPULZPQM1CEG0TK9K7OAKSSCZEAF60MFGHDSQFMCUBAP1DACR3OXRXGZBXTJNRLDOB9TIJWAOPH5FS7VPJDZWO7PFCH6T4YLL8M6KEZ1BK80QKPFPAPMJTGFFWMB897KP7JAYHFX8UJDGSBAU5OM0BJW90MCD0WXA97FDFLP3JF73DZOEM8A2S1GSDC50LRRDVRHDGR2MI8SO0DXUXO2AMCCZMHKI7F2YUS6EFM7Q4C2VP9BDXNMEEPP78FGK038S7UBUR0Y1Q2RT3KWNT6YOSYHWRNW2PQN40HR7GDQECLIJ3DUG4GCK17NG5KJ0SQKH2KJFQW12KRUB5FF0BC933HUD9786KK3NQFMFIPM5YUQT9629FSMWJJ4YB83HPJG7K1JY0LWSD0W9GAAHUDD6NFAWZP1IGVYIDYZ7OE9ROVH9N7768B39MVT0QMK2PXDFYLIJHA50UH5H7GI8JMXI2QVXMVM4HA7C8N8KDC2W8158LJBLQBP12NW1EW455BYFZ13IOB2XJE96XD9DQIPI2AII0RJZW6GMUSJD60HDXIQPUET0KEXGZ06BANT5Z823GLN1MQTI8BC09WYA4BBXJ0VO0RQJRLMK05ZHET86L6YVC5USBA4F8QDK1PLMY2Y3MGA8VAW1LOZSCFXV5TRQA2UXFMK3NJEH888Q3KM8X9O5YVUM6J847LDTMTE51EHML7DUZUBMCC3IUBJ2TUIO0V34AM96BGALLAKHP8L6THS7PEDOZ1N6NWDRA9OBL3IDS4LJOHD30RM1AYHMPRJ5AL7LKFL7SLKKHWHSNOW0TJMRXXBVV4ZIE29DVIAF92CGGW5VC9K3D0R8H4XFLFR71SVU49FU4YNN9218QRHGQ97J7ZP2K1A1HKG1G81HYBLFSX0L29CWFICQ9BOSLCVN4MJ69JRB7O65Q49AZ9N4GQGCS7F15YGOWGR5VTBG9U4IPQMHZB9PGSMLF0G2IEL684OG8H94JFJ5XEGHX0XFZDC8URTLWEDPQQEM0BWEEY1LDGN59B6VIRUF4NAMKWJLN1FW4WV4MLMOA2TF2M6LAT887DM1VQV4GQU6H50HQF3ZINAUEOAP22SS7NBD3VC0XKPHZA1B4GHML4EE4JA65ZISW43CL5BCZ7W892A9YSAE84VUP6GEQW5W3RHLC5UPPV03VB8CFI6ZP9STQTID5BMULQBARFGN5PXDE375YQPIY2UY98QJ129GZBGXQTUSPIYAZVIELP5E34NS369AAFISAMW1HSPSOFKORZUVTJFCASJAZVIF794PDU6LHUGNKG67UQ9N8RNBFVRTVEVX454W5ZA08G0OWKMOMJCYMS4GQLPKQTQQS5NVY0PBTHXO6RZY1E9123SV82V3EV5LIR4IYECOGJKPUDWFB7SU26QUC6WKXYRRAC94A4S3D6RBQ5FC4EFHZ52YVQWQWQBPPOV1OEA14M8SAK4P15IVVFFVTLXDCINV0IQCJN259E7ETI6IR77ZF500OHWBJ9U6FQRSUEQXGMEO0OJXIGR9DN7ZSJQZGJK8JF4F3HDJXRPMPZNEAD8RSAUYW0LWL32V5GJROM65SA0976NXMAWGU94DU0B2JP3FPY99UD1X89ZUDV9M2IHHELRSZG8TTFLGH797PCVV8RFNZDGH7THK6U1CZW3YZ9SD1DZV0VTCLU3G8LROL6NM15L9JXQ64FFZHG7KHA8548OKMFUNLWNP1UFCEBIH5CTID8HWCJ692BKH7DGTJW9KV69JOSW12S9KPK535FZ5JBTZYYXZ224FJ5KJ8VVCZJCJKQD6S7AQGD4BNOH3DR6TMOAT9EIFRA1B7EETQPO39FNETIS709GN3IIEATTIZXTR8L5RY1U396AO0LWIJ8NICYCZVILGS26A5EWE5L59PSJUZ8L9CSFPBJ4QCL32SN0PXGN1MFUEY9AAA1JWOH0KG2V39GZ3N9WFHS7ZRFA3OIY28I8MBBM86XUF59QX1SRWJB0IKLDHXIBFMH3PO19L1LC3X5P4OGYZYFJGLRY7UBUHYJ95597X5XM7LLWXINGJFQNSQPBQ64CO6FNJYK45OD7MQ",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000084921076` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-018946.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018946.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000006871550</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019053</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000042697534</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019019</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000081357599</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-018986</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000084921076</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-018946</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-018946**<br>**Test case IDs:** TC-018946, TC-018986, TC-019019, TC-019053<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-018946** (BR66_TS1_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-018986 (BR66_TS2_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019019 (BR66_TS3_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019053 (BR66_TS4_TC11) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-018946** (BR66_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018946.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018946.json>))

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
      "AccountNumber": "816232143017457223487527",
      "CardDiscretionaryBlockData": "096105429498916525176286750382382453337131243671506",
      "EncryptedPINBlockData": "2B6186363E25B204ACC4387643827A84E066",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189461",
      "ApprovalNumber": "Q44CSU",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "5881604417",
      "WICDiscountAmount": "0000000000000000000000000000000084921076",
      "WICProductData": "74YIJG5BKVVABCSUL0KEYU0IY12P7DFJ1U30M8HE89V4JGS04MUGWTTH1663PFAWJI6A8NS98Y4KUDNX28ANHYTRUX2VDTXNIHVMCNKI1DQELESSYDBRB07M39CY8HUN8K4K11DTMC0BV1FLO6FM4Z2AUVT3KWF82C5K7TJCWMD8KGF8D9KZAQ06B8QW3K8R9ZAUVZYBO40LMY93XPYZOKH1W6NZ1G59430EJIMI6GOI2ZLLXCNEF975PEHSW7OBQW71ADUA87GNFVZ5P7HWXCOLA9KFPI9TPKOWJF5CKMRYH4AQ003E1AZ6V3300LI0MQI49NMMOPXUOX49DCJ8IWKN4BKRST4I2B0OM8MA2QFNHLVE7J4690BA9JP4MQAGDYHEDESXMEAI5YA42TZI1VREY4TD3GR2VNUANEWG0VJU7IXB4VW1P37MGGUQGVNCHLH0SI8WS4M9AOE45KFITI3LSSU512164QJXB2PV0PYAIODCR6KLTSSHTFYKY151X4V87CGZXZKOVHBL7NIAVTC8ZGIYTHIK9DGT2UONU3CH9QRU8SWN1VB6ZLB1HN0L6WY8MPTWP2H7TOLSJXSQH8RJXNZRLII3B4WJ69231PJAZYUGOU5FFQFDY7AXBZEACRVX9JBEQN7CQV5RCEM5LU6VJF1Q4B0E32PNNPHZJ96G41QEB9KLKMNVSIN0APNS0YVGXTS898BZFY8XKIXZE3TE58UYDBBLZ1UXE1FGJHSDU62K6Z1O8HNDYS31JD3B5MVUJGLL28SAXTGCKN5TDSPUXXQBSCYS5QECAMR9UMQNLBGCIHVFGTZ5QJUBZ28D5CA4UQ40Z5LHEZFH2SZOVDFH2GN8PGYW1HMXB8D8V6BHC55PV7E57SSPVX071AWQE9DT1XMELV889ZVAI77GK7LYPULZPQM1CEG0TK9K7OAKSSCZEAF60MFGHDSQFMCUBAP1DACR3OXRXGZBXTJNRLDOB9TIJWAOPH5FS7VPJDZWO7PFCH6T4YLL8M6KEZ1BK80QKPFPAPMJTGFFWMB897KP7JAYHFX8UJDGSBAU5OM0BJW90MCD0WXA97FDFLP3JF73DZOEM8A2S1GSDC50LRRDVRHDGR2MI8SO0DXUXO2AMCCZMHKI7F2YUS6EFM7Q4C2VP9BDXNMEEPP78FGK038S7UBUR0Y1Q2RT3KWNT6YOSYHWRNW2PQN40HR7GDQECLIJ3DUG4GCK17NG5KJ0SQKH2KJFQW12KRUB5FF0BC933HUD9786KK3NQFMFIPM5YUQT9629FSMWJJ4YB83HPJG7K1JY0LWSD0W9GAAHUDD6NFAWZP1IGVYIDYZ7OE9ROVH9N7768B39MVT0QMK2PXDFYLIJHA50UH5H7GI8JMXI2QVXMVM4HA7C8N8KDC2W8158LJBLQBP12NW1EW455BYFZ13IOB2XJE96XD9DQIPI2AII0RJZW6GMUSJD60HDXIQPUET0KEXGZ06BANT5Z823GLN1MQTI8BC09WYA4BBXJ0VO0RQJRLMK05ZHET86L6YVC5USBA4F8QDK1PLMY2Y3MGA8VAW1LOZSCFXV5TRQA2UXFMK3NJEH888Q3KM8X9O5YVUM6J847LDTMTE51EHML7DUZUBMCC3IUBJ2TUIO0V34AM96BGALLAKHP8L6THS7PEDOZ1N6NWDRA9OBL3IDS4LJOHD30RM1AYHMPRJ5AL7LKFL7SLKKHWHSNOW0TJMRXXBVV4ZIE29DVIAF92CGGW5VC9K3D0R8H4XFLFR71SVU49FU4YNN9218QRHGQ97J7ZP2K1A1HKG1G81HYBLFSX0L29CWFICQ9BOSLCVN4MJ69JRB7O65Q49AZ9N4GQGCS7F15YGOWGR5VTBG9U4IPQMHZB9PGSMLF0G2IEL684OG8H94JFJ5XEGHX0XFZDC8URTLWEDPQQEM0BWEEY1LDGN59B6VIRUF4NAMKWJLN1FW4WV4MLMOA2TF2M6LAT887DM1VQV4GQU6H50HQF3ZINAUEOAP22SS7NBD3VC0XKPHZA1B4GHML4EE4JA65ZISW43CL5BCZ7W892A9YSAE84VUP6GEQW5W3RHLC5UPPV03VB8CFI6ZP9STQTID5BMULQBARFGN5PXDE375YQPIY2UY98QJ129GZBGXQTUSPIYAZVIELP5E34NS369AAFISAMW1HSPSOFKORZUVTJFCASJAZVIF794PDU6LHUGNKG67UQ9N8RNBFVRTVEVX454W5ZA08G0OWKMOMJCYMS4GQLPKQTQQS5NVY0PBTHXO6RZY1E9123SV82V3EV5LIR4IYECOGJKPUDWFB7SU26QUC6WKXYRRAC94A4S3D6RBQ5FC4EFHZ52YVQWQWQBPPOV1OEA14M8SAK4P15IVVFFVTLXDCINV0IQCJN259E7ETI6IR77ZF500OHWBJ9U6FQRSUEQXGMEO0OJXIGR9DN7ZSJQZGJK8JF4F3HDJXRPMPZNEAD8RSAUYW0LWL32V5GJROM65SA0976NXMAWGU94DU0B2JP3FPY99UD1X89ZUDV9M2IHHELRSZG8TTFLGH797PCVV8RFNZDGH7THK6U1CZW3YZ9SD1DZV0VTCLU3G8LROL6NM15L9JXQ64FFZHG7KHA8548OKMFUNLWNP1UFCEBIH5CTID8HWCJ692BKH7DGTJW9KV69JOSW12S9KPK535FZ5JBTZYYXZ224FJ5KJ8VVCZJCJKQD6S7AQGD4BNOH3DR6TMOAT9EIFRA1B7EETQPO39FNETIS709GN3IIEATTIZXTR8L5RY1U396AO0LWIJ8NICYCZVILGS26A5EWE5L59PSJUZ8L9CSFPBJ4QCL32SN0PXGN1MFUEY9AAA1JWOH0KG2V39GZ3N9WFHS7ZRFA3OIY28I8MBBM86XUF59QX1SRWJB0IKLDHXIBFMH3PO19L1LC3X5P4OGYZYFJGLRY7UBUHYJ95597X5XM7LLWXINGJFQNSQPBQ64CO6FNJYK45OD7MQ",  // ❌ ACTUAL "74YIJG5BKVVABCSUL0KEYU0IY12P7DFJ1U30M8HE89V4JGS04MUGWTTH1663PFAWJI6A8NS98Y4KUDNX28ANHYTRUX2VDTXNIHVMCNKI1DQELESSYDBRB07M39CY8HUN8K4K11DTMC0BV1FLO6FM4Z2AUVT3KWF82C5K7TJCWMD8KGF8D9KZAQ06B8QW3K8R9ZAUVZYBO40LMY93XPYZOKH1W6NZ1G59430EJIMI6GOI2ZLLXCNEF975PEHSW7OBQW71ADUA87GNFVZ5P7HWXCOLA9KFPI9TPKOWJF5CKMRYH4AQ003E1AZ6V3300LI0MQI49NMMOPXUOX49DCJ8IWKN4BKRST4I2B0OM8MA2QFNHLVE7J4690BA9JP4MQAGDYHEDESXMEAI5YA42TZI1VREY4TD3GR2VNUANEWG0VJU7IXB4VW1P37MGGUQGVNCHLH0SI8WS4M9AOE45KFITI3LSSU512164QJXB2PV0PYAIODCR6KLTSSHTFYKY151X4V87CGZXZKOVHBL7NIAVTC8ZGIYTHIK9DGT2UONU3CH9QRU8SWN1VB6ZLB1HN0L6WY8MPTWP2H7TOLSJXSQH8RJXNZRLII3B4WJ69231PJAZYUGOU5FFQFDY7AXBZEACRVX9JBEQN7CQV5RCEM5LU6VJF1Q4B0E32PNNPHZJ96G41QEB9KLKMNVSIN0APNS0YVGXTS898BZFY8XKIXZE3TE58UYDBBLZ1UXE1FGJHSDU62K6Z1O8HNDYS31JD3B5MVUJGLL28SAXTGCKN5TDSPUXXQBSCYS5QECAMR9UMQNLBGCIHVFGTZ5QJUBZ28D5CA4UQ40Z5LHEZFH2SZOVDFH2GN8PGYW1HMXB8D8V6BHC55PV7E57SSPVX071AWQE9DT1XMELV889ZVAI77GK7LYPULZPQM1CEG0TK9K7OAKSSCZEAF60MFGHDSQFMCUBAP1DACR3OXRXGZBXTJNRLDOB9TIJWAOPH5FS7VPJDZWO7PFCH6T4YLL8M6KEZ1BK80QKPFPAPMJTGFFWMB897KP7JAYHFX8UJDGSBAU5OM0BJW90MCD0WXA97FDFLP3JF73DZOEM8A2S1GSDC50LRRDVRHDGR2MI8SO0DXUXO2AMCCZMHKI7F2YUS6EFM7Q4C2VP9BDXNMEEPP78FGK038S7UBUR0Y1Q2RT3KWNT6YOSYHWRNW2PQN40HR7GDQECLIJ3DUG4GCK17NG5KJ0SQKH2KJFQW12KRUB5FF0BC933HUD9786KK3NQFMFIPM5YUQT9629FSMWJJ4YB83HPJG7K1JY0LWSD0W9GAAHUDD6NFAWZP1IGVYIDYZ7OE9ROVH9N7768B39MVT0QMK2PXDFYLIJHA50UH5H7GI8JMXI2QVXMVM4HA7C8N8KDC2W8158LJBLQBP12NW1EW455BYFZ13IOB2XJE96XD9DQIPI2AII0RJZW6GMUSJD60HDXIQPUET0KEXGZ06BANT5Z823GLN1MQTI8BC09WYA4BBXJ0VO0RQJRLMK05ZHET86L6YVC5USBA4F8QDK1PLMY2Y3MGA8VAW1LOZSCFXV5TRQA2UXFMK3NJEH888Q3KM8X9O5YVUM6J847LDTMTE51EHML7DUZUBMCC3IUBJ2TUIO0V34AM96BGALLAKHP8L6THS7PEDOZ1N6NWDRA9OBL3IDS4LJOHD30RM1AYHMPRJ5AL7LKFL7SLKKHWHSNOW0TJMRXXBVV4ZIE29DVIAF92CGGW5VC9K3D0R8H4XFLFR71SVU49FU4YNN9218QRHGQ97J7ZP2K1A1HKG1G81HYBLFSX0L29CWFICQ9BOSLCVN4MJ69JRB7O65Q49AZ9N4GQGCS7F15YGOWGR5VTBG9U4IPQMHZB9PGSMLF0G2IEL684OG8H94JFJ5XEGHX0XFZDC8URTLWEDPQQEM0BWEEY1LDGN59B6VIRUF4NAMKWJLN1FW4WV4MLMOA2TF2M6LAT887DM1VQV4GQU6H50HQF3ZINAUEOAP22SS7NBD3VC0XKPHZA1B4GHML4EE4JA65ZISW43CL5BCZ7W892A9YSAE84VUP6GEQW5W3RHLC5UPPV03VB8CFI6ZP9STQTID5BMULQBARFGN5PXDE375YQPIY2UY98QJ129GZBGXQTUSPIYAZVIELP5E34NS369AAFISAMW1HSPSOFKORZUVTJFCASJAZVIF794PDU6LHUGNKG67UQ9N8RNBFVRTVEVX454W5ZA08G0OWKMOMJCYMS4GQLPKQTQQS5NVY0PBTHXO6RZY1E9123SV82V3EV5LIR4IYECOGJKPUDWFB7SU26QUC6WKXYRRAC94A4S3D6RBQ5FC4EFHZ52YVQWQWQBPPOV1OEA14M8SAK4P15IVVFFVTLXDCINV0IQCJN259E7ETI6IR77ZF500OHWBJ9U6FQRSUEQXGMEO0OJXIGR9DN7ZSJQZGJK8JF4F3HDJXRPMPZNEAD8RSAUYW0LWL32V5GJROM65SA0976NXMAWGU94DU0B2JP3FPY99UD1X89ZUDV9M2IHHELRSZG8TTFLGH797PCVV8RFNZDGH7THK6U1CZW3YZ9SD1DZV0VTCLU3G8LROL6NM15L9JXQ64FFZHG7KHA8548OKMFUNLWNP1UFCEBIH5CTID8HWCJ692BKH7DGTJW9KV69JOSW12S9KPK535FZ5JBTZYYXZ224FJ5KJ8VVCZJCJKQD6S7AQGD4BNOH3DR6TMOAT9EIFRA1B7EETQPO39FNETIS709GN3IIEATTIZXTR8L5RY1U396AO0LWIJ8NICYCZVILGS26A5EWE5L59PSJUZ8L9CSFPBJ4QCL32SN0PXGN1MFUEY9AAA1JWOH0KG2V39GZ3N9WFHS7ZRFA3OIY28I8MBBM86XUF59QX1SRWJB0IKLDHXIBFMH3PO19L1LC3X5P4OGYZYFJGLRY7UBUHYJ95597X5XM7LLWXINGJFQNSQPBQ64CO6FNJYK45OD7MQ" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `74YIJG5BKVVABCSUL0KEYU0IY12P7DFJ1U30M8HE89V4JGS04MUGWTTH1663PFAWJI6A8NS98Y4KUDNX28ANHYTRUX2VDTXNIHVMCNKI1DQELESSYDBRB07M39CY8HUN8K4K11DTMC0BV1FLO6FM4Z2AUVT3KWF82C5K7TJCWMD8KGF8D9KZAQ06B8QW3K8R9ZAUVZYBO40LMY93XPYZOKH1W6NZ1G59430EJIMI6GOI2ZLLXCNEF975PEHSW7OBQW71ADUA87GNFVZ5P7HWXCOLA9KFPI9TPKOWJF5CKMRYH4AQ003E1AZ6V3300LI0MQI49NMMOPXUOX49DCJ8IWKN4BKRST4I2B0OM8MA2QFNHLVE7J4690BA9JP4MQAGDYHEDESXMEAI5YA42TZI1VREY4TD3GR2VNUANEWG0VJU7IXB4VW1P37MGGUQGVNCHLH0SI8WS4M9AOE45KFITI3LSSU512164QJXB2PV0PYAIODCR6KLTSSHTFYKY151X4V87CGZXZKOVHBL7NIAVTC8ZGIYTHIK9DGT2UONU3CH9QRU8SWN1VB6ZLB1HN0L6WY8MPTWP2H7TOLSJXSQH8RJXNZRLII3B4WJ69231PJAZYUGOU5FFQFDY7AXBZEACRVX9JBEQN7CQV5RCEM5LU6VJF1Q4B0E32PNNPHZJ96G41QEB9KLKMNVSIN0APNS0YVGXTS898BZFY8XKIXZE3TE58UYDBBLZ1UXE1FGJHSDU62K6Z1O8HNDYS31JD3B5MVUJGLL28SAXTGCKN5TDSPUXXQBSCYS5QECAMR9UMQNLBGCIHVFGTZ5QJUBZ28D5CA4UQ40Z5LHEZFH2SZOVDFH2GN8PGYW1HMXB8D8V6BHC55PV7E57SSPVX071AWQE9DT1XMELV889ZVAI77GK7LYPULZPQM1CEG0TK9K7OAKSSCZEAF60MFGHDSQFMCUBAP1DACR3OXRXGZBXTJNRLDOB9TIJWAOPH5FS7VPJDZWO7PFCH6T4YLL8M6KEZ1BK80QKPFPAPMJTGFFWMB897KP7JAYHFX8UJDGSBAU5OM0BJW90MCD0WXA97FDFLP3JF73DZOEM8A2S1GSDC50LRRDVRHDGR2MI8SO0DXUXO2AMCCZMHKI7F2YUS6EFM7Q4C2VP9BDXNMEEPP78FGK038S7UBUR0Y1Q2RT3KWNT6YOSYHWRNW2PQN40HR7GDQECLIJ3DUG4GCK17NG5KJ0SQKH2KJFQW12KRUB5FF0BC933HUD9786KK3NQFMFIPM5YUQT9629FSMWJJ4YB83HPJG7K1JY0LWSD0W9GAAHUDD6NFAWZP1IGVYIDYZ7OE9ROVH9N7768B39MVT0QMK2PXDFYLIJHA50UH5H7GI8JMXI2QVXMVM4HA7C8N8KDC2W8158LJBLQBP12NW1EW455BYFZ13IOB2XJE96XD9DQIPI2AII0RJZW6GMUSJD60HDXIQPUET0KEXGZ06BANT5Z823GLN1MQTI8BC09WYA4BBXJ0VO0RQJRLMK05ZHET86L6YVC5USBA4F8QDK1PLMY2Y3MGA8VAW1LOZSCFXV5TRQA2UXFMK3NJEH888Q3KM8X9O5YVUM6J847LDTMTE51EHML7DUZUBMCC3IUBJ2TUIO0V34AM96BGALLAKHP8L6THS7PEDOZ1N6NWDRA9OBL3IDS4LJOHD30RM1AYHMPRJ5AL7LKFL7SLKKHWHSNOW0TJMRXXBVV4ZIE29DVIAF92CGGW5VC9K3D0R8H4XFLFR71SVU49FU4YNN9218QRHGQ97J7ZP2K1A1HKG1G81HYBLFSX0L29CWFICQ9BOSLCVN4MJ69JRB7O65Q49AZ9N4GQGCS7F15YGOWGR5VTBG9U4IPQMHZB9PGSMLF0G2IEL684OG8H94JFJ5XEGHX0XFZDC8URTLWEDPQQEM0BWEEY1LDGN59B6VIRUF4NAMKWJLN1FW4WV4MLMOA2TF2M6LAT887DM1VQV4GQU6H50HQF3ZINAUEOAP22SS7NBD3VC0XKPHZA1B4GHML4EE4JA65ZISW43CL5BCZ7W892A9YSAE84VUP6GEQW5W3RHLC5UPPV03VB8CFI6ZP9STQTID5BMULQBARFGN5PXDE375YQPIY2UY98QJ129GZBGXQTUSPIYAZVIELP5E34NS369AAFISAMW1HSPSOFKORZUVTJFCASJAZVIF794PDU6LHUGNKG67UQ9N8RNBFVRTVEVX454W5ZA08G0OWKMOMJCYMS4GQLPKQTQQS5NVY0PBTHXO6RZY1E9123SV82V3EV5LIR4IYECOGJKPUDWFB7SU26QUC6WKXYRRAC94A4S3D6RBQ5FC4EFHZ52YVQWQWQBPPOV1OEA14M8SAK4P15IVVFFVTLXDCINV0IQCJN259E7ETI6IR77ZF500OHWBJ9U6FQRSUEQXGMEO0OJXIGR9DN7ZSJQZGJK8JF4F3HDJXRPMPZNEAD8RSAUYW0LWL32V5GJROM65SA0976NXMAWGU94DU0B2JP3FPY99UD1X89ZUDV9M2IHHELRSZG8TTFLGH797PCVV8RFNZDGH7THK6U1CZW3YZ9SD1DZV0VTCLU3G8LROL6NM15L9JXQ64FFZHG7KHA8548OKMFUNLWNP1UFCEBIH5CTID8HWCJ692BKH7DGTJW9KV69JOSW12S9KPK535FZ5JBTZYYXZ224FJ5KJ8VVCZJCJKQD6S7AQGD4BNOH3DR6TMOAT9EIFRA1B7EETQPO39FNETIS709GN3IIEATTIZXTR8L5RY1U396AO0LWIJ8NICYCZVILGS26A5EWE5L59PSJUZ8L9CSFPBJ4QCL32SN0PXGN1MFUEY9AAA1JWOH0KG2V39GZ3N9WFHS7ZRFA3OIY28I8MBBM86XUF59QX1SRWJB0IKLDHXIBFMH3PO19L1LC3X5P4OGYZYFJGLRY7UBUHYJ95597X5XM7LLWXINGJFQNSQPBQ64CO6FNJYK45OD7MQ` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with '74YI'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-018946.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018946.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>74YIJG5BKVVABCSUL0KEYU0IY12P7DFJ1U30M8HE89V4JGS04MUGWTTH1663PFAWJI6A8NS98Y4KUDNX28ANHYTRUX2VDTXNIHVMCNKI1DQELESSYDBRB07M39CY8HUN8K4K11DTMC0BV1FLO6FM4Z2AUVT3KWF82C5K7TJCWMD8KGF8D9KZAQ06B8QW3K8R9ZAUVZYBO40LMY93XPYZOKH1W6NZ1G59430EJIMI6GOI2ZLLXCNEF975PEHSW7OBQW71ADUA87GNFVZ5P7HWXCOLA9KFPI9TPKOWJF5CKMRYH4AQ003E1AZ6V3300LI0MQI49NMMOPXUOX49DCJ8IWKN4BKRST4I2B0OM8MA2QFNHLVE7J4690BA9JP4MQAGDYHEDESXMEAI5YA42TZI1VREY4TD3GR2VNUANEWG0VJU7IXB4VW1P37MGGUQGVNCHLH0SI8WS4M9AOE45KFITI3LSSU512164QJXB2PV0PYAIODCR6KLTSSHTFYKY151X4V87CGZXZKOVHBL7NIAVTC8ZGIYTHIK9DGT2UONU3CH9QRU8SWN1VB6ZLB1HN0L6WY8MPTWP2H7TOLSJXSQH8RJXNZRLII3B4WJ69231PJAZYUGOU5FFQFDY7AXBZEACRVX9JBEQN7CQV5RCEM5LU6VJF1Q4B0E32PNNPHZJ96G41QEB9KLKMNVSIN0APNS0YVGXTS898BZFY8XKIXZE3TE58UYDBBLZ1UXE1FGJHSDU62K6Z1O8HNDYS31JD3B5MVUJGLL28SAXTGCKN5TDSPUXXQBSCYS5QECAMR9UMQNLBGCIHVFGTZ5QJUBZ28D5CA4UQ40Z5LHEZFH2SZOVDFH2GN8PGYW1HMXB8D8V6BHC55PV7E57SSPVX071AWQE9DT1XMELV889ZVAI77GK7LYPULZPQM1CEG0TK9K7OAKSSCZEAF60MFGHDSQFMCUBAP1DACR3OXRXGZBXTJNRLDOB9TIJWAOPH5FS7VPJDZWO7PFCH6T4YLL8M6KEZ1BK80QKPFPAPMJTGFFWMB897KP7JAYHFX8UJDGSBAU5OM0BJW90MCD0WXA97FDFLP3JF73DZOEM8A2S1GSDC50LRRDVRHDGR2MI8SO0DXUXO2AMCCZMHKI7F2YUS6EFM7Q4C2VP9BDXNMEEPP78FGK038S7UBUR0Y1Q2RT3KWNT6YOSYHWRNW2PQN40HR7GDQECLIJ3DUG4GCK17NG5KJ0SQKH2KJFQW12KRUB5FF0BC933HUD9786KK3NQFMFIPM5YUQT9629FSMWJJ4YB83HPJG7K1JY0LWSD0W9GAAHUDD6NFAWZP1IGVYIDYZ7OE9ROVH9N7768B39MVT0QMK2PXDFYLIJHA50UH5H7GI8JMXI2QVXMVM4HA7C8N8KDC2W8158LJBLQBP12NW1EW455BYFZ13IOB2XJE96XD9DQIPI2AII0RJZW6GMUSJD60HDXIQPUET0KEXGZ06BANT5Z823GLN1MQTI8BC09WYA4BBXJ0VO0RQJRLMK05ZHET86L6YVC5USBA4F8QDK1PLMY2Y3MGA8VAW1LOZSCFXV5TRQA2UXFMK3NJEH888Q3KM8X9O5YVUM6J847LDTMTE51EHML7DUZUBMCC3IUBJ2TUIO0V34AM96BGALLAKHP8L6THS7PEDOZ1N6NWDRA9OBL3IDS4LJOHD30RM1AYHMPRJ5AL7LKFL7SLKKHWHSNOW0TJMRXXBVV4ZIE29DVIAF92CGGW5VC9K3D0R8H4XFLFR71SVU49FU4YNN9218QRHGQ97J7ZP2K1A1HKG1G81HYBLFSX0L29CWFICQ9BOSLCVN4MJ69JRB7O65Q49AZ9N4GQGCS7F15YGOWGR5VTBG9U4IPQMHZB9PGSMLF0G2IEL684OG8H94JFJ5XEGHX0XFZDC8URTLWEDPQQEM0BWEEY1LDGN59B6VIRUF4NAMKWJLN1FW4WV4MLMOA2TF2M6LAT887DM1VQV4GQU6H50HQF3ZINAUEOAP22SS7NBD3VC0XKPHZA1B4GHML4EE4JA65ZISW43CL5BCZ7W892A9YSAE84VUP6GEQW5W3RHLC5UPPV03VB8CFI6ZP9STQTID5BMULQBARFGN5PXDE375YQPIY2UY98QJ129GZBGXQTUSPIYAZVIELP5E34NS369AAFISAMW1HSPSOFKORZUVTJFCASJAZVIF794PDU6LHUGNKG67UQ9N8RNBFVRTVEVX454W5ZA08G0OWKMOMJCYMS4GQLPKQTQQS5NVY0PBTHXO6RZY1E9123SV82V3EV5LIR4IYECOGJKPUDWFB7SU26QUC6WKXYRRAC94A4S3D6RBQ5FC4EFHZ52YVQWQWQBPPOV1OEA14M8SAK4P15IVVFFVTLXDCINV0IQCJN259E7ETI6IR77ZF500OHWBJ9U6FQRSUEQXGMEO0OJXIGR9DN7ZSJQZGJK8JF4F3HDJXRPMPZNEAD8RSAUYW0LWL32V5GJROM65SA0976NXMAWGU94DU0B2JP3FPY99UD1X89ZUDV9M2IHHELRSZG8TTFLGH797PCVV8RFNZDGH7THK6U1CZW3YZ9SD1DZV0VTCLU3G8LROL6NM15L9JXQ64FFZHG7KHA8548OKMFUNLWNP1UFCEBIH5CTID8HWCJ692BKH7DGTJW9KV69JOSW12S9KPK535FZ5JBTZYYXZ224FJ5KJ8VVCZJCJKQD6S7AQGD4BNOH3DR6TMOAT9EIFRA1B7EETQPO39FNETIS709GN3IIEATTIZXTR8L5RY1U396AO0LWIJ8NICYCZVILGS26A5EWE5L59PSJUZ8L9CSFPBJ4QCL32SN0PXGN1MFUEY9AAA1JWOH0KG2V39GZ3N9WFHS7ZRFA3OIY28I8MBBM86XUF59QX1SRWJB0IKLDHXIBFMH3PO19L1LC3X5P4OGYZYFJGLRY7UBUHYJ95597X5XM7LLWXINGJFQNSQPBQ64CO6FNJYK45OD7MQ</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-018946</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>QFNUROXOH3M1WF5086SD3IZ6C492BS7DL8S3RLCG9AN6DWOZ7LTDDSHEGXCSJVYK9CZBWKYI8CCDTRDD8FY2CXREZT0214OV0U7YU8Z1RZV1VSP806KGX5DFPLSD1K5VA9XFG9LN3O18ODYEMZOAUQCHWRRHUR9UC4W3XBT0I9BB3WFK6Q9DR8YPHYN8H0S63Y0NY6O70OK7XJYGI9EGI7WTTB4O5BZTZJUW9OPP9URM7UAYZPDJWMYSRAK86YADDCSTNBOE1GSW272DVLBS1UZ8R78QMLBSU4RSZEAEBGADVUY0EB8DS3G0UBRD4NMMD5W5M4PAIMGH9DAUB4NBW9OBJE39YEH0VSDZ2LQJ60YE2TQBHJJYSB49ETX7GN07UTJPQY2VRXZ6B7RDV5RYNDRAQ6P477XWL2WBIBUGTX4HODCEOLOEJ7GNPDI990Z4DGWLAWVZ09ZG8KOLHJ18VAZ2CS19WJJI64L3S5S8JE6SB9FV0S9KGER1X63PL19YZ44J9IS0CC0GXNMULY5YDLAR39HYYD264AVVKAM4TRUKMVHGTLGJXAE0E83C94Z7CN8BLR45PPGTK4LM9M62KVV0M5YW0XT9T51ZVQYD54SFIYCP81VUT93MP9IB5RTJ6XUPZKMATK3RV5CHSUXKN77PRT4D5017SVAEJQ4BK8YX16V7N8A1NE61961IWD3P8EIP2UEHYPIQRS5F2H09OBY1B2OYSE1NCWQNBTM9QX7C32F0SBCCTJ7CDJHSQIAW333OCTDP3850364W23RKQOLR0Y7JP7VNFS59S0Q2W2NJZQJX15WA0DJP42VQG4ZRHELF5C14SN36RLB5L9JQNVPJVZYFKE9VQUPQ8FQT87IPML5APCYCDB2YR4E027DRFKWP875DMIPF7TIERW5B72M6CK2FIGZOKU1VX9356J5H7146460HE7DXYOP8XFKMEZCK7JQS2VHE4R3961K6HW285JIGEFPRTLHYCM5EG2J1IC0OGDDGTMWIZ5QPEFPOO6HWG9XICTG8MSDPDQ6ZDV2XEBGWM2NNINO64W4ESGANEV2XI2PSIC2ZM9F3A0GRL2BK1VT0XU5K0IJ75B8QIZ5OA7ZKV5DR40ONEJP6ZM6TEYYXHUFTFA4QEL5MYX19R3SIMTYFDN74XO5M1WAJHOGHWYOCCVUJEXGTV55OGCBCSRTT3605WTFZASIBQIJZ6IWIVEX4YTYK1014TJGMSYV9RPTQA8384DB3WLL57NSC47049CC763TAGBQ5K94HPRFQES6WMXDQB4M92P6YX8APVXUNCJ83ZNMX6045NL1KU3LRHKXLBA72V0G2UA5T5PUFX4TO0ZKWW7WD1ADIJXIVKTAGM29QZT6KEWM6A36BD5MJS5PZHB8VQ5QSNAMDO3PJGXX35TM9MU4NHROAJEHXG5H9J28BZYP8WHM8WV1J1W2CPDO31S76G15B2DZ27RDO62PGWALX0GE3CDM1C4VGLXSSVN4WUEBHH7AAZLBLYR11E23BBU6O13X6WV0VHGMWRGQBOMR4BBEJFCG153O845922KXK9TU9YL4DR7TFATBKY2C0AUGAHYCSAH1V0LFS8BCRD6ONIK9BSYNIJD9IW1ONW1K11AAP3CI9CP2ER9TRK7ULIYZI0AJ14O5GV04HNJIGX7FHBOYSZ7T237VN23R44E7MLJY968ITECYWK8SATSJPVRASJPYTTJ5N0F7APY3ADE10P8FL7NX9KCNT3JX4DW5FS1C9JSLFD3VDZKNRE79DWZUN46ACUYRC35R8C3MN4IIXNHD08L1EMLMK26935W45RVCNWGWEQZTXHOOA90O03RC4LNYY0T0XRWAUL9J5CC0R95MIO438F18J56YG9Q8GQUMH0MT1V4FDZBOG3PIK7B3LSWHTDDW7ZYDU4DE4XY83QXW4K13MT1PK4204I9T7B3QWR7QTSL8VPH7AO7W248TFMH6UUJK85R7M467OOOWLMMAGVYRRG2WKVAWOXQQZN0IXCP2QG43TSH9WE8G98O5RJ4XR4VTNXZ78ACTXL865A0B84QJSP0WXT9GZ5MU37A2990Y56M1YHYHDJST6LPR6MZLEDDUQFDANJFPUG2RQQLGO6O1S6HHYOK23GO2RYP6QJ94BIJYG2DYNJGL8CNMRRG7DIRJ8K9KK8P1QPCQ0FAHVPT2SZ9UNIVTPRC2G0C3W913T628KMXNU6LRPV4ZYGMQL6EMCNFA4YT31C5BPLKC1AF3P1U65L1XCAAJU3KRX3NPIPQE0BEVB5YRCFEOZ5OEHT4DB4O12EESD1CM0OZYAPT97X616GJ4417QYL7QXQYSO6F6NMJKMB5TP9NX1HCXOH0HPH54T8AABT59Z7BK8EVNYTZWACE1YTSOD6N4N31RI3GGKJJZKFBAJCXQWR525Y6TPVO41AF5M2WH5T2QQHG3YRMYEEILE4B8H5IA8ACA00KCDZM8KXC4NW6ZUEPFDRHLEOD9W19GYO7IUJF5BH1KXW7IPAUSNYQEQ2JF46V9PFM492TQY4R4AXV5YSOS72UHX7HC89KM9FQRABV08K5LNIUISGVIP41NL9BNQ3IONT0WK3LZZ920LWP4E0LTFEKDAS0B6TX9MQT4TPD4P77Y1FW223BO0EXV965ALMZUEE8OV5D86CMPPFHT7ITDIAF5V61TNJND8F3GBNCH444RVSU3WKKAMWE78D3ZVWWINAN3EN7BABQI9WS25KP1O4M1ZVLZUDCD5MN1CTS4HXU1H73QOG73RVIDIYC5K4ZHBQR198QS88SKOHEHM1XZ9RRINEV3Y2T54FO0S933J2NJSQFFXFJYKCBH3Q2PQD5IUDG9EDLRSWX727R4QJH5MZF5WRJARMB3OT16FSZM5DWVAEDYP0VOGE89G2TSVMUQ7ZFVKJJNAN67H5VO21OA4EWBEA5TD3WTT85ETA9U8MCTZ7E9J09TZK7O65WUUWF92CCWIZDJRDPWIZEODH</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-018986</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>Y2V7GIGC19GIJ06LVKE8RFF9W9L87954BVC00BCZJ3ECT8QF1RFSS5VZC51Z8VYS7EFZQOF49YQPIU3X66HVHW4HJL6AO4IR17EZSACCKZ8ECQGIL1R0RJRN8HTRXOPO7TRWND5F52NXP5JI79C0HO7GSIUH28JWOSURA0NXQZRTE9WC2SPUW3BCMG7U634NMAGEG8CF1WBVGPR5JZL1SLNFPYCOBZCVKAGW5QEJLAQ2BGTAVG1GQCRIN0XV8HHDAWCNEQD2YGCE8J8ROBFSTT15VHV29L4N3XL8YK4Z5F761JLM53881MKLSNHYYLJH4HA9BH1AKH4BWCO3EKH5VUJ3CHJ3FWKHBIT7WHKMK49PJ93T6BCCH84XOFX4RTTECKOO0QCLGVRDWHT8CWWMZIALON04HBN4NS3S8XVWBTSY6GZOJ6S4MHBAQBS8ZR1SBWRGY4E9S45Y90P1GW4C18JG1SNVPAC5X82ZL8X5HT2MH0BVQJHLX5EWATYUYOVCCDIDQEH3HEB4Q06D0T44NEAV5ZHGWSJMVG0NAHY54HT7D5Z2JBU8HGQH9F57SPRC711NEQMOLKWNNW6KP84DIDA5RZVMUTSGCBFQYDCHGCIPSAACCQD4IDQ7N4IID108YNJDGLC0F7EQ7CP51YV14IXMHA8PXRNEIBV4UDRANTSTD3WUG9LZCAA5BO2GLM1XLOJ16Q4PHX93AAX16J44TAO7Q0GR8O1Z1VKFZ8ZYHLO26U7C5YDC6Q0S1AIN6XNWFAKI5VD2EP4B832P5Z2PIQHMP3GKRL28Q1B4QD7TLYYHULCWF6XAZ3AZ9ZJJOHDG1JHWRPI7VKDFYXKW55BJCUUN5RJS4S08AX86X1CMNUYBSIAIZO5FJJAYDRZSXQMYBBVCM1SZJ8AI9YDURFUTNAMLJ8DCY70K895S4OQLUPAUJGGBP6PL00EA1USDY69CEF8SQAVE2R6SIQJ50HPO1A5E7R5LATZUSA4UYVB2HX2K96M65WKBST6AT3NWZBDP3I3UYLSM07RUD6F66SUSB1QCMG77RD68WF0L3TD86GB0CZ1UAAPE0ITU81JN23RO5L7EB8MSN9A0J67DVUXZ7MRI0V7SC3UCG8LC0DFSBNNMJ8BCX960Q352ZWJDRNFJAWEOZN7QZN8NZJBF1XBXIGCHD4WFXNO66AYC758T46TIP98JCB3F529Y4K1G4PPPWYLKAC7WVJRYPD0CUB3DHYPYTFU1QH2GV4U934D3CNRQTLTBU0VSGH6FFX3TM1LQLVNMURBIFQ8RJMUINQG7TJHR97E9IIFA4HE2MLAP4MWC4R805X91QPYJ9TYXX8XR0OU3EBYX20DOE35B29GVG86YUV3PCRVFEFM63NJBKOIRAGWMCXKRD7MDG7IYTXMNY67TEE63CSFLPU2NZH8WI2EGR0VNA0VT1S06SFQBJYKSR6EEWR3S56OWDASMPNW4VWIAYBUAOAWQY48EDW578OZ2F02CRPQ73USNX38NOJQ2P9KBDWEDJBDPMWITWTDKHDTBNU4XCS15NEN46SADDNWZL2UVCCZUXZV4XMF973A4571V0Y0K84P4A172IO2O2YK54RCJWY8VU5RP1IJ9GRH1F5TJZNABA8F70T0UQP0R7GRE97YFXB5QLHOCIBP7BQW1GQDO73Q3IYJQ5WMVAPK7QFK004B3AZCCQWFZX3BVOD3VNQ11WKYYWIOJWWDAVYO9C58S3HRIYIE6SEISGNUNGLU8IFJ14RJFCYUDH3G2UJU2E1795ESXN5Z3E0Q440H7RNL8FDJQDGDVT9C6TQ4RXC6JI1HVTJNKA3H4UIVDE8T50ZH7FWI039XEOIQTLBCKHVOHOZ0HT8VJG2UPPG28E42E95X2FRT0JOUGIC0LVYPL2OHMFH7HS7IMF79C5S3C8M9HBVQSBT6VMFKDRH0WNCBBHET5XYX8YG46P2E9F75JA2087KTBWRTZWU7H23PEF2PQYQS5UJL0RRY74OF19LYVDC3JFSE0O7XBEAWK4DHPBF8HTA5G69ZBGTYB37NGKJ2O2YBBDYOOYYH32FJ2NYDDXOBEPZ4Z88UY8TJSDXLL4N7FJNBI0U1OUE7XVVSQ00UNIRNB4GL7D9LY18M0DZ0NHG5B1HDDQBM9T7FL9S2QG2P4D6NS0L10RLHFRMA40SU4KAX63UV1BKGZE4USS0FEXHFLWA4JCXGOOC3MPJL0RFHCFIYCLYM0X5LUAWYL82YMGVE44UYZF3NAP2MSD3EO9MBBSXSKJS38LWDRESTGSEU1GF08V2ROVF1IFGPEJD7WR1LPHIMVNWSYGEU0KL2PMC9IRSP72PB232WY2R9XDWPH43MJCILB765VN2IB62J5T5D5F2K531U83Y2TIGS5PP9MCL5WHSW4D1WA3QN161G7XVIIST6LWWTP4V2ZN2GQKXVZSKBCGR1UOY5ZKOI4BJV2BRO1WMK58NW5L6YHA3G0SFB78O6C35NPD2VTJBE782F3NIQWDCQIEBDMS606ISC7JIY9Y69JZTWDR6FE45ZWSQTZ4XZ2D7AL5WAWS8YDZG9D1NNJG739JSXA2U9RTEMYQSA3PIPA5T2RPRPWBJAW4F582UJX8U235WHC7XXC73IPSBI74DDSMHXNCU7PLJNMDVVWPXALARI1G11JLEEUMWBVIJUOTM72EQHUJ8H3LQDSDQDB3SHGM316788ZVW4PXCXVPZG8MGUJTQ9JERIB5JPAWZ2VVRU68B0FQDOXZHKCGMC9CV4J37W82VRBI0U4CAPM9CL3RJES0XX636D5LHW5GGRLFD55ATEKAUL3LJGGELG67CZND40AHV5G9PQETY32RQL6UN1FAG5ZTGVSCGPJLI8K30LIOCGJ9DWYQ73C0DE2R1II2P1G0X7R7XCTZHBC19N6XU6DN8L1PAF8HJIKVTCPG8NWZ0DJ3NH3M8KWDM2NJ55C7EFMMOQ1YD5WMO9TBQZV45WFJ5584JP7APZXE</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019019</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>ZEGI0I4ML0VSZJO08FZWRFHGUCO9C1I8ACLU3UYUYLT3NNF8QOEA88GRCUAFNOLZQ8LOM1O0IO6HS8L93SZJ86NNNA1LHEBFIF0BQ2T9ZT9LXSKHICEUSODK67JWZ0VFNCFLNMRQ19ANGCLQD57MDF8E1NG5K19NEWX2A0SDF7P8BORZMLIWGQYEVNR8NEOEJ246JXPT36UP0QGJBMK3SCKKY9UPI01IBXALQ3I0ZS8DSF6DXRN8TCV3FLSUKYY79B9BN1M8I6ENZ8ICEOIUW5WP4WQEC79A4JWY7I3D7T2DVPE9FNKK6GKDS1TS889ZWQTOCZYJS9UFBN6LC0289M67VDVHAFX46OU1CRLWT4G9AIL46GPXVLNKZ5V8FZ9610ILLW6HDF1GF8ZHUM3JONXXKESEUPU2QS2XPDH3M2NLKY1GWKRE6I59G5BFG4DK2CBQ0IDD8T5PGNJW2ED1PHIFUL9VA6BO7GWC2B4QHHZGOMY53DSDL7GN0T7AZWW85P15GHDCANJXF6NW6F5O4A7MLX53G0KZOSUF0FCBM8NB99142K9S76HL1RKOR8CIYHD6MMUJEFR3955PW6MU199GBJLNDGAZGZ1KIMU0SI4PVEN1M22C6EBP90M1IVOTDD5RS0XGM4OXDKCRADUL56S3PBSJC8KVBOCG0IJYHYL6RXON3JHGZW633GE1KO6FQFN6L1A9DCRSLPTW1UFZ3PLJX05ZJCO6AUP1GRIXHFUW3CYPHMZ88WI9QMEL84WPQB5F7M8AQI3XKF4UCGEIE2DER7EVS0U8R29JRB5K8GBWYMT9811T289R4YPIXDS0PZAYUZCZGGI9VMDIZTXVF1MP31Y1CLGDDWUU28CHBF9HEWAANRC8BOHRZ0MY7K9YD3E7S0Z5XG8DY12SX4EEZI169OEB5LDBAP3ORP19KD0HZ4OZZ3NG6G0IRV2IHGWYIOOYS5VU7CVW9FWH9Q1RGFL1R3IJBTP5IFF21PVXUYKH2B5DMZZ4ONHCPK1DKEAO8VI11BL5UGCNPV14GF4ETQBWCS9M49Y7LENKC6BOAIVF8OTXP2EBEUHNGBF7GWHY20KWJIPX90MJQFZLV2P6W5OBPLRRCQN4EW9JFV3JXRIPJJ9DD6QIAXYY7DHCCHUIHT27ATCSPHPT9QQB8EZBKZTQC2FP5C8TTATIYMABN2FEMZWKTQBTTMP73DJ0CL0I4WHOIOGHPT1IAPBS18SGSSHMQDMS4D5ZHHZRCH3V3FP157LJ1U0TZA7YEDLTKIPQW8YASFKJTDUIK2B2JRFS9JZ78CJ92PJF4SDAWRYXBLMPUOXH6QO8ELG0G6E0BXJYK3PCYLNSIWLVPO4JRZGUFYFFPMSYCR417S7ILMEIBRBMP0XIYNU1QYZ7XE8CC13V2SYPTDJBS3I5FF8400EV4MKVIPUH06IU2V9J5H0CSVVI1699K2DU7VRNIVTNP0CAAPZCV9WUZKCC3ZB7Z8X5COGRT3S1BEZLTT06IRUN444FBOJ9F91LBV92DUPONRXIUCVY5BSPP38PNUIC5DYL0OUAHUDS4HQ5YTB11HYAYQMWTYBRLEZACIOAO8UZ57VH4PRN433G9YWOB92WC0SU3U5ZUO9CBK3SRRSKA2HP3OHTM7U6GJ944OJNLVYZ91GK0XA5L0CJ1ZI8RC6ILUECJ72A5BTYW8D419DOQGAPLO5VB61ZPBK2GGX2QUCDAQZWQ7YCQ7U65HD4TZVYX37BOC6OBVDS8RWGCS9BU62JZBEAPVKGD69VA5UNHVPEX2TBBAWD3SWHBYN77ONOCP3C793MYA0OOABSQVR6I1QFIGKNPXCKUHK8GE3W1Q909826UQE37WN9EVTRIN4K58O63FC9VP02XDVQ56EKTWKRXH7EEBBM5SUBUA5GZ7VN6KIPS73P4RVCOE0JA3BOYQT6W03OSP9EIWH28XR9RZSMEO7AI4U73MHODS5SCJOVA2JA1I0Q1E2KYTKCCVTWD7H8MQVGT5J6929ORSWJEIX2P6LHP6BVPM8ZU4JVH7UNB5H71KN5JNA7MNI1DBLYL9EP3P15GGPICDR9NKXGYTAX5A7BYT2ADFYPSZ86RWU2KRLVKYO1IE1IAWXUM6SXI2L1ADVVGUIV9F93WZN953E4470CL2CPG9CSUSVC4WJKWS4U0DDRY299UYJDM6HSFD2BD55EJEC41DYWEYFW5SJXHJRYYED04TO2MR2O9K0HB30CQ2A94MB9MUMNGL8PKW4MAUFN3PI50ASFED1AQ9VK17V2P5VP1KL3ZODJHWPNPCS86079G8U7SFA7MQD4NBQECUUB4Y293ZJ8F6M3EW8VT57RYD0UP2BLRJQSOBQCB8EYMFMX3PZN66R1J76S5JFB70Q2OEZ6ATQ8DQFX4UX9XA0YWUJMKD9WBFTKQLRZ6D8XNKES2X9O4PSA2TUDQ4KD0EPD3CV0TBVGYN0PYT5A9GN7ZVSDBL1M7U5PEEZZ0MMHS25H4HX984VWOQ5MQKN1ABFEP618H56OXP6VJN8STZJLRS6O78K20IX7JMGR0I9BLJ4H2WXHXSSCIDLA0ADUWTQ2PWDLE0TC3MUIKZI4UJTZ28F433OMB9HF7SROS43FBBFYLZKHAVD7WEB420IY4LGBKCDF9W2Q11DBHCX3XBVQ1DVQXTN1K67JS8EJN0CFBFY7LDEWZL7O3SREK9JTJL90N4BM5PXOO6LUQTOZ37NQS63WBAD16O9LXU7HWGUOIC8ZUU9PLPS8SL5YE5DSNAVCFJA6HEFU0S39681TLC9JXJZKUARBIJIRY9K5SG3P5028LE0SUD90Y0092XKICJZ9EQ8KCXV4L1XEDQZLJXNBZCHNU54M04OJW29B8C72YOZS8N45I5HM43FFGXLD93US0KNB7HFAWH1KBAFMH60T2GIP75IK2DDOIO1XVPKPXEB93XUEBQJJK1OLN722C395OA6HZ9OJRVLPH0EI03NS3NWUHN781R0IJ</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019053</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-018965**<br>**Test case IDs:** TC-018965, TC-019003, TC-019037, TC-019071<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-018965** (BR66_TS1_TC27) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019003 (BR66_TS2_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019037 (BR66_TS3_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019071 (BR66_TS4_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-018965** (BR66_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018965.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018965.json>))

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
      "AccountNumber": "695046077612739111981229",
      "CardDiscretionaryBlockData": "101541406344644368963465026971048028631991798821660",
      "EncryptedPINBlockData": "C1C8A22E0ADAC2A3CB2ED2A36CC504FD776E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189651",
      "ApprovalNumber": "Q44CSU",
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
          "VariableInformation": "7664"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-018965.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018965.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-018965, TC-019003, TC-019037, TC-019071</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019055**<br>**Test case IDs:** TC-019055<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019055** (BR66_TS4_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-019055** (BR66_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019055.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-019055.json>))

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
      "AccountNumber": "523985646477243600073054",
      "CardDiscretionaryBlockData": "782417241224323872162513764627915125037816231877559",
      "EncryptedPINBlockData": "9657BB77950EF36314D8E125A07476E353D1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "190551",
      "ApprovalNumber": "537OHK",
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
      "TokenPANSuffix": "1326",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-019055.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-019055.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-019055</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-018966**<br>**Test case IDs:** TC-018966..TC-018970<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-018966** (BR66_TS1_TC28) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018967 (BR66_TS1_TC29) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018968 (BR66_TS1_TC30) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018969 (BR66_TS1_TC31) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018970 (BR66_TS1_TC32) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-018966** (BR66_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-018966.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018966.json>))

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
      "AccountNumber": "171633529497636165440758",
      "CardDiscretionaryBlockData": "869688596774607936391250036392683874937857377346341",
      "EncryptedPINBlockData": "46DA5C12D7913EEC3A1694CDB19E7415E0EF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189661",
      "ApprovalNumber": "Q44CSU",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/deluxe_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-018967</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-018966</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-018970</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-018968</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-018969</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-019072**<br>**Test case IDs:** TC-018950, TC-018952, TC-018958, TC-018966..TC-018970, TC-018988, TC-018990, TC-018996, TC-019022, TC-019024, TC-019030, TC-019056, TC-019058, TC-019064, TC-019072..TC-019076, TC-019078..TC-019098, TC-019100..TC-019111<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-018950 (BR66_TS1_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-018952 (BR66_TS1_TC17) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-018958 (BR66_TS1_TC23) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018966 (BR66_TS1_TC28) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018967 (BR66_TS1_TC29) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018968 (BR66_TS1_TC30) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018969 (BR66_TS1_TC31) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018970 (BR66_TS1_TC32) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-018988 (BR66_TS2_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-018990 (BR66_TS2_TC14) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-018996 (BR66_TS2_TC20) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019022 (BR66_TS3_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019024 (BR66_TS3_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019030 (BR66_TS3_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019056 (BR66_TS4_TC13) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019058 (BR66_TS4_TC15) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019064 (BR66_TS4_TC21) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-019072** (BR66_TS5_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019073 (BR66_TS5_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019074 (BR66_TS5_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019075 (BR66_TS5_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019076 (BR66_TS5_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019078 (BR66_TS6_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019079 (BR66_TS6_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019080 (BR66_TS6_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019081 (BR66_TS6_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019082 (BR66_TS6_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019083 (BR66_TS6_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019084 (BR66_TS7_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019085 (BR66_TS7_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019086 (BR66_TS7_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019087 (BR66_TS7_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019088 (BR66_TS7_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019089 (BR66_TS7_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019090 (BR66_TS8_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019091 (BR66_TS8_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019092 (BR66_TS8_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019093 (BR66_TS8_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019094 (BR66_TS8_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019095 (BR66_TS8_TC7) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019096 (BR66_TS9_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019097 (BR66_TS9_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019098 (BR66_TS9_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019100 (BR66_TS10_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019101 (BR66_TS10_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019102 (BR66_TS10_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019103 (BR66_TS10_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019104 (BR66_TS11_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-019105 (BR66_TS11_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019106 (BR66_TS11_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019107 (BR66_TS11_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019108 (BR66_TS12_TC1) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019109 (BR66_TS12_TC2) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019110 (BR66_TS12_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019111 (BR66_TS12_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-019072** (BR66_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019072.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-019072.json>))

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
      "AccountNumber": "983413259339612971278674",
      "CardDiscretionaryBlockData": "646860724901212766127337212092010575592276555330594",
      "EncryptedPINBlockData": "93167D5376643FE3F0161E06FA59DD0A39A6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "190721",
      "ApprovalNumber": "LYGHWH",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-019072.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-019072.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-018950 (step 2), TC-018952 (step 2), TC-018958 (step 2), TC-018966, TC-018967, TC-018968, TC-018969, TC-018970, TC-018988 (step 2), TC-018990 (step 2), TC-018996 (step 2), TC-019022 (step 2), TC-019024 (step 2), TC-019030 (step 2), TC-019056 (step 2), TC-019058 (step 2), TC-019064 (step 2), TC-019072, TC-019073, TC-019074, TC-019074 (step 2), TC-019075, TC-019075 (step 2), TC-019076, TC-019078, TC-019079, TC-019080, TC-019080 (step 2), TC-019081, TC-019081 (step 2), TC-019082, TC-019083, TC-019084, TC-019085, TC-019086, TC-019086 (step 2), TC-019087, TC-019087 (step 2), TC-019088, TC-019089, TC-019090, TC-019091, TC-019092, TC-019092 (step 2), TC-019093, TC-019093 (step 2), TC-019094, TC-019095, TC-019096, TC-019097, TC-019098, TC-019100, TC-019101, TC-019102, TC-019103, TC-019104, TC-019105, TC-019106, TC-019107, TC-019108, TC-019109, TC-019110, TC-019111</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-018963**<br>**Test case IDs:** TC-018963, TC-019001, TC-019035, TC-019069<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-018963** (BR66_TS1_TC26) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019001 (BR66_TS2_TC24) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019035 (BR66_TS3_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019069 (BR66_TS4_TC25) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-018963** (BR66_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018963.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018963.json>))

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
      "AccountNumber": "695046077612739111981229",
      "CardDiscretionaryBlockData": "101541406344644368963465026971048028631991798821660",
      "EncryptedPINBlockData": "C1C8A22E0ADAC2A3CB2ED2A36CC504FD776E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189631",
      "ApprovalNumber": "Q44CSU",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-018963.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018963.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-018963, TC-019001, TC-019035, TC-019069</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-018937**<br>**Test case IDs:** TC-018937, TC-018978, TC-019045<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-018937** (BR66_TS1_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018978 (BR66_TS2_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019045 (BR66_TS4_TC6) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-018937** (BR66_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-018937.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018937.json>))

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
      "AccountNumber": "695046077612739111981229",
      "CardDiscretionaryBlockData": "101541406344644368963465026971048028631991798821660",
      "EncryptedPINBlockData": "C1C8A22E0ADAC2A3CB2ED2A36CC504FD776E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "189371",
      "ApprovalNumber": "Q44CSU",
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
          "VariableInformation": "78971801"  // ❌ ACTUAL "78971801" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `78971801` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '78971801' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-018937.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-018937.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>40052451</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-018978</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>78971801</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-018937</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>96394294</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019045</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019055**<br>**Test case IDs:** TC-019055<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019055** (BR66_TS4_TC12) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-019055** (BR66_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019055.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-019055.json>))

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
      "AccountNumber": "523985646477243600073054",
      "CardDiscretionaryBlockData": "782417241224323872162513764627915125037816231877559",
      "EncryptedPINBlockData": "9657BB77950EF36314D8E125A07476E353D1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "190551",
      "ApprovalNumber": "537OHK",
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
      "TokenPANSuffix": "1326",  // ❌ ACTUAL "1326" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `1326` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-019055.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-019055.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>1326</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-019055</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-019074**<br>**Test case IDs:** TC-019074..TC-019075, TC-019080..TC-019081, TC-019086..TC-019087, TC-019092..TC-019093<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-019074** (BR66_TS5_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019075 (BR66_TS5_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019080 (BR66_TS6_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019081 (BR66_TS6_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019086 (BR66_TS7_TC3) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019087 (BR66_TS7_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019092 (BR66_TS8_TC4) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019093 (BR66_TS8_TC5) - BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019074** (BR66_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019074.step1.return.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-019074.step1.return.json>))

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
      "AccountNumber": "349758001897887313491236",
      "CardDiscretionaryBlockData": "115848737650504181132291010488990238935662180194237",
      "EncryptedPINBlockData": "84D994EF223B8FC1F8476D0096FA2538A6C3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "190741",
      "ApprovalNumber": "FF87ZC",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-019074.step2.void-return.json](<../../../Full-run-11_Dec/deluxe_ebt/test_data/TD-TC-019074.step2.void-return.json>))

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
      "AccountNumber": "349758001897887313491236",
      "CardDiscretionaryBlockData": "115848737650504181132291010488990238935662180194237",
      "EncryptedPINBlockData": "411A205F2C3DC1A2A817C87BABFF5963880E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "190741",
      "ApprovalNumber": "QH7299",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/deluxe_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-019074 (step 2), TC-019075 (step 2), TC-019080 (step 2), TC-019081 (step 2), TC-019086 (step 2), TC-019087 (step 2), TC-019092 (step 2), TC-019093 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011452Z` · 2026-12-13 01:14 UTC
