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

Rules on 100%: 232/232 test data files and 148/148 test cases evaluated by 112 rules; AI review: 18/18 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**7 defects** (6 test data · 1 test design · 0 BR / scenario) in 147 test cases and 231 test data files; High 4 · Medium 2 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>3</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>24</td><td>24</td></tr>
<tr><td>4</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>5</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>55</td><td>63</td></tr>
<tr><td>6</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>8</td><td>0</td></tr>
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

## Defect 3: Totals Request is sent without the merchant password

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

## Defect 4: Variable Information Length is not the 3-digit length of its Variable Information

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

## Defect 5: Local Date and Local Time sent on a transaction that does not carry it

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

## Defect 6: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

## Defect 7: Step message label does not match the transaction actually sent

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

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233216Z` · 2026-12-12 23:35 UTC
