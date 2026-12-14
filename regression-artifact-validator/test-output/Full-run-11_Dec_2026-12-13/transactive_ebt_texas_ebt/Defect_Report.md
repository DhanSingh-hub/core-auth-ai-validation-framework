# Full-run-11_Dec - transactive_ebt_texas_ebt (BR59 BUYPASS ATL105 Transactive EBT (Texas) EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/transactive_ebt_texas_ebt](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt>) - BR `transactive_ebt_texas_ebt` (BR59 BUYPASS ATL105 Transactive EBT (Texas) EBT, build `full-atl105-ba93fa14f8`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-016969**<br>**Test case IDs:** TC-016969..TC-016970, TC-016972..TC-016974, TC-016976..TC-016977, TC-016981..TC-016985, TC-016987..TC-016999, TC-017002, TC-017004..TC-017011, TC-017013..TC-017015, TC-017017..TC-017018, TC-017022..TC-017025, TC-017027..TC-017037, TC-017039..TC-017040, TC-017042..TC-017044, TC-017046..TC-017048, TC-017050..TC-017051, TC-017055..TC-017058, TC-017060..TC-017071, TC-017073..TC-017074, TC-017076..TC-017078, TC-017080..TC-017082, TC-017084..TC-017085, TC-017089..TC-017092, TC-017094..TC-017105, TC-017107..TC-017108, TC-017110..TC-017115, TC-017117..TC-017137, TC-017139..TC-017150<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-016969** (BR59_TS1_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016970 (BR59_TS1_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016972 (BR59_TS1_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016973 (BR59_TS1_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016974 (BR59_TS1_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016976 (BR59_TS1_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016977 (BR59_TS1_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016981 (BR59_TS1_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016982 (BR59_TS1_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016983 (BR59_TS1_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016984 (BR59_TS1_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016985 (BR59_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016987 (BR59_TS1_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016988 (BR59_TS1_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016989 (BR59_TS1_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016990 (BR59_TS1_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016991 (BR59_TS1_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016992 (BR59_TS1_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016993 (BR59_TS1_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016994 (BR59_TS1_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016995 (BR59_TS1_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016996 (BR59_TS1_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016997 (BR59_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016998 (BR59_TS1_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016999 (BR59_TS1_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017002 (BR59_TS1_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-017004 (BR59_TS1_TC27) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-017005 (BR59_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017006 (BR59_TS1_TC29) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017007 (BR59_TS1_TC30) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017008 (BR59_TS1_TC31) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-017009 (BR59_TS1_TC32) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-017010 (BR59_TS2_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017011 (BR59_TS2_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017013 (BR59_TS2_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017014 (BR59_TS2_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017015 (BR59_TS2_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-017017 (BR59_TS2_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017018 (BR59_TS2_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-017022 (BR59_TS2_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-017023 (BR59_TS2_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-017024 (BR59_TS2_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-017025 (BR59_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017027 (BR59_TS2_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017028 (BR59_TS2_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017029 (BR59_TS2_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017030 (BR59_TS2_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-017031 (BR59_TS2_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-017032 (BR59_TS2_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017033 (BR59_TS2_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017034 (BR59_TS2_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017035 (BR59_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017036 (BR59_TS2_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017037 (BR59_TS2_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017039 (BR59_TS2_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017040 (BR59_TS2_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017042 (BR59_TS2_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017043 (BR59_TS3_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017044 (BR59_TS3_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017046 (BR59_TS3_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017047 (BR59_TS3_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017048 (BR59_TS3_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-017050 (BR59_TS3_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017051 (BR59_TS3_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-017055 (BR59_TS3_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-017056 (BR59_TS3_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-017057 (BR59_TS3_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-017058 (BR59_TS3_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017060 (BR59_TS3_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-017061 (BR59_TS3_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017062 (BR59_TS3_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017063 (BR59_TS3_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017064 (BR59_TS3_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-017065 (BR59_TS3_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-017066 (BR59_TS3_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017067 (BR59_TS3_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017068 (BR59_TS3_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017069 (BR59_TS3_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017070 (BR59_TS3_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017071 (BR59_TS3_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017073 (BR59_TS3_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017074 (BR59_TS3_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017076 (BR59_TS3_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017077 (BR59_TS4_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017078 (BR59_TS4_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017080 (BR59_TS4_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017081 (BR59_TS4_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017082 (BR59_TS4_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-017084 (BR59_TS4_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017085 (BR59_TS4_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-017089 (BR59_TS4_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-017090 (BR59_TS4_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-017091 (BR59_TS4_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-017092 (BR59_TS4_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017094 (BR59_TS4_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-017095 (BR59_TS4_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017096 (BR59_TS4_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017097 (BR59_TS4_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017098 (BR59_TS4_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-017099 (BR59_TS4_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-017100 (BR59_TS4_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017101 (BR59_TS4_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017102 (BR59_TS4_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017103 (BR59_TS4_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017104 (BR59_TS4_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017105 (BR59_TS4_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017107 (BR59_TS4_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017108 (BR59_TS4_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017110 (BR59_TS4_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017111 (BR59_TS5_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-017112 (BR59_TS5_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-017113 (BR59_TS5_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-017114 (BR59_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017115 (BR59_TS5_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017117 (BR59_TS6_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017118 (BR59_TS6_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017119 (BR59_TS6_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017120 (BR59_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017121 (BR59_TS6_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017122 (BR59_TS6_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017123 (BR59_TS7_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017124 (BR59_TS7_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017125 (BR59_TS7_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017126 (BR59_TS7_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017127 (BR59_TS7_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017128 (BR59_TS7_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017129 (BR59_TS8_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017130 (BR59_TS8_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017131 (BR59_TS8_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017132 (BR59_TS8_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017133 (BR59_TS8_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017134 (BR59_TS8_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017135 (BR59_TS9_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-017136 (BR59_TS9_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-017137 (BR59_TS9_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017139 (BR59_TS10_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-017140 (BR59_TS10_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-017141 (BR59_TS10_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017142 (BR59_TS10_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017143 (BR59_TS11_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-017144 (BR59_TS11_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-017145 (BR59_TS11_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017146 (BR59_TS11_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017147 (BR59_TS12_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-017148 (BR59_TS12_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-017149 (BR59_TS12_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017150 (BR59_TS12_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-016969** (BR59_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016969.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016969.json>))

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
      "AccountNumber": "366938291893273065192601",
      "CardDiscretionaryBlockData": "008246140956420949685810516380526311419213248970942",
      "EncryptedPINBlockData": "A3FC2D2418430359C2DE32CBBD91C5FBFCE2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169691",
      "ApprovalNumber": "QHRRMH",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-016969.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016969.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-017065 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-017143, TC-017144, TC-017145, TC-017146</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-017063 (step 2), TC-017064 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-017043, TC-017044, TC-017046, TC-017047, TC-017048, TC-017050, TC-017051, TC-017055, TC-017056, TC-017057, TC-017058, TC-017060, TC-017061, TC-017061 (step 2), TC-017062, TC-017062 (step 2), TC-017063, TC-017064, TC-017065, TC-017066, TC-017066 (step 2), TC-017066 (step 3), TC-017067, TC-017067 (step 2), TC-017068, TC-017068 (step 2), TC-017068 (step 3), TC-017068 (step 4), TC-017069, TC-017069 (step 2), TC-017070, TC-017070 (step 2), TC-017071, TC-017073, TC-017074, TC-017076, TC-017123, TC-017124, TC-017125, TC-017125 (step 2), TC-017126, TC-017126 (step 2), TC-017127, TC-017128</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-016993 (step 2), TC-017031 (step 2), TC-017099 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-017135, TC-017136, TC-017137, TC-017139, TC-017140, TC-017141, TC-017142, TC-017147, TC-017148, TC-017149, TC-017150</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-016991 (step 2), TC-016992 (step 2), TC-017029 (step 2), TC-017030 (step 2), TC-017097 (step 2), TC-017098 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-016969, TC-016970, TC-016972, TC-016973, TC-016974, TC-016976, TC-016977, TC-016981, TC-016982, TC-016983, TC-016984, TC-016985, TC-016987, TC-016988, TC-016989, TC-016989 (step 2), TC-016990, TC-016990 (step 2), TC-016991, TC-016992, TC-016993, TC-016994, TC-016994 (step 2), TC-016994 (step 3), TC-016995, TC-016995 (step 2), TC-016996, TC-016996 (step 2), TC-016996 (step 3), TC-016996 (step 4), TC-016997, TC-016997 (step 2), TC-016998, TC-016998 (step 2), TC-016999, TC-017002, TC-017004, TC-017005, TC-017006, TC-017007, TC-017008, TC-017009, TC-017010, TC-017011, TC-017013, TC-017014, TC-017015, TC-017017, TC-017018, TC-017022, TC-017023, TC-017024, TC-017025, TC-017027, TC-017027 (step 2), TC-017028, TC-017028 (step 2), TC-017029, TC-017030, TC-017031, TC-017032, TC-017032 (step 2), TC-017032 (step 3), TC-017033, TC-017033 (step 2), TC-017034, TC-017034 (step 2), TC-017034 (step 3), TC-017034 (step 4), TC-017035, TC-017035 (step 2), TC-017036, TC-017036 (step 2), TC-017037, TC-017039, TC-017040, TC-017042, TC-017077, TC-017078, TC-017080, TC-017081, TC-017082, TC-017084, TC-017085, TC-017089, TC-017090, TC-017091, TC-017092, TC-017094, TC-017095, TC-017095 (step 2), TC-017096, TC-017096 (step 2), TC-017097, TC-017098, TC-017099, TC-017100, TC-017100 (step 2), TC-017100 (step 3), TC-017101, TC-017101 (step 2), TC-017102, TC-017102 (step 2), TC-017102 (step 3), TC-017102 (step 4), TC-017103, TC-017103 (step 2), TC-017104, TC-017104 (step 2), TC-017105, TC-017107, TC-017108, TC-017110, TC-017111, TC-017112, TC-017113, TC-017113 (step 2), TC-017114, TC-017114 (step 2), TC-017115, TC-017117, TC-017118, TC-017119, TC-017119 (step 2), TC-017120, TC-017120 (step 2), TC-017121, TC-017122, TC-017129, TC-017130, TC-017131, TC-017131 (step 2), TC-017132, TC-017132 (step 2), TC-017133, TC-017134</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-016969**<br>**Test case IDs:** TC-016969..TC-016970, TC-016972..TC-016974, TC-016976..TC-016977, TC-016981..TC-016985, TC-016987..TC-016999, TC-017002, TC-017004..TC-017005, TC-017010..TC-017011, TC-017013..TC-017015, TC-017017..TC-017018, TC-017022..TC-017025, TC-017027..TC-017037, TC-017039..TC-017040, TC-017042..TC-017044, TC-017046..TC-017048, TC-017050..TC-017051, TC-017055..TC-017058, TC-017060..TC-017071, TC-017073..TC-017074, TC-017076..TC-017078, TC-017080..TC-017082, TC-017084..TC-017085, TC-017089..TC-017092, TC-017094..TC-017105, TC-017107..TC-017108, TC-017110<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-016969** (BR59_TS1_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016970 (BR59_TS1_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016972 (BR59_TS1_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016973 (BR59_TS1_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016974 (BR59_TS1_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016976 (BR59_TS1_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016977 (BR59_TS1_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016981 (BR59_TS1_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016982 (BR59_TS1_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016983 (BR59_TS1_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016984 (BR59_TS1_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016985 (BR59_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016987 (BR59_TS1_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016988 (BR59_TS1_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016989 (BR59_TS1_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016990 (BR59_TS1_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016991 (BR59_TS1_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016992 (BR59_TS1_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016993 (BR59_TS1_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016994 (BR59_TS1_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016995 (BR59_TS1_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016996 (BR59_TS1_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016997 (BR59_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016998 (BR59_TS1_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016999 (BR59_TS1_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017002 (BR59_TS1_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-017004 (BR59_TS1_TC27) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-017005 (BR59_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017010 (BR59_TS2_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017011 (BR59_TS2_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017013 (BR59_TS2_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017014 (BR59_TS2_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017015 (BR59_TS2_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-017017 (BR59_TS2_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017018 (BR59_TS2_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-017022 (BR59_TS2_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-017023 (BR59_TS2_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-017024 (BR59_TS2_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-017025 (BR59_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017027 (BR59_TS2_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017028 (BR59_TS2_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017029 (BR59_TS2_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017030 (BR59_TS2_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-017031 (BR59_TS2_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-017032 (BR59_TS2_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017033 (BR59_TS2_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017034 (BR59_TS2_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017035 (BR59_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017036 (BR59_TS2_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017037 (BR59_TS2_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017039 (BR59_TS2_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017040 (BR59_TS2_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017042 (BR59_TS2_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017043 (BR59_TS3_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017044 (BR59_TS3_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017046 (BR59_TS3_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017047 (BR59_TS3_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017048 (BR59_TS3_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-017050 (BR59_TS3_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017051 (BR59_TS3_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-017055 (BR59_TS3_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-017056 (BR59_TS3_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-017057 (BR59_TS3_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-017058 (BR59_TS3_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017060 (BR59_TS3_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-017061 (BR59_TS3_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017062 (BR59_TS3_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017063 (BR59_TS3_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017064 (BR59_TS3_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-017065 (BR59_TS3_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-017066 (BR59_TS3_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017067 (BR59_TS3_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017068 (BR59_TS3_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017069 (BR59_TS3_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017070 (BR59_TS3_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017071 (BR59_TS3_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017073 (BR59_TS3_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017074 (BR59_TS3_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017076 (BR59_TS3_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017077 (BR59_TS4_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017078 (BR59_TS4_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017080 (BR59_TS4_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017081 (BR59_TS4_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017082 (BR59_TS4_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-017084 (BR59_TS4_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017085 (BR59_TS4_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-017089 (BR59_TS4_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-017090 (BR59_TS4_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-017091 (BR59_TS4_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-017092 (BR59_TS4_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017094 (BR59_TS4_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-017095 (BR59_TS4_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017096 (BR59_TS4_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017097 (BR59_TS4_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017098 (BR59_TS4_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-017099 (BR59_TS4_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-017100 (BR59_TS4_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017101 (BR59_TS4_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017102 (BR59_TS4_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017103 (BR59_TS4_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017104 (BR59_TS4_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017105 (BR59_TS4_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017107 (BR59_TS4_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017108 (BR59_TS4_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017110 (BR59_TS4_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-016969** (BR59_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016969.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016969.json>))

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
      "AccountNumber": "366938291893273065192601",
      "CardDiscretionaryBlockData": "008246140956420949685810516380526311419213248970942",
      "EncryptedPINBlockData": "A3FC2D2418430359C2DE32CBBD91C5FBFCE2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169691",
      "ApprovalNumber": "QHRRMH",  // ❌ ACTUAL "QHRRMH" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `QHRRMH` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-016969.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016969.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>03HC91</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-017043, TC-017044, TC-017046, TC-017047, TC-017048, TC-017050, TC-017051, TC-017055, TC-017056, TC-017057, TC-017058, TC-017060, TC-017073, TC-017074, TC-017076</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0YW4WQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016999</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1EQ2RZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016998</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1XP2VQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017103</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2QQLFF</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-017077, TC-017078, TC-017080, TC-017081, TC-017082, TC-017084, TC-017085, TC-017089, TC-017090, TC-017091, TC-017092, TC-017094, TC-017107, TC-017108, TC-017110</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2W0WO7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016992</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3HXQ10</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017070</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3PB7DR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017066</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>41EKT1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017096</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4C1MC8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017035</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4SBW2J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017097</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4V8CBU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016996</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5CPOKO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017034</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>69L0IA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017065</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7MG8V7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017068</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7OR1TR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017063</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7SAML8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016993</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9KYMPU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016990</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ASF86P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017032</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B8CIT0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017028</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BU0Y0D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017098</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C83QDF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017061</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DH6X2O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016994 (step 3)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DNZPM2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017064</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DQLXD0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017102</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DZEHDC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017100</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EI6PBG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017104</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ER3RB9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017031</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EUXM99</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017029</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EYAE9G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017036</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FSBBVJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017099</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G6PMDK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016994</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GLK3X1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017105</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GVNSFU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017027</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J2YVV7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017033</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JK1437</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016997</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JW724D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016995</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LTW7WW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017032 (step 3)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MAN5XR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017101</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N1TSGC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017067</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OCR9QB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017037</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OZNCFW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017071</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QHRRMH</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-016969, TC-016970, TC-016972, TC-016973, TC-016974, TC-016976, TC-016977, TC-016981, TC-016982, TC-016983, TC-016984, TC-016985, TC-016987, TC-016988, TC-017002, TC-017004, TC-017005</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SYM0FB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016989</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TKDZNG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017069</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UA96E4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017062</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UQJXVI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017066 (step 3)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WCET1Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017095</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WJ07G3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017100 (step 3)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XAH0GJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-017030</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XE5THK</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-017010, TC-017011, TC-017013, TC-017014, TC-017015, TC-017017, TC-017018, TC-017022, TC-017023, TC-017024, TC-017025, TC-017039, TC-017040, TC-017042</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZYQ1KU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016991</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-016997**<br>**Test case IDs:** TC-016997..TC-016999, TC-017035..TC-017037, TC-017069..TC-017071, TC-017103..TC-017105, TC-017114..TC-017115, TC-017120..TC-017121, TC-017126..TC-017127, TC-017132..TC-017133, TC-017137, TC-017141, TC-017145, TC-017149<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-016997** (BR59_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016998 (BR59_TS1_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016999 (BR59_TS1_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017035 (BR59_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017036 (BR59_TS2_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017037 (BR59_TS2_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017069 (BR59_TS3_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017070 (BR59_TS3_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017071 (BR59_TS3_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017103 (BR59_TS4_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017104 (BR59_TS4_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017105 (BR59_TS4_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017114 (BR59_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017115 (BR59_TS5_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017120 (BR59_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017121 (BR59_TS6_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017126 (BR59_TS7_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017127 (BR59_TS7_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017132 (BR59_TS8_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017133 (BR59_TS8_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017137 (BR59_TS9_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017141 (BR59_TS10_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017145 (BR59_TS11_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017149 (BR59_TS12_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-016997** (BR59_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016997.step1.purchase.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016997.step1.purchase.json>))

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
      "AccountNumber": "036698259467484026589675",
      "CardDiscretionaryBlockData": "894458512098941081238487223960282298454852432856871",
      "EncryptedPINBlockData": "8E2E61E7326EDE8867A360E73DEBC040BDA5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169971",
      "ApprovalNumber": "JK1437",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-016997.step2.reversal.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016997.step2.reversal.json>))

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
      "AccountNumber": "036698259467484026589675",
      "CardDiscretionaryBlockData": "894458512098941081238487223960282298454852432856871",
      "EncryptedPINBlockData": "4B514956BB73CD3B1D30A461E0C56C5002B6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169971",
      "ApprovalNumber": "NZ0I5E",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-016997.step3.totals.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016997.step3.totals.json>))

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
      "HardwareVersion": "SS9EKBDF",
      "SoftwareVersion": "ZRU9DW2Y",
      "FirmwareVersion": "2KBDI9G9",
      "SequenceNumber": "169972",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-016997.step3.totals.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016997.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-016997 (step 3), TC-016998 (step 3), TC-016999 (step 2), TC-017035 (step 3), TC-017036 (step 3), TC-017037 (step 2), TC-017069 (step 3), TC-017070 (step 3), TC-017071 (step 2), TC-017103 (step 3), TC-017104 (step 3), TC-017105 (step 2), TC-017114 (step 3), TC-017115 (step 2), TC-017120 (step 3), TC-017121 (step 2), TC-017126 (step 3), TC-017127 (step 2), TC-017132 (step 3), TC-017133 (step 2), TC-017137 (step 2), TC-017141 (step 2), TC-017145 (step 2), TC-017149 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-017004**<br>**Test case IDs:** TC-017004, TC-017042, TC-017076, TC-017110<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-017004** (BR59_TS1_TC27) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-017042 (BR59_TS2_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017076 (BR59_TS3_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017110 (BR59_TS4_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-017004** (BR59_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-017004.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017004.json>))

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
      "AccountNumber": "366938291893273065192601",
      "CardDiscretionaryBlockData": "008246140956420949685810516380526311419213248970942",
      "EncryptedPINBlockData": "A3FC2D2418430359C2DE32CBBD91C5FBFCE2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "170041",
      "ApprovalNumber": "QHRRMH",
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
          "VariableInformation": "0055"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-017004.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017004.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-017004, TC-017042, TC-017076, TC-017110</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-017111**<br>**Test case IDs:** TC-016989, TC-016991, TC-016997, TC-017005..TC-017009, TC-017027, TC-017029, TC-017035, TC-017061, TC-017063, TC-017069, TC-017095, TC-017097, TC-017103, TC-017111..TC-017115, TC-017117..TC-017137, TC-017139..TC-017150<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-016989 (BR59_TS1_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016991 (BR59_TS1_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016997 (BR59_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-017005 (BR59_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017006 (BR59_TS1_TC29) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017007 (BR59_TS1_TC30) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017008 (BR59_TS1_TC31) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-017009 (BR59_TS1_TC32) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-017027 (BR59_TS2_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017029 (BR59_TS2_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017035 (BR59_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017061 (BR59_TS3_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017063 (BR59_TS3_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017069 (BR59_TS3_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017095 (BR59_TS4_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017097 (BR59_TS4_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017103 (BR59_TS4_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-017111** (BR59_TS5_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-017112 (BR59_TS5_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-017113 (BR59_TS5_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-017114 (BR59_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017115 (BR59_TS5_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017117 (BR59_TS6_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017118 (BR59_TS6_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017119 (BR59_TS6_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017120 (BR59_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017121 (BR59_TS6_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017122 (BR59_TS6_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017123 (BR59_TS7_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017124 (BR59_TS7_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017125 (BR59_TS7_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017126 (BR59_TS7_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017127 (BR59_TS7_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017128 (BR59_TS7_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017129 (BR59_TS8_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017130 (BR59_TS8_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017131 (BR59_TS8_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017132 (BR59_TS8_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017133 (BR59_TS8_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017134 (BR59_TS8_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017135 (BR59_TS9_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-017136 (BR59_TS9_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-017137 (BR59_TS9_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017139 (BR59_TS10_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-017140 (BR59_TS10_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-017141 (BR59_TS10_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017142 (BR59_TS10_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017143 (BR59_TS11_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-017144 (BR59_TS11_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-017145 (BR59_TS11_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017146 (BR59_TS11_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-017147 (BR59_TS12_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-017148 (BR59_TS12_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-017149 (BR59_TS12_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017150 (BR59_TS12_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-017111** (BR59_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-017111.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017111.json>))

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
      "AccountNumber": "517300485963194596402988",
      "CardDiscretionaryBlockData": "885621142531997465378125711632585025721643632881833",
      "EncryptedPINBlockData": "0BA7CB9A7AC673020C31A6FCC371CE451F16",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "171111",
      "ApprovalNumber": "D1HHUJ",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-017111.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017111.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-016989 (step 2), TC-016991 (step 2), TC-016997 (step 2), TC-017005, TC-017006, TC-017007, TC-017008, TC-017009, TC-017027 (step 2), TC-017029 (step 2), TC-017035 (step 2), TC-017061 (step 2), TC-017063 (step 2), TC-017069 (step 2), TC-017095 (step 2), TC-017097 (step 2), TC-017103 (step 2), TC-017111, TC-017112, TC-017113, TC-017113 (step 2), TC-017114, TC-017114 (step 2), TC-017115, TC-017117, TC-017118, TC-017119, TC-017119 (step 2), TC-017120, TC-017120 (step 2), TC-017121, TC-017122, TC-017123, TC-017124, TC-017125, TC-017125 (step 2), TC-017126, TC-017126 (step 2), TC-017127, TC-017128, TC-017129, TC-017130, TC-017131, TC-017131 (step 2), TC-017132, TC-017132 (step 2), TC-017133, TC-017134, TC-017135, TC-017136, TC-017137, TC-017139, TC-017140, TC-017141, TC-017142, TC-017143, TC-017144, TC-017145, TC-017146, TC-017147, TC-017148, TC-017149, TC-017150</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016976**<br>**Test case IDs:** TC-016976, TC-017017, TC-017050, TC-017084<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016976** (BR59_TS1_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-017017 (BR59_TS2_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017050 (BR59_TS3_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017084 (BR59_TS4_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-016976** (BR59_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016976.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016976.json>))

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
      "AccountNumber": "366938291893273065192601",
      "CardDiscretionaryBlockData": "008246140956420949685810516380526311419213248970942",
      "EncryptedPINBlockData": "A3FC2D2418430359C2DE32CBBD91C5FBFCE2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169761",
      "ApprovalNumber": "QHRRMH",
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
          "VariableInformation": "51257560"  // ❌ ACTUAL "51257560" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51257560` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '51257560' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-016976.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016976.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>13862107</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-017017</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>16466090</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-017050</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51257560</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016976</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>74518214</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-017084</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-017113**<br>**Test case IDs:** TC-017113..TC-017114, TC-017119..TC-017120, TC-017125..TC-017126, TC-017131..TC-017132<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-017113** (BR59_TS5_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-017114 (BR59_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017119 (BR59_TS6_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017120 (BR59_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017125 (BR59_TS7_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017126 (BR59_TS7_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017131 (BR59_TS8_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017132 (BR59_TS8_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-017113** (BR59_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-017113.step1.return.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017113.step1.return.json>))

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
      "AccountNumber": "582226365569278426096063",
      "CardDiscretionaryBlockData": "428693626904308775907206225731775406361508769689981",
      "EncryptedPINBlockData": "A5D0EA989B6A629221DE216BCDA79BB0DC14",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "171131",
      "ApprovalNumber": "F2XK5M",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-017113.step2.void-return.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017113.step2.void-return.json>))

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
      "AccountNumber": "582226365569278426096063",
      "CardDiscretionaryBlockData": "428693626904308775907206225731775406361508769689981",
      "EncryptedPINBlockData": "24D817632FCD17E155826D28BD0E1CACE231",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "171131",
      "ApprovalNumber": "M4L165",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-017113 (step 2), TC-017114 (step 2), TC-017119 (step 2), TC-017120 (step 2), TC-017125 (step 2), TC-017126 (step 2), TC-017131 (step 2), TC-017132 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233154Z` · 2026-12-12 23:35 UTC
