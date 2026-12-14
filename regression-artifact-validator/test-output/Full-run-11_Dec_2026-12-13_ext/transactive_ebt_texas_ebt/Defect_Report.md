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

Rules on 100%: 232/232 test data files and 148/148 test cases evaluated by 142 rules; AI review: 33/33 failure patterns reviewed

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-016969**<br>**Test case IDs:** TC-016969..TC-016970, TC-016972..TC-016974, TC-016976..TC-016977, TC-016981..TC-016985, TC-016987..TC-016999, TC-017002, TC-017004..TC-017011, TC-017013..TC-017015, TC-017017..TC-017018, TC-017022..TC-017025, TC-017027..TC-017037, TC-017039..TC-017040, TC-017042, TC-017111..TC-017115, TC-017117..TC-017122, TC-017135..TC-017137, TC-017139..TC-017142<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-016969** (BR59_TS1_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016970 (BR59_TS1_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016972 (BR59_TS1_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016973 (BR59_TS1_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016974 (BR59_TS1_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016976 (BR59_TS1_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016977 (BR59_TS1_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016981 (BR59_TS1_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016982 (BR59_TS1_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016983 (BR59_TS1_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016984 (BR59_TS1_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016985 (BR59_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016987 (BR59_TS1_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016988 (BR59_TS1_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016989 (BR59_TS1_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016990 (BR59_TS1_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016991 (BR59_TS1_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016992 (BR59_TS1_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016993 (BR59_TS1_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016994 (BR59_TS1_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016995 (BR59_TS1_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016996 (BR59_TS1_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016997 (BR59_TS1_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016998 (BR59_TS1_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016999 (BR59_TS1_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-017002 (BR59_TS1_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-017004 (BR59_TS1_TC27) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-017005 (BR59_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017006 (BR59_TS1_TC29) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017007 (BR59_TS1_TC30) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017008 (BR59_TS1_TC31) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-017009 (BR59_TS1_TC32) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-017010 (BR59_TS2_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-017011 (BR59_TS2_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017013 (BR59_TS2_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-017014 (BR59_TS2_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-017015 (BR59_TS2_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-017017 (BR59_TS2_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-017018 (BR59_TS2_TC7) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-017022 (BR59_TS2_TC8) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-017023 (BR59_TS2_TC9) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-017024 (BR59_TS2_TC10) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-017025 (BR59_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017027 (BR59_TS2_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-017028 (BR59_TS2_TC13) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-017029 (BR59_TS2_TC14) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-017030 (BR59_TS2_TC15) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-017031 (BR59_TS2_TC16) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-017032 (BR59_TS2_TC17) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-017033 (BR59_TS2_TC18) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-017034 (BR59_TS2_TC19) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-017035 (BR59_TS2_TC20) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017036 (BR59_TS2_TC21) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017037 (BR59_TS2_TC22) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017039 (BR59_TS2_TC23) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017040 (BR59_TS2_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017042 (BR59_TS2_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-017111 (BR59_TS5_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-017112 (BR59_TS5_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-017113 (BR59_TS5_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-017114 (BR59_TS5_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017115 (BR59_TS5_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-017117 (BR59_TS6_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-017118 (BR59_TS6_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-017119 (BR59_TS6_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-017120 (BR59_TS6_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017121 (BR59_TS6_TC5) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017122 (BR59_TS6_TC6) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-017135 (BR59_TS9_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-017136 (BR59_TS9_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-017137 (BR59_TS9_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-017139 (BR59_TS10_TC1) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-017140 (BR59_TS10_TC2) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-017141 (BR59_TS10_TC3) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-017142 (BR59_TS10_TC4) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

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
      "CardDiscretionaryBlockData": "008246140956420949685810516380526311419213248970942",  // ❌ ACTUAL "008246140956420949685810516380526311419213248970942" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `008246140956420949685810516380526311419213248970942` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-016969.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016969.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>008246140956420949685810516380526311419213248970942</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-016969, TC-016972, TC-016973, TC-016974, TC-016976, TC-016977, TC-016981, TC-016982, TC-016983, TC-016984, TC-016987, TC-016988, TC-017002, TC-017004</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>014527195103150286875561056461582246193308184163081</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-017034, TC-017034 (step 2), TC-017034 (step 3), TC-017034 (step 4)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>024655294010620189130676861981394724125712000894186</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017035, TC-017035 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>042866667865223681061596382496401119693542932661964</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017007</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>133150327115119000612796933800704977551492696589812</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017030, TC-017030 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>175639837415181210148533182901983666291698907732071</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016994, TC-016994 (step 2), TC-016994 (step 3)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>178598744241288574852263320266574769741570452875013</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017009</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>205323368868423604678247268124359536314414223424321</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016989, TC-016989 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>210630780909022840335308933010566070544979500845238</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017025</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>211802377867776761538949768493655140331401513304999</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016990, TC-016990 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>227084297519143921021677646224807763049911946739270</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016993 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>236913616412632211950944094778967722486156981219266</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017029, TC-017029 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>249360910467730029396340763910031903875886059872167</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016998, TC-016998 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>272170032221572394281381814885432390539601191091073</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017005</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>275319331411348157757929189527784404185429521342924</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016970</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>291889875935643366394755646032745513180759865394978</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017136</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>294051347269759716355610248641918171685920596714203</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017140</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>294355828449193422956666544731695901186482573260656</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016992, TC-016992 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>301649868585358155050599624701125958528480588193994</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017008</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>304588877704237408592978316724704032893112724940090</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017117, TC-017122</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>325385196366242592369209630263367823400760170476869</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017031</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>327841616745624116716193080814166079837559177942815</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016993</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>344426027734174007446263226466459802081580611893707</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017114, TC-017114 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>344537648115771001762328068255959828273646441043643</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016985</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>347459505137906329805579247333332965605701721164023</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017112</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>400440036989780175802589107529599179675665180842017</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-017010, TC-017013, TC-017014, TC-017015, TC-017017, TC-017018, TC-017022, TC-017023, TC-017024, TC-017039, TC-017040, TC-017042</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>409990245426572104464156416219413068333570492555113</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017006</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>428693626904308775907206225731775406361508769689981</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017113, TC-017113 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>465012710996803287961498561994127867155400001769797</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017036, TC-017036 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>502012976994594781510226661430115652409821203998385</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017135</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>504168241027590636158462575167634829182085057108141</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016995, TC-016995 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>561592605861459273863730413948125421030226131992768</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017031 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>579617183389468694620100436883230901182143190041318</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017028, TC-017028 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>665521878593731598433506089658155559865978440373144</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017139, TC-017142</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>667489648919522435907648616002510342836312003017381</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017037</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>679126321946520479530292968455014669768033437152579</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016991, TC-016991 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>747829597583587834888554886880683527931904964172648</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017137</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>755296175608509459934564645373225409673462317519238</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017033, TC-017033 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>793142368357569853257125469718304947974965324669938</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-016996, TC-016996 (step 2), TC-016996 (step 3), TC-016996 (step 4)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>808648742757392435945425449756371862342004404605887</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017120, TC-017120 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>815210813674831648043807354167180489433642137000074</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017118</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>831863452460307180754400326981006426164396841486573</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017119, TC-017119 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>845242259684038547373829312667863947789700787537157</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017115</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>855012934983327890149075752096460831995290992293994</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017141</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>865329793931882851991736535387308208588117329565123</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-017027, TC-017027 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>885621142531997465378125711632585025721643632881833</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017111</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>894458512098941081238487223960282298454852432856871</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016997, TC-016997 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>908676440460966578505968333232415237600789303822360</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017011</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>946876494432878957554761583680219372864880644469014</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-017032, TC-017032 (step 2), TC-017032 (step 3)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>991107153614073638190703153174372852218881118414152</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016999</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>996525010648762615271304933940872136391479475393203</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-017121</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016985**<br>**Test case IDs:** TC-016985, TC-017025, TC-017058, TC-017092<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016985** (BR59_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-017025 (BR59_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017058 (BR59_TS3_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017092 (BR59_TS4_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-016985** (BR59_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016985.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016985.json>))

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
      "AccountNumber": "523952762600102852684332",
      "CardDiscretionaryBlockData": "344537648115771001762328068255959828273646441043643",
      "EncryptedPINBlockData": "1991894BDDD347D6BC3F4E83EF7BDD6FB2F6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169851",
      "ApprovalNumber": "QHRRMH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "5675339701",
      "WICDiscountAmount": "0000000000000000000000000000000079072932",  // ❌ ACTUAL "0000000000000000000000000000000079072932" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "N73J4YF2OU4WS6KY9X5FNEU9D6H2PT6QAT1LG1A2Z2C9SN7CGETPAJTSFLG1ZOVX9O7HGPNP8Y8HZJKJNPTUIXDFG592F9TPPWZURPZACEG2RLZLG2Y4DXPP3NAIQEDJPWFUPJ4JWCFRW6OG3RFZHVV2V1PDC7LT5PGZH2REH3BN5ZFYLO1Z3QT4BEIR7UD17Z4EZ0IK48JVFCUD09M9P77MD755FNXU4M87AAB6H4WIAXB1167TGBWI49ONLQH09XB160XWDVRC5U0JAYE7GR03VXMOQ31TEI78V7O1YK9IB5C9DAXDVBDH2FJUY4ZFFYENUEYI81Q0V9JPU61WS4OHWSGYW66R9TG4IR6589BXFSB6IA6BP3H9Y1J91WUFFIGLQTY4HY6W4ZROE97CDO8UE3QKIXOABEBVHLNE9K1NLG186KVBANJVOA4WGAWQRQ4GUCHF2D8YCZ2HWOJU8JN74UXFFVLVEQX4C679CI6T4VC39DW51KFTISLGRJSEO9649UEFE7SC4DMV2ABKA4FZR01LZXN4GVBESV10HB8MBQ6Y8BAQYPRZU9167QG20ZBYN8VFR5YDP09ZPACSG0GTD9YJ5CDAKVR2WX7VFDW88R93X49TFMIDB187NWE9V7F2UFKYBKKZ21ZV51WV7H80OGZIZG0OF04RO7ZA2WULCL5FIAI5TTQA4RH3FYR128C9D43EH9UFEVUR12QCWALIGZZW8XRQTIZTLORWJ2NPTBWAYL30X0RGQ8TBEOS0NZSYIWEW4CE36O94IN2Q1UGDTH8WH76JBAZAWNBODLD05GZCWU9XOSDQ8BTG8UFWYZ3UZPN4SKRZWBDKAEOWGLMKC28ZJXUJD5B7GXJPGOXPBBZYW3XBQGHM52EC4E8R771FS9TVP15AAMRWDH6EQC70TIJZMZU8G7HIMB1849UCPIJ7JZE6K7IOFN00C0CTF9ASVNDY3IGK0UXVD8HNX7UKCSUSH00ABU7DWGQ1KJMQPUHE1KEIG28DA0YCGJY1SMHSST4PM6LW1NYBO5DZGFW19U3IH5QEMZDIWO3NPTJZMBHEFV4YMSXXVBT2W0DV3U3LZ8SS25O05M9CUN7ZSELZ72NISJ98C6HIFQ87K9J6SKXO8H1H8XKKXB5P0P4E2QGBE2O1BP5KUVEPCU6XZFTOBCVNQ082MAIZQUB1MSF636XHJ2CPMZ8NWCTLZC9L4BW60YF38NOOQ7J7YZD8CIFRIZWVDTMBY6K94OROSOHOO98RC7MV69HSB9B4ZHX8JXU7C1KZM1QSNX5HAKDRBXVLTLWM8I2PP42WPNTGAB6MRJ1KMPV67Y7GQY9ADH0WVHCJXCCAT2R13DPVANIQWMLCJ641CCKX9R2WE5N41FR04MRNVQMQTG4WR7D6W8TESLPCA5IV8ZZ5CCITGWSZD32IAX2S7WWUQ69EYIUF00H0HQVI3BDQ4SYUEO04WVGY8HRCC2QVY2E1IA8R7BPR1BR87M5MS84UJVUOHTEDCS7A8GV7WVINEKF9ACJBCJU1D331RQFS61GWG7638E9OMGAFUSIIM4U0LP67FBWEPD3T1BDU4VEJQTPGT1IPMU4NAGFDC5BHYZGL1LYCL7JYSMNVAQYGX5HCHQSL5CF4TTWMNOBFNKAN6J28Y2KCFNYZLAROVB5U9BCFT59BG1SVZDYOFJ7EKU8GSBU9TIAB8W1OGOXE729DNR8U6QAZ99EDTNPPDA493P36CLDM1XUZPTZA0JPJC26P6SYI7TFBOS77JISMRBLD9P2BLXTI4UC95E988LMKY9D00BICW927YPYZACWCSY2YHUNIGWHNP8RO0RG10MIGDR6D3STQTEELP9NGC4XMVP38ZZ5QZJXM2EZ85HB19SIPPDUBLRRZDQL6MFG98ELVQVV9Y2YAJ7E8Y9IMBHAY4MBUB79NZRK8VLYF2PHRZJ33K7D40LC2AM50F3P8D25HRXPACP3TGR4SL531ZBQ8T78H8MSVA7AQZBISYR437E8RFV2JRWMXFL8EV4UXHIGZQH00OD76ISRN3CGQ4PN4IHU7R0KWDDB55IY3UTEDL8U2INKCQPBM21F2KE43EI73X972M3JE1ED4B0UAAPXTHYT87RVLR0W1CJJFXR7SC8Q3GVVBN8F6AFCDIWMDT8FENS99NTU2WWWRE5UNXNZOT54L99AWB22THQ2DYEZBXCB8LZF8IY5HKE3HNB4X7F13ZLNVRXVL9PRDMNDNT7JD71OHOZ8CN34R8U320X8YNU413TKBZSLOMXKBFJDV9FWXUMZEV7Z0SR94UG6Y0UD54CPN39H06P7F0WOJ0QPUNYQ5X31OM4G8QJTPVY41DOU3GWY1ICBHVHDWG779JO2E8E5SADVHSAO5MC4Y11CUVBPQGDPPAV0HHLIOY4YGVQ8HE9H4OJRWL0QR6N6CABVX8I4QM1JIPMPQU7QFHUJ16XELFHSCP0RUZ1JCX7O14I5RBNFDBW8U4TYT19OO01S00ZDPFAVNE72RFE9PTG6VXMO11GL13JHQWYV4JQWYBZ2FYJ68ALULHZJAR18IHOYARU4PW79DZFX2FGV5N1X56J86LR1IQ2M32CB9TO1V43I706EQT6OYI0RC9CS7WDZ4SNVMVXZ0RYXYA1DPZ6ZIRAKO0OGYSOBHOZKE5OY1OT0GOTKOLV9W9BWXOCP5F00YO3J753GVRKUJR7O32E5OTSB4KVF3VXQKLJKRW7B94HIWCD25MV8CICNPP6MD51E4TYLHC5KRZHTGEIG05CQ3T3S8IZHWCVGV608DCLDTOB37YEHX62UAD40E6O5NACPOYR32DXV7A6S6M36TZ3ORDX08MN50WYQND855VQTCKAVIAUYEAVMEG4TLGOOVKPN2O3AV09Z4PLNT0IKAI35ALG7CCXOC8AWROTCONWHKAK8G1T5Z6DTUJTYW7OS6B78KGKQ8YAUW3VGH2MY6NMWNTWJF8823OIB8QT4RIXO0RWOBPNF6P",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000079072932` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-016985.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016985.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000016440152</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-017025</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000056473080</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-017058</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000079072932</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016985</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000094375985</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-017092</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016985**<br>**Test case IDs:** TC-016985, TC-017025, TC-017058, TC-017092<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016985** (BR59_TS1_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-017025 (BR59_TS2_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017058 (BR59_TS3_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-017092 (BR59_TS4_TC11) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-016985** (BR59_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016985.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016985.json>))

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
      "AccountNumber": "523952762600102852684332",
      "CardDiscretionaryBlockData": "344537648115771001762328068255959828273646441043643",
      "EncryptedPINBlockData": "1991894BDDD347D6BC3F4E83EF7BDD6FB2F6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169851",
      "ApprovalNumber": "QHRRMH",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "5675339701",
      "WICDiscountAmount": "0000000000000000000000000000000079072932",
      "WICProductData": "N73J4YF2OU4WS6KY9X5FNEU9D6H2PT6QAT1LG1A2Z2C9SN7CGETPAJTSFLG1ZOVX9O7HGPNP8Y8HZJKJNPTUIXDFG592F9TPPWZURPZACEG2RLZLG2Y4DXPP3NAIQEDJPWFUPJ4JWCFRW6OG3RFZHVV2V1PDC7LT5PGZH2REH3BN5ZFYLO1Z3QT4BEIR7UD17Z4EZ0IK48JVFCUD09M9P77MD755FNXU4M87AAB6H4WIAXB1167TGBWI49ONLQH09XB160XWDVRC5U0JAYE7GR03VXMOQ31TEI78V7O1YK9IB5C9DAXDVBDH2FJUY4ZFFYENUEYI81Q0V9JPU61WS4OHWSGYW66R9TG4IR6589BXFSB6IA6BP3H9Y1J91WUFFIGLQTY4HY6W4ZROE97CDO8UE3QKIXOABEBVHLNE9K1NLG186KVBANJVOA4WGAWQRQ4GUCHF2D8YCZ2HWOJU8JN74UXFFVLVEQX4C679CI6T4VC39DW51KFTISLGRJSEO9649UEFE7SC4DMV2ABKA4FZR01LZXN4GVBESV10HB8MBQ6Y8BAQYPRZU9167QG20ZBYN8VFR5YDP09ZPACSG0GTD9YJ5CDAKVR2WX7VFDW88R93X49TFMIDB187NWE9V7F2UFKYBKKZ21ZV51WV7H80OGZIZG0OF04RO7ZA2WULCL5FIAI5TTQA4RH3FYR128C9D43EH9UFEVUR12QCWALIGZZW8XRQTIZTLORWJ2NPTBWAYL30X0RGQ8TBEOS0NZSYIWEW4CE36O94IN2Q1UGDTH8WH76JBAZAWNBODLD05GZCWU9XOSDQ8BTG8UFWYZ3UZPN4SKRZWBDKAEOWGLMKC28ZJXUJD5B7GXJPGOXPBBZYW3XBQGHM52EC4E8R771FS9TVP15AAMRWDH6EQC70TIJZMZU8G7HIMB1849UCPIJ7JZE6K7IOFN00C0CTF9ASVNDY3IGK0UXVD8HNX7UKCSUSH00ABU7DWGQ1KJMQPUHE1KEIG28DA0YCGJY1SMHSST4PM6LW1NYBO5DZGFW19U3IH5QEMZDIWO3NPTJZMBHEFV4YMSXXVBT2W0DV3U3LZ8SS25O05M9CUN7ZSELZ72NISJ98C6HIFQ87K9J6SKXO8H1H8XKKXB5P0P4E2QGBE2O1BP5KUVEPCU6XZFTOBCVNQ082MAIZQUB1MSF636XHJ2CPMZ8NWCTLZC9L4BW60YF38NOOQ7J7YZD8CIFRIZWVDTMBY6K94OROSOHOO98RC7MV69HSB9B4ZHX8JXU7C1KZM1QSNX5HAKDRBXVLTLWM8I2PP42WPNTGAB6MRJ1KMPV67Y7GQY9ADH0WVHCJXCCAT2R13DPVANIQWMLCJ641CCKX9R2WE5N41FR04MRNVQMQTG4WR7D6W8TESLPCA5IV8ZZ5CCITGWSZD32IAX2S7WWUQ69EYIUF00H0HQVI3BDQ4SYUEO04WVGY8HRCC2QVY2E1IA8R7BPR1BR87M5MS84UJVUOHTEDCS7A8GV7WVINEKF9ACJBCJU1D331RQFS61GWG7638E9OMGAFUSIIM4U0LP67FBWEPD3T1BDU4VEJQTPGT1IPMU4NAGFDC5BHYZGL1LYCL7JYSMNVAQYGX5HCHQSL5CF4TTWMNOBFNKAN6J28Y2KCFNYZLAROVB5U9BCFT59BG1SVZDYOFJ7EKU8GSBU9TIAB8W1OGOXE729DNR8U6QAZ99EDTNPPDA493P36CLDM1XUZPTZA0JPJC26P6SYI7TFBOS77JISMRBLD9P2BLXTI4UC95E988LMKY9D00BICW927YPYZACWCSY2YHUNIGWHNP8RO0RG10MIGDR6D3STQTEELP9NGC4XMVP38ZZ5QZJXM2EZ85HB19SIPPDUBLRRZDQL6MFG98ELVQVV9Y2YAJ7E8Y9IMBHAY4MBUB79NZRK8VLYF2PHRZJ33K7D40LC2AM50F3P8D25HRXPACP3TGR4SL531ZBQ8T78H8MSVA7AQZBISYR437E8RFV2JRWMXFL8EV4UXHIGZQH00OD76ISRN3CGQ4PN4IHU7R0KWDDB55IY3UTEDL8U2INKCQPBM21F2KE43EI73X972M3JE1ED4B0UAAPXTHYT87RVLR0W1CJJFXR7SC8Q3GVVBN8F6AFCDIWMDT8FENS99NTU2WWWRE5UNXNZOT54L99AWB22THQ2DYEZBXCB8LZF8IY5HKE3HNB4X7F13ZLNVRXVL9PRDMNDNT7JD71OHOZ8CN34R8U320X8YNU413TKBZSLOMXKBFJDV9FWXUMZEV7Z0SR94UG6Y0UD54CPN39H06P7F0WOJ0QPUNYQ5X31OM4G8QJTPVY41DOU3GWY1ICBHVHDWG779JO2E8E5SADVHSAO5MC4Y11CUVBPQGDPPAV0HHLIOY4YGVQ8HE9H4OJRWL0QR6N6CABVX8I4QM1JIPMPQU7QFHUJ16XELFHSCP0RUZ1JCX7O14I5RBNFDBW8U4TYT19OO01S00ZDPFAVNE72RFE9PTG6VXMO11GL13JHQWYV4JQWYBZ2FYJ68ALULHZJAR18IHOYARU4PW79DZFX2FGV5N1X56J86LR1IQ2M32CB9TO1V43I706EQT6OYI0RC9CS7WDZ4SNVMVXZ0RYXYA1DPZ6ZIRAKO0OGYSOBHOZKE5OY1OT0GOTKOLV9W9BWXOCP5F00YO3J753GVRKUJR7O32E5OTSB4KVF3VXQKLJKRW7B94HIWCD25MV8CICNPP6MD51E4TYLHC5KRZHTGEIG05CQ3T3S8IZHWCVGV608DCLDTOB37YEHX62UAD40E6O5NACPOYR32DXV7A6S6M36TZ3ORDX08MN50WYQND855VQTCKAVIAUYEAVMEG4TLGOOVKPN2O3AV09Z4PLNT0IKAI35ALG7CCXOC8AWROTCONWHKAK8G1T5Z6DTUJTYW7OS6B78KGKQ8YAUW3VGH2MY6NMWNTWJF8823OIB8QT4RIXO0RWOBPNF6P",  // ❌ ACTUAL "N73J4YF2OU4WS6KY9X5FNEU9D6H2PT6QAT1LG1A2Z2C9SN7CGETPAJTSFLG1ZOVX9O7HGPNP8Y8HZJKJNPTUIXDFG592F9TPPWZURPZACEG2RLZLG2Y4DXPP3NAIQEDJPWFUPJ4JWCFRW6OG3RFZHVV2V1PDC7LT5PGZH2REH3BN5ZFYLO1Z3QT4BEIR7UD17Z4EZ0IK48JVFCUD09M9P77MD755FNXU4M87AAB6H4WIAXB1167TGBWI49ONLQH09XB160XWDVRC5U0JAYE7GR03VXMOQ31TEI78V7O1YK9IB5C9DAXDVBDH2FJUY4ZFFYENUEYI81Q0V9JPU61WS4OHWSGYW66R9TG4IR6589BXFSB6IA6BP3H9Y1J91WUFFIGLQTY4HY6W4ZROE97CDO8UE3QKIXOABEBVHLNE9K1NLG186KVBANJVOA4WGAWQRQ4GUCHF2D8YCZ2HWOJU8JN74UXFFVLVEQX4C679CI6T4VC39DW51KFTISLGRJSEO9649UEFE7SC4DMV2ABKA4FZR01LZXN4GVBESV10HB8MBQ6Y8BAQYPRZU9167QG20ZBYN8VFR5YDP09ZPACSG0GTD9YJ5CDAKVR2WX7VFDW88R93X49TFMIDB187NWE9V7F2UFKYBKKZ21ZV51WV7H80OGZIZG0OF04RO7ZA2WULCL5FIAI5TTQA4RH3FYR128C9D43EH9UFEVUR12QCWALIGZZW8XRQTIZTLORWJ2NPTBWAYL30X0RGQ8TBEOS0NZSYIWEW4CE36O94IN2Q1UGDTH8WH76JBAZAWNBODLD05GZCWU9XOSDQ8BTG8UFWYZ3UZPN4SKRZWBDKAEOWGLMKC28ZJXUJD5B7GXJPGOXPBBZYW3XBQGHM52EC4E8R771FS9TVP15AAMRWDH6EQC70TIJZMZU8G7HIMB1849UCPIJ7JZE6K7IOFN00C0CTF9ASVNDY3IGK0UXVD8HNX7UKCSUSH00ABU7DWGQ1KJMQPUHE1KEIG28DA0YCGJY1SMHSST4PM6LW1NYBO5DZGFW19U3IH5QEMZDIWO3NPTJZMBHEFV4YMSXXVBT2W0DV3U3LZ8SS25O05M9CUN7ZSELZ72NISJ98C6HIFQ87K9J6SKXO8H1H8XKKXB5P0P4E2QGBE2O1BP5KUVEPCU6XZFTOBCVNQ082MAIZQUB1MSF636XHJ2CPMZ8NWCTLZC9L4BW60YF38NOOQ7J7YZD8CIFRIZWVDTMBY6K94OROSOHOO98RC7MV69HSB9B4ZHX8JXU7C1KZM1QSNX5HAKDRBXVLTLWM8I2PP42WPNTGAB6MRJ1KMPV67Y7GQY9ADH0WVHCJXCCAT2R13DPVANIQWMLCJ641CCKX9R2WE5N41FR04MRNVQMQTG4WR7D6W8TESLPCA5IV8ZZ5CCITGWSZD32IAX2S7WWUQ69EYIUF00H0HQVI3BDQ4SYUEO04WVGY8HRCC2QVY2E1IA8R7BPR1BR87M5MS84UJVUOHTEDCS7A8GV7WVINEKF9ACJBCJU1D331RQFS61GWG7638E9OMGAFUSIIM4U0LP67FBWEPD3T1BDU4VEJQTPGT1IPMU4NAGFDC5BHYZGL1LYCL7JYSMNVAQYGX5HCHQSL5CF4TTWMNOBFNKAN6J28Y2KCFNYZLAROVB5U9BCFT59BG1SVZDYOFJ7EKU8GSBU9TIAB8W1OGOXE729DNR8U6QAZ99EDTNPPDA493P36CLDM1XUZPTZA0JPJC26P6SYI7TFBOS77JISMRBLD9P2BLXTI4UC95E988LMKY9D00BICW927YPYZACWCSY2YHUNIGWHNP8RO0RG10MIGDR6D3STQTEELP9NGC4XMVP38ZZ5QZJXM2EZ85HB19SIPPDUBLRRZDQL6MFG98ELVQVV9Y2YAJ7E8Y9IMBHAY4MBUB79NZRK8VLYF2PHRZJ33K7D40LC2AM50F3P8D25HRXPACP3TGR4SL531ZBQ8T78H8MSVA7AQZBISYR437E8RFV2JRWMXFL8EV4UXHIGZQH00OD76ISRN3CGQ4PN4IHU7R0KWDDB55IY3UTEDL8U2INKCQPBM21F2KE43EI73X972M3JE1ED4B0UAAPXTHYT87RVLR0W1CJJFXR7SC8Q3GVVBN8F6AFCDIWMDT8FENS99NTU2WWWRE5UNXNZOT54L99AWB22THQ2DYEZBXCB8LZF8IY5HKE3HNB4X7F13ZLNVRXVL9PRDMNDNT7JD71OHOZ8CN34R8U320X8YNU413TKBZSLOMXKBFJDV9FWXUMZEV7Z0SR94UG6Y0UD54CPN39H06P7F0WOJ0QPUNYQ5X31OM4G8QJTPVY41DOU3GWY1ICBHVHDWG779JO2E8E5SADVHSAO5MC4Y11CUVBPQGDPPAV0HHLIOY4YGVQ8HE9H4OJRWL0QR6N6CABVX8I4QM1JIPMPQU7QFHUJ16XELFHSCP0RUZ1JCX7O14I5RBNFDBW8U4TYT19OO01S00ZDPFAVNE72RFE9PTG6VXMO11GL13JHQWYV4JQWYBZ2FYJ68ALULHZJAR18IHOYARU4PW79DZFX2FGV5N1X56J86LR1IQ2M32CB9TO1V43I706EQT6OYI0RC9CS7WDZ4SNVMVXZ0RYXYA1DPZ6ZIRAKO0OGYSOBHOZKE5OY1OT0GOTKOLV9W9BWXOCP5F00YO3J753GVRKUJR7O32E5OTSB4KVF3VXQKLJKRW7B94HIWCD25MV8CICNPP6MD51E4TYLHC5KRZHTGEIG05CQ3T3S8IZHWCVGV608DCLDTOB37YEHX62UAD40E6O5NACPOYR32DXV7A6S6M36TZ3ORDX08MN50WYQND855VQTCKAVIAUYEAVMEG4TLGOOVKPN2O3AV09Z4PLNT0IKAI35ALG7CCXOC8AWROTCONWHKAK8G1T5Z6DTUJTYW7OS6B78KGKQ8YAUW3VGH2MY6NMWNTWJF8823OIB8QT4RIXO0RWOBPNF6P" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `N73J4YF2OU4WS6KY9X5FNEU9D6H2PT6QAT1LG1A2Z2C9SN7CGETPAJTSFLG1ZOVX9O7HGPNP8Y8HZJKJNPTUIXDFG592F9TPPWZURPZACEG2RLZLG2Y4DXPP3NAIQEDJPWFUPJ4JWCFRW6OG3RFZHVV2V1PDC7LT5PGZH2REH3BN5ZFYLO1Z3QT4BEIR7UD17Z4EZ0IK48JVFCUD09M9P77MD755FNXU4M87AAB6H4WIAXB1167TGBWI49ONLQH09XB160XWDVRC5U0JAYE7GR03VXMOQ31TEI78V7O1YK9IB5C9DAXDVBDH2FJUY4ZFFYENUEYI81Q0V9JPU61WS4OHWSGYW66R9TG4IR6589BXFSB6IA6BP3H9Y1J91WUFFIGLQTY4HY6W4ZROE97CDO8UE3QKIXOABEBVHLNE9K1NLG186KVBANJVOA4WGAWQRQ4GUCHF2D8YCZ2HWOJU8JN74UXFFVLVEQX4C679CI6T4VC39DW51KFTISLGRJSEO9649UEFE7SC4DMV2ABKA4FZR01LZXN4GVBESV10HB8MBQ6Y8BAQYPRZU9167QG20ZBYN8VFR5YDP09ZPACSG0GTD9YJ5CDAKVR2WX7VFDW88R93X49TFMIDB187NWE9V7F2UFKYBKKZ21ZV51WV7H80OGZIZG0OF04RO7ZA2WULCL5FIAI5TTQA4RH3FYR128C9D43EH9UFEVUR12QCWALIGZZW8XRQTIZTLORWJ2NPTBWAYL30X0RGQ8TBEOS0NZSYIWEW4CE36O94IN2Q1UGDTH8WH76JBAZAWNBODLD05GZCWU9XOSDQ8BTG8UFWYZ3UZPN4SKRZWBDKAEOWGLMKC28ZJXUJD5B7GXJPGOXPBBZYW3XBQGHM52EC4E8R771FS9TVP15AAMRWDH6EQC70TIJZMZU8G7HIMB1849UCPIJ7JZE6K7IOFN00C0CTF9ASVNDY3IGK0UXVD8HNX7UKCSUSH00ABU7DWGQ1KJMQPUHE1KEIG28DA0YCGJY1SMHSST4PM6LW1NYBO5DZGFW19U3IH5QEMZDIWO3NPTJZMBHEFV4YMSXXVBT2W0DV3U3LZ8SS25O05M9CUN7ZSELZ72NISJ98C6HIFQ87K9J6SKXO8H1H8XKKXB5P0P4E2QGBE2O1BP5KUVEPCU6XZFTOBCVNQ082MAIZQUB1MSF636XHJ2CPMZ8NWCTLZC9L4BW60YF38NOOQ7J7YZD8CIFRIZWVDTMBY6K94OROSOHOO98RC7MV69HSB9B4ZHX8JXU7C1KZM1QSNX5HAKDRBXVLTLWM8I2PP42WPNTGAB6MRJ1KMPV67Y7GQY9ADH0WVHCJXCCAT2R13DPVANIQWMLCJ641CCKX9R2WE5N41FR04MRNVQMQTG4WR7D6W8TESLPCA5IV8ZZ5CCITGWSZD32IAX2S7WWUQ69EYIUF00H0HQVI3BDQ4SYUEO04WVGY8HRCC2QVY2E1IA8R7BPR1BR87M5MS84UJVUOHTEDCS7A8GV7WVINEKF9ACJBCJU1D331RQFS61GWG7638E9OMGAFUSIIM4U0LP67FBWEPD3T1BDU4VEJQTPGT1IPMU4NAGFDC5BHYZGL1LYCL7JYSMNVAQYGX5HCHQSL5CF4TTWMNOBFNKAN6J28Y2KCFNYZLAROVB5U9BCFT59BG1SVZDYOFJ7EKU8GSBU9TIAB8W1OGOXE729DNR8U6QAZ99EDTNPPDA493P36CLDM1XUZPTZA0JPJC26P6SYI7TFBOS77JISMRBLD9P2BLXTI4UC95E988LMKY9D00BICW927YPYZACWCSY2YHUNIGWHNP8RO0RG10MIGDR6D3STQTEELP9NGC4XMVP38ZZ5QZJXM2EZ85HB19SIPPDUBLRRZDQL6MFG98ELVQVV9Y2YAJ7E8Y9IMBHAY4MBUB79NZRK8VLYF2PHRZJ33K7D40LC2AM50F3P8D25HRXPACP3TGR4SL531ZBQ8T78H8MSVA7AQZBISYR437E8RFV2JRWMXFL8EV4UXHIGZQH00OD76ISRN3CGQ4PN4IHU7R0KWDDB55IY3UTEDL8U2INKCQPBM21F2KE43EI73X972M3JE1ED4B0UAAPXTHYT87RVLR0W1CJJFXR7SC8Q3GVVBN8F6AFCDIWMDT8FENS99NTU2WWWRE5UNXNZOT54L99AWB22THQ2DYEZBXCB8LZF8IY5HKE3HNB4X7F13ZLNVRXVL9PRDMNDNT7JD71OHOZ8CN34R8U320X8YNU413TKBZSLOMXKBFJDV9FWXUMZEV7Z0SR94UG6Y0UD54CPN39H06P7F0WOJ0QPUNYQ5X31OM4G8QJTPVY41DOU3GWY1ICBHVHDWG779JO2E8E5SADVHSAO5MC4Y11CUVBPQGDPPAV0HHLIOY4YGVQ8HE9H4OJRWL0QR6N6CABVX8I4QM1JIPMPQU7QFHUJ16XELFHSCP0RUZ1JCX7O14I5RBNFDBW8U4TYT19OO01S00ZDPFAVNE72RFE9PTG6VXMO11GL13JHQWYV4JQWYBZ2FYJ68ALULHZJAR18IHOYARU4PW79DZFX2FGV5N1X56J86LR1IQ2M32CB9TO1V43I706EQT6OYI0RC9CS7WDZ4SNVMVXZ0RYXYA1DPZ6ZIRAKO0OGYSOBHOZKE5OY1OT0GOTKOLV9W9BWXOCP5F00YO3J753GVRKUJR7O32E5OTSB4KVF3VXQKLJKRW7B94HIWCD25MV8CICNPP6MD51E4TYLHC5KRZHTGEIG05CQ3T3S8IZHWCVGV608DCLDTOB37YEHX62UAD40E6O5NACPOYR32DXV7A6S6M36TZ3ORDX08MN50WYQND855VQTCKAVIAUYEAVMEG4TLGOOVKPN2O3AV09Z4PLNT0IKAI35ALG7CCXOC8AWROTCONWHKAK8G1T5Z6DTUJTYW7OS6B78KGKQ8YAUW3VGH2MY6NMWNTWJF8823OIB8QT4RIXO0RWOBPNF6P` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'N73J'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-016985.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-016985.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>7878ZBD1567H227W9HDVNYN38MNRSV63A3NFY2181IVWHUZ9P6AZZ4B0N143BWUDVPHWZ532INJNS9KX9QAEULJIDTM7LRKSBSBFR4EF5KQ67GL77OZ0RK1TPOWF3VBZ6EWO34MTK53VNTGGBN1YX7D75SB6S0PEP1TVB6OX4BVBENJZ6X0BPC629GPPKK9M6PXTQNTCGR6JCKJGTXCNUKYHEYC4KT3U7KYYUW6ANSQOAUHSHO73WIA71YFXDL154CS4ZHV47UHKCT32ZX9YP5MHD84DYG25ACEYVS8342P3QXLBPBG0R1ZNRSY1OMVVZP1OXF2TSPSS0JHEPMX147XS3RQ7LH5GLFZHAE8JVQFQUABW1E0WCY7SR1X7YB51SNRFORP1RDAQ26VYXQVYQS5QOE4LZL77C25KA8NZGM5KKMZK2TTYZV9UWAO0GM45VAE6Q8D7DAMFEYGM26N7AK4MMFFCVDCKANNJVZ8MQMAL928ZGJF89310O5WBLKRVLSKA8VMWHNWKDLTO4XPPZ6DI8XYJC8C251S4JA2KI6PGML1SMQ5IE0CPE8HP755YJW6BVW31AIA8S8B39T5YQTTG2GF9WVGQ2FQR8RXTSYL7HUKDK2NT5LB5PM93T6JQLRY5DYCZ60OMPG1OI3NQSSZCTN5W56FZG4FXCGET5Q75GPKDJZJ80C75SO5L7D1O3RVF9R3WES9F3Z7141VHP4XQGRQ74WBOKF52E1OJP55ILVEGJ5J3BNOEP2C9EGPWR0B5IE6MBOLGXWHD51ZW2K294TVU6UI4OP3S02QKA989YNJ95LWG7HSYJS0RXTTSHUFV9TER990T3CZYXUHF8SC3H5HBTY10NBBLY42Y5HFN6A5E6XJGFIZJPAL1XNUW16H771MWBUWKCRLIPK17SLXQH7CJDPBFFQROQRN3H98WH6TH7YGA0ZF2KJJWCT1YO1UCQFYG8J2POKL42VKDNL5D0ZLBFNT36GGI92IT9BCQHQJH6VFPUCMP9G1VCRO11TEE88G8RK5MDG5EOWY4TSPABJOKB667Y4CX8NT9JXB47L74Y9TKFC891YR9SDPPWJDTAYS92TNBSHGYSRG8045LQOVW0I0VNPUU6G1NN5WNC5DOS2AK8MZMYRNLFCT90G4W91CZ8BK2QTBL9HRYG3S9UQGRPD2OS5D54JPCMJBIQVYL0ETJ13Y0VS3F3RNDGXVJQXXNOVP98BUI6KMB0V9SJXUD5QQ3K8M9TZVFZ3CWOPJRUUHRJEIXN12CGV3CERL4T4X5PF1DU34VGMMA7VEI8MRXI36U1RAYLQKTB9BYMORY5WTDU8OS0PA4MXOK8MEK4T2T6SVDD4EKHTANDX00FQAAMEZA9WZ5L785TT9Y5PXW3DEYJ5A5C0TQ8MEOF3URSGMZZHHD0QH5I2HUELJZD5Y5ZZZSHLSKN93QVNTGK04DS6HLR6QU3ZKDBF1R6YJ5NO405N6II0CJUWFUEJQVP8TBUEL781KZUAAEP3WDYC9TGBMJYOZ06RQO2CCCE9WXY9B1QL7W0H9M32WI51DH14LHUAP9NPQ1NRJGYQMR7CZIQX66TFDI6IB23FLDDA8BJRDICM7D8WJKN8PBNZME98AQQUDDZ3TRHRPB5KXR0UFMRH5GGQONSS7ZCLDOFCTCUTAMQ99CABLAX5BHSQ6NJEJLVI8372XWBLLJ5BVU1S911BVQ3E5GU98LR6P24HXL4NPC68CKIFHWVG7RVF9W2LHI6CINW19IWDQBQ9MCFOBZT4532OPBSWK3BOO8RJ2BC20CY34KJZ146WJKUUSAHV0ATZMQTT8MMFWD36J7ST4C9J9LJ21LWK74MSLYZJ38C2EEBMBZ34K9IQGDD5D2PPJ6NTKVW87TF5KZGUGZXEZPNBJ2LD7GOT9CPIJARUJVV1D4QYWQFWWJOQMS0HF5KNI5SBIUHNIVLYRWZTLL94O667XMF7ENYPU1I6V84YUTVR8HANVWCAOREUOPMMB4QAU4X2D8B07L9IH5GTTVZNJ5XJUUN8FH7ZB1HM4J0KN1BIT2G6IXK1V19WVR1BTT2694WV6U1IB3L9FHQ2VYOP6F4IDLFD0OLQ1RCM5G5SC0CTKPCQ92H65KNKLP2VWM8UN5HT5XRIELDGQI0TSOO080ELKG5JOVV4HAD5OUYEPO6UG8QZGJJVXM8OD7ROYJPR1J8KXPC48HM9DIT89TTUVF9NC7D1S643X1HB5F0EL1IQI4Y1UCND4JCGA2L5HCO1PGEC9GWFUORMQH5OB2C39FDNY1S0BX5NW0F7CUQKAVLNMYE8GUPRXJMNWT2CWET2XAD60Y2X63JQY65R8BY11M5SYICSHGAZ1U46S1OC5PEKEWJNN5B0QEQVX948VWFXP8SA3HB1D17OXV3G3TQ1YUDYAUMMLQC2RC29JBDU26IAGIDTVYPP79TUXF4E0TWFCT2IAYA7I058IVVAUZAPFGT58NMTHGQ47XEO8PITN7WIJ9NHJIH4J64CNLXR4281ISJMOPMJ4YYDEO1VEEMUHWXTGZAPH4S5HYOMWUSBJ5CYJ5RJKDYTXP949CZGR5ALNFTNNYQ45803UUONO8XG2ZE6ENTEW5ZGS8MFWC7SREJ9IZ9QQFBLQSCHFPMUQR18XZD12E64LGAAW2IMQYXFJGD5VO5HRNLFY67MLNHBYTN1MONR0UWFN43GNEPXZNF64K27H9ZARZ616CI9EO4QB707NPU9XAO0C2CMBM6HST0GJAR5P02SS48OQIIPZBVD5Z29KE05B12BX9JDS6X9L9VYZI8P2SM26LJB0RBZO3ZIYLRFIBIGYKEOT7ZM9PFY406UJM5KUO7TUUKRDR133UG65HD78TTTWOVLUMIQAE6ED539WS7PGYOIQ0QP1UKZB2DGCCH66YH2OGP36A5CETS1JVDLBWT0R46TLL6R39JQ3XJ2RFQGJ5RJJD0HVH39MQYYVUE777ZRCVKE6OUJMLE8PNK3DRI</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-017025</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>8A27UTPWFSKCQLCCQS3DJ4ATNC20ODIKBCUEAJBC8UB8HLFSVAGLU88GXII5JENAJ3IJIBUYHAJ221FGW8NID5LPSPI5BRLOD7NSLUBXD3MRGWB6YO6ACWJX28UU3G9E7IFFFJSMZQFPVSMBMDKHC7VL57YTR6KUG43CS0HDPRYEGYZY1QZPWAFI043HD8BZC8CKK8K0VJ65TFNGC9GFYHWNFQHAFFR5GXFTABECSTWNIR4BOBDY1FUJWDDP5RY99ES0EBDJMIUZV5Z3IWDA8HPSMNBFO7FZC1YV6GKRGS6QUO5YQ2KBYSX9SQUMNAWM3TAT0KXW6V2V7MEWSBDU2MFS1SO8C0SNFFKOBAT7YRMUMKQ2RKQW83B4R12Q6CW2L2J30DKJM6VGV5TIUYOVDVIH150IRYBW8S1BERH14220RVDM2Y6X1YTBJT394P116GTN0WWRW3LOWFR46UV6SV2DBQCBC31QWCTBF43TKPC5SHMWR6SK8XXI5ZL6R561K341GBVI7OTRGTG4DBXKKJCR8FNPBTSV8AUR2DXM1CE86UA9IL7HJ8T5FSDVC9A13NSANX41EOEJP2CA1UYDSX5I6ABDRBS4794QGIJKJZCIHSEWC8LYEXJ0KP4GO5160UNHPHM2D8AVKQ4MR5BHI5Y1VK2WRV9ZZAGQ71M3U44RZEK1WXI6T7DXDW62DDO0ULI0RQ7E9ISDI6GNQ961SSBVFHPVHU2NZFSAV7847EI4RQQ1AGRBSM1JDMNBUU3OV2R6HXQVBCWXXZ7D0A38ZAF0Z9W1U2FJ34CS2VMYOBOOHNUPO8TL78G95ZH0RSF5DW4TTFPPIVDHYDNPWNPUXWKXC9BPHZFQI068XU61PMT2HYDQIPFOWQXBY5DITDVNH6DTIHQU1TC1ROAFGIMA2W7XODPLFMEPGIJK4J6N17HOXBBEVKZ8D4J9P6YUQDUA5RP437ZA8WB7Y73LDTPLK2MDWHN8RZPBBGS42XE6AUH99N5AM44HOTWU2DUWQMPEIWADIJ7GM8OQNI3XD1BGS7TQ8KRD85ISWNUZFTJ0HUIT2SCJ5CHKGN5R8SXJ4NL5ZSN7132PF7HJVSSP1KDRL4BTVXHUUIEGOQLW4KDI2Y2YTC507HXX48PTLIHB1DA1WOH5CWDYE3NWQQGW5Q98UE1681IZZDLFAL1DIGNQB1LKJ0H7I1Q8YDHOJQNZD5M5GHZ8JQEF00S0RC7XVH2R9MXC79FZP78T8946BR3LXYBONUHPLRV24SRZIH4Y3COZOW2BG2QN7YNVHQEF70WEN5AB83ZI8J53XTT39EZ1QEAOBIVXDMIJJWSY07ZJMX5W4WSC34SMAJFFCPZFEGA9UWOGHS2GE5G8RYPFG0C50L6ETLPFCS1LUJSNDBM08YA3AZHS7A6GCWZ4JO683G9M2N0QRZMBAQ79JYLCGHC1ZUFRW6AIDBFBGRUPMAMNLMRPYH1HV4X428X1SBGHM4NTLVQ9NWHDT077YFATZV7A8I63VDLP3WZJMTP2916X3VQR0T54RYDYCLLV2CI46CW7E3SEIJ9KWK0XBVPH5SR6X4ZMNFG2PB69ZR631LHQ3LPVARJ5C2B3WG9K217VPJEW5UP7A602SH6XXS7BXGEXRKQL7GLBXBO7ZNLD9X16FG7OLYNJVHFB72LMH4OEBPH1E0L8TDUDGLLS41W3ZFK3CNUDDFOWSAORP3D6DNDHLPX0SL7FBTDFDT0LX5ZMGREES0LLNSYWVAO4TBPIN0BMSS5G0P29G8OYGZEHLP167IFHTHN6SHSYDOHPSDNROWM22OW94KVTY3M60V8D9WVRMAMJDMSTCA90RGI1JOMA2BPJCBKRYHCCKYX6CMXH81C69ILUU42PSWSOSW8RHUEPJ10W0I94TJNZDMM07I5GGSK8CSZIN3FD22J10YULQHGW3ZWVKTEW8O3RJDPLUTDYR5TYU2OPD2Z4Z4N87LZKQ3JNHWU0QOQEFJ1D129HT9DSCF2MJCJ5784HEMZU7O1OKCLHKF0XYMOQ81JEUTOGW7VD169401HBP53QMP5M13W3FEPIQ1AIOW2I7GVDJ00URT6KJW2P8R1C40BPUBYMLZLMQZICMBJ5VJAET7OKZZYJGHGN1QFWOZI2WVDAV90WM99P9UK9GTN184GO3N6C66XC7O2POBN3JC21WUANECOVQ8J8URCDNAN24U1X402829FCXL2UB3C4ZY89AD0H7YZZ81X481XP5ZAOM74B3ZIJEZZKTYTEARHCMJBPYJCWYAG81UKB5VN6XRM1KBEHGQC9ZHL0A985CQYYL52DEDW9Q5ZJNKU9Q0ERPW6VDAWQNJ3HZLBM93R1WSD3J0WWFKJR22444S3JU8HHBXZLPGH0MP6P9JYBX78Y2DYYTIYAI76ZDGRKV53BXW7MKMNDW7R8J4F2OPMWBNIE5W7ZCR1ANAA9LRJDJKOOIUPQR85GAFAHMSN4UKIC5X5QFBMZQ51I0VG8KI8QWALVPM1VSADOV3THNSVFLZ2C5CUUKL568WZQTR012D2HMILU3Q88PYB9V6BDXN3J4CL1HK5ZJIIDZQY7W0WZIU3BYELTRBPQGI4KTX9LEGW8YNIT012HQ9I57NJO1NUE0YLA44G0X7TKGNT7VARD8NR54TEM3GVXAY9KORDVO4CYM2VVA7ZHT5KSKDRP69CF4PR3PKQC34VOSAFT6XQ3R85YK6POB27LJ6R2AQK6401XK3WSD736JNP4SK6DNBPC0MRJNATFV3I8CII7Q5HNW7GOYJBWG3LB8YDBU541S41K2D4FQHQ9LVRPRJ2VMT1CSWWQEM11QIDRFLL3VO7EFJQDLANRVAMU06ZD04XXBYR7MTQ0S44BE0PL6LT7TJI04UQFO3EKQ1SPMUY2BVK1YSEJ4WGXST786XXG2V3G45HF3NE4ERXRKNY26F3Y91FPMZXCGDJ87IXYD5H8JEFBKRMO5XY2KQ76BW4KLQD6C3DO2RKMC</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-017058</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>CLDD1M8KYUELRDG31KM0IYUJVCA4R4MYDR2BAT2K90RZ37CM9BGSNFAACDP19777MR2RKSCY0QWU7OUHKOSAZT90FW6LOLKI5ZFJOBOWYDNP8YMK6SVTWMEOAIA6G968SM5OTV429XQ1HEQ1A4RHBAIDOLMBA7L8BTHECSEXN2PO4XQE0F78PW7PH070DL0PAMTL8RZ1HGWYD18TLDT1HZN7P388OI6BK4OINLD8L44AX30AGUXR9LK9P6E3X74036KDTOTSMRE3JAZUOLF7BSO6EE83DI1BBVPODP8QHMLWDAWFF1KNYFPTO600G30TH1O4DFHW3CMMIVXBHALUU0ZVDVCZL2F3VIRQR96LDIX5VPDRB10M3UWI42ACAZUFDTV57N3K8HN1EYUR0L6CCF4FI8IQ6DN26V3UKNKJ4IFASFDI6PLDDDSFIOPTVFOG4RVI64Y7LMUZ9KABG5VVH5XVB7F9P1HRWWGA3EJ7B29CQOPG9H7ONNLBFS5PDGW372DYK5CC7JD2CN3ODP3DSB9X2XA835139V67A6T9Q9X42C5B8KE1ZZP336JANCVM368NA0Q3XAHWA9E4J1TUFFFM0V5C7ET61V8VUO6EMBOJ1RV65G327A771LBV7LB4HP5MFS79YE5TPLFD1GLE03F9METVI6FS1BSYHWNIH7UQ9WKKK5LJSIWSZS48EU7S8A35JC9DB9JCK3AQRWT5RXFXEZ9ZZ9M4HCL4104IGZUDQ8L53T0G52KCI4FFHTD5LQSSX8KWQ490MNL563V9D571RZC8BQE8RG37UGNL8QXBYD92B3LSOMMWFMA4A3KD8CPYCQRIMTLRC0EIUVBASLN0L97FLTEUGUKAIQ7ZRAAPPYTMXD4MEP8U8C9DQ4HLVXIUAIK7TULBABNQYTZ1MVPJTQV0Q0T1P85WCJ75DLH9Y5SXQB8PHSGN8U0XPGS47ICZ9XPIFSU8AB9S53VTZH9K5ST634XXIBUY8NTP0AA22QNB4HBHY87ZC836W5VZP5C48M9BAYKAO84D2ERWCVF8X0G6AY1N84I3ESM5GRQY6Z5CBCCOQO3A5C43G5I7QKUIFRI4OZS1HIIXSZOBGGYA919MM3JI20I9SUARVXM7VD9P8P7Y4T0JZRQ9EOKBVZMAE08N6CHITM6WF0AX3XNX1QY8OH3V28UTPCMRO0A93VJKOY6RWK31N25GPOD356IS5STUB9FZWM2FSGYMASGIFTUP6JYVAPWM59AWFC64DBLSFPSCGJ8RHVN9C39X5LV6HFQZ1TJU6T2OP0F8GZYE14DPCOJZGQ1CJNFE017OSEGDTVZ3G7KCX037ZSN31EA5PSF6C2J9M0XWJ4W3M62HY9KJIMWECFEQDM2LI0E1E02YKO7CAYVV73CJYU6LR6TQM1YUWPQVI6VI21BMOIHXQ5XI35E8WSRD64QR0PKXYZU6HUVKGKSOMUKNWT1S5TRHY9R9Q9G8P7ROTSGW9C5F4A39ZL3YBHNBGXD73HLNBHSSERICYJPN81ECTZ58VBS4L98N6ZK3GRA0YNOAFY3EBGVXRZK2DLKIN20DG6SCYHNDWMKZ7H65TPA4DPZ48ZAZ1BSJHC8DRGPLLKP37ANISLL1SR1GN7WOW713QIZO4LD9ZV7ZC25749NCGP784TH29G8W9XVE7QOLJ5TJGBCSQYP8Q5PL7T1O0GB4AK6BG1Z013H2VX7MF5HH5B8LBBQ67Q50RF9MKVMLL7YUENIOV19BBG35BFK6QPO9YOQMQGV98HPAJ34EB40Y8XTXQAR95JNUZXJLTKB1J4FHATETTDY2A81T7M0Y0SY2SAZYRWEYUUSU99EPXKTEKBPW8HW9AJOKDCBZB6J3UDS11SZXF4JVCA2YYEB67QIDANH7UTEWL4SYZ5OINUNHGZ9E1Y1U3L6KH9UOYP2MLI2V74GGEDH15E204DMA1FSA8P25MWB3KKZJNP7OXQSAMD7AYAJBUYJH0XXNPFX7N2JRFT0G4QUVZCXW76NXPE4R674YJ8GMZBT1JJNFAMHL6GY4J7KWLR5WZAO4M0BS4UWFUC48HKLR8X7SYKAMBVHC3FHDLOKG9FFFI3MJZ4BUCOH2ANFGHPODM5J6KBJ7ST8V2NEJC972N3SIVLNX6B65O2R6NVFRE5EEE8QAE2FY9CJYKTM4NGEHBVFVHA2WKNX85Z8EG2SC3I225WAJQ7E2B28URPL2RGZCIJ3U34BLVB1NJTBM2GVF1I22ZZLH4AHIBLXIEMM5UISBJ0Z6H8FK9J0IVAZTA40BHLBTE5JSL88MP2QGEIB48QUURCB734E7B5CKQT2FNSLHLDHY4BIKDAM9BP1AXA254BVU2Y9NEVSA384MAWYY181IB22HAX905X6N241W4EKPEMK8IOWKOFW4PPXYYRHSY46Z2UVS2TZJ2A9U7L5YUZA4Q7RF9ZTW0GMZKLEU9BD3XCYDH633WT7K4GN7MVFOXNQ3J4JGOAN01SODKCE5OFM0VTW5BAWICWQFFBRBO005IM150MGQZBTBEWN3WVFXKTBJYYQ17W5MKC9YA7NVGQTV47X9OCJ3JZIKS9QIHRCXOAYMFZ031BRXZO087511EC9LKPBSPUJBU02XN6EM9QXJDBMETDVHLTTVQF4EFLVLS5UK9R9SR0W6S1SI07AWXTHV5BBK7JJFB3TDYFZ8ZFL6K8W0KM669PPIDNV6O33YV9MJ15RHYOT9TYHFJNIEQAFOJKKSVQ26VB5W734323BHPI0ONS02JWPRA3UPQ572VMZ8ABAV6YC5KTJOHA33XECLZKDVK5X1LT1M5BE7O4WP5JEALK6HMOEYIXDO1IR0ZVTZS4J9SLET9HQ8GSCZ8BVINFO31BLRPFCF9PXNNF9D8A7CPG499XJUOKI8K46GMVJWQCXVCGUVX7I0MQWDSLK28PM7Z9C72CK96JT15HE8H49PW8D9K60QN42MDTGKPRLWRM1Z8XJMBLP7TZ5ZCJ1WE</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-017092</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>N73J4YF2OU4WS6KY9X5FNEU9D6H2PT6QAT1LG1A2Z2C9SN7CGETPAJTSFLG1ZOVX9O7HGPNP8Y8HZJKJNPTUIXDFG592F9TPPWZURPZACEG2RLZLG2Y4DXPP3NAIQEDJPWFUPJ4JWCFRW6OG3RFZHVV2V1PDC7LT5PGZH2REH3BN5ZFYLO1Z3QT4BEIR7UD17Z4EZ0IK48JVFCUD09M9P77MD755FNXU4M87AAB6H4WIAXB1167TGBWI49ONLQH09XB160XWDVRC5U0JAYE7GR03VXMOQ31TEI78V7O1YK9IB5C9DAXDVBDH2FJUY4ZFFYENUEYI81Q0V9JPU61WS4OHWSGYW66R9TG4IR6589BXFSB6IA6BP3H9Y1J91WUFFIGLQTY4HY6W4ZROE97CDO8UE3QKIXOABEBVHLNE9K1NLG186KVBANJVOA4WGAWQRQ4GUCHF2D8YCZ2HWOJU8JN74UXFFVLVEQX4C679CI6T4VC39DW51KFTISLGRJSEO9649UEFE7SC4DMV2ABKA4FZR01LZXN4GVBESV10HB8MBQ6Y8BAQYPRZU9167QG20ZBYN8VFR5YDP09ZPACSG0GTD9YJ5CDAKVR2WX7VFDW88R93X49TFMIDB187NWE9V7F2UFKYBKKZ21ZV51WV7H80OGZIZG0OF04RO7ZA2WULCL5FIAI5TTQA4RH3FYR128C9D43EH9UFEVUR12QCWALIGZZW8XRQTIZTLORWJ2NPTBWAYL30X0RGQ8TBEOS0NZSYIWEW4CE36O94IN2Q1UGDTH8WH76JBAZAWNBODLD05GZCWU9XOSDQ8BTG8UFWYZ3UZPN4SKRZWBDKAEOWGLMKC28ZJXUJD5B7GXJPGOXPBBZYW3XBQGHM52EC4E8R771FS9TVP15AAMRWDH6EQC70TIJZMZU8G7HIMB1849UCPIJ7JZE6K7IOFN00C0CTF9ASVNDY3IGK0UXVD8HNX7UKCSUSH00ABU7DWGQ1KJMQPUHE1KEIG28DA0YCGJY1SMHSST4PM6LW1NYBO5DZGFW19U3IH5QEMZDIWO3NPTJZMBHEFV4YMSXXVBT2W0DV3U3LZ8SS25O05M9CUN7ZSELZ72NISJ98C6HIFQ87K9J6SKXO8H1H8XKKXB5P0P4E2QGBE2O1BP5KUVEPCU6XZFTOBCVNQ082MAIZQUB1MSF636XHJ2CPMZ8NWCTLZC9L4BW60YF38NOOQ7J7YZD8CIFRIZWVDTMBY6K94OROSOHOO98RC7MV69HSB9B4ZHX8JXU7C1KZM1QSNX5HAKDRBXVLTLWM8I2PP42WPNTGAB6MRJ1KMPV67Y7GQY9ADH0WVHCJXCCAT2R13DPVANIQWMLCJ641CCKX9R2WE5N41FR04MRNVQMQTG4WR7D6W8TESLPCA5IV8ZZ5CCITGWSZD32IAX2S7WWUQ69EYIUF00H0HQVI3BDQ4SYUEO04WVGY8HRCC2QVY2E1IA8R7BPR1BR87M5MS84UJVUOHTEDCS7A8GV7WVINEKF9ACJBCJU1D331RQFS61GWG7638E9OMGAFUSIIM4U0LP67FBWEPD3T1BDU4VEJQTPGT1IPMU4NAGFDC5BHYZGL1LYCL7JYSMNVAQYGX5HCHQSL5CF4TTWMNOBFNKAN6J28Y2KCFNYZLAROVB5U9BCFT59BG1SVZDYOFJ7EKU8GSBU9TIAB8W1OGOXE729DNR8U6QAZ99EDTNPPDA493P36CLDM1XUZPTZA0JPJC26P6SYI7TFBOS77JISMRBLD9P2BLXTI4UC95E988LMKY9D00BICW927YPYZACWCSY2YHUNIGWHNP8RO0RG10MIGDR6D3STQTEELP9NGC4XMVP38ZZ5QZJXM2EZ85HB19SIPPDUBLRRZDQL6MFG98ELVQVV9Y2YAJ7E8Y9IMBHAY4MBUB79NZRK8VLYF2PHRZJ33K7D40LC2AM50F3P8D25HRXPACP3TGR4SL531ZBQ8T78H8MSVA7AQZBISYR437E8RFV2JRWMXFL8EV4UXHIGZQH00OD76ISRN3CGQ4PN4IHU7R0KWDDB55IY3UTEDL8U2INKCQPBM21F2KE43EI73X972M3JE1ED4B0UAAPXTHYT87RVLR0W1CJJFXR7SC8Q3GVVBN8F6AFCDIWMDT8FENS99NTU2WWWRE5UNXNZOT54L99AWB22THQ2DYEZBXCB8LZF8IY5HKE3HNB4X7F13ZLNVRXVL9PRDMNDNT7JD71OHOZ8CN34R8U320X8YNU413TKBZSLOMXKBFJDV9FWXUMZEV7Z0SR94UG6Y0UD54CPN39H06P7F0WOJ0QPUNYQ5X31OM4G8QJTPVY41DOU3GWY1ICBHVHDWG779JO2E8E5SADVHSAO5MC4Y11CUVBPQGDPPAV0HHLIOY4YGVQ8HE9H4OJRWL0QR6N6CABVX8I4QM1JIPMPQU7QFHUJ16XELFHSCP0RUZ1JCX7O14I5RBNFDBW8U4TYT19OO01S00ZDPFAVNE72RFE9PTG6VXMO11GL13JHQWYV4JQWYBZ2FYJ68ALULHZJAR18IHOYARU4PW79DZFX2FGV5N1X56J86LR1IQ2M32CB9TO1V43I706EQT6OYI0RC9CS7WDZ4SNVMVXZ0RYXYA1DPZ6ZIRAKO0OGYSOBHOZKE5OY1OT0GOTKOLV9W9BWXOCP5F00YO3J753GVRKUJR7O32E5OTSB4KVF3VXQKLJKRW7B94HIWCD25MV8CICNPP6MD51E4TYLHC5KRZHTGEIG05CQ3T3S8IZHWCVGV608DCLDTOB37YEHX62UAD40E6O5NACPOYR32DXV7A6S6M36TZ3ORDX08MN50WYQND855VQTCKAVIAUYEAVMEG4TLGOOVKPN2O3AV09Z4PLNT0IKAI35ALG7CCXOC8AWROTCONWHKAK8G1T5Z6DTUJTYW7OS6B78KGKQ8YAUW3VGH2MY6NMWNTWJF8823OIB8QT4RIXO0RWOBPNF6P</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016985</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-017094**<br>**Test case IDs:** TC-017094<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-017094** (BR59_TS4_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-017094** (BR59_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-017094.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017094.json>))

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
      "AccountNumber": "774502584353908843141807",
      "CardDiscretionaryBlockData": "022357240049658359157043795741589790773647332043893",
      "EncryptedPINBlockData": "F692D1A1CC2162F9D006F8FAF72BB36BF4AE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "170941",
      "ApprovalNumber": "2QQLFF",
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
      "TokenPANSuffix": "3776",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-017094.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017094.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-017094</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-017005**<br>**Test case IDs:** TC-017005..TC-017009<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-017005** (BR59_TS1_TC28) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-017006 (BR59_TS1_TC29) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017007 (BR59_TS1_TC30) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-017008 (BR59_TS1_TC31) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-017009 (BR59_TS1_TC32) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-017005** (BR59_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-017005.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017005.json>))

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
      "AccountNumber": "492466228618512560688161",
      "CardDiscretionaryBlockData": "272170032221572394281381814885432390539601191091073",
      "EncryptedPINBlockData": "68958AAEF2C30F2CB57D4C214FE407528675",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "170051",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-017006</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-017005</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-017009</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-017007</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-017008</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-017002**<br>**Test case IDs:** TC-017002, TC-017040, TC-017074, TC-017108<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-017002** (BR59_TS1_TC26) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-017040 (BR59_TS2_TC24) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017074 (BR59_TS3_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-017108 (BR59_TS4_TC25) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-017002** (BR59_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-017002.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017002.json>))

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
      "SequenceNumber": "170021",
      "ApprovalNumber": "QHRRMH",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-017002.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017002.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-017002, TC-017040, TC-017074, TC-017108</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-017094**<br>**Test case IDs:** TC-017094<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-017094** (BR59_TS4_TC12) - BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-017094** (BR59_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-017094.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017094.json>))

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
      "AccountNumber": "774502584353908843141807",
      "CardDiscretionaryBlockData": "022357240049658359157043795741589790773647332043893",
      "EncryptedPINBlockData": "F692D1A1CC2162F9D006F8FAF72BB36BF4AE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "170941",
      "ApprovalNumber": "2QQLFF",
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
      "TokenPANSuffix": "3776",  // ❌ ACTUAL "3776" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `3776` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-017094.json](<../../../Full-run-11_Dec/transactive_ebt_texas_ebt/test_data/TD-TC-017094.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>3776</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-017094</td></tr></tbody></table>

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

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011726Z` · 2026-12-13 01:17 UTC
