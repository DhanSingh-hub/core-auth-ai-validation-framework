# Full-run-11_Dec - stored_value_systems_stored_value (BR77 BUYPASS ATL105 Stored Value Systems Stored Value): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/stored_value_systems_stored_value](<../../../Full-run-11_Dec/stored_value_systems_stored_value>) - BR `stored_value_systems_stored_value` (BR77 BUYPASS ATL105 Stored Value Systems Stored Value, build `full-atl105-6a06ebc42d`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

228 TCs (187 positive / 41 negative; 109 multi-step) · 377 test data files · 212 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 228; **status_reasons:** `pending_sme` 228 · `needs_client_input` 150 · `requires_review` 224 (of 228 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 226 of these test cases (status_reasons: `pending_sme` 226 · `needs_client_input` 148 · `requires_review` 224).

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

Rules on 100%: 377/377 test data files and 228/228 test cases evaluated by 142 rules; AI review: 36/36 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**13 defects** (11 test data · 2 test design · 0 BR / scenario) in 226 test cases and 375 test data files; High 8 · Medium 4 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>224</td><td>321</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>112</td><td>161</td></tr>
<tr><td>3</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>52</td><td>52</td></tr>
<tr><td>4</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>44</td><td>48</td></tr>
<tr><td>5</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>8</td><td>8</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>8</td><td><code>D-PRG-014</code> Transaction type not supported for stored value card processing</td><td>Test design defect</td><td>High</td><td>3</td><td>0</td></tr>
<tr><td>9</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>189</td><td>214</td></tr>
<tr><td>10</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>11</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>12</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>13</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**224 test cases · 321 test data files** (187 positive / 37 negative)<br>**DEV status of these test cases:** `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224<br>**Example:** **TC-020815**<br>**Test case IDs:** TC-020815..TC-020824, TC-020826..TC-020835, TC-020837..TC-020860, TC-020862..TC-020864, TC-020866..TC-020867, TC-020871..TC-020887, TC-020889, TC-020891, TC-020893..TC-020897, TC-020899..TC-020901, TC-020903..TC-020904, TC-020908..TC-020921, TC-020923..TC-020925, TC-020927..TC-020928, TC-020930..TC-020932, TC-020934..TC-020935, TC-020939..TC-020953, TC-020955..TC-020957, TC-020959..TC-020960, TC-020962..TC-020964, TC-020966..TC-020967, TC-020971..TC-020985, TC-020987..TC-020989, TC-020991..TC-020993, TC-020995..TC-021006, TC-021008..TC-021018, TC-021020..TC-021030, TC-021032..TC-021042, TC-021044..TC-021054, TC-021056..TC-021066, TC-021068..TC-021076<br>

<details><summary>All 224 test cases (ID - name)</summary>

• **TC-020815** (BR77_TS1_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020816 (BR77_TS1_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020817 (BR77_TS1_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020818 (BR77_TS1_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020819 (BR77_TS1_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020820 (BR77_TS1_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020821 (BR77_TS1_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020822 (BR77_TS1_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020823 (BR77_TS1_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020824 (BR77_TS1_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020826 (BR77_TS2_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020827 (BR77_TS2_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020828 (BR77_TS2_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020829 (BR77_TS2_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020830 (BR77_TS2_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020831 (BR77_TS2_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020832 (BR77_TS2_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020833 (BR77_TS2_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020834 (BR77_TS2_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020835 (BR77_TS2_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020837 (BR77_TS2_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020838 (BR77_TS3_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020839 (BR77_TS3_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020840 (BR77_TS3_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020841 (BR77_TS3_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020842 (BR77_TS3_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020843 (BR77_TS3_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020844 (BR77_TS3_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020845 (BR77_TS3_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020846 (BR77_TS3_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020847 (BR77_TS3_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020848 (BR77_TS3_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020849 (BR77_TS4_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020850 (BR77_TS4_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020851 (BR77_TS4_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020852 (BR77_TS4_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020853 (BR77_TS4_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020854 (BR77_TS4_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020855 (BR77_TS4_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020856 (BR77_TS4_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020857 (BR77_TS4_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020858 (BR77_TS4_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020859 (BR77_TS4_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020860 (BR77_TS5_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-020862 (BR77_TS5_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-020863 (BR77_TS5_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-020864 (BR77_TS5_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-020866 (BR77_TS5_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-020867 (BR77_TS5_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-020871 (BR77_TS5_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020872 (BR77_TS5_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-020873 (BR77_TS5_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-020874 (BR77_TS5_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-020875 (BR77_TS5_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-020876 (BR77_TS5_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020877 (BR77_TS5_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-020878 (BR77_TS5_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-020879 (BR77_TS5_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-020880 (BR77_TS5_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-020881 (BR77_TS5_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-020882 (BR77_TS5_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-020883 (BR77_TS5_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-020884 (BR77_TS5_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-020885 (BR77_TS5_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-020886 (BR77_TS5_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020887 (BR77_TS5_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-020889 (BR77_TS5_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-020891 (BR77_TS5_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-020893 (BR77_TS5_TC26) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-020894 (BR77_TS5_TC27) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020895 (BR77_TS5_TC28) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020896 (BR77_TS5_TC29) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020897 (BR77_TS6_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-020899 (BR77_TS6_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-020900 (BR77_TS6_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020901 (BR77_TS6_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-020903 (BR77_TS6_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020904 (BR77_TS6_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-020908 (BR77_TS6_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-020909 (BR77_TS6_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-020910 (BR77_TS6_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-020911 (BR77_TS6_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-020912 (BR77_TS6_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-020913 (BR77_TS6_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020914 (BR77_TS6_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020915 (BR77_TS6_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-020916 (BR77_TS6_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-020917 (BR77_TS6_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-020918 (BR77_TS6_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-020919 (BR77_TS6_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020920 (BR77_TS6_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020921 (BR77_TS6_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020923 (BR77_TS6_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-020924 (BR77_TS6_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020925 (BR77_TS6_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020927 (BR77_TS6_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020928 (BR77_TS7_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-020930 (BR77_TS7_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-020931 (BR77_TS7_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020932 (BR77_TS7_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-020934 (BR77_TS7_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020935 (BR77_TS7_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-020939 (BR77_TS7_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-020940 (BR77_TS7_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-020941 (BR77_TS7_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-020942 (BR77_TS7_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-020943 (BR77_TS7_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-020944 (BR77_TS7_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-020945 (BR77_TS7_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020946 (BR77_TS7_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020947 (BR77_TS7_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-020948 (BR77_TS7_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-020949 (BR77_TS7_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-020950 (BR77_TS7_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-020951 (BR77_TS7_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020952 (BR77_TS7_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020953 (BR77_TS7_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020955 (BR77_TS7_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-020956 (BR77_TS7_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020957 (BR77_TS7_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020959 (BR77_TS7_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020960 (BR77_TS8_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-020962 (BR77_TS8_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-020963 (BR77_TS8_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020964 (BR77_TS8_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-020966 (BR77_TS8_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020967 (BR77_TS8_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-020971 (BR77_TS8_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-020972 (BR77_TS8_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-020973 (BR77_TS8_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-020974 (BR77_TS8_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-020975 (BR77_TS8_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-020976 (BR77_TS8_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-020977 (BR77_TS8_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020978 (BR77_TS8_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020979 (BR77_TS8_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-020980 (BR77_TS8_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-020981 (BR77_TS8_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-020982 (BR77_TS8_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-020983 (BR77_TS8_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020984 (BR77_TS8_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020985 (BR77_TS8_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020987 (BR77_TS8_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-020988 (BR77_TS8_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020989 (BR77_TS8_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020991 (BR77_TS8_TC26) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020992 (BR77_TS9_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020993 (BR77_TS9_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020995 (BR77_TS9_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-020996 (BR77_TS10_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020997 (BR77_TS10_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020998 (BR77_TS10_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020999 (BR77_TS11_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021000 (BR77_TS11_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021001 (BR77_TS11_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021002 (BR77_TS12_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021003 (BR77_TS12_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021004 (BR77_TS12_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021005 (BR77_TS13_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-021006 (BR77_TS13_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021008 (BR77_TS14_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-021009 (BR77_TS14_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021010 (BR77_TS14_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021011 (BR77_TS15_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-021012 (BR77_TS15_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021013 (BR77_TS15_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021014 (BR77_TS16_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-021015 (BR77_TS16_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021016 (BR77_TS16_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021017 (BR77_TS17_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-021018 (BR77_TS17_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-021020 (BR77_TS18_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-021021 (BR77_TS18_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021022 (BR77_TS18_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021023 (BR77_TS19_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-021024 (BR77_TS19_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021025 (BR77_TS19_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021026 (BR77_TS20_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-021027 (BR77_TS20_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021028 (BR77_TS20_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021029 (BR77_TS21_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-021030 (BR77_TS21_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-021032 (BR77_TS22_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-021033 (BR77_TS22_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021034 (BR77_TS22_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021035 (BR77_TS23_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-021036 (BR77_TS23_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021037 (BR77_TS23_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021038 (BR77_TS24_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-021039 (BR77_TS24_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021040 (BR77_TS24_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021041 (BR77_TS25_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-021042 (BR77_TS25_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-021044 (BR77_TS26_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-021045 (BR77_TS26_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021046 (BR77_TS26_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-021047 (BR77_TS27_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-021048 (BR77_TS27_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021049 (BR77_TS27_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-021050 (BR77_TS28_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-021051 (BR77_TS28_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021052 (BR77_TS28_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-021053 (BR77_TS29_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-021054 (BR77_TS29_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-021056 (BR77_TS30_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-021057 (BR77_TS30_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021058 (BR77_TS30_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-021059 (BR77_TS31_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-021060 (BR77_TS31_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021061 (BR77_TS31_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-021062 (BR77_TS32_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-021063 (BR77_TS32_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021064 (BR77_TS32_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-021065 (BR77_TS33_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-021066 (BR77_TS33_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-021068 (BR77_TS34_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-021069 (BR77_TS34_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021070 (BR77_TS34_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021071 (BR77_TS35_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-021072 (BR77_TS35_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021073 (BR77_TS35_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021074 (BR77_TS36_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-021075 (BR77_TS36_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021076 (BR77_TS36_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-020815** (BR77_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020815.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020815.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "937349805221910244872435",
      "CardDiscretionaryBlockData": "355568056770757935816449780761356926792481980345213",
      "EncryptedPINBlockData": "C34EE23DDD551FFD0A740E272FD7F0D28AC8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208151",
      "ApprovalNumber": "O0N8TU",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-020815.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020815.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 321 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-020949 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>9</td><td>TC-021011, TC-021012, TC-021013, TC-021047, TC-021048, TC-021049, TC-021059, TC-021060, TC-021061</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>71</td><td>TC-020838, TC-020839, TC-020840, TC-020840 (step 2), TC-020841, TC-020841 (step 2), TC-020842, TC-020842 (step 2), TC-020842 (step 3), TC-020843, TC-020843 (step 2), TC-020844, TC-020844 (step 2), TC-020844 (step 3), TC-020844 (step 4), TC-020845, TC-020845 (step 2), TC-020846, TC-020846 (step 2), TC-020847, TC-020848, TC-020928, TC-020930, TC-020931, TC-020932, TC-020934, TC-020935, TC-020939, TC-020940, TC-020941, TC-020942, TC-020943, TC-020943 (step 2), TC-020944, TC-020944 (step 2), TC-020945, TC-020945 (step 2), TC-020945 (step 3), TC-020946, TC-020946 (step 2), TC-020946 (step 3), TC-020947, TC-020947 (step 2), TC-020948, TC-020948 (step 2), TC-020949, TC-020950, TC-020950 (step 2), TC-020950 (step 3), TC-020951, TC-020951 (step 2), TC-020952, TC-020952 (step 2), TC-020953, TC-020955, TC-020955 (step 2), TC-020956, TC-020957, TC-020959, TC-020999, TC-021000, TC-021001, TC-021023, TC-021024, TC-021025, TC-021035, TC-021036, TC-021037, TC-021071, TC-021072, TC-021073</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-020883 (step 2), TC-020917 (step 2), TC-020981 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>24</td><td>TC-021005, TC-021006, TC-021008, TC-021009, TC-021010, TC-021014, TC-021015, TC-021016, TC-021041, TC-021042, TC-021044, TC-021045, TC-021046, TC-021050, TC-021051, TC-021052, TC-021053, TC-021054, TC-021056, TC-021057, TC-021058, TC-021062, TC-021063, TC-021064</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>213</td><td>TC-020815, TC-020816, TC-020817, TC-020817 (step 2), TC-020818, TC-020818 (step 2), TC-020819, TC-020819 (step 2), TC-020819 (step 3), TC-020820, TC-020820 (step 2), TC-020821, TC-020821 (step 2), TC-020821 (step 3), TC-020821 (step 4), TC-020822, TC-020822 (step 2), TC-020823, TC-020823 (step 2), TC-020824, TC-020826, TC-020827, TC-020828, TC-020828 (step 2), TC-020829, TC-020829 (step 2), TC-020830, TC-020830 (step 2), TC-020830 (step 3), TC-020831, TC-020831 (step 2), TC-020832, TC-020832 (step 2), TC-020832 (step 3), TC-020832 (step 4), TC-020833, TC-020833 (step 2), TC-020834, TC-020834 (step 2), TC-020835, TC-020837, TC-020849, TC-020850, TC-020851, TC-020851 (step 2), TC-020852, TC-020852 (step 2), TC-020853, TC-020853 (step 2), TC-020853 (step 3), TC-020854, TC-020854 (step 2), TC-020855, TC-020855 (step 2), TC-020855 (step 3), TC-020855 (step 4), TC-020856, TC-020856 (step 2), TC-020857, TC-020857 (step 2), TC-020858, TC-020859, TC-020860, TC-020862, TC-020863, TC-020864, TC-020866, TC-020867, TC-020871, TC-020872, TC-020873, TC-020874, TC-020875, TC-020876, TC-020877, TC-020877 (step 2), TC-020878, TC-020878 (step 2), TC-020879, TC-020879 (step 2), TC-020879 (step 3), TC-020880, TC-020880 (step 2), TC-020880 (step 3), TC-020881, TC-020881 (step 2), TC-020882, TC-020882 (step 2), TC-020883, TC-020884, TC-020884 (step 2), TC-020884 (step 3), TC-020885, TC-020885 (step 2), TC-020886, TC-020886 (step 2), TC-020887, TC-020889, TC-020889 (step 2), TC-020891, TC-020893, TC-020894, TC-020895, TC-020896, TC-020897, TC-020899, TC-020900, TC-020901, TC-020903, TC-020904, TC-020908, TC-020909, TC-020910, TC-020911, TC-020911 (step 2), TC-020912, TC-020912 (step 2), TC-020913, TC-020913 (step 2), TC-020913 (step 3), TC-020914, TC-020914 (step 2), TC-020914 (step 3), TC-020915, TC-020915 (step 2), TC-020916, TC-020916 (step 2), TC-020917, TC-020918, TC-020918 (step 2), TC-020918 (step 3), TC-020919, TC-020919 (step 2), TC-020920, TC-020920 (step 2), TC-020921, TC-020923, TC-020923 (step 2), TC-020924, TC-020925, TC-020927, TC-020960, TC-020962, TC-020963, TC-020964, TC-020966, TC-020967, TC-020971, TC-020972, TC-020973, TC-020974, TC-020975, TC-020975 (step 2), TC-020976, TC-020976 (step 2), TC-020977, TC-020977 (step 2), TC-020977 (step 3), TC-020978, TC-020978 (step 2), TC-020978 (step 3), TC-020979, TC-020979 (step 2), TC-020980, TC-020980 (step 2), TC-020981, TC-020982, TC-020982 (step 2), TC-020982 (step 3), TC-020983, TC-020983 (step 2), TC-020984, TC-020984 (step 2), TC-020985, TC-020987, TC-020987 (step 2), TC-020988, TC-020989, TC-020991, TC-020992, TC-020993, TC-020995, TC-020995 (step 2), TC-020996, TC-020997, TC-020998, TC-021002, TC-021003, TC-021004, TC-021017, TC-021018, TC-021020, TC-021021, TC-021022, TC-021026, TC-021027, TC-021028, TC-021029, TC-021030, TC-021032, TC-021033, TC-021034, TC-021038, TC-021039, TC-021040, TC-021065, TC-021066, TC-021068, TC-021069, TC-021070, TC-021074, TC-021075, TC-021076</td></tr></tbody></table>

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

**112 test cases · 161 test data files** (95 positive / 17 negative)<br>**DEV status of these test cases:** `pending_sme` 112 · `needs_client_input` 59 · `requires_review` 110<br>**Example:** **TC-020826**<br>**Test case IDs:** TC-020815..TC-020824, TC-020826..TC-020835, TC-020837, TC-020860, TC-020862..TC-020864, TC-020866..TC-020867, TC-020871..TC-020887, TC-020889, TC-020891, TC-020893..TC-020897, TC-020899..TC-020901, TC-020903..TC-020904, TC-020908..TC-020921, TC-020923..TC-020925, TC-020927, TC-020992..TC-020993, TC-020995..TC-020998, TC-021005..TC-021006, TC-021008..TC-021010, TC-021017..TC-021018, TC-021020..TC-021022, TC-021029..TC-021030, TC-021032..TC-021034, TC-021041..TC-021042, TC-021044..TC-021046, TC-021053..TC-021054, TC-021056..TC-021058, TC-021065..TC-021066, TC-021068..TC-021070, TC-021079..TC-021080<br>

<details><summary>All 112 test cases (ID - name)</summary>

• TC-020815 (BR77_TS1_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020816 (BR77_TS1_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020817 (BR77_TS1_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020818 (BR77_TS1_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020819 (BR77_TS1_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020820 (BR77_TS1_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020821 (BR77_TS1_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020822 (BR77_TS1_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020823 (BR77_TS1_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020824 (BR77_TS1_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• **TC-020826** (BR77_TS2_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020827 (BR77_TS2_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020828 (BR77_TS2_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020829 (BR77_TS2_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020830 (BR77_TS2_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020831 (BR77_TS2_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020832 (BR77_TS2_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020833 (BR77_TS2_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020834 (BR77_TS2_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020835 (BR77_TS2_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020837 (BR77_TS2_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020860 (BR77_TS5_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-020862 (BR77_TS5_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-020863 (BR77_TS5_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-020864 (BR77_TS5_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-020866 (BR77_TS5_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-020867 (BR77_TS5_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-020871 (BR77_TS5_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020872 (BR77_TS5_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-020873 (BR77_TS5_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-020874 (BR77_TS5_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-020875 (BR77_TS5_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-020876 (BR77_TS5_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020877 (BR77_TS5_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-020878 (BR77_TS5_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-020879 (BR77_TS5_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-020880 (BR77_TS5_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-020881 (BR77_TS5_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-020882 (BR77_TS5_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-020883 (BR77_TS5_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-020884 (BR77_TS5_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-020885 (BR77_TS5_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-020886 (BR77_TS5_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020887 (BR77_TS5_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-020889 (BR77_TS5_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-020891 (BR77_TS5_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-020893 (BR77_TS5_TC26) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-020894 (BR77_TS5_TC27) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020895 (BR77_TS5_TC28) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020896 (BR77_TS5_TC29) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020897 (BR77_TS6_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-020899 (BR77_TS6_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-020900 (BR77_TS6_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020901 (BR77_TS6_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-020903 (BR77_TS6_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020904 (BR77_TS6_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-020908 (BR77_TS6_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-020909 (BR77_TS6_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-020910 (BR77_TS6_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-020911 (BR77_TS6_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-020912 (BR77_TS6_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-020913 (BR77_TS6_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020914 (BR77_TS6_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020915 (BR77_TS6_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-020916 (BR77_TS6_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-020917 (BR77_TS6_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-020918 (BR77_TS6_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-020919 (BR77_TS6_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020920 (BR77_TS6_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020921 (BR77_TS6_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020923 (BR77_TS6_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-020924 (BR77_TS6_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020925 (BR77_TS6_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020927 (BR77_TS6_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020992 (BR77_TS9_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020993 (BR77_TS9_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020995 (BR77_TS9_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-020996 (BR77_TS10_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020997 (BR77_TS10_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020998 (BR77_TS10_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021005 (BR77_TS13_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-021006 (BR77_TS13_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021008 (BR77_TS14_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-021009 (BR77_TS14_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021010 (BR77_TS14_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021017 (BR77_TS17_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-021018 (BR77_TS17_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-021020 (BR77_TS18_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-021021 (BR77_TS18_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021022 (BR77_TS18_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021029 (BR77_TS21_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-021030 (BR77_TS21_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-021032 (BR77_TS22_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-021033 (BR77_TS22_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021034 (BR77_TS22_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021041 (BR77_TS25_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-021042 (BR77_TS25_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-021044 (BR77_TS26_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-021045 (BR77_TS26_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021046 (BR77_TS26_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-021053 (BR77_TS29_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-021054 (BR77_TS29_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-021056 (BR77_TS30_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-021057 (BR77_TS30_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021058 (BR77_TS30_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-021065 (BR77_TS33_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-021066 (BR77_TS33_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-021068 (BR77_TS34_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-021069 (BR77_TS34_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021070 (BR77_TS34_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021079 (BR77_TS29_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card Required field Terminal Identifier omitted → declined<br>• TC-021080 (BR77_TS33_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-020826** (BR77_TS2_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020826.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020826.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "671248634537626634757487",
      "CardDiscretionaryBlockData": "377188051885161513464397209286671211911100459033765",  // ❌ ACTUAL "377188051885161513464397209286671211911100459033765" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "61A1FEA002DA110FEB4447DAC70E3B02B436",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208261",
      "ApprovalNumber": "ZE6ID3",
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
          "VariableInformation": "911"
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `377188051885161513464397209286671211911100459033765` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-020826.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020826.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 161 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>008479205431018832837682439736129303226720739333417</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021066</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>015116995241361287584325613427872413887013597199815</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-020860, TC-020862, TC-020863, TC-020864, TC-020866, TC-020867, TC-020871, TC-020872, TC-020873, TC-020874, TC-020875, TC-020876, TC-020891, TC-020893</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>027483711962091052775065987283894456463989628499485</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020823, TC-020823 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>029993751654002940799973865686466204094695852834069</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020880, TC-020880 (step 2), TC-020880 (step 3)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>039119474020625880259799623440351570273268885106920</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020878, TC-020878 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>058265182593974172240022056387308008038904011932586</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020834, TC-020834 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>066599006819631251320637040306765009852072547603847</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020830, TC-020830 (step 2), TC-020830 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>066999777597111532173739188450334885223958576631256</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021054</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>080787859160410598855150280940337704293263411639523</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021029</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>094867409150984923582341849929298603958899315625994</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021009</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>095312116788076161874647626970397561061357560829040</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021042</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>096792753430709233890515200611556950358750705030335</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020911, TC-020911 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>109893823190411064952375655539079733288254474163566</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-020821, TC-020821 (step 2), TC-020821 (step 3), TC-020821 (step 4)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>112360922595773302691873061954710332986811966472753</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020835</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>132168078884760654075333438826898178231757759157447</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020877, TC-020877 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>181456154267911882567276885223137958836508895068830</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020889, TC-020889 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>181631742605848955510685979116314616529900466704233</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020920, TC-020920 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>192547996764790849640952391014184974511162782009234</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020820, TC-020820 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>202224822701091364625416558229410017000929277235480</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020992</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>209887559725118895055972974384233167921979780090659</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021005</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>213037068285990163213077879996083533989991015214589</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020885, TC-020885 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>257302589029362647006475144228543487615612528076626</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020829, TC-020829 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>280000713770386086428268614706490618645309801673817</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020993</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>286149682161610731376007928830683898323253754176957</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020833, TC-020833 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>309541365533218095525658669756183095624983954796643</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020884, TC-020884 (step 2), TC-020884 (step 3)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>319778913272850275633675181346426172730031973897972</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020896</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>321483295397563953157165378581246902675965221830331</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021030</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>329544320488531549829324368911167319755475166387134</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021069</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>329966728379830050583787719625953269402650853276712</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021056, TC-021058</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>346010209210122402243331495772349758977519473898953</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020995, TC-020995 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>355568056770757935816449780761356926792481980345213</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020815, TC-020816</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>377188051885161513464397209286671211911100459033765</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020826, TC-020827, TC-020837</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>391478835751984172090504627362309522602478779252640</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020895</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>426070085170532647401819211780771739813721808671703</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021065</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>434911769854373337740668662155406850991588798062926</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020883 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>465062630959982693839913613317460206530089764939177</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020996, TC-020998</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>474694505978578508759857371517169635190889554850989</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020914, TC-020914 (step 2), TC-020914 (step 3)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>524805020047702826336338321003490282766047844990087</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020913, TC-020913 (step 2), TC-020913 (step 3)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>539079296551040226443516655301544211367081860895314</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020919, TC-020919 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>554760848918026112276894390516349796960105163291043</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021044, TC-021046</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>555055807465655400809737689245202373949932487840666</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020828, TC-020828 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>558755205038436480259075295131795514237868855420740</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020881, TC-020881 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>558970971778129744693151858782947885957081349753457</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020831, TC-020831 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>581004632299650522043097455720530101296594982541962</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021045</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>587008170744153415100650818130328268070755042051548</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021020, TC-021022</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>611334532617674110991054285287276897194478166937374</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020917</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>613119776311346650561587504784672006557343568326067</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-020832, TC-020832 (step 2), TC-020832 (step 3), TC-020832 (step 4)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>617477843200027352002339272995230158168968647381216</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020887</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>631079152491077673364033003996023016920542321769131</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020916, TC-020916 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>657110927136682751562594452010233637896656199144196</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021018</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>657482961498795553253080197083608729185393270256017</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020882, TC-020882 (step 2)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>713135423311545790460577849658101139504056883231698</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-020897, TC-020899, TC-020900, TC-020901, TC-020903, TC-020904, TC-020908, TC-020909, TC-020910, TC-020924, TC-020925, TC-020927</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>717184546482729119764270207005561447153145659104748</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021006</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>725095373944966425892648411845068033840723396795141</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021021</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>733410035839529860970214619678304127125143949482688</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020915, TC-020915 (step 2)</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>739299261471135968483718781330997390951505242217026</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021053</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>756145153588815260357933491096488309401643435221211</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021068, TC-021070</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>763181653318655621768682361464001657585403747723667</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021033</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>772181649340637693733890665800016886061302736340878</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021057</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>777475579053188120350422014696550853546673087337158</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020894</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>777708900163826396268165117806421554503013600746542</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020817, TC-020817 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>797998342861740891330163527278438324469715401213233</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021008, TC-021010</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>801370733525372038483371038924751845665569739829432</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020883</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>803353169097430384360051466147304370078033535519056</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020822, TC-020822 (step 2)</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>808791137175561837471462053388828094287189950232770</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020918, TC-020918 (step 2), TC-020918 (step 3)</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>817469231890293156389808676524735693011086337619107</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020819, TC-020819 (step 2), TC-020819 (step 3)</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>834832788158252413030775787545221996240515685763728</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021017</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>841364407807682847096539673963133012528466359811413</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020818, TC-020818 (step 2)</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>843434340720863390251528966156940526364757216909004</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020824</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>853066992689006453652422200530215758437273421122951</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020997</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>871639485073695305217993706584962605991215880364769</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020921</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>893465119354970655524162920063768376491831440380964</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021032, TC-021034</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>906806157751369742298432368829375604638969780340302</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021080</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>959316367212176682645662949454743776226137745533281</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020923, TC-020923 (step 2)</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>963457119922054429543180743658622799769855284173277</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021041</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>964846877845451727461118418548062293522051066289940</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-020879, TC-020879 (step 2), TC-020879 (step 3)</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>971359407629771580226777197173580453265196308458536</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021079</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>976681004676973906617019136428747777601750371626241</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-020917 (step 2)</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>989789262455004369724580564359054604222749167267754</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020886, TC-020886 (step 2)</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>996218819095214199937378043122648744349654060410741</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-020912, TC-020912 (step 2)</td></tr></tbody></table>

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

**52 test cases · 52 test data files** (52 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 37 · `requires_review` 52<br>**Example:** **TC-020822**<br>**Test case IDs:** TC-020822..TC-020824, TC-020833..TC-020835, TC-020845..TC-020847, TC-020856..TC-020858, TC-020885..TC-020887, TC-020919..TC-020921, TC-020951..TC-020953, TC-020983..TC-020985, TC-020993, TC-020997, TC-021000, TC-021003, TC-021006, TC-021009, TC-021012, TC-021015, TC-021018, TC-021021, TC-021024, TC-021027, TC-021030, TC-021033, TC-021036, TC-021039, TC-021042, TC-021045, TC-021048, TC-021051, TC-021054, TC-021057, TC-021060, TC-021063, TC-021066, TC-021069, TC-021072, TC-021075<br>

<details><summary>All 52 test cases (ID - name)</summary>

• **TC-020822** (BR77_TS1_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020823 (BR77_TS1_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020824 (BR77_TS1_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020833 (BR77_TS2_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020834 (BR77_TS2_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020835 (BR77_TS2_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020845 (BR77_TS3_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020846 (BR77_TS3_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020847 (BR77_TS3_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020856 (BR77_TS4_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020857 (BR77_TS4_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020858 (BR77_TS4_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020885 (BR77_TS5_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-020886 (BR77_TS5_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020887 (BR77_TS5_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-020919 (BR77_TS6_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020920 (BR77_TS6_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020921 (BR77_TS6_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020951 (BR77_TS7_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020952 (BR77_TS7_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020953 (BR77_TS7_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020983 (BR77_TS8_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020984 (BR77_TS8_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020985 (BR77_TS8_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020993 (BR77_TS9_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020997 (BR77_TS10_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021000 (BR77_TS11_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021003 (BR77_TS12_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021006 (BR77_TS13_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021009 (BR77_TS14_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021012 (BR77_TS15_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021015 (BR77_TS16_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021018 (BR77_TS17_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-021021 (BR77_TS18_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021024 (BR77_TS19_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021027 (BR77_TS20_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021030 (BR77_TS21_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-021033 (BR77_TS22_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021036 (BR77_TS23_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021039 (BR77_TS24_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021042 (BR77_TS25_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-021045 (BR77_TS26_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021048 (BR77_TS27_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021051 (BR77_TS28_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021054 (BR77_TS29_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-021057 (BR77_TS30_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021060 (BR77_TS31_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021063 (BR77_TS32_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021066 (BR77_TS33_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-021069 (BR77_TS34_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021072 (BR77_TS35_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021075 (BR77_TS36_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-020822** (BR77_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020822.step1.purchase.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020822.step1.purchase.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "906768668345685321938622",
      "CardDiscretionaryBlockData": "803353169097430384360051466147304370078033535519056",
      "EncryptedPINBlockData": "DF5EB067D023931A004A50D495197D32E852",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208221",
      "ApprovalNumber": "0UQRS5",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-020822.step2.reversal.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020822.step2.reversal.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "906768668345685321938622",
      "CardDiscretionaryBlockData": "803353169097430384360051466147304370078033535519056",
      "EncryptedPINBlockData": "6271A23F1EE5DC7D4ADA19DACB4B3B46CDCE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208221",
      "ApprovalNumber": "EWP5MP",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-020822.step3.totals.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020822.step3.totals.json>))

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
      "HardwareVersion": "56K311NQ",
      "SoftwareVersion": "GI3A6B66",
      "FirmwareVersion": "PALHWYOX",
      "SequenceNumber": "208222",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-020822.step3.totals.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020822.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 52 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>52</td><td>TC-020822 (step 3), TC-020823 (step 3), TC-020824 (step 2), TC-020833 (step 3), TC-020834 (step 3), TC-020835 (step 2), TC-020845 (step 3), TC-020846 (step 3), TC-020847 (step 2), TC-020856 (step 3), TC-020857 (step 3), TC-020858 (step 2), TC-020885 (step 3), TC-020886 (step 3), TC-020887 (step 2), TC-020919 (step 3), TC-020920 (step 3), TC-020921 (step 2), TC-020951 (step 3), TC-020952 (step 3), TC-020953 (step 2), TC-020983 (step 3), TC-020984 (step 3), TC-020985 (step 2), TC-020993 (step 2), TC-020997 (step 2), TC-021000 (step 2), TC-021003 (step 2), TC-021006 (step 2), TC-021009 (step 2), TC-021012 (step 2), TC-021015 (step 2), TC-021018 (step 2), TC-021021 (step 2), TC-021024 (step 2), TC-021027 (step 2), TC-021030 (step 2), TC-021033 (step 2), TC-021036 (step 2), TC-021039 (step 2), TC-021042 (step 2), TC-021045 (step 2), TC-021048 (step 2), TC-021051 (step 2), TC-021054 (step 2), TC-021057 (step 2), TC-021060 (step 2), TC-021063 (step 2), TC-021066 (step 2), TC-021069 (step 2), TC-021072 (step 2), TC-021075 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 4: Approval Number sent on an original purchase request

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

**44 test cases · 48 test data files** (41 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 44 · `needs_client_input` 19 · `requires_review` 44<br>**Example:** **TC-020815**<br>**Test case IDs:** TC-020815..TC-020824, TC-020826..TC-020835, TC-020837..TC-020859, TC-020894<br>

<details><summary>All 44 test cases (ID - name)</summary>

• **TC-020815** (BR77_TS1_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-020816 (BR77_TS1_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-020817 (BR77_TS1_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020818 (BR77_TS1_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-020819 (BR77_TS1_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-020820 (BR77_TS1_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-020821 (BR77_TS1_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-020822 (BR77_TS1_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020823 (BR77_TS1_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020824 (BR77_TS1_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020826 (BR77_TS2_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020827 (BR77_TS2_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020828 (BR77_TS2_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020829 (BR77_TS2_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020830 (BR77_TS2_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020831 (BR77_TS2_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020832 (BR77_TS2_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020833 (BR77_TS2_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020834 (BR77_TS2_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020835 (BR77_TS2_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020837 (BR77_TS2_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020838 (BR77_TS3_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020839 (BR77_TS3_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020840 (BR77_TS3_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020841 (BR77_TS3_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020842 (BR77_TS3_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020843 (BR77_TS3_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020844 (BR77_TS3_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020845 (BR77_TS3_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020846 (BR77_TS3_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020847 (BR77_TS3_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020848 (BR77_TS3_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020849 (BR77_TS4_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-020850 (BR77_TS4_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-020851 (BR77_TS4_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020852 (BR77_TS4_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-020853 (BR77_TS4_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-020854 (BR77_TS4_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-020855 (BR77_TS4_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-020856 (BR77_TS4_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020857 (BR77_TS4_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020858 (BR77_TS4_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020859 (BR77_TS4_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020894 (BR77_TS5_TC27) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-020815** (BR77_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-020815.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020815.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "937349805221910244872435",
      "CardDiscretionaryBlockData": "355568056770757935816449780761356926792481980345213",
      "EncryptedPINBlockData": "C34EE23DDD551FFD0A740E272FD7F0D28AC8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208151",
      "ApprovalNumber": "O0N8TU",  // ❌ ACTUAL "O0N8TU" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `O0N8TU` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-020815.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020815.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 48 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>048KRG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020820</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0UQRS5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020822</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>14NYY7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020819 (step 3)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>17EN3B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020817</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1LHIG1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020819</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>33LKEO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020835</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>35HWPP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020842 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4AOX0G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020857</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4ZI655</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020846</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5VMNOT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020831</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>734O40</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020832</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>88EMXN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020854</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9HCTBK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020830</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9QEDLL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020818</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AILIJ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020833</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AOE8CU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020843</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CN6K7X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020824</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CNX6NV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020856</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CQFHQP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020840</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DEWRSV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020841</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DHYIDA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020834</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EJUP0E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020852</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FWRCMO</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-020838, TC-020839, TC-020848</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FYLUZ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020855</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IV86FJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020829</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KHRBXQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020828</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KLGN9T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020847</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MIAX4O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020842</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O0N8TU</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-020815, TC-020816</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O4PU7Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020844</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OM9VP4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020823</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PEBWOX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020853</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>STMXH3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020845</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SU8K6G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020858</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TLSNAN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020851</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VK36XX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020821</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W6I7LB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020830 (step 3)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X4JQHS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020853 (step 3)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YNOHG8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-020894</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YOVRIC</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-020849, TC-020850, TC-020859</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZE6ID3</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-020826, TC-020827, TC-020837</td></tr></tbody></table>

</details>

---

## Defect 5: Card Label is not a listed code of four characters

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-020886**<br>**Test case IDs:** TC-020886, TC-020920, TC-020952, TC-020984, TC-021006, TC-021009, TC-021012, TC-021015<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-020886** (BR77_TS5_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020920 (BR77_TS6_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020952 (BR77_TS7_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020984 (BR77_TS8_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021006 (BR77_TS13_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021009 (BR77_TS14_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021012 (BR77_TS15_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021015 (BR77_TS16_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-020886** (BR77_TS5_TC22) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-020886.step1.auth-only.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020886.step1.auth-only.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "358924255903871111069593",
      "CardDiscretionaryBlockData": "989789262455004369724580564359054604222749167267754",
      "EncryptedPINBlockData": "A27777E85B573889843C5EF13DE84D3BC1CE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208861",
      "ApprovalNumber": "ST0KMB",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-020886.step2.completion.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020886.step2.completion.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "358924255903871111069593",
      "CardDiscretionaryBlockData": "989789262455004369724580564359054604222749167267754",
      "EncryptedPINBlockData": "EB77055034E3372F26FD4BC58C39FF36A259",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208861",
      "ApprovalNumber": "I27U4H",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-020886.step3.totals.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020886.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "C2EQF52B",
      "SoftwareVersion": "E5EV65P5",
      "FirmwareVersion": "GEMYSJTK",
      "SequenceNumber": "208862",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "1390",  // ❌ ACTUAL "1390" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `1390` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '1390' is not a Card Label code<br><br>**Check by hand:** [TD-TC-020886.step3.totals.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020886.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0520</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-021009 (step 2)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0837</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-020984 (step 3)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1390</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-020886 (step 3)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>3761</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-021012 (step 2)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5647</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-021006 (step 2)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>7481</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-021015 (step 2)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>7798</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-020952 (step 3)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8735</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-020920 (step 3)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020893**<br>**Test case IDs:** TC-020893, TC-020927, TC-020959, TC-020991<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020893** (BR77_TS5_TC26) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-020927 (BR77_TS6_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020959 (BR77_TS7_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020991 (BR77_TS8_TC26) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-020893** (BR77_TS5_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-020893.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020893.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "342845999718266495124621",
      "CardDiscretionaryBlockData": "015116995241361287584325613427872413887013597199815",
      "EncryptedPINBlockData": "34623B6D1A61817A44B09452562E34EC6906",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208931",
      "ApprovalNumber": "YNOHG8",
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
          "VariableInformation": "7232"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-020893.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020893.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-020893, TC-020927, TC-020959, TC-020991</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-020974**<br>**Test case IDs:** TC-020974<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020974** (BR77_TS8_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-020974** (BR77_TS8_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-020974.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020974.json>))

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
        "TransactionType": "3",
        "CardType": "079"
      },
      "AccountNumber": "068567470597205119075728",
      "CardDiscretionaryBlockData": "030868057982947630411286325973079941323582429945177",
      "EncryptedPINBlockData": "080019ED1CBE665BB3AD0A32CF0A21AA4C8E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "209741",
      "ApprovalNumber": "W85AOE",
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
      "TokenPANSuffix": "8790",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-020974.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020974.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-020974</td></tr></tbody></table>

</details>

---

## Defect 8: Transaction type not supported for stored value card processing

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-020894**<br>**Test case IDs:** TC-020894..TC-020896<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-020894** (BR77_TS5_TC27) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020895 (BR77_TS5_TC28) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020896 (BR77_TS5_TC29) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-014` · High

</td>
<td align="left" valign="top">

**Test cases for stored value card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for stored value card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Stored value test cases use Mail/Phone (6/B) and Account Verification (A, listed only for InComm), which 10.7.3 (p.128) does not list.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following point-of-sale transactions are supported for SVC processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following customer-activated transactions are supported for SVC processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)

</td>
<td align="left" valign="top">

**Worked example - TC-020894** (BR77_TS5_TC27) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for stored value card processing  [D-PRG-014]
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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-020894.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020894.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "715228883176503122493344",
      "CardDiscretionaryBlockData": "777475579053188120350422014696550853546673087337158",
      "EncryptedPINBlockData": "6E6E249B7E1567FF8773B694A40B3D9E5457",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208941",
      "ApprovalNumber": "YNOHG8",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for stored value card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.128](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-014 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-020894</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-020896</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-020895</td></tr></tbody></table>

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

**189 test cases · 214 test data files** (155 positive / 34 negative)<br>**DEV status of these test cases:** `pending_sme` 189 · `needs_client_input` 130 · `requires_review` 189<br>**Example:** **TC-020860**<br>**Test case IDs:** TC-020817, TC-020822, TC-020828, TC-020833, TC-020840, TC-020845, TC-020851, TC-020856, TC-020860, TC-020862..TC-020864, TC-020866..TC-020867, TC-020871..TC-020887, TC-020889, TC-020891, TC-020893..TC-020897, TC-020899..TC-020901, TC-020903..TC-020904, TC-020908..TC-020921, TC-020923..TC-020925, TC-020927..TC-020928, TC-020930..TC-020932, TC-020934..TC-020935, TC-020939..TC-020953, TC-020955..TC-020957, TC-020959..TC-020960, TC-020962..TC-020964, TC-020966..TC-020967, TC-020971..TC-020985, TC-020987..TC-020989, TC-020991..TC-020993, TC-020995..TC-021006, TC-021008..TC-021018, TC-021020..TC-021030, TC-021032..TC-021042, TC-021044..TC-021054, TC-021056..TC-021066, TC-021068..TC-021076<br>

<details><summary>All 189 test cases (ID - name)</summary>

• TC-020817 (BR77_TS1_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-020822 (BR77_TS1_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-020828 (BR77_TS2_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020833 (BR77_TS2_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020840 (BR77_TS3_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020845 (BR77_TS3_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020851 (BR77_TS4_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-020856 (BR77_TS4_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-020860** (BR77_TS5_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-020862 (BR77_TS5_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-020863 (BR77_TS5_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-020864 (BR77_TS5_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-020866 (BR77_TS5_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-020867 (BR77_TS5_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-020871 (BR77_TS5_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-020872 (BR77_TS5_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-020873 (BR77_TS5_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-020874 (BR77_TS5_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-020875 (BR77_TS5_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-020876 (BR77_TS5_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-020877 (BR77_TS5_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-020878 (BR77_TS5_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-020879 (BR77_TS5_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-020880 (BR77_TS5_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-020881 (BR77_TS5_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-020882 (BR77_TS5_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-020883 (BR77_TS5_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-020884 (BR77_TS5_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-020885 (BR77_TS5_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-020886 (BR77_TS5_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-020887 (BR77_TS5_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-020889 (BR77_TS5_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-020891 (BR77_TS5_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-020893 (BR77_TS5_TC26) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-020894 (BR77_TS5_TC27) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-020895 (BR77_TS5_TC28) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-020896 (BR77_TS5_TC29) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-020897 (BR77_TS6_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-020899 (BR77_TS6_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-020900 (BR77_TS6_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020901 (BR77_TS6_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-020903 (BR77_TS6_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020904 (BR77_TS6_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-020908 (BR77_TS6_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-020909 (BR77_TS6_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-020910 (BR77_TS6_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-020911 (BR77_TS6_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-020912 (BR77_TS6_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-020913 (BR77_TS6_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020914 (BR77_TS6_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020915 (BR77_TS6_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-020916 (BR77_TS6_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-020917 (BR77_TS6_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-020918 (BR77_TS6_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-020919 (BR77_TS6_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020920 (BR77_TS6_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020921 (BR77_TS6_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020923 (BR77_TS6_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-020924 (BR77_TS6_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020925 (BR77_TS6_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020927 (BR77_TS6_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020928 (BR77_TS7_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-020930 (BR77_TS7_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-020931 (BR77_TS7_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020932 (BR77_TS7_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-020934 (BR77_TS7_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020935 (BR77_TS7_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-020939 (BR77_TS7_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-020940 (BR77_TS7_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-020941 (BR77_TS7_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-020942 (BR77_TS7_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-020943 (BR77_TS7_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-020944 (BR77_TS7_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-020945 (BR77_TS7_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020946 (BR77_TS7_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020947 (BR77_TS7_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-020948 (BR77_TS7_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-020949 (BR77_TS7_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-020950 (BR77_TS7_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-020951 (BR77_TS7_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020952 (BR77_TS7_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020953 (BR77_TS7_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020955 (BR77_TS7_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-020956 (BR77_TS7_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020957 (BR77_TS7_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020959 (BR77_TS7_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020960 (BR77_TS8_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-020962 (BR77_TS8_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-020963 (BR77_TS8_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-020964 (BR77_TS8_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-020966 (BR77_TS8_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020967 (BR77_TS8_TC7) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-020971 (BR77_TS8_TC8) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-020972 (BR77_TS8_TC9) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-020973 (BR77_TS8_TC10) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-020974 (BR77_TS8_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-020975 (BR77_TS8_TC12) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-020976 (BR77_TS8_TC13) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-020977 (BR77_TS8_TC14) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020978 (BR77_TS8_TC15) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-020979 (BR77_TS8_TC16) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-020980 (BR77_TS8_TC17) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-020981 (BR77_TS8_TC18) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-020982 (BR77_TS8_TC19) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-020983 (BR77_TS8_TC20) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020984 (BR77_TS8_TC21) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020985 (BR77_TS8_TC22) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020987 (BR77_TS8_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-020988 (BR77_TS8_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020989 (BR77_TS8_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020991 (BR77_TS8_TC26) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-020992 (BR77_TS9_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-020993 (BR77_TS9_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-020995 (BR77_TS9_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-020996 (BR77_TS10_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-020997 (BR77_TS10_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-020998 (BR77_TS10_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-020999 (BR77_TS11_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021000 (BR77_TS11_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021001 (BR77_TS11_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021002 (BR77_TS12_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021003 (BR77_TS12_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021004 (BR77_TS12_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021005 (BR77_TS13_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-021006 (BR77_TS13_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-021008 (BR77_TS14_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-021009 (BR77_TS14_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021010 (BR77_TS14_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021011 (BR77_TS15_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-021012 (BR77_TS15_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021013 (BR77_TS15_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021014 (BR77_TS16_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-021015 (BR77_TS16_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021016 (BR77_TS16_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-021017 (BR77_TS17_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-021018 (BR77_TS17_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-021020 (BR77_TS18_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-021021 (BR77_TS18_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021022 (BR77_TS18_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021023 (BR77_TS19_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-021024 (BR77_TS19_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021025 (BR77_TS19_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021026 (BR77_TS20_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-021027 (BR77_TS20_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021028 (BR77_TS20_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021029 (BR77_TS21_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-021030 (BR77_TS21_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-021032 (BR77_TS22_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-021033 (BR77_TS22_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021034 (BR77_TS22_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021035 (BR77_TS23_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-021036 (BR77_TS23_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021037 (BR77_TS23_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021038 (BR77_TS24_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-021039 (BR77_TS24_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021040 (BR77_TS24_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021041 (BR77_TS25_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-021042 (BR77_TS25_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-021044 (BR77_TS26_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-021045 (BR77_TS26_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021046 (BR77_TS26_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-021047 (BR77_TS27_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-021048 (BR77_TS27_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021049 (BR77_TS27_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-021050 (BR77_TS28_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-021051 (BR77_TS28_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021052 (BR77_TS28_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-021053 (BR77_TS29_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-021054 (BR77_TS29_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-021056 (BR77_TS30_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-021057 (BR77_TS30_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021058 (BR77_TS30_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-021059 (BR77_TS31_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-021060 (BR77_TS31_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021061 (BR77_TS31_TC4) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-021062 (BR77_TS32_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-021063 (BR77_TS32_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021064 (BR77_TS32_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-021065 (BR77_TS33_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-021066 (BR77_TS33_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-021068 (BR77_TS34_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-021069 (BR77_TS34_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021070 (BR77_TS34_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021071 (BR77_TS35_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-021072 (BR77_TS35_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021073 (BR77_TS35_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021074 (BR77_TS36_TC1) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-021075 (BR77_TS36_TC2) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021076 (BR77_TS36_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-020860** (BR77_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-020860.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020860.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "342845999718266495124621",
      "CardDiscretionaryBlockData": "015116995241361287584325613427872413887013597199815",
      "EncryptedPINBlockData": "34623B6D1A61817A44B09452562E34EC6906",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208601",
      "ApprovalNumber": "YNOHG8",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-020860.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020860.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 214 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>214</td><td>TC-020817 (step 2), TC-020822 (step 2), TC-020828 (step 2), TC-020833 (step 2), TC-020840 (step 2), TC-020845 (step 2), TC-020851 (step 2), TC-020856 (step 2), TC-020860, TC-020862, TC-020863, TC-020864, TC-020866, TC-020867, TC-020871, TC-020872, TC-020873, TC-020874, TC-020875, TC-020876, TC-020877, TC-020877 (step 2), TC-020878, TC-020879, TC-020879 (step 3), TC-020880, TC-020881, TC-020882, TC-020883, TC-020883 (step 2), TC-020884, TC-020884 (step 2), TC-020884 (step 3), TC-020885, TC-020885 (step 2), TC-020886, TC-020887, TC-020889, TC-020891, TC-020893, TC-020894, TC-020895, TC-020896, TC-020897, TC-020899, TC-020900, TC-020901, TC-020903, TC-020904, TC-020908, TC-020909, TC-020910, TC-020911, TC-020911 (step 2), TC-020912, TC-020913, TC-020913 (step 3), TC-020914, TC-020915, TC-020916, TC-020917, TC-020917 (step 2), TC-020918, TC-020918 (step 2), TC-020918 (step 3), TC-020919, TC-020919 (step 2), TC-020920, TC-020921, TC-020923, TC-020924, TC-020925, TC-020927, TC-020928, TC-020930, TC-020931, TC-020932, TC-020934, TC-020935, TC-020939, TC-020940, TC-020941, TC-020942, TC-020943, TC-020943 (step 2), TC-020944, TC-020945, TC-020945 (step 3), TC-020946, TC-020947, TC-020948, TC-020949, TC-020949 (step 2), TC-020950, TC-020950 (step 2), TC-020950 (step 3), TC-020951, TC-020951 (step 2), TC-020952, TC-020953, TC-020955, TC-020956, TC-020957, TC-020959, TC-020960, TC-020962, TC-020963, TC-020964, TC-020966, TC-020967, TC-020971, TC-020972, TC-020973, TC-020974, TC-020975, TC-020975 (step 2), TC-020976, TC-020977, TC-020977 (step 3), TC-020978, TC-020979, TC-020980, TC-020981, TC-020981 (step 2), TC-020982, TC-020982 (step 2), TC-020982 (step 3), TC-020983, TC-020983 (step 2), TC-020984, TC-020985, TC-020987, TC-020988, TC-020989, TC-020991, TC-020992, TC-020993, TC-020995, TC-020995 (step 2), TC-020996, TC-020997, TC-020998, TC-020999, TC-021000, TC-021001, TC-021002, TC-021003, TC-021004, TC-021005, TC-021006, TC-021008, TC-021009, TC-021010, TC-021011, TC-021012, TC-021013, TC-021014, TC-021015, TC-021016, TC-021017, TC-021018, TC-021020, TC-021021, TC-021022, TC-021023, TC-021024, TC-021025, TC-021026, TC-021027, TC-021028, TC-021029, TC-021030, TC-021032, TC-021033, TC-021034, TC-021035, TC-021036, TC-021037, TC-021038, TC-021039, TC-021040, TC-021041, TC-021042, TC-021044, TC-021045, TC-021046, TC-021047, TC-021048, TC-021049, TC-021050, TC-021051, TC-021052, TC-021053, TC-021054, TC-021056, TC-021057, TC-021058, TC-021059, TC-021060, TC-021061, TC-021062, TC-021063, TC-021064, TC-021065, TC-021066, TC-021068, TC-021069, TC-021070, TC-021071, TC-021072, TC-021073, TC-021074, TC-021075, TC-021076</td></tr></tbody></table>

</details>

---

## Defect 10: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-020866**<br>**Test case IDs:** TC-020866, TC-020903, TC-020934, TC-020966<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020866** (BR77_TS5_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-020903 (BR77_TS6_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020934 (BR77_TS7_TC5) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-020966 (BR77_TS8_TC6) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-020866** (BR77_TS5_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-020866.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020866.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "342845999718266495124621",
      "CardDiscretionaryBlockData": "015116995241361287584325613427872413887013597199815",
      "EncryptedPINBlockData": "34623B6D1A61817A44B09452562E34EC6906",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208661",
      "ApprovalNumber": "YNOHG8",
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
          "VariableInformation": "94609298"  // ❌ ACTUAL "94609298" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `94609298` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '94609298' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-020866.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020866.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>01840174</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020966</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>57504151</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020903</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>92798552</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020934</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>94609298</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-020866</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-020891**<br>**Test case IDs:** TC-020891, TC-020925, TC-020957, TC-020989<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-020891** (BR77_TS5_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-020925 (BR77_TS6_TC23) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020957 (BR77_TS7_TC24) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-020989 (BR77_TS8_TC25) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-020891** (BR77_TS5_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-020891.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020891.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "342845999718266495124621",
      "CardDiscretionaryBlockData": "015116995241361287584325613427872413887013597199815",
      "EncryptedPINBlockData": "34623B6D1A61817A44B09452562E34EC6906",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "208911",
      "ApprovalNumber": "YNOHG8",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-020891.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020891.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-020891, TC-020925, TC-020957, TC-020989</td></tr></tbody></table>

</details>

---

## Defect 12: Token PAN Suffix is sent in the request although the authorizer returns it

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-020974**<br>**Test case IDs:** TC-020974<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020974** (BR77_TS8_TC11) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-020974** (BR77_TS8_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-020974.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020974.json>))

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
        "TransactionType": "3",
        "CardType": "079"
      },
      "AccountNumber": "068567470597205119075728",
      "CardDiscretionaryBlockData": "030868057982947630411286325973079941323582429945177",
      "EncryptedPINBlockData": "080019ED1CBE665BB3AD0A32CF0A21AA4C8E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "209741",
      "ApprovalNumber": "W85AOE",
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
      "TokenPANSuffix": "8790",  // ❌ ACTUAL "8790" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `8790` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-020974.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020974.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>8790</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-020974</td></tr></tbody></table>

</details>

---

## Defect 13: Step message label does not match the transaction actually sent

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-020995**<br>**Test case IDs:** TC-020995<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-020995** (BR77_TS9_TC3) - BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-020995** (BR77_TS9_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-020995.step1.return.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020995.step1.return.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "522168340884068576172677",
      "CardDiscretionaryBlockData": "346010209210122402243331495772349758977519473898953",
      "EncryptedPINBlockData": "1A19D26B2F9C5247050DDE8C3F1A41AEA666",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "209951",
      "ApprovalNumber": "4K4UFG",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-020995.step2.void-return.json](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_data/TD-TC-020995.step2.void-return.json>))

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
        "CardType": "079"
      },
      "AccountNumber": "522168340884068576172677",
      "CardDiscretionaryBlockData": "346010209210122402243331495772349758977519473898953",
      "EncryptedPINBlockData": "41349316BABDEF193D8C36FD0AA2B804D510",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "209951",
      "ApprovalNumber": "V01GMH",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/stored_value_systems_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-020995 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: intended violation of a negative test class<br>• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011713Z` · 2026-12-13 01:17 UTC
