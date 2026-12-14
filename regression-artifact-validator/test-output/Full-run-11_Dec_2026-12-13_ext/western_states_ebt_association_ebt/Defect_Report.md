# Full-run-11_Dec - western_states_ebt_association_ebt (BR72 BUYPASS ATL105 Western States EBT Association EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/western_states_ebt_association_ebt](<../../../Full-run-11_Dec/western_states_ebt_association_ebt>) - BR `western_states_ebt_association_ebt` (BR72 BUYPASS ATL105 Western States EBT Association EBT, build `full-atl105-d48c9f4b97`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-019965**<br>**Test case IDs:** TC-019965..TC-019966, TC-019968..TC-019970, TC-019972..TC-019973, TC-019977..TC-019981, TC-019983..TC-019995, TC-019998, TC-020000..TC-020007, TC-020009..TC-020011, TC-020013..TC-020014, TC-020018..TC-020021, TC-020023..TC-020033, TC-020035..TC-020036, TC-020038..TC-020040, TC-020042..TC-020044, TC-020046..TC-020047, TC-020051..TC-020054, TC-020056..TC-020067, TC-020069..TC-020070, TC-020072..TC-020074, TC-020076..TC-020078, TC-020080..TC-020081, TC-020085..TC-020088, TC-020090..TC-020101, TC-020103..TC-020104, TC-020106..TC-020111, TC-020113..TC-020133, TC-020135..TC-020146<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-019965** (BR72_TS1_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019966 (BR72_TS1_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019968 (BR72_TS1_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019969 (BR72_TS1_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019970 (BR72_TS1_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019972 (BR72_TS1_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019973 (BR72_TS1_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019977 (BR72_TS1_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019978 (BR72_TS1_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019979 (BR72_TS1_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019980 (BR72_TS1_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019981 (BR72_TS1_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019983 (BR72_TS1_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019984 (BR72_TS1_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019985 (BR72_TS1_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019986 (BR72_TS1_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019987 (BR72_TS1_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019988 (BR72_TS1_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019989 (BR72_TS1_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019990 (BR72_TS1_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019991 (BR72_TS1_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019992 (BR72_TS1_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019993 (BR72_TS1_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019994 (BR72_TS1_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019995 (BR72_TS1_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019998 (BR72_TS1_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020000 (BR72_TS1_TC27) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020001 (BR72_TS1_TC28) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020002 (BR72_TS1_TC29) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020003 (BR72_TS1_TC30) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020004 (BR72_TS1_TC31) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020005 (BR72_TS1_TC32) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020006 (BR72_TS2_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020007 (BR72_TS2_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020009 (BR72_TS2_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020010 (BR72_TS2_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020011 (BR72_TS2_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020013 (BR72_TS2_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020014 (BR72_TS2_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020018 (BR72_TS2_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020019 (BR72_TS2_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020020 (BR72_TS2_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020021 (BR72_TS2_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020023 (BR72_TS2_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020024 (BR72_TS2_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020025 (BR72_TS2_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020026 (BR72_TS2_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020027 (BR72_TS2_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020028 (BR72_TS2_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020029 (BR72_TS2_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020030 (BR72_TS2_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020031 (BR72_TS2_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020032 (BR72_TS2_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020033 (BR72_TS2_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020035 (BR72_TS2_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020036 (BR72_TS2_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020038 (BR72_TS2_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020039 (BR72_TS3_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020040 (BR72_TS3_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020042 (BR72_TS3_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020043 (BR72_TS3_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020044 (BR72_TS3_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020046 (BR72_TS3_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020047 (BR72_TS3_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020051 (BR72_TS3_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020052 (BR72_TS3_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020053 (BR72_TS3_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020054 (BR72_TS3_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020056 (BR72_TS3_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-020057 (BR72_TS3_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020058 (BR72_TS3_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020059 (BR72_TS3_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020060 (BR72_TS3_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020061 (BR72_TS3_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020062 (BR72_TS3_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020063 (BR72_TS3_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020064 (BR72_TS3_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020065 (BR72_TS3_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020066 (BR72_TS3_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020067 (BR72_TS3_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020069 (BR72_TS3_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020070 (BR72_TS3_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020072 (BR72_TS3_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020073 (BR72_TS4_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020074 (BR72_TS4_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020076 (BR72_TS4_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020077 (BR72_TS4_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020078 (BR72_TS4_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020080 (BR72_TS4_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020081 (BR72_TS4_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020085 (BR72_TS4_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020086 (BR72_TS4_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020087 (BR72_TS4_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020088 (BR72_TS4_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020090 (BR72_TS4_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-020091 (BR72_TS4_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020092 (BR72_TS4_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020093 (BR72_TS4_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020094 (BR72_TS4_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020095 (BR72_TS4_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020096 (BR72_TS4_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020097 (BR72_TS4_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020098 (BR72_TS4_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020099 (BR72_TS4_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020100 (BR72_TS4_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020101 (BR72_TS4_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020103 (BR72_TS4_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020104 (BR72_TS4_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020106 (BR72_TS4_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020107 (BR72_TS5_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020108 (BR72_TS5_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020109 (BR72_TS5_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020110 (BR72_TS5_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020111 (BR72_TS5_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020113 (BR72_TS6_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020114 (BR72_TS6_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020115 (BR72_TS6_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020116 (BR72_TS6_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020117 (BR72_TS6_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020118 (BR72_TS6_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020119 (BR72_TS7_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020120 (BR72_TS7_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020121 (BR72_TS7_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020122 (BR72_TS7_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020123 (BR72_TS7_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020124 (BR72_TS7_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020125 (BR72_TS8_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020126 (BR72_TS8_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020127 (BR72_TS8_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020128 (BR72_TS8_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020129 (BR72_TS8_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020130 (BR72_TS8_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020131 (BR72_TS9_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020132 (BR72_TS9_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020133 (BR72_TS9_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020135 (BR72_TS10_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020136 (BR72_TS10_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020137 (BR72_TS10_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020138 (BR72_TS10_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020139 (BR72_TS11_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-020140 (BR72_TS11_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020141 (BR72_TS11_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020142 (BR72_TS11_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020143 (BR72_TS12_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-020144 (BR72_TS12_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020145 (BR72_TS12_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020146 (BR72_TS12_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-019965** (BR72_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019965.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019965.json>))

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
      "AccountNumber": "098229595817754124913977",
      "CardDiscretionaryBlockData": "732221456823089525737361400085144275116491021967174",
      "EncryptedPINBlockData": "B67989E2B607F8E3E55E5FFE034F15725E02",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199651",
      "ApprovalNumber": "WEO9SP",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-019965.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019965.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-020061 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-020139, TC-020140, TC-020141, TC-020142</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-020059 (step 2), TC-020060 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-020039, TC-020040, TC-020042, TC-020043, TC-020044, TC-020046, TC-020047, TC-020051, TC-020052, TC-020053, TC-020054, TC-020056, TC-020057, TC-020057 (step 2), TC-020058, TC-020058 (step 2), TC-020059, TC-020060, TC-020061, TC-020062, TC-020062 (step 2), TC-020062 (step 3), TC-020063, TC-020063 (step 2), TC-020064, TC-020064 (step 2), TC-020064 (step 3), TC-020064 (step 4), TC-020065, TC-020065 (step 2), TC-020066, TC-020066 (step 2), TC-020067, TC-020069, TC-020070, TC-020072, TC-020119, TC-020120, TC-020121, TC-020121 (step 2), TC-020122, TC-020122 (step 2), TC-020123, TC-020124</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-019989 (step 2), TC-020027 (step 2), TC-020095 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-020131, TC-020132, TC-020133, TC-020135, TC-020136, TC-020137, TC-020138, TC-020143, TC-020144, TC-020145, TC-020146</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-019987 (step 2), TC-019988 (step 2), TC-020025 (step 2), TC-020026 (step 2), TC-020093 (step 2), TC-020094 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-019965, TC-019966, TC-019968, TC-019969, TC-019970, TC-019972, TC-019973, TC-019977, TC-019978, TC-019979, TC-019980, TC-019981, TC-019983, TC-019984, TC-019985, TC-019985 (step 2), TC-019986, TC-019986 (step 2), TC-019987, TC-019988, TC-019989, TC-019990, TC-019990 (step 2), TC-019990 (step 3), TC-019991, TC-019991 (step 2), TC-019992, TC-019992 (step 2), TC-019992 (step 3), TC-019992 (step 4), TC-019993, TC-019993 (step 2), TC-019994, TC-019994 (step 2), TC-019995, TC-019998, TC-020000, TC-020001, TC-020002, TC-020003, TC-020004, TC-020005, TC-020006, TC-020007, TC-020009, TC-020010, TC-020011, TC-020013, TC-020014, TC-020018, TC-020019, TC-020020, TC-020021, TC-020023, TC-020023 (step 2), TC-020024, TC-020024 (step 2), TC-020025, TC-020026, TC-020027, TC-020028, TC-020028 (step 2), TC-020028 (step 3), TC-020029, TC-020029 (step 2), TC-020030, TC-020030 (step 2), TC-020030 (step 3), TC-020030 (step 4), TC-020031, TC-020031 (step 2), TC-020032, TC-020032 (step 2), TC-020033, TC-020035, TC-020036, TC-020038, TC-020073, TC-020074, TC-020076, TC-020077, TC-020078, TC-020080, TC-020081, TC-020085, TC-020086, TC-020087, TC-020088, TC-020090, TC-020091, TC-020091 (step 2), TC-020092, TC-020092 (step 2), TC-020093, TC-020094, TC-020095, TC-020096, TC-020096 (step 2), TC-020096 (step 3), TC-020097, TC-020097 (step 2), TC-020098, TC-020098 (step 2), TC-020098 (step 3), TC-020098 (step 4), TC-020099, TC-020099 (step 2), TC-020100, TC-020100 (step 2), TC-020101, TC-020103, TC-020104, TC-020106, TC-020107, TC-020108, TC-020109, TC-020109 (step 2), TC-020110, TC-020110 (step 2), TC-020111, TC-020113, TC-020114, TC-020115, TC-020115 (step 2), TC-020116, TC-020116 (step 2), TC-020117, TC-020118, TC-020125, TC-020126, TC-020127, TC-020127 (step 2), TC-020128, TC-020128 (step 2), TC-020129, TC-020130</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-019965**<br>**Test case IDs:** TC-019965..TC-019966, TC-019968..TC-019970, TC-019972..TC-019973, TC-019977..TC-019981, TC-019983..TC-019995, TC-019998, TC-020000..TC-020001, TC-020006..TC-020007, TC-020009..TC-020011, TC-020013..TC-020014, TC-020018..TC-020021, TC-020023..TC-020033, TC-020035..TC-020036, TC-020038..TC-020040, TC-020042..TC-020044, TC-020046..TC-020047, TC-020051..TC-020054, TC-020056..TC-020067, TC-020069..TC-020070, TC-020072..TC-020074, TC-020076..TC-020078, TC-020080..TC-020081, TC-020085..TC-020088, TC-020090..TC-020101, TC-020103..TC-020104, TC-020106<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-019965** (BR72_TS1_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019966 (BR72_TS1_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019968 (BR72_TS1_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019969 (BR72_TS1_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019970 (BR72_TS1_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019972 (BR72_TS1_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019973 (BR72_TS1_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019977 (BR72_TS1_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019978 (BR72_TS1_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019979 (BR72_TS1_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019980 (BR72_TS1_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019981 (BR72_TS1_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019983 (BR72_TS1_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019984 (BR72_TS1_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019985 (BR72_TS1_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019986 (BR72_TS1_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019987 (BR72_TS1_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019988 (BR72_TS1_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019989 (BR72_TS1_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019990 (BR72_TS1_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019991 (BR72_TS1_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019992 (BR72_TS1_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019993 (BR72_TS1_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019994 (BR72_TS1_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019995 (BR72_TS1_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019998 (BR72_TS1_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020000 (BR72_TS1_TC27) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020001 (BR72_TS1_TC28) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020006 (BR72_TS2_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020007 (BR72_TS2_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020009 (BR72_TS2_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020010 (BR72_TS2_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020011 (BR72_TS2_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020013 (BR72_TS2_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020014 (BR72_TS2_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020018 (BR72_TS2_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020019 (BR72_TS2_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020020 (BR72_TS2_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020021 (BR72_TS2_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020023 (BR72_TS2_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020024 (BR72_TS2_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020025 (BR72_TS2_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020026 (BR72_TS2_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020027 (BR72_TS2_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020028 (BR72_TS2_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020029 (BR72_TS2_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020030 (BR72_TS2_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020031 (BR72_TS2_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020032 (BR72_TS2_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020033 (BR72_TS2_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020035 (BR72_TS2_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020036 (BR72_TS2_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020038 (BR72_TS2_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020039 (BR72_TS3_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020040 (BR72_TS3_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020042 (BR72_TS3_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020043 (BR72_TS3_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020044 (BR72_TS3_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020046 (BR72_TS3_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020047 (BR72_TS3_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020051 (BR72_TS3_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020052 (BR72_TS3_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020053 (BR72_TS3_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020054 (BR72_TS3_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020056 (BR72_TS3_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-020057 (BR72_TS3_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020058 (BR72_TS3_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020059 (BR72_TS3_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020060 (BR72_TS3_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020061 (BR72_TS3_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020062 (BR72_TS3_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020063 (BR72_TS3_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020064 (BR72_TS3_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020065 (BR72_TS3_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020066 (BR72_TS3_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020067 (BR72_TS3_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020069 (BR72_TS3_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020070 (BR72_TS3_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020072 (BR72_TS3_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020073 (BR72_TS4_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020074 (BR72_TS4_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020076 (BR72_TS4_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020077 (BR72_TS4_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020078 (BR72_TS4_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020080 (BR72_TS4_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020081 (BR72_TS4_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020085 (BR72_TS4_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020086 (BR72_TS4_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020087 (BR72_TS4_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020088 (BR72_TS4_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020090 (BR72_TS4_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-020091 (BR72_TS4_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020092 (BR72_TS4_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020093 (BR72_TS4_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020094 (BR72_TS4_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020095 (BR72_TS4_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020096 (BR72_TS4_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020097 (BR72_TS4_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020098 (BR72_TS4_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020099 (BR72_TS4_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020100 (BR72_TS4_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020101 (BR72_TS4_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020103 (BR72_TS4_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020104 (BR72_TS4_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020106 (BR72_TS4_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019965** (BR72_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019965.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019965.json>))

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
      "AccountNumber": "098229595817754124913977",
      "CardDiscretionaryBlockData": "732221456823089525737361400085144275116491021967174",
      "EncryptedPINBlockData": "B67989E2B607F8E3E55E5FFE034F15725E02",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199651",
      "ApprovalNumber": "WEO9SP",  // ❌ ACTUAL "WEO9SP" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `WEO9SP` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-019965.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019965.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0OL0XM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020067</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2GMY49</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020062 (step 3)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>315SU5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020063</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3H7WJ1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020023</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>490YX1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020064</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4W3ZUR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019994</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5780O3</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-020006, TC-020007, TC-020009, TC-020010, TC-020011, TC-020013, TC-020014, TC-020018, TC-020019, TC-020020, TC-020021, TC-020035, TC-020036, TC-020038</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5B0G35</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019985</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5RII59</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020060</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6QSHM9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020066</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7MKG4Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020099</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7YUA8Q</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020029</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8EHF7W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020091</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8U4600</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019995</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9WM0HZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019987</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A1RIV9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020025</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BIN93H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020101</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BOHJ5D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020058</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BTZ38U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020100</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CHK8P9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020057</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CQMH1G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020065</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D3WL10</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019990</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DKHWW6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020033</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DQP20W</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020032</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DTH57Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020028 (step 3)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DUEZ4J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020094</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E7FC34</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020059</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GC84U1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020092</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H39N8F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020095</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HSYVZ8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019990 (step 3)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JDSK5H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020024</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KEC59M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020031</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LFYK27</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019993</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LIWLPY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020097</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MOWDJV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020098</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NNQDGB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020061</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OMDTPV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020093</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PQJGVW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020030</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q8T3O3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020062</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R1PKOF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019991</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RVE6AV</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-020039, TC-020040, TC-020042, TC-020043, TC-020044, TC-020046, TC-020047, TC-020051, TC-020052, TC-020053, TC-020054, TC-020056, TC-020069, TC-020070, TC-020072</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TEWGQH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020096</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UTLKK6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020026</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W9ZA1H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020096 (step 3)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WEO9SP</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-019965, TC-019966, TC-019968, TC-019969, TC-019970, TC-019972, TC-019973, TC-019977, TC-019978, TC-019979, TC-019980, TC-019981, TC-019983, TC-019984, TC-019998, TC-020000, TC-020001</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WF7WNW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019992</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WO5091</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019989</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X3RJ0O</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-020073, TC-020074, TC-020076, TC-020077, TC-020078, TC-020080, TC-020081, TC-020085, TC-020086, TC-020087, TC-020088, TC-020090, TC-020103, TC-020104, TC-020106</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X7G0HG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020028</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XTN1G0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020027</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YHA3KU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019986</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YUFJRO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019988</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-019965**<br>**Test case IDs:** TC-019965..TC-019966, TC-019968..TC-019970, TC-019972..TC-019973, TC-019977..TC-019981, TC-019983..TC-019995, TC-019998, TC-020000..TC-020007, TC-020009..TC-020011, TC-020013..TC-020014, TC-020018..TC-020021, TC-020023..TC-020033, TC-020035..TC-020036, TC-020038, TC-020107..TC-020111, TC-020113..TC-020118, TC-020131..TC-020133, TC-020135..TC-020138<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-019965** (BR72_TS1_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019966 (BR72_TS1_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019968 (BR72_TS1_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019969 (BR72_TS1_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019970 (BR72_TS1_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019972 (BR72_TS1_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019973 (BR72_TS1_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019977 (BR72_TS1_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019978 (BR72_TS1_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019979 (BR72_TS1_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019980 (BR72_TS1_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019981 (BR72_TS1_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019983 (BR72_TS1_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019984 (BR72_TS1_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019985 (BR72_TS1_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019986 (BR72_TS1_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019987 (BR72_TS1_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019988 (BR72_TS1_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019989 (BR72_TS1_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019990 (BR72_TS1_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019991 (BR72_TS1_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019992 (BR72_TS1_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019993 (BR72_TS1_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019994 (BR72_TS1_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019995 (BR72_TS1_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019998 (BR72_TS1_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020000 (BR72_TS1_TC27) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020001 (BR72_TS1_TC28) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020002 (BR72_TS1_TC29) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020003 (BR72_TS1_TC30) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020004 (BR72_TS1_TC31) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020005 (BR72_TS1_TC32) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020006 (BR72_TS2_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020007 (BR72_TS2_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020009 (BR72_TS2_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020010 (BR72_TS2_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020011 (BR72_TS2_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-020013 (BR72_TS2_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020014 (BR72_TS2_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-020018 (BR72_TS2_TC8) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-020019 (BR72_TS2_TC9) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-020020 (BR72_TS2_TC10) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-020021 (BR72_TS2_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020023 (BR72_TS2_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020024 (BR72_TS2_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020025 (BR72_TS2_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020026 (BR72_TS2_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-020027 (BR72_TS2_TC16) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-020028 (BR72_TS2_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020029 (BR72_TS2_TC18) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020030 (BR72_TS2_TC19) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020031 (BR72_TS2_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020032 (BR72_TS2_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020033 (BR72_TS2_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020035 (BR72_TS2_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020036 (BR72_TS2_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020038 (BR72_TS2_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020107 (BR72_TS5_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020108 (BR72_TS5_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020109 (BR72_TS5_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020110 (BR72_TS5_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020111 (BR72_TS5_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020113 (BR72_TS6_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020114 (BR72_TS6_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020115 (BR72_TS6_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020116 (BR72_TS6_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020117 (BR72_TS6_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020118 (BR72_TS6_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020131 (BR72_TS9_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020132 (BR72_TS9_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020133 (BR72_TS9_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020135 (BR72_TS10_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020136 (BR72_TS10_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020137 (BR72_TS10_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020138 (BR72_TS10_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-019965** (BR72_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019965.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019965.json>))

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
      "AccountNumber": "098229595817754124913977",
      "CardDiscretionaryBlockData": "732221456823089525737361400085144275116491021967174",  // ❌ ACTUAL "732221456823089525737361400085144275116491021967174" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "B67989E2B607F8E3E55E5FFE034F15725E02",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199651",
      "ApprovalNumber": "WEO9SP",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `732221456823089525737361400085144275116491021967174` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-019965.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019965.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>006761423093148224628731512962246852403139079358012</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020131</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>078149836112035745469933987411841104473460794211494</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020026, TC-020026 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>122299796801542906736919671633908186722082863898161</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020132</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>135305709591735881051069589773190471693898489848781</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019992, TC-019992 (step 2), TC-019992 (step 3), TC-019992 (step 4)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>143824045243649182807347998316948563947860665505276</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020007</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>157003461213612901688228006364905733079616462284411</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019995</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>160823968390991112939317750075375996116894128954324</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020117</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>162161920784068451858025901681434856115510269025689</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020028, TC-020028 (step 2), TC-020028 (step 3)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>219787318654868930388079355198305744606105671987379</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019981</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>224379568668719909679060822918611099993620119331761</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020027 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>228367758083000801804946761902823116270606636786556</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020136</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>259806776489438903717549259344830005716008775290513</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020137</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>276122090616949344985553756249868709379547939959723</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019990, TC-019990 (step 2), TC-019990 (step 3)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>279643195163260342738412814932674623778715323695153</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020133</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>284095997139757145253018166657557294978226010720629</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020135, TC-020138</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>315373550977740352843913642129075553992494946599033</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020033</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>345967974940431333788508980761564676932727923116525</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020003</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>384928990654295727655494448656300873195615848578280</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020032, TC-020032 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>390801822698351063970286563638516919187762897479398</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019989</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>399384473491434681427762007070465876768892926432965</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019991, TC-019991 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>424331927940420401626760212404819966824940962804086</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020109, TC-020109 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>425485440634963009736791211481953621099458825481559</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019993, TC-019993 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>447990768775578642451749323676062530109105559893322</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020002</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>466788245820379186164353787793580988502008194597455</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020025, TC-020025 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>474944460951211377112051578240117633728033493461805</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020107</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>494337852493471197656277021708640617296211903033550</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020114</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>522513128871173740425743908444426301695009168152395</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020111</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>523486527998883162436158151386342379405791556418900</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-020030, TC-020030 (step 2), TC-020030 (step 3), TC-020030 (step 4)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>565572456544357635918667798212184964188548961354383</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020001</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>572226803577230364885762598228241595805910468468328</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020021</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>593273399257093635002359093930313253112176751989230</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020023, TC-020023 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>612279396332741164306921115540427958178236029017604</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020024, TC-020024 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>614248444140576682782672086889615720194373100265175</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019985, TC-019985 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>638398484366753283739798109609924152228809422433170</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019994, TC-019994 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>648316367788322486492445890309022953466632356795130</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-020006, TC-020009, TC-020010, TC-020011, TC-020013, TC-020014, TC-020018, TC-020019, TC-020020, TC-020035, TC-020036, TC-020038</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>662077588400861690757444837626523236132904282285663</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020029, TC-020029 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>692913395730039126722714426706510430184098844202862</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020004</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>699500239629846523631709709491664590642956910659281</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019989 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>730434494525263815562061809993087871619333648635218</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020110, TC-020110 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>732221456823089525737361400085144275116491021967174</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-019965, TC-019968, TC-019969, TC-019970, TC-019972, TC-019973, TC-019977, TC-019978, TC-019979, TC-019980, TC-019983, TC-019984, TC-019998, TC-020000</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>748162822637616752574701106999355484401140446273044</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020113, TC-020118</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>762949107505970169575180813727638023891751549736459</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020115, TC-020115 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>767265893495945787253553295620630108685712086822369</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019987, TC-019987 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>811941753232780080166550928426536290782667849274324</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019966</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>843745226963000993534283335652965953274893139208231</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019988, TC-019988 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>873488013612164782572259630765923237430514311888669</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020108</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>925573303737926203771479923858351200038133083437583</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020116, TC-020116 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>928253232162764146104776712174017396292054947810685</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020031, TC-020031 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>956432283876103810455090523774157362310301311115166</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020027</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>960442838043023521845780038442090215877111258145824</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019986, TC-019986 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>994157357465526956540566349973778190822453490338374</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020005</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-019993**<br>**Test case IDs:** TC-019993..TC-019995, TC-020031..TC-020033, TC-020065..TC-020067, TC-020099..TC-020101, TC-020110..TC-020111, TC-020116..TC-020117, TC-020122..TC-020123, TC-020128..TC-020129, TC-020133, TC-020137, TC-020141, TC-020145<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-019993** (BR72_TS1_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019994 (BR72_TS1_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019995 (BR72_TS1_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020031 (BR72_TS2_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020032 (BR72_TS2_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020033 (BR72_TS2_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020065 (BR72_TS3_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020066 (BR72_TS3_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020067 (BR72_TS3_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020099 (BR72_TS4_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020100 (BR72_TS4_TC22) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020101 (BR72_TS4_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020110 (BR72_TS5_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020111 (BR72_TS5_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020116 (BR72_TS6_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020117 (BR72_TS6_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020122 (BR72_TS7_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020123 (BR72_TS7_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020128 (BR72_TS8_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020129 (BR72_TS8_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020133 (BR72_TS9_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020137 (BR72_TS10_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020141 (BR72_TS11_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020145 (BR72_TS12_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-019993** (BR72_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019993.step1.purchase.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019993.step1.purchase.json>))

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
      "AccountNumber": "625625864353315885894550",
      "CardDiscretionaryBlockData": "425485440634963009736791211481953621099458825481559",
      "EncryptedPINBlockData": "4CDE674CB10F043DDAFA054A0B55FF8B0473",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199931",
      "ApprovalNumber": "LFYK27",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-019993.step2.reversal.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019993.step2.reversal.json>))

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
      "AccountNumber": "625625864353315885894550",
      "CardDiscretionaryBlockData": "425485440634963009736791211481953621099458825481559",
      "EncryptedPINBlockData": "FEAE188D79ECB173E9E467BC65A86C918955",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199931",
      "ApprovalNumber": "GL17XC",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-019993.step3.totals.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019993.step3.totals.json>))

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
      "HardwareVersion": "XATV8CEP",
      "SoftwareVersion": "4SYWLUWG",
      "FirmwareVersion": "3NE4XWM3",
      "SequenceNumber": "199932",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-019993.step3.totals.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019993.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-019993 (step 3), TC-019994 (step 3), TC-019995 (step 2), TC-020031 (step 3), TC-020032 (step 3), TC-020033 (step 2), TC-020065 (step 3), TC-020066 (step 3), TC-020067 (step 2), TC-020099 (step 3), TC-020100 (step 3), TC-020101 (step 2), TC-020110 (step 3), TC-020111 (step 2), TC-020116 (step 3), TC-020117 (step 2), TC-020122 (step 3), TC-020123 (step 2), TC-020128 (step 3), TC-020129 (step 2), TC-020133 (step 2), TC-020137 (step 2), TC-020141 (step 2), TC-020145 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019981**<br>**Test case IDs:** TC-019981, TC-020021, TC-020054, TC-020088<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019981** (BR72_TS1_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020021 (BR72_TS2_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020054 (BR72_TS3_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020088 (BR72_TS4_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-019981** (BR72_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019981.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019981.json>))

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
      "AccountNumber": "619439383918035925205729",
      "CardDiscretionaryBlockData": "219787318654868930388079355198305744606105671987379",
      "EncryptedPINBlockData": "F56C1924127E831F3580461EFC1EA3C414E1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199811",
      "ApprovalNumber": "WEO9SP",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "3335462755",
      "WICDiscountAmount": "0000000000000000000000000000000053296603",  // ❌ ACTUAL "0000000000000000000000000000000053296603" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "DRGA6TAFT9XSMIX72H43GLG8KS3SRBHNLLRXET0DA4B7LKJJBNXLADOUREC59G0FSLOHPJOJMVC1XQUN5CGKXWK073QTOM1M3PO6VRQPZUO7Z5LLLZSYBA8UIZJNQUNE4KPWGMXTTVOG6XUN5MR3JIGTD8UAJ0QMXN2KCI8EJ3FG3M49KCJ276X6NVIC8HIXCHVI4OGC76U7GH0U5H5MSD5TNMLLT4FPVPL2ESG24ZCKTIOD3UQ9N8D3VHADGYAZYEL8SZNBOT8BOX8VF7EDVD491RDDKXVN23HYWWVV55ENQCQDZ5HAU2OU7FHSDMMK3CJV0S52VD99W7SKEHHOII0GOVNJ083D8N5514DCHWWAB43ZRLB305PJ9BUR376AYDREOFHADJQB78IXWR2OORJP0802FRH4CFTQ1M4DJLXTNGRTZN3Q9XJAT2BOZ6LCVXBFC89G4GLJVD7GCQF42I3HKTJX7PKRJH0IS3LT660JVA1M02USUWEF6WO8SGXDN2DBKW5E6504XTOLSGHEDZSSREW9MJJ25ZW0Z5MM7IYCDEQC2SKF31Z4GV3CKHWZW8RAPD8G0M4A27F0IXOQ19WZ2EL1WCECV06D90KDJ9L785ZWNEUELRVWUX15TEH23BDZZUKC19XXJZ3PF421GJZY1D5ZO77DA9HO129MME0MYCC3U6Q67HNQJ533YS0GP6SQD0WF5OO70GYE0PDC90ZDBYM6PV9BHVNBG6DNG71BJEE61AIJVWQSFRZBQNCCRVIOQPJ94PC8G3FPDDONFXFVSW663LP6UR06BNWH77TSM3UCY3LS2042R3SWRTZ4VIK4JN5JL4Y5GIRORRZFJFMXD61BWA6ATN77WU6DJJ2RWSKE3D7BDKMEJ88ER1GFWET3BECV3H5X96RX44FBGNJ4AR9DF5RYU1U2HKHIVG1J1HAZRA8E1U8WL3UK588OWHVR4RLOHG2T2L808GJGWH7WC5FDMYUWLTSOO39H8MCGTDQDPJP0IR35ZG9GE862B4S9QJ9A4SANK09V6T9OTU620P4PNY6S0QL8DW1L5B4U0KQ7B0Z319T4GWQDN8U3P92RU1WNGDGMMQU2LGKORUTLCIZ1XQ9LNQX1C4X6Y0BBERWW8QNJHXWGHWWABSAFR3YREK6CCHA0KBX0XH96WB9NKFN56LMFSDNWHADD3SS233W6T71XSPQJI8TFN7KK3PSWUCLPKULSLQ9C2XXRJZELTT2QQB6FM0EQFR3R7C6NHJ2PYUQBZPKC1RQ5V8R6E976NU2JI3BOA6AO20CTPXXCAE7OE8EMK7BWBIMZV9NHDHAXITBVLBVBXLHQ8ZYAYYHS4W7I42GYL3126O8XK8A9KCN17DSVYPZPKJISSSRENXQW3QGGVVBC2LAAZCH1QHFKNXBMFRCVKXKLSHCJPSL0ERN36CI3CURKOK85HJQ7T6ZXOS6TFBVUQBW3O8BMUQQ4DU66FBRNF078JVAEP5V6D1AAN1404BTT9KAP5FM35Q99IDYACLIAN3P6JOVONCQOHW81I7S7B0WXMUNM3UMWVDYYZVNWEX1XZXDO15HBNAAD6U3Z822EEXCE2AG3R0HRA22166Q32DAYWKB7G7ESTWY3BYGNCZN7OJMPDVDVNIFHP05U8KGJJ9XVJW64J5D4LC7YCB9QLH16ZUA7LIK12TSF15O5PTVZT3NBHCI25BTR24WA6TW8I5MIFAEK0GQS3J6A2R00C4MXWNKXO6XFLOX4930AGBZO1PDEP1KPRFZ1BKAAIJOU320PEBIC7N29FRTCQEBDTV3GY5QE1OWEQHZDJLYJF3Z0WVHPVAXRT6OS2HG96FAEAY1K76ZDA8P60CW929MEJSH69GKPF1ZQPWCNR1EHII0NWTVC0YSO2WISBZ7CYPLKWZXLR0MUEAB1QO087YZQK6202U1CNZFJ6Q23F9U5KHWVSXURCFGLY9EJCQ9DGBZ4M6B91J6I5VIQ2XO1FZIRPO9WNUGYS6F4L900WBAU6KSEDCAMWQQYW4C40Y3DJOCOQFH3SLYETXWV5842NMPC2VNB1Q99CIZ0M1EXDYB8SAQ9H7B5295Q6LMYA209KH5F71JKP6DZCT4G0Y797BKSO1D3F7OIAPWJH8YAK4O3E93WDSYIJ0TPMMS06HCNJ57Y1ZGB20NQZGQ7U02VPU819NFHK6BJRDFOI78KBTCXMSGZVDT6FMA7K66YKE24NAO8KN7J5O2US200YMA8F2GB256YDP894C2PJ9AO53841USW4A87CCKZGD3UGT01HP85GHXXR4XGEMWBVZVL3KDK5HD7MIGPDKWL0PUZRC6XX9ZI05GAYHWJ1YV82K1B49CVS5DFADLBUCKTNW196FY1P3OCGKLMQRWWCCE9AQXS0BGMGRZZ8SA00CR5WPXMY248CF7HDQ202UERT63HRSLD9W5W9WKFYLFCBN9ZNATKBQI6G72ZCRD8573CKC62TBCKZQH72TLLAOTZSP7QWR8HMA92SE1SUE7ORSPYFTYOCVNSJDMZP2WRA0ZZOTQC5WO7APODF33E4OA91M4GXTFLIEXFTW30VU16E3AHAHBEX6U12FEXTN25BW1BVPC6UL4RME9IGZQGTWE23ZAD214AOHF6MQTT7PFXYV6AD8TOHVHFOW2QNGTAY7YZVK43UR6BCPH5AY8SP4L0EKO1FO5HRD99BHBHB9QYR9XK3LT3V75PO2VU7JESP6VZL03Y5KQP060FP3Q7AJKVCLVBUSILRFD0RF7S2XVI65OPAP2FZWGAAIEHYP42473EIY3YKTIMJLTFLVFDNS0W9A1CMNYDEE2BP0H5YYQ3YA8ULFXWEUTXW05Z965M8U8RQZF3O7H6N5KHBPW461L4JZUJN9MSXE2XK0BO1N9G5ZF1PUNBB2EQHZLE4KI1BO4FFVTDJ4238IDW2Q6UU75424R8PDOUCEZ7TSFS3DV7XKOTU7PMDWXQQBE2OGOOU3PG8LL90RD22",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000053296603` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-019981.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019981.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000022757214</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020054</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000053296603</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019981</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000071669692</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020088</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000091800353</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-020021</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019981**<br>**Test case IDs:** TC-019981, TC-020021, TC-020054, TC-020088<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019981** (BR72_TS1_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-020021 (BR72_TS2_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020054 (BR72_TS3_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-020088 (BR72_TS4_TC11) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-019981** (BR72_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019981.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019981.json>))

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
      "AccountNumber": "619439383918035925205729",
      "CardDiscretionaryBlockData": "219787318654868930388079355198305744606105671987379",
      "EncryptedPINBlockData": "F56C1924127E831F3580461EFC1EA3C414E1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199811",
      "ApprovalNumber": "WEO9SP",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "3335462755",
      "WICDiscountAmount": "0000000000000000000000000000000053296603",
      "WICProductData": "DRGA6TAFT9XSMIX72H43GLG8KS3SRBHNLLRXET0DA4B7LKJJBNXLADOUREC59G0FSLOHPJOJMVC1XQUN5CGKXWK073QTOM1M3PO6VRQPZUO7Z5LLLZSYBA8UIZJNQUNE4KPWGMXTTVOG6XUN5MR3JIGTD8UAJ0QMXN2KCI8EJ3FG3M49KCJ276X6NVIC8HIXCHVI4OGC76U7GH0U5H5MSD5TNMLLT4FPVPL2ESG24ZCKTIOD3UQ9N8D3VHADGYAZYEL8SZNBOT8BOX8VF7EDVD491RDDKXVN23HYWWVV55ENQCQDZ5HAU2OU7FHSDMMK3CJV0S52VD99W7SKEHHOII0GOVNJ083D8N5514DCHWWAB43ZRLB305PJ9BUR376AYDREOFHADJQB78IXWR2OORJP0802FRH4CFTQ1M4DJLXTNGRTZN3Q9XJAT2BOZ6LCVXBFC89G4GLJVD7GCQF42I3HKTJX7PKRJH0IS3LT660JVA1M02USUWEF6WO8SGXDN2DBKW5E6504XTOLSGHEDZSSREW9MJJ25ZW0Z5MM7IYCDEQC2SKF31Z4GV3CKHWZW8RAPD8G0M4A27F0IXOQ19WZ2EL1WCECV06D90KDJ9L785ZWNEUELRVWUX15TEH23BDZZUKC19XXJZ3PF421GJZY1D5ZO77DA9HO129MME0MYCC3U6Q67HNQJ533YS0GP6SQD0WF5OO70GYE0PDC90ZDBYM6PV9BHVNBG6DNG71BJEE61AIJVWQSFRZBQNCCRVIOQPJ94PC8G3FPDDONFXFVSW663LP6UR06BNWH77TSM3UCY3LS2042R3SWRTZ4VIK4JN5JL4Y5GIRORRZFJFMXD61BWA6ATN77WU6DJJ2RWSKE3D7BDKMEJ88ER1GFWET3BECV3H5X96RX44FBGNJ4AR9DF5RYU1U2HKHIVG1J1HAZRA8E1U8WL3UK588OWHVR4RLOHG2T2L808GJGWH7WC5FDMYUWLTSOO39H8MCGTDQDPJP0IR35ZG9GE862B4S9QJ9A4SANK09V6T9OTU620P4PNY6S0QL8DW1L5B4U0KQ7B0Z319T4GWQDN8U3P92RU1WNGDGMMQU2LGKORUTLCIZ1XQ9LNQX1C4X6Y0BBERWW8QNJHXWGHWWABSAFR3YREK6CCHA0KBX0XH96WB9NKFN56LMFSDNWHADD3SS233W6T71XSPQJI8TFN7KK3PSWUCLPKULSLQ9C2XXRJZELTT2QQB6FM0EQFR3R7C6NHJ2PYUQBZPKC1RQ5V8R6E976NU2JI3BOA6AO20CTPXXCAE7OE8EMK7BWBIMZV9NHDHAXITBVLBVBXLHQ8ZYAYYHS4W7I42GYL3126O8XK8A9KCN17DSVYPZPKJISSSRENXQW3QGGVVBC2LAAZCH1QHFKNXBMFRCVKXKLSHCJPSL0ERN36CI3CURKOK85HJQ7T6ZXOS6TFBVUQBW3O8BMUQQ4DU66FBRNF078JVAEP5V6D1AAN1404BTT9KAP5FM35Q99IDYACLIAN3P6JOVONCQOHW81I7S7B0WXMUNM3UMWVDYYZVNWEX1XZXDO15HBNAAD6U3Z822EEXCE2AG3R0HRA22166Q32DAYWKB7G7ESTWY3BYGNCZN7OJMPDVDVNIFHP05U8KGJJ9XVJW64J5D4LC7YCB9QLH16ZUA7LIK12TSF15O5PTVZT3NBHCI25BTR24WA6TW8I5MIFAEK0GQS3J6A2R00C4MXWNKXO6XFLOX4930AGBZO1PDEP1KPRFZ1BKAAIJOU320PEBIC7N29FRTCQEBDTV3GY5QE1OWEQHZDJLYJF3Z0WVHPVAXRT6OS2HG96FAEAY1K76ZDA8P60CW929MEJSH69GKPF1ZQPWCNR1EHII0NWTVC0YSO2WISBZ7CYPLKWZXLR0MUEAB1QO087YZQK6202U1CNZFJ6Q23F9U5KHWVSXURCFGLY9EJCQ9DGBZ4M6B91J6I5VIQ2XO1FZIRPO9WNUGYS6F4L900WBAU6KSEDCAMWQQYW4C40Y3DJOCOQFH3SLYETXWV5842NMPC2VNB1Q99CIZ0M1EXDYB8SAQ9H7B5295Q6LMYA209KH5F71JKP6DZCT4G0Y797BKSO1D3F7OIAPWJH8YAK4O3E93WDSYIJ0TPMMS06HCNJ57Y1ZGB20NQZGQ7U02VPU819NFHK6BJRDFOI78KBTCXMSGZVDT6FMA7K66YKE24NAO8KN7J5O2US200YMA8F2GB256YDP894C2PJ9AO53841USW4A87CCKZGD3UGT01HP85GHXXR4XGEMWBVZVL3KDK5HD7MIGPDKWL0PUZRC6XX9ZI05GAYHWJ1YV82K1B49CVS5DFADLBUCKTNW196FY1P3OCGKLMQRWWCCE9AQXS0BGMGRZZ8SA00CR5WPXMY248CF7HDQ202UERT63HRSLD9W5W9WKFYLFCBN9ZNATKBQI6G72ZCRD8573CKC62TBCKZQH72TLLAOTZSP7QWR8HMA92SE1SUE7ORSPYFTYOCVNSJDMZP2WRA0ZZOTQC5WO7APODF33E4OA91M4GXTFLIEXFTW30VU16E3AHAHBEX6U12FEXTN25BW1BVPC6UL4RME9IGZQGTWE23ZAD214AOHF6MQTT7PFXYV6AD8TOHVHFOW2QNGTAY7YZVK43UR6BCPH5AY8SP4L0EKO1FO5HRD99BHBHB9QYR9XK3LT3V75PO2VU7JESP6VZL03Y5KQP060FP3Q7AJKVCLVBUSILRFD0RF7S2XVI65OPAP2FZWGAAIEHYP42473EIY3YKTIMJLTFLVFDNS0W9A1CMNYDEE2BP0H5YYQ3YA8ULFXWEUTXW05Z965M8U8RQZF3O7H6N5KHBPW461L4JZUJN9MSXE2XK0BO1N9G5ZF1PUNBB2EQHZLE4KI1BO4FFVTDJ4238IDW2Q6UU75424R8PDOUCEZ7TSFS3DV7XKOTU7PMDWXQQBE2OGOOU3PG8LL90RD22",  // ❌ ACTUAL "DRGA6TAFT9XSMIX72H43GLG8KS3SRBHNLLRXET0DA4B7LKJJBNXLADOUREC59G0FSLOHPJOJMVC1XQUN5CGKXWK073QTOM1M3PO6VRQPZUO7Z5LLLZSYBA8UIZJNQUNE4KPWGMXTTVOG6XUN5MR3JIGTD8UAJ0QMXN2KCI8EJ3FG3M49KCJ276X6NVIC8HIXCHVI4OGC76U7GH0U5H5MSD5TNMLLT4FPVPL2ESG24ZCKTIOD3UQ9N8D3VHADGYAZYEL8SZNBOT8BOX8VF7EDVD491RDDKXVN23HYWWVV55ENQCQDZ5HAU2OU7FHSDMMK3CJV0S52VD99W7SKEHHOII0GOVNJ083D8N5514DCHWWAB43ZRLB305PJ9BUR376AYDREOFHADJQB78IXWR2OORJP0802FRH4CFTQ1M4DJLXTNGRTZN3Q9XJAT2BOZ6LCVXBFC89G4GLJVD7GCQF42I3HKTJX7PKRJH0IS3LT660JVA1M02USUWEF6WO8SGXDN2DBKW5E6504XTOLSGHEDZSSREW9MJJ25ZW0Z5MM7IYCDEQC2SKF31Z4GV3CKHWZW8RAPD8G0M4A27F0IXOQ19WZ2EL1WCECV06D90KDJ9L785ZWNEUELRVWUX15TEH23BDZZUKC19XXJZ3PF421GJZY1D5ZO77DA9HO129MME0MYCC3U6Q67HNQJ533YS0GP6SQD0WF5OO70GYE0PDC90ZDBYM6PV9BHVNBG6DNG71BJEE61AIJVWQSFRZBQNCCRVIOQPJ94PC8G3FPDDONFXFVSW663LP6UR06BNWH77TSM3UCY3LS2042R3SWRTZ4VIK4JN5JL4Y5GIRORRZFJFMXD61BWA6ATN77WU6DJJ2RWSKE3D7BDKMEJ88ER1GFWET3BECV3H5X96RX44FBGNJ4AR9DF5RYU1U2HKHIVG1J1HAZRA8E1U8WL3UK588OWHVR4RLOHG2T2L808GJGWH7WC5FDMYUWLTSOO39H8MCGTDQDPJP0IR35ZG9GE862B4S9QJ9A4SANK09V6T9OTU620P4PNY6S0QL8DW1L5B4U0KQ7B0Z319T4GWQDN8U3P92RU1WNGDGMMQU2LGKORUTLCIZ1XQ9LNQX1C4X6Y0BBERWW8QNJHXWGHWWABSAFR3YREK6CCHA0KBX0XH96WB9NKFN56LMFSDNWHADD3SS233W6T71XSPQJI8TFN7KK3PSWUCLPKULSLQ9C2XXRJZELTT2QQB6FM0EQFR3R7C6NHJ2PYUQBZPKC1RQ5V8R6E976NU2JI3BOA6AO20CTPXXCAE7OE8EMK7BWBIMZV9NHDHAXITBVLBVBXLHQ8ZYAYYHS4W7I42GYL3126O8XK8A9KCN17DSVYPZPKJISSSRENXQW3QGGVVBC2LAAZCH1QHFKNXBMFRCVKXKLSHCJPSL0ERN36CI3CURKOK85HJQ7T6ZXOS6TFBVUQBW3O8BMUQQ4DU66FBRNF078JVAEP5V6D1AAN1404BTT9KAP5FM35Q99IDYACLIAN3P6JOVONCQOHW81I7S7B0WXMUNM3UMWVDYYZVNWEX1XZXDO15HBNAAD6U3Z822EEXCE2AG3R0HRA22166Q32DAYWKB7G7ESTWY3BYGNCZN7OJMPDVDVNIFHP05U8KGJJ9XVJW64J5D4LC7YCB9QLH16ZUA7LIK12TSF15O5PTVZT3NBHCI25BTR24WA6TW8I5MIFAEK0GQS3J6A2R00C4MXWNKXO6XFLOX4930AGBZO1PDEP1KPRFZ1BKAAIJOU320PEBIC7N29FRTCQEBDTV3GY5QE1OWEQHZDJLYJF3Z0WVHPVAXRT6OS2HG96FAEAY1K76ZDA8P60CW929MEJSH69GKPF1ZQPWCNR1EHII0NWTVC0YSO2WISBZ7CYPLKWZXLR0MUEAB1QO087YZQK6202U1CNZFJ6Q23F9U5KHWVSXURCFGLY9EJCQ9DGBZ4M6B91J6I5VIQ2XO1FZIRPO9WNUGYS6F4L900WBAU6KSEDCAMWQQYW4C40Y3DJOCOQFH3SLYETXWV5842NMPC2VNB1Q99CIZ0M1EXDYB8SAQ9H7B5295Q6LMYA209KH5F71JKP6DZCT4G0Y797BKSO1D3F7OIAPWJH8YAK4O3E93WDSYIJ0TPMMS06HCNJ57Y1ZGB20NQZGQ7U02VPU819NFHK6BJRDFOI78KBTCXMSGZVDT6FMA7K66YKE24NAO8KN7J5O2US200YMA8F2GB256YDP894C2PJ9AO53841USW4A87CCKZGD3UGT01HP85GHXXR4XGEMWBVZVL3KDK5HD7MIGPDKWL0PUZRC6XX9ZI05GAYHWJ1YV82K1B49CVS5DFADLBUCKTNW196FY1P3OCGKLMQRWWCCE9AQXS0BGMGRZZ8SA00CR5WPXMY248CF7HDQ202UERT63HRSLD9W5W9WKFYLFCBN9ZNATKBQI6G72ZCRD8573CKC62TBCKZQH72TLLAOTZSP7QWR8HMA92SE1SUE7ORSPYFTYOCVNSJDMZP2WRA0ZZOTQC5WO7APODF33E4OA91M4GXTFLIEXFTW30VU16E3AHAHBEX6U12FEXTN25BW1BVPC6UL4RME9IGZQGTWE23ZAD214AOHF6MQTT7PFXYV6AD8TOHVHFOW2QNGTAY7YZVK43UR6BCPH5AY8SP4L0EKO1FO5HRD99BHBHB9QYR9XK3LT3V75PO2VU7JESP6VZL03Y5KQP060FP3Q7AJKVCLVBUSILRFD0RF7S2XVI65OPAP2FZWGAAIEHYP42473EIY3YKTIMJLTFLVFDNS0W9A1CMNYDEE2BP0H5YYQ3YA8ULFXWEUTXW05Z965M8U8RQZF3O7H6N5KHBPW461L4JZUJN9MSXE2XK0BO1N9G5ZF1PUNBB2EQHZLE4KI1BO4FFVTDJ4238IDW2Q6UU75424R8PDOUCEZ7TSFS3DV7XKOTU7PMDWXQQBE2OGOOU3PG8LL90RD22" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `DRGA6TAFT9XSMIX72H43GLG8KS3SRBHNLLRXET0DA4B7LKJJBNXLADOUREC59G0FSLOHPJOJMVC1XQUN5CGKXWK073QTOM1M3PO6VRQPZUO7Z5LLLZSYBA8UIZJNQUNE4KPWGMXTTVOG6XUN5MR3JIGTD8UAJ0QMXN2KCI8EJ3FG3M49KCJ276X6NVIC8HIXCHVI4OGC76U7GH0U5H5MSD5TNMLLT4FPVPL2ESG24ZCKTIOD3UQ9N8D3VHADGYAZYEL8SZNBOT8BOX8VF7EDVD491RDDKXVN23HYWWVV55ENQCQDZ5HAU2OU7FHSDMMK3CJV0S52VD99W7SKEHHOII0GOVNJ083D8N5514DCHWWAB43ZRLB305PJ9BUR376AYDREOFHADJQB78IXWR2OORJP0802FRH4CFTQ1M4DJLXTNGRTZN3Q9XJAT2BOZ6LCVXBFC89G4GLJVD7GCQF42I3HKTJX7PKRJH0IS3LT660JVA1M02USUWEF6WO8SGXDN2DBKW5E6504XTOLSGHEDZSSREW9MJJ25ZW0Z5MM7IYCDEQC2SKF31Z4GV3CKHWZW8RAPD8G0M4A27F0IXOQ19WZ2EL1WCECV06D90KDJ9L785ZWNEUELRVWUX15TEH23BDZZUKC19XXJZ3PF421GJZY1D5ZO77DA9HO129MME0MYCC3U6Q67HNQJ533YS0GP6SQD0WF5OO70GYE0PDC90ZDBYM6PV9BHVNBG6DNG71BJEE61AIJVWQSFRZBQNCCRVIOQPJ94PC8G3FPDDONFXFVSW663LP6UR06BNWH77TSM3UCY3LS2042R3SWRTZ4VIK4JN5JL4Y5GIRORRZFJFMXD61BWA6ATN77WU6DJJ2RWSKE3D7BDKMEJ88ER1GFWET3BECV3H5X96RX44FBGNJ4AR9DF5RYU1U2HKHIVG1J1HAZRA8E1U8WL3UK588OWHVR4RLOHG2T2L808GJGWH7WC5FDMYUWLTSOO39H8MCGTDQDPJP0IR35ZG9GE862B4S9QJ9A4SANK09V6T9OTU620P4PNY6S0QL8DW1L5B4U0KQ7B0Z319T4GWQDN8U3P92RU1WNGDGMMQU2LGKORUTLCIZ1XQ9LNQX1C4X6Y0BBERWW8QNJHXWGHWWABSAFR3YREK6CCHA0KBX0XH96WB9NKFN56LMFSDNWHADD3SS233W6T71XSPQJI8TFN7KK3PSWUCLPKULSLQ9C2XXRJZELTT2QQB6FM0EQFR3R7C6NHJ2PYUQBZPKC1RQ5V8R6E976NU2JI3BOA6AO20CTPXXCAE7OE8EMK7BWBIMZV9NHDHAXITBVLBVBXLHQ8ZYAYYHS4W7I42GYL3126O8XK8A9KCN17DSVYPZPKJISSSRENXQW3QGGVVBC2LAAZCH1QHFKNXBMFRCVKXKLSHCJPSL0ERN36CI3CURKOK85HJQ7T6ZXOS6TFBVUQBW3O8BMUQQ4DU66FBRNF078JVAEP5V6D1AAN1404BTT9KAP5FM35Q99IDYACLIAN3P6JOVONCQOHW81I7S7B0WXMUNM3UMWVDYYZVNWEX1XZXDO15HBNAAD6U3Z822EEXCE2AG3R0HRA22166Q32DAYWKB7G7ESTWY3BYGNCZN7OJMPDVDVNIFHP05U8KGJJ9XVJW64J5D4LC7YCB9QLH16ZUA7LIK12TSF15O5PTVZT3NBHCI25BTR24WA6TW8I5MIFAEK0GQS3J6A2R00C4MXWNKXO6XFLOX4930AGBZO1PDEP1KPRFZ1BKAAIJOU320PEBIC7N29FRTCQEBDTV3GY5QE1OWEQHZDJLYJF3Z0WVHPVAXRT6OS2HG96FAEAY1K76ZDA8P60CW929MEJSH69GKPF1ZQPWCNR1EHII0NWTVC0YSO2WISBZ7CYPLKWZXLR0MUEAB1QO087YZQK6202U1CNZFJ6Q23F9U5KHWVSXURCFGLY9EJCQ9DGBZ4M6B91J6I5VIQ2XO1FZIRPO9WNUGYS6F4L900WBAU6KSEDCAMWQQYW4C40Y3DJOCOQFH3SLYETXWV5842NMPC2VNB1Q99CIZ0M1EXDYB8SAQ9H7B5295Q6LMYA209KH5F71JKP6DZCT4G0Y797BKSO1D3F7OIAPWJH8YAK4O3E93WDSYIJ0TPMMS06HCNJ57Y1ZGB20NQZGQ7U02VPU819NFHK6BJRDFOI78KBTCXMSGZVDT6FMA7K66YKE24NAO8KN7J5O2US200YMA8F2GB256YDP894C2PJ9AO53841USW4A87CCKZGD3UGT01HP85GHXXR4XGEMWBVZVL3KDK5HD7MIGPDKWL0PUZRC6XX9ZI05GAYHWJ1YV82K1B49CVS5DFADLBUCKTNW196FY1P3OCGKLMQRWWCCE9AQXS0BGMGRZZ8SA00CR5WPXMY248CF7HDQ202UERT63HRSLD9W5W9WKFYLFCBN9ZNATKBQI6G72ZCRD8573CKC62TBCKZQH72TLLAOTZSP7QWR8HMA92SE1SUE7ORSPYFTYOCVNSJDMZP2WRA0ZZOTQC5WO7APODF33E4OA91M4GXTFLIEXFTW30VU16E3AHAHBEX6U12FEXTN25BW1BVPC6UL4RME9IGZQGTWE23ZAD214AOHF6MQTT7PFXYV6AD8TOHVHFOW2QNGTAY7YZVK43UR6BCPH5AY8SP4L0EKO1FO5HRD99BHBHB9QYR9XK3LT3V75PO2VU7JESP6VZL03Y5KQP060FP3Q7AJKVCLVBUSILRFD0RF7S2XVI65OPAP2FZWGAAIEHYP42473EIY3YKTIMJLTFLVFDNS0W9A1CMNYDEE2BP0H5YYQ3YA8ULFXWEUTXW05Z965M8U8RQZF3O7H6N5KHBPW461L4JZUJN9MSXE2XK0BO1N9G5ZF1PUNBB2EQHZLE4KI1BO4FFVTDJ4238IDW2Q6UU75424R8PDOUCEZ7TSFS3DV7XKOTU7PMDWXQQBE2OGOOU3PG8LL90RD22` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'DRGA'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-019981.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019981.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>A1AA5LKJ00BBVAL9EMTMK9I8CZ0EZG2CTH1OH5KFS5A6UCKPWUE169KLK9ACCG3VBRU49BHPGPFVSCPC4R5E1DXX2J6HMIKR2UBOP7ZG5STUGDTVRINJRE4Q1AMTI973QFNI4IZG3BRY9HSD1VT96FVIK1E5U26JPZ13NCCJ7DTMVYVU3MR6KFQ1KA69L2KCDM26JDOJG3YS6RNNJJZN80LGXZVSMF5FVYIO2LEWB1BOGDGCU7PEVJV0T2ZAOL8RZDM5KRUF4Z0E1C9LWHSWYUYQHMZHUDW65U49FO13PP2S6J13TC24HV8C7P2SLDPQFE87GK30VC5SVZEZ5FZSZZMN11WRG6WUR2CIFIDHB5MECBZ45POJ50LMFDEWZOGBN3IEA3DFLO8KYF26VWQ7IKYBWN5OP208OEUQYHTUPJZS1TREB42BZTUDKF9WOJ44HUC8U9CVMCZ1RT2947RZLYNMVUXZJ7UOKGRWW3EV154TMKCJMXWGNSDOHQQAAEXJR27M11CMT6KL1GKLMLIPFZOBT5CEUVOK2B36E6RUYZAMYMBYD9NVT8H23V71GMMD78IEQEQA2NBEUAX91MGYE41Q7BXDPU18Q66L9X0WRUATGP82B6ISMI5L1Y4NK6KCAJMWLWJPUC2LBCIXDE1P1191XROQ69SLMGFEJDCV0VAX1G05BLJSCJCQ6C2VLM4HZP0PV9F5BKUF27ZIG9M7JZK16CS79V1D9WX3OAPA6WP2JHBW4KL72P3EZP3HLGT7Q1KTPCQ4OJIXUK4KYG9ODJW46656278766S360Z173GECV8STQPYPVN7R8ZO3TP24FZ2OCKEL3VLBNQWWO07F3ZL35KDTMODW3QEU4IVB8PE6E8C7CZOX64M1G99FPEJWTARANISUQ1ZM8PU4SULG4TVOYO6210WMSPQ3XT0IGCE52JLW4OP1VY5IFL2CAFKZKEJH5T0ON1UCAFHGB7V7CURHO2KTPR6UQGMKYKPSK3L3XQPXT5U8ERQGOZB90H292IGC1JORCJITA1JIQICL6XF6K0FWC5QQAQ7FWHPOP24WWVTO4W4S9CZ9D3G1XEDOW8E82KK3DV0WKTFWB0ZMYVF5Y28UM9WQBWC59Z0WQTAS9JOOFV5SP5SG9RDDLVDO7NB6CGIQ6E9CXKIVPZKKWIXDG86Q9PXC25GU6CEKRSESV6W5HSJPJJIT80M8LPQESTYTLKCXR8BF2HGVCJULX7YENBWZPSQC9CAVT6M87TY5O1WI8GTB0RAJ1GAMCI8JZY4UK160TGJ8G1LX830NNW718NCZFPOGKYIKVA3XMPRB4FSR1I9P939NNBD6RZG763SUD167J1BCVTT5LUNQ2I4LRBCAQKW1DTZO3GY48L71T309CHLTHZH8PZVN1HY3NKEC1RZBDJTAOU0PD7QSLQZIJ6RHRLHUBRUA8C18T4TYDJO91ATZUE4GJZ27DHY65C0UM1RMV94U2TNZJ5TGI56Z2GVB9O8CPU2T6XHJV1UV0GCAJMFK9XSG6FRU9HMXJPIEEQN0QZ06MHA7XEHRLP9YSX3XUNW5FDVVACWU0W421ZP0OZA3A667P92YSUUCZX98F7SU8GN4RC19B7FDS44U3PXQXJH6DAGOP7J2S4OPNABBYPXLXHPN56G0TK59PYZFVWTG4OEE46KU28DMX0RYXWIDGSZGM88408KANWVLFNDPAQZJ704GY82HG3A82UWKU57C9KAME8SYOYGBLGS9YIFQN9TWD7TBCOVGKIT39C9LYNGDP3B9GIM1V58QDTP1BYLMK0I9XGPE8G8Q7YZF4B1VHJDZLX4SR716I6NDOVVQ3SHRFMXGLHWO95NKVVGXSQF1QBSIISJC7TR3NP3YNSYZXNGVYL0TM82MP5N3TXOAHV84PXKPNMJ5APJ9HF7XXNCT9J814TNQC3Q1KQPTK8KF7DYTRJVRCZJ62KGDK0UBSPBQ2NDWUXDXGFC6SHWNWSSEUKC97AI3VKUZVT37DNUC5JLKIH2X9HDTUMNPQGBU6RXODCXAGS5MX6JZAEIIVKDCYN3IH5C4D9PNQ3IL5U0WHOTGLJEGN5RSL9BCN2ZKTQF1B8HDTEQDCAUBVO7GQNY3N0ENT4LX6CL3KNVHYVJD6QH0RDYEJBA8KC6QXLBBMF5ZBYNV72NFXZMS0XNPCQJMO8KSW28BJPQE6AYYC7LVSRQOQJY9WM8N9N6JAR1EY43LKSID3TE8TKGG396XLHHY9G39S3IP0LOO4AC0KV5IHY6KGQJXS7LRWHPQCK9ZOLDJEVPFL3PVDYEIC4TQWC1Y15DWT6FW8KBMBVRZ4S9AJW0QNFED2GIGAMNN760IP19ZPGXXCCK8I33LPCW851BY1LODYIQRULJAOEQYDOMFZGQD41WNOISG45Y5JSXI6WY2A18QZBQBU4VAQM5T9EZX98X5ECIUWBB7IDWM512M3W8MWTYZG5C6618NVTJBGNJMXVQ7PKSLLLBAEMQJ400YARSBXTO85WC2NQNJE8W56O8GWMX77U5A8UA7TULAGZ5WXYP2EQBF2PN3SH09JF6ICA9A8B2AVPZ1YMLXQJYVV2JQG6DTZHWX4EV6TT8OW3WPGFJQAR9R995HB37SGDAT79URBP27Q5BLC9KKXGFRZ93BI6A96LDYAADCFIBDT143DMBDIW4QBZSKIVGDEHDK2UD02I9DGGXQXYOJIIO5ED9N7YCN989PTH3XHOUFJL2PXK71SRIV63SXZU3GA0LUKAUMAAYY4ZQQHLBZQMIKVZ1KJZI4L7XS922G9JSH4WNZI6L2YUJZ9DNFBSNNAE6NRR5AJXBAG5370BFOCY9EKY8G4H2YZNDLQQXRN1O5FJJH33A9HGSPEZESZLUE9YVKV6Z4OBDJ5J1R00L8AWO2OOJT009351DBRSPDCJH8IKZDG416JJJ1AWSNZK1CE7D1QR10UADDTVS1ZL776XLOZ8CBLQFIBBH8JCD2S5EKIW27QFH5</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020021</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>C6OAJ0NVRJQ6QMPH61NSGPMM78EVA7BHK7THLULWF5PXFELTIM50M4UVBSM7DSF75CGTKD01KXSDSM7SV6OJ5X4BEJLPOI6KOIMUL4VUBU0CW0ZOAESJA6ZRAWSNG90PGNA9YTNYK4GGT0WK0MS4JLZL7NMRPI3QSC7A50F73LH2AEWCDQYO4AXIM6EM4YVMIOQRA64VFC6COFAOJPKAR6MM4M4XZ20F9W43629MEIFRZ53MHP0SHZ9VJWEQMVHLLF47BL9LBHSZ993TD1F8HS5PX9WD2WHNS6BHUC42PXZC1AIT156BTE6E615ZZOKUFHFT46JSUWC9R0ZWW70OJLYDD6H7BCQD6TS1NCCHUQA47CLYZ5128YE5C4TV35U3CVWL59AK6AKKDL9UM57U4K4Q0AOM792E5G7DTWGABDH2VUPJRU787WHML2NHDPT1IMJUT77QY5AIP19T6MERVO4AGN31MENAEYDJWUBQQV9G9V2P5056Z0AW9MPS6QVNFBB7OCCRAQ2BFG2G3CSK30LKLJXWD6ZIIR1L3Y3P8NCHBHQK54TUABLPBZS1985W44PCEZRYGJ49WNRRQBYUSBKWQPMFJXJW5SZZZ73D847DVU5CASK8YL79OOQ1D4V6GPW9UHSLYE83W5GN0UJRUHNBAZ1OS5UOCGEH36AU820B2QHA8UVEYEUAO2WCFUQCTR9J68T3N3H018U4N3BMDPHC7MO5CFY182IHX62RE2KF9V5UI1VSZWWTEO03CB7UFMVET20UBH5GOMZSY4J632O1CZBSEQN226WQBSVLFRKG669YQZ5EQPJY758BOQDM4JSWGX9M4VQEZF1DC4NVVHUCVRDCHX86GN0AWBUFI7N8OQF1KUCDH8ICWSKX2ULK7RG2K6MIAXHYQ34A4PYRS37SXE8XD1DQOW4ZD7N1RSNDX7WYO1LRRQW1POFG8SA9GA8PXGAH9EC2XBDYEWW4M026HIR11BIJ9DA6TWCEXYC3ZGEZBJGB356RMIMN7IY09QBZK2QMFDRAIWR4PH6VZC9Z6K90PGGALDDKJ5Y9I7ERC51G4PEAJWIRAHZXLXUY54HCEVINA9JTES56Y0BDIMO82TE460W5VSIWCEQS7DDFZTQS08M60OBOAM3XNRRJ51X5XMVR93QQZ0Q5HFI9B8BYWP0JECR3H2BHP28OC41SYPNUJI10D0M4R5VB9PHBT22R5GP67DL5VM2CET6N00HURT41O9EGXXKW2XOOT9COIOOIX2MG7T6DH07IC5O8TI2OGV2DOQLF84S36ZN3XE69O21OG1LTQWR2XYKV3S319BVQUSEUDRWR1S2OD6WM2BWI8S8538BRISE8WIEJBOASXX9CE1BF9KOOL7G5VP3PEAVKQ4ABDFJVTH8TVDZDBMAW7UFQM26HJBTUF966Q2DSBMYSF5YD6RMRP7M8EHL0ID0IOYV5U9IUCDIA67UUZJRZZIRI4B1MEW4VKS6GVYT3OQG338QVAK8ZFNZB7VCNJTYK50VT9OOIIHLYDG91TOR9SNXYANUB94T8A8R4U8KEJ5E9G4N16KAFDT038YB0LZXQ24JGOMH7KIFQM588C59VSTYY4B2GM0YE6JKHL8J9RWYFHY6DON4PVJSGVDB60PUVAXYNUTDAWKX49834EBA0RDC311VQICO5M6QOLH244IB7LMXGSDF0XE4DJQWKSRYSTMXZKVOBM8SK64Q4WSLTA1KU2U7MY0ZDSSPQTA11NKNA9OOBTOBSIXHAMQCCVW2UZF56BFL4Y7M0DXUNIYX12NPG9EVDOVSS0TZYDCY0GC564YMJQC0K6DRV8GJBQ8W64SF0X7WW6W3P0W9KHN8RB176ALQWAEN8HX43QHEPHPEQBX9WH44C4Y40D3L3RL2M8J047XFEL3N3M1428L4SMAOV7XH5Y5MWN8OTZBV6809FTBN2GKDQYMF6WP7PDFYY8XZXDP6HQLS4RAUXMN9WXZV4CN111NRO2BGI4TKRYOIT4HD4QE01WE4DY4QTTAF3CX4E0S9UM33N9WW3FH96DX6TXW7VUBF8RVTSHCT0O4QEBNC8IKACO3MNNAEKEY1RQKFAH49ZQ18B95EA4CE0TLDRYXVCALLJGS8V0EB66BZNGOYON3XCDSO1Z5H1F50ECIK1JGN4MQE27IJMU6E3YIV36LJRR5LMGK76NUE6NB1TJQB4N7AC2NXW3NBJOSJKVQIDFZMTPKEYDMW7NDFZJXQ17BUAMEL3VIU1P3Q2RC2ZVDIPBK2AQZG338LFYUK3CK44E7B4LGQTZSQC8OBQF3RWH7NUQACGDTWGCZZD6EEEPZCKFPIT3A5VGNFBVH8H5OU8R3A8TXBMWN2SQSTD4UDLASSZ2VORTZXXWIPBHQPPTV9U6KDB0XKO772UWMLTKIRI3X70QZVR310XD8V4ULL8BF40DEBZF0DGJA6HB2ZFWOVP92AVCDXIAQ51Y3R6GH386KGGYFPLCEU4C1SVX94OMGERO5XETE304RWRNQ2LT0VT0797NZC40VOLDNFMRTW1M5X9ZHTWSWOIS7EQSWCF6WXO68K92AP4M47KE7QC90CQPAA724E2HXC0VCNOQXY9BR725YLKO7EZN9F44JUD9Q9DKUFL6B64KJZ59FW5ZEKE3V4B14LF1XF6EDFAH8K0US1DDO2K1MLU7JHT4TCMX3B9NPI12QUXQ88QIOK7WX3ZSM863TUG5N7DR5WN6GL3QYNX87KG3JV6AXWG5CM7KTIRCZ6D2JEBWNCMNDBIBOKBN4ORZ6QSO0W4SVVL3HKO2B8GQ3YIGDV43DRCR5NBP4TAZP5JRKIMK3EW1GYTCA2TVA2GBOXYDC1SQYNPEH3PV6G4LTWQXCRMLD5DM719QEONQL2RLARHTG87DOGQJ7WDT7H7RU4I8IGA7N2KTH62EVB4PUD0MBC0OVNC4K1F212SX93HQ41L55H6PJTEHOWCXAGOPK3LE4N8FT15ZYNA2OUSK</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020088</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>DRGA6TAFT9XSMIX72H43GLG8KS3SRBHNLLRXET0DA4B7LKJJBNXLADOUREC59G0FSLOHPJOJMVC1XQUN5CGKXWK073QTOM1M3PO6VRQPZUO7Z5LLLZSYBA8UIZJNQUNE4KPWGMXTTVOG6XUN5MR3JIGTD8UAJ0QMXN2KCI8EJ3FG3M49KCJ276X6NVIC8HIXCHVI4OGC76U7GH0U5H5MSD5TNMLLT4FPVPL2ESG24ZCKTIOD3UQ9N8D3VHADGYAZYEL8SZNBOT8BOX8VF7EDVD491RDDKXVN23HYWWVV55ENQCQDZ5HAU2OU7FHSDMMK3CJV0S52VD99W7SKEHHOII0GOVNJ083D8N5514DCHWWAB43ZRLB305PJ9BUR376AYDREOFHADJQB78IXWR2OORJP0802FRH4CFTQ1M4DJLXTNGRTZN3Q9XJAT2BOZ6LCVXBFC89G4GLJVD7GCQF42I3HKTJX7PKRJH0IS3LT660JVA1M02USUWEF6WO8SGXDN2DBKW5E6504XTOLSGHEDZSSREW9MJJ25ZW0Z5MM7IYCDEQC2SKF31Z4GV3CKHWZW8RAPD8G0M4A27F0IXOQ19WZ2EL1WCECV06D90KDJ9L785ZWNEUELRVWUX15TEH23BDZZUKC19XXJZ3PF421GJZY1D5ZO77DA9HO129MME0MYCC3U6Q67HNQJ533YS0GP6SQD0WF5OO70GYE0PDC90ZDBYM6PV9BHVNBG6DNG71BJEE61AIJVWQSFRZBQNCCRVIOQPJ94PC8G3FPDDONFXFVSW663LP6UR06BNWH77TSM3UCY3LS2042R3SWRTZ4VIK4JN5JL4Y5GIRORRZFJFMXD61BWA6ATN77WU6DJJ2RWSKE3D7BDKMEJ88ER1GFWET3BECV3H5X96RX44FBGNJ4AR9DF5RYU1U2HKHIVG1J1HAZRA8E1U8WL3UK588OWHVR4RLOHG2T2L808GJGWH7WC5FDMYUWLTSOO39H8MCGTDQDPJP0IR35ZG9GE862B4S9QJ9A4SANK09V6T9OTU620P4PNY6S0QL8DW1L5B4U0KQ7B0Z319T4GWQDN8U3P92RU1WNGDGMMQU2LGKORUTLCIZ1XQ9LNQX1C4X6Y0BBERWW8QNJHXWGHWWABSAFR3YREK6CCHA0KBX0XH96WB9NKFN56LMFSDNWHADD3SS233W6T71XSPQJI8TFN7KK3PSWUCLPKULSLQ9C2XXRJZELTT2QQB6FM0EQFR3R7C6NHJ2PYUQBZPKC1RQ5V8R6E976NU2JI3BOA6AO20CTPXXCAE7OE8EMK7BWBIMZV9NHDHAXITBVLBVBXLHQ8ZYAYYHS4W7I42GYL3126O8XK8A9KCN17DSVYPZPKJISSSRENXQW3QGGVVBC2LAAZCH1QHFKNXBMFRCVKXKLSHCJPSL0ERN36CI3CURKOK85HJQ7T6ZXOS6TFBVUQBW3O8BMUQQ4DU66FBRNF078JVAEP5V6D1AAN1404BTT9KAP5FM35Q99IDYACLIAN3P6JOVONCQOHW81I7S7B0WXMUNM3UMWVDYYZVNWEX1XZXDO15HBNAAD6U3Z822EEXCE2AG3R0HRA22166Q32DAYWKB7G7ESTWY3BYGNCZN7OJMPDVDVNIFHP05U8KGJJ9XVJW64J5D4LC7YCB9QLH16ZUA7LIK12TSF15O5PTVZT3NBHCI25BTR24WA6TW8I5MIFAEK0GQS3J6A2R00C4MXWNKXO6XFLOX4930AGBZO1PDEP1KPRFZ1BKAAIJOU320PEBIC7N29FRTCQEBDTV3GY5QE1OWEQHZDJLYJF3Z0WVHPVAXRT6OS2HG96FAEAY1K76ZDA8P60CW929MEJSH69GKPF1ZQPWCNR1EHII0NWTVC0YSO2WISBZ7CYPLKWZXLR0MUEAB1QO087YZQK6202U1CNZFJ6Q23F9U5KHWVSXURCFGLY9EJCQ9DGBZ4M6B91J6I5VIQ2XO1FZIRPO9WNUGYS6F4L900WBAU6KSEDCAMWQQYW4C40Y3DJOCOQFH3SLYETXWV5842NMPC2VNB1Q99CIZ0M1EXDYB8SAQ9H7B5295Q6LMYA209KH5F71JKP6DZCT4G0Y797BKSO1D3F7OIAPWJH8YAK4O3E93WDSYIJ0TPMMS06HCNJ57Y1ZGB20NQZGQ7U02VPU819NFHK6BJRDFOI78KBTCXMSGZVDT6FMA7K66YKE24NAO8KN7J5O2US200YMA8F2GB256YDP894C2PJ9AO53841USW4A87CCKZGD3UGT01HP85GHXXR4XGEMWBVZVL3KDK5HD7MIGPDKWL0PUZRC6XX9ZI05GAYHWJ1YV82K1B49CVS5DFADLBUCKTNW196FY1P3OCGKLMQRWWCCE9AQXS0BGMGRZZ8SA00CR5WPXMY248CF7HDQ202UERT63HRSLD9W5W9WKFYLFCBN9ZNATKBQI6G72ZCRD8573CKC62TBCKZQH72TLLAOTZSP7QWR8HMA92SE1SUE7ORSPYFTYOCVNSJDMZP2WRA0ZZOTQC5WO7APODF33E4OA91M4GXTFLIEXFTW30VU16E3AHAHBEX6U12FEXTN25BW1BVPC6UL4RME9IGZQGTWE23ZAD214AOHF6MQTT7PFXYV6AD8TOHVHFOW2QNGTAY7YZVK43UR6BCPH5AY8SP4L0EKO1FO5HRD99BHBHB9QYR9XK3LT3V75PO2VU7JESP6VZL03Y5KQP060FP3Q7AJKVCLVBUSILRFD0RF7S2XVI65OPAP2FZWGAAIEHYP42473EIY3YKTIMJLTFLVFDNS0W9A1CMNYDEE2BP0H5YYQ3YA8ULFXWEUTXW05Z965M8U8RQZF3O7H6N5KHBPW461L4JZUJN9MSXE2XK0BO1N9G5ZF1PUNBB2EQHZLE4KI1BO4FFVTDJ4238IDW2Q6UU75424R8PDOUCEZ7TSFS3DV7XKOTU7PMDWXQQBE2OGOOU3PG8LL90RD22</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019981</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>NNO7UVPFSAFBHQRJF9D4FL54Q4SF2ACSEE8MPA7FS44VEVQJSYGYWICWWAQQJFZQ1NYEQEYRVJUS52WPBY71V4DOFH1FB2KCN1AVDW6D20Q9YWEIJRBEEAE5CQZDKSNIDZWF6X0MHHFKP5LBCK2U9DPKVHQ14N58GY13P1X9IC76DY4O8DMM3Q007FE7YP7GFZMKXBCTTMPB7HS6BXIOH0QSBMVAQ80HM0DYEQUVRNV8LBHL3M1RF6O4VNV9Q6CTLQ5N8O35KBI5S38N63ATQB93N4BE05AJQ1ELC7FSKYWFYPO2REGG77SJUWP9Q3FQXQPJGJX5GU23JS2CUQTP27AQXZQ2SPFPIPO98T9NXZ1IL92YXC82WFW6D3YLBWLJQJ2AYT04NDAL21VAMZRWZ5M992FKC3WG6N3HN9MAAJFYSLOC9RGWK80WLQ7JZ4NA5L207P8HZJX9AIEW8GJZFMABRIH9CUTQ5GC2PEZKEE0E5AAAB2KN7EQJMIIOHK7LPNACKFNX5NP18DPEHLGDYJ6A1IKZ35FW59IAE0OR341SXCNJ0E25JVRMKQAYA0TD5Q1IJ3FD9R7UHFZ4ZUJWU255DXGGAACBIDBOTY959IOPMOYVUGEMO8BA83A7VFJT2FK7TAKO5U3DOACA3WOFKRZQYU6EWR61S4JR4R4KKE5UHS4CH8VKDEQW50Y2BEG55I9T9P2CU3JCMRDGVS8ERA1D1QHTO2JTY46RD13PNB934IQT3X5SU8YV4ABHDVC03FVWT7ENCXDQKQWKCQP6R52DBKRNF820XO5U4ZHR1J1PDCNT7XJRJ88VMICCMQ4O75I3WNUC2FS1MWSDIQXI2E4I0TMD71CIM6O5BE3QDF6K31FJBQ7SOATJV12PTYI5YM4YBZE0UXR7CER3HQBZ7OU5ONLZUG8KBRMARAMZWEH4VXSI5R3UY8A1GDQYDDUAKHOYIPZKT8ZC450C6Y25PXHW8MMXMP3UM9L2E2NWD0AMJ1QIVBLBH377QV2KYCOY79G6HUNVIWVXVQSBPX7IOAFIX02T6E56UUP5683XF2J2SOEDL1JLCS48FCNGH88VWJHY4VFQIQM9ZHZJDX3V6TBZ57D4LTCNURLZMXJAS5BACB07IF0IBWCCGU4D8ILQQ3SXFN570XX09LR0KQQ24U0GBQZ2ZKGP7PISO0KWBFJU09GDVRM54K8MJFS38ZP14CS8KRUANDLZ99A4FU12JYSGBV67N1IF66ZDY6SHLGOYCLJ74I69IU2S6RZNJGYNUQPYUUR3YGGEMGCPZ29ZO8L2YIE1KB2QQFB0TMXL12YONOAM0KYLHCZDXXGH4BUKAJ6PDH23TFGKP2Q8UH3F78JEVRLAH3JZ5CRQLR5REJSXT48VBH7BEE6RHIMKSEG0VUYKRMQTRI3MU7ORTCQ041MPVPXE5B8VC0VKORPM3TANQKA3CUPBTA14HFCBBDCHAQNJCFHSY5K4TMZSXHTM4U56BFK8TFXXPZ32E1ST9JOOLP2MAXR9OSP2DN1REMAF1UDH4WVAZBM6BYB9D0M03C7QAWD345DOUC21R1ZWDBMM8V920O3M7XVQU5HJ6DC9C3255KYO8LHKD1U96D171CGITUQESQ03FHGXVTJYHJAL9VKMU52R5BJPFCLMZ2QTMPLIUCIEBWKLB7YC9CD5LUQBBNKRY4A80F6WIM5TUBW0I2A887UGTDF7HUQXB8JNAX40C27UZDZSREX8FRTJC8YD1QOPCXKIEQKCI1SB6UGNHG2MHTRA7W538VDN65NWX5KN8M3SGDLHXAAPFY4302YO96PR8T9KU3MQ6CSWFFBRDLMF7MSKBF77OZ6HEEX45U7AH1N66POZ7ULK1AA2DFKNYXCXWVZDWPOJWCABYVWNTFVSK2HCOVES78IKKYBBLIQ78NG7JQ323IIVCNVSGR7JJA0I8ZO14BOSDR3CKCCFC5JNBB7LAIQAHJBEC1PDPFXGLEAAE7IWI48JK9NNINQL7N8FACRHQEOBXAXLJR2A12X2NO0DY433DWPJ5RUC0PCLKYX9JLZ4HIZBDCVQBBPVA0DD9I2ACMA547BHFBA4CP1G40KE7LH7C2E2XT6KMXJQM8RPB6EWDM2FWCGTSR1TAUCNCUBI7BD5HY4MF1YN5TTIQ9T8Y3NFABJCTO07SXAOOZV5TF0ES6IQ5DV6YKCJZZB5X7KZMOZTPW2YQRZNXW3QRX39NO9VBV5A27JM1SWV6JY79LX66W2NM3FFJFEQ96DXS26B0DAMDPSRDG738KTEV5ANYRDV8WTGGT6816VB7F4SWBRKMFDAVHRR7YAQYEF4H16SNHUEKIVBAB01A2XNXEU0L9L2NV6NC69D2LYJSAJMID8I42L60DG3WD879NJVVEEUPGQACA8WU7JDOX470QDI2HSXLH8SRJIKLBE8U8A824PYJB9A8CIYJP4EBV4HUQRQVARPT6ZY9OF05JMITSO0KX10RT1LPS645WVB8DCA5SX6F232MAAO6GNNKDJABJGCKP9LD0WVBVZ3O0RCR43KDVVM8CJV5TTIKEO6MQFA9N07OO9W6KAI6DJ33MS0GU3EO6BIGTIS59KJEARTPKOLUXVWQ7XROAF5MM4OB88BF48SGNUEF3XNT5F0PB7OA1K7QDP19YR7SDB9Y4UR3UJW4PSPQXAYMCH3G7163BZSM93JY717EHIW6YK9LVE4HK6N0AXV7QX618LQIDYB2N760V9GA1L4RPHCFF8WSOPOT8GFK4441GP0MR0NC4C5U8MGRMWY56FK8U1YTTB5IXUOKM6THGSKQ0S3RT0W61JOQTLXADFDA571MXNZLJXU54DN0OMOGFN4HYQUAXL6X2GO5KM3TPUEABH2OV61PN5BD3VOYVWYC9M9O97X6E9045CXMJJNMW50Y38IX5IAKLCSLR03WVSVA7T21V4LMARRTBTXXVKMJDBJQI11DNPOIRA0YLMSSJGEBYMT8SFLS1HY6X32J</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-020054</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020000**<br>**Test case IDs:** TC-020000, TC-020038, TC-020072, TC-020106<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020000** (BR72_TS1_TC27) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-020038 (BR72_TS2_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020072 (BR72_TS3_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020106 (BR72_TS4_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-020000** (BR72_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020000.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020000.json>))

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
      "AccountNumber": "098229595817754124913977",
      "CardDiscretionaryBlockData": "732221456823089525737361400085144275116491021967174",
      "EncryptedPINBlockData": "B67989E2B607F8E3E55E5FFE034F15725E02",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "200001",
      "ApprovalNumber": "WEO9SP",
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
          "VariableInformation": "2480"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-020000.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020000.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-020000, TC-020038, TC-020072, TC-020106</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-020090**<br>**Test case IDs:** TC-020090<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020090** (BR72_TS4_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-020090** (BR72_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020090.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020090.json>))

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
      "AccountNumber": "215653441499415896068731",
      "CardDiscretionaryBlockData": "707311747642920139817800574328581908851780155468593",
      "EncryptedPINBlockData": "6D35E12329FC3A6D96199CE3120DACBE2D7A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "200901",
      "ApprovalNumber": "X3RJ0O",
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
      "TokenPANSuffix": "3433",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-020090.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020090.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-020090</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-020001**<br>**Test case IDs:** TC-020001..TC-020005<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-020001** (BR72_TS1_TC28) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020002 (BR72_TS1_TC29) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020003 (BR72_TS1_TC30) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020004 (BR72_TS1_TC31) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020005 (BR72_TS1_TC32) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-020001** (BR72_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-020001.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020001.json>))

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
      "AccountNumber": "274648353085570704329926",
      "CardDiscretionaryBlockData": "565572456544357635918667798212184964188548961354383",
      "EncryptedPINBlockData": "E0D728275346BD1EB4114FBE69D3BCFA0960",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "200011",
      "ApprovalNumber": "WEO9SP",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020002</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020001</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020005</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020003</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-020004</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-020107**<br>**Test case IDs:** TC-019985, TC-019987, TC-019993, TC-020001..TC-020005, TC-020023, TC-020025, TC-020031, TC-020057, TC-020059, TC-020065, TC-020091, TC-020093, TC-020099, TC-020107..TC-020111, TC-020113..TC-020133, TC-020135..TC-020146<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-019985 (BR72_TS1_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019987 (BR72_TS1_TC17) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019993 (BR72_TS1_TC23) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020001 (BR72_TS1_TC28) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020002 (BR72_TS1_TC29) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020003 (BR72_TS1_TC30) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020004 (BR72_TS1_TC31) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-020005 (BR72_TS1_TC32) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020023 (BR72_TS2_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020025 (BR72_TS2_TC14) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020031 (BR72_TS2_TC20) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020057 (BR72_TS3_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020059 (BR72_TS3_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020065 (BR72_TS3_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020091 (BR72_TS4_TC13) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020093 (BR72_TS4_TC15) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-020099 (BR72_TS4_TC21) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-020107** (BR72_TS5_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020108 (BR72_TS5_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-020109 (BR72_TS5_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020110 (BR72_TS5_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020111 (BR72_TS5_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020113 (BR72_TS6_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020114 (BR72_TS6_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020115 (BR72_TS6_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020116 (BR72_TS6_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020117 (BR72_TS6_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020118 (BR72_TS6_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020119 (BR72_TS7_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020120 (BR72_TS7_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020121 (BR72_TS7_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020122 (BR72_TS7_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020123 (BR72_TS7_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020124 (BR72_TS7_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020125 (BR72_TS8_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020126 (BR72_TS8_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-020127 (BR72_TS8_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020128 (BR72_TS8_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020129 (BR72_TS8_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020130 (BR72_TS8_TC7) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020131 (BR72_TS9_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-020132 (BR72_TS9_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-020133 (BR72_TS9_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-020135 (BR72_TS10_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-020136 (BR72_TS10_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020137 (BR72_TS10_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020138 (BR72_TS10_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020139 (BR72_TS11_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-020140 (BR72_TS11_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020141 (BR72_TS11_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020142 (BR72_TS11_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-020143 (BR72_TS12_TC1) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-020144 (BR72_TS12_TC2) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-020145 (BR72_TS12_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020146 (BR72_TS12_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-020107** (BR72_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-020107.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020107.json>))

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
      "AccountNumber": "326737847374935138938934",
      "CardDiscretionaryBlockData": "474944460951211377112051578240117633728033493461805",
      "EncryptedPINBlockData": "825B2AE3CE6364398A25842F9CC163A258C7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201071",
      "ApprovalNumber": "D0BAOZ",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-020107.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020107.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-019985 (step 2), TC-019987 (step 2), TC-019993 (step 2), TC-020001, TC-020002, TC-020003, TC-020004, TC-020005, TC-020023 (step 2), TC-020025 (step 2), TC-020031 (step 2), TC-020057 (step 2), TC-020059 (step 2), TC-020065 (step 2), TC-020091 (step 2), TC-020093 (step 2), TC-020099 (step 2), TC-020107, TC-020108, TC-020109, TC-020109 (step 2), TC-020110, TC-020110 (step 2), TC-020111, TC-020113, TC-020114, TC-020115, TC-020115 (step 2), TC-020116, TC-020116 (step 2), TC-020117, TC-020118, TC-020119, TC-020120, TC-020121, TC-020121 (step 2), TC-020122, TC-020122 (step 2), TC-020123, TC-020124, TC-020125, TC-020126, TC-020127, TC-020127 (step 2), TC-020128, TC-020128 (step 2), TC-020129, TC-020130, TC-020131, TC-020132, TC-020133, TC-020135, TC-020136, TC-020137, TC-020138, TC-020139, TC-020140, TC-020141, TC-020142, TC-020143, TC-020144, TC-020145, TC-020146</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019972**<br>**Test case IDs:** TC-019972, TC-020013, TC-020046, TC-020080<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019972** (BR72_TS1_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-020013 (BR72_TS2_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020046 (BR72_TS3_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020080 (BR72_TS4_TC6) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-019972** (BR72_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019972.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019972.json>))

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
      "AccountNumber": "098229595817754124913977",
      "CardDiscretionaryBlockData": "732221456823089525737361400085144275116491021967174",
      "EncryptedPINBlockData": "B67989E2B607F8E3E55E5FFE034F15725E02",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199721",
      "ApprovalNumber": "WEO9SP",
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
          "VariableInformation": "12259235"  // ❌ ACTUAL "12259235" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `12259235` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '12259235' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-019972.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019972.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>12259235</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019972</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>17389642</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020046</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>21415346</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020013</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>45167288</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020080</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-019998**<br>**Test case IDs:** TC-019998, TC-020036, TC-020070, TC-020104<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019998** (BR72_TS1_TC26) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-020036 (BR72_TS2_TC24) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020070 (BR72_TS3_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020104 (BR72_TS4_TC25) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-019998** (BR72_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019998.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019998.json>))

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
      "AccountNumber": "098229595817754124913977",
      "CardDiscretionaryBlockData": "732221456823089525737361400085144275116491021967174",
      "EncryptedPINBlockData": "B67989E2B607F8E3E55E5FFE034F15725E02",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199981",
      "ApprovalNumber": "WEO9SP",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-019998.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-019998.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-019998, TC-020036, TC-020070, TC-020104</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-020090**<br>**Test case IDs:** TC-020090<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020090** (BR72_TS4_TC12) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-020090** (BR72_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020090.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020090.json>))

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
      "AccountNumber": "215653441499415896068731",
      "CardDiscretionaryBlockData": "707311747642920139817800574328581908851780155468593",
      "EncryptedPINBlockData": "6D35E12329FC3A6D96199CE3120DACBE2D7A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "200901",
      "ApprovalNumber": "X3RJ0O",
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
      "TokenPANSuffix": "3433",  // ❌ ACTUAL "3433" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `3433` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-020090.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020090.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>3433</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-020090</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-020109**<br>**Test case IDs:** TC-020109..TC-020110, TC-020115..TC-020116, TC-020121..TC-020122, TC-020127..TC-020128<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-020109** (BR72_TS5_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-020110 (BR72_TS5_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020115 (BR72_TS6_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020116 (BR72_TS6_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020121 (BR72_TS7_TC3) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020122 (BR72_TS7_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020127 (BR72_TS8_TC4) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-020128 (BR72_TS8_TC5) - BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-020109** (BR72_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-020109.step1.return.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020109.step1.return.json>))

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
      "AccountNumber": "814861399930108013065550",
      "CardDiscretionaryBlockData": "424331927940420401626760212404819966824940962804086",
      "EncryptedPINBlockData": "C60ACA14B5B1677D101E69FDC05FDCAA979C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201091",
      "ApprovalNumber": "IQBEKZ",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-020109.step2.void-return.json](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_data/TD-TC-020109.step2.void-return.json>))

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
      "AccountNumber": "814861399930108013065550",
      "CardDiscretionaryBlockData": "424331927940420401626760212404819966824940962804086",
      "EncryptedPINBlockData": "355A69F342448C49321D1308E8966BB57B3B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "201091",
      "ApprovalNumber": "6RIT7L",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/western_states_ebt_association_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-020109 (step 2), TC-020110 (step 2), TC-020115 (step 2), TC-020116 (step 2), TC-020121 (step 2), TC-020122 (step 2), TC-020127 (step 2), TC-020128 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011748Z` · 2026-12-13 01:17 UTC
