# Full-run-11_Dec - esi_loyalty_canada_stored_value (BR24 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/esi_loyalty_canada_stored_value](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value>) - BR `esi_loyalty_canada_stored_value` (BR24 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value, build `full-atl105-8fd189e40c`), validated only from this run's own files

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
<tr><td>10</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>11</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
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

**224 test cases · 321 test data files** (187 positive / 37 negative)<br>**DEV status of these test cases:** `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224<br>**Example:** **TC-008686**<br>**Test case IDs:** TC-008686..TC-008695, TC-008697..TC-008706, TC-008708..TC-008731, TC-008733..TC-008735, TC-008737..TC-008738, TC-008742..TC-008758, TC-008760, TC-008762, TC-008764..TC-008768, TC-008770..TC-008772, TC-008774..TC-008775, TC-008779..TC-008792, TC-008794..TC-008796, TC-008798..TC-008799, TC-008801..TC-008803, TC-008805..TC-008806, TC-008810..TC-008824, TC-008826..TC-008828, TC-008830..TC-008831, TC-008833..TC-008835, TC-008837..TC-008838, TC-008842..TC-008856, TC-008858..TC-008860, TC-008862..TC-008864, TC-008866..TC-008877, TC-008879..TC-008889, TC-008891..TC-008901, TC-008903..TC-008913, TC-008915..TC-008925, TC-008927..TC-008937, TC-008939..TC-008947<br>

<details><summary>All 224 test cases (ID - name)</summary>

• **TC-008686** (BR24_TS1_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-008687 (BR24_TS1_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-008688 (BR24_TS1_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008689 (BR24_TS1_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-008690 (BR24_TS1_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-008691 (BR24_TS1_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-008692 (BR24_TS1_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-008693 (BR24_TS1_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008694 (BR24_TS1_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008695 (BR24_TS1_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008697 (BR24_TS2_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008698 (BR24_TS2_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008699 (BR24_TS2_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008700 (BR24_TS2_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008701 (BR24_TS2_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008702 (BR24_TS2_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008703 (BR24_TS2_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008704 (BR24_TS2_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008705 (BR24_TS2_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008706 (BR24_TS2_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008708 (BR24_TS2_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008709 (BR24_TS3_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008710 (BR24_TS3_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008711 (BR24_TS3_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008712 (BR24_TS3_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008713 (BR24_TS3_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008714 (BR24_TS3_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008715 (BR24_TS3_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008716 (BR24_TS3_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008717 (BR24_TS3_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008718 (BR24_TS3_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008719 (BR24_TS3_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008720 (BR24_TS4_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008721 (BR24_TS4_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008722 (BR24_TS4_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008723 (BR24_TS4_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008724 (BR24_TS4_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008725 (BR24_TS4_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008726 (BR24_TS4_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008727 (BR24_TS4_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008728 (BR24_TS4_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008729 (BR24_TS4_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008730 (BR24_TS4_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008731 (BR24_TS5_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-008733 (BR24_TS5_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-008734 (BR24_TS5_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-008735 (BR24_TS5_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-008737 (BR24_TS5_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-008738 (BR24_TS5_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-008742 (BR24_TS5_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-008743 (BR24_TS5_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-008744 (BR24_TS5_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-008745 (BR24_TS5_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-008746 (BR24_TS5_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-008747 (BR24_TS5_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-008748 (BR24_TS5_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-008749 (BR24_TS5_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-008750 (BR24_TS5_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008751 (BR24_TS5_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008752 (BR24_TS5_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-008753 (BR24_TS5_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-008754 (BR24_TS5_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-008755 (BR24_TS5_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-008756 (BR24_TS5_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-008757 (BR24_TS5_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008758 (BR24_TS5_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-008760 (BR24_TS5_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-008762 (BR24_TS5_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-008764 (BR24_TS5_TC26) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-008765 (BR24_TS5_TC27) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-008766 (BR24_TS5_TC28) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-008767 (BR24_TS5_TC29) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-008768 (BR24_TS6_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008770 (BR24_TS6_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008771 (BR24_TS6_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008772 (BR24_TS6_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008774 (BR24_TS6_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008775 (BR24_TS6_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008779 (BR24_TS6_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008780 (BR24_TS6_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008781 (BR24_TS6_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008782 (BR24_TS6_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008783 (BR24_TS6_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008784 (BR24_TS6_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008785 (BR24_TS6_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008786 (BR24_TS6_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008787 (BR24_TS6_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008788 (BR24_TS6_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008789 (BR24_TS6_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008790 (BR24_TS6_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008791 (BR24_TS6_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008792 (BR24_TS6_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008794 (BR24_TS6_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008795 (BR24_TS6_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008796 (BR24_TS6_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008798 (BR24_TS6_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008799 (BR24_TS7_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008801 (BR24_TS7_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008802 (BR24_TS7_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008803 (BR24_TS7_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008805 (BR24_TS7_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008806 (BR24_TS7_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008810 (BR24_TS7_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008811 (BR24_TS7_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008812 (BR24_TS7_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008813 (BR24_TS7_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-008814 (BR24_TS7_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008815 (BR24_TS7_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008816 (BR24_TS7_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008817 (BR24_TS7_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008818 (BR24_TS7_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008819 (BR24_TS7_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008820 (BR24_TS7_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008821 (BR24_TS7_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008822 (BR24_TS7_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008823 (BR24_TS7_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008824 (BR24_TS7_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008826 (BR24_TS7_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008827 (BR24_TS7_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008828 (BR24_TS7_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008830 (BR24_TS7_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008831 (BR24_TS8_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008833 (BR24_TS8_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008834 (BR24_TS8_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008835 (BR24_TS8_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008837 (BR24_TS8_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008838 (BR24_TS8_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008842 (BR24_TS8_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008843 (BR24_TS8_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008844 (BR24_TS8_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008845 (BR24_TS8_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-008846 (BR24_TS8_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008847 (BR24_TS8_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008848 (BR24_TS8_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008849 (BR24_TS8_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008850 (BR24_TS8_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008851 (BR24_TS8_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008852 (BR24_TS8_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008853 (BR24_TS8_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008854 (BR24_TS8_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008855 (BR24_TS8_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008856 (BR24_TS8_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008858 (BR24_TS8_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008859 (BR24_TS8_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008860 (BR24_TS8_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008862 (BR24_TS8_TC26) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008863 (BR24_TS9_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-008864 (BR24_TS9_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-008866 (BR24_TS9_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-008867 (BR24_TS10_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008868 (BR24_TS10_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008869 (BR24_TS10_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008870 (BR24_TS11_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008871 (BR24_TS11_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008872 (BR24_TS11_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008873 (BR24_TS12_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008874 (BR24_TS12_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008875 (BR24_TS12_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008876 (BR24_TS13_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-008877 (BR24_TS13_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008879 (BR24_TS14_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-008880 (BR24_TS14_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008881 (BR24_TS14_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008882 (BR24_TS15_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-008883 (BR24_TS15_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008884 (BR24_TS15_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008885 (BR24_TS16_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-008886 (BR24_TS16_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008887 (BR24_TS16_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008888 (BR24_TS17_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-008889 (BR24_TS17_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-008891 (BR24_TS18_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-008892 (BR24_TS18_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008893 (BR24_TS18_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008894 (BR24_TS19_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-008895 (BR24_TS19_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008896 (BR24_TS19_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008897 (BR24_TS20_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-008898 (BR24_TS20_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008899 (BR24_TS20_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008900 (BR24_TS21_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-008901 (BR24_TS21_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-008903 (BR24_TS22_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-008904 (BR24_TS22_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008905 (BR24_TS22_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008906 (BR24_TS23_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-008907 (BR24_TS23_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008908 (BR24_TS23_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008909 (BR24_TS24_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-008910 (BR24_TS24_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008911 (BR24_TS24_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008912 (BR24_TS25_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-008913 (BR24_TS25_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-008915 (BR24_TS26_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-008916 (BR24_TS26_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008917 (BR24_TS26_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008918 (BR24_TS27_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-008919 (BR24_TS27_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008920 (BR24_TS27_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008921 (BR24_TS28_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-008922 (BR24_TS28_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008923 (BR24_TS28_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008924 (BR24_TS29_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-008925 (BR24_TS29_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008927 (BR24_TS30_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-008928 (BR24_TS30_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008929 (BR24_TS30_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008930 (BR24_TS31_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-008931 (BR24_TS31_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008932 (BR24_TS31_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008933 (BR24_TS32_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-008934 (BR24_TS32_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008935 (BR24_TS32_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008936 (BR24_TS33_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-008937 (BR24_TS33_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008939 (BR24_TS34_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-008940 (BR24_TS34_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008941 (BR24_TS34_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008942 (BR24_TS35_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-008943 (BR24_TS35_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008944 (BR24_TS35_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008945 (BR24_TS36_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-008946 (BR24_TS36_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008947 (BR24_TS36_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-008686** (BR24_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008686.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008686.json>))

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
      "AccountNumber": "549806453373265388612393",
      "CardDiscretionaryBlockData": "003545187866315020491029012114430121959087052864872",
      "EncryptedPINBlockData": "8810932183C4021E96AAACE859A7F3F18273",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "086861",
      "ApprovalNumber": "6R83Y5",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-008686.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008686.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 321 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-008820 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>9</td><td>TC-008882, TC-008883, TC-008884, TC-008918, TC-008919, TC-008920, TC-008930, TC-008931, TC-008932</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>71</td><td>TC-008709, TC-008710, TC-008711, TC-008711 (step 2), TC-008712, TC-008712 (step 2), TC-008713, TC-008713 (step 2), TC-008713 (step 3), TC-008714, TC-008714 (step 2), TC-008715, TC-008715 (step 2), TC-008715 (step 3), TC-008715 (step 4), TC-008716, TC-008716 (step 2), TC-008717, TC-008717 (step 2), TC-008718, TC-008719, TC-008799, TC-008801, TC-008802, TC-008803, TC-008805, TC-008806, TC-008810, TC-008811, TC-008812, TC-008813, TC-008814, TC-008814 (step 2), TC-008815, TC-008815 (step 2), TC-008816, TC-008816 (step 2), TC-008816 (step 3), TC-008817, TC-008817 (step 2), TC-008817 (step 3), TC-008818, TC-008818 (step 2), TC-008819, TC-008819 (step 2), TC-008820, TC-008821, TC-008821 (step 2), TC-008821 (step 3), TC-008822, TC-008822 (step 2), TC-008823, TC-008823 (step 2), TC-008824, TC-008826, TC-008826 (step 2), TC-008827, TC-008828, TC-008830, TC-008870, TC-008871, TC-008872, TC-008894, TC-008895, TC-008896, TC-008906, TC-008907, TC-008908, TC-008942, TC-008943, TC-008944</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-008754 (step 2), TC-008788 (step 2), TC-008852 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>24</td><td>TC-008876, TC-008877, TC-008879, TC-008880, TC-008881, TC-008885, TC-008886, TC-008887, TC-008912, TC-008913, TC-008915, TC-008916, TC-008917, TC-008921, TC-008922, TC-008923, TC-008924, TC-008925, TC-008927, TC-008928, TC-008929, TC-008933, TC-008934, TC-008935</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>213</td><td>TC-008686, TC-008687, TC-008688, TC-008688 (step 2), TC-008689, TC-008689 (step 2), TC-008690, TC-008690 (step 2), TC-008690 (step 3), TC-008691, TC-008691 (step 2), TC-008692, TC-008692 (step 2), TC-008692 (step 3), TC-008692 (step 4), TC-008693, TC-008693 (step 2), TC-008694, TC-008694 (step 2), TC-008695, TC-008697, TC-008698, TC-008699, TC-008699 (step 2), TC-008700, TC-008700 (step 2), TC-008701, TC-008701 (step 2), TC-008701 (step 3), TC-008702, TC-008702 (step 2), TC-008703, TC-008703 (step 2), TC-008703 (step 3), TC-008703 (step 4), TC-008704, TC-008704 (step 2), TC-008705, TC-008705 (step 2), TC-008706, TC-008708, TC-008720, TC-008721, TC-008722, TC-008722 (step 2), TC-008723, TC-008723 (step 2), TC-008724, TC-008724 (step 2), TC-008724 (step 3), TC-008725, TC-008725 (step 2), TC-008726, TC-008726 (step 2), TC-008726 (step 3), TC-008726 (step 4), TC-008727, TC-008727 (step 2), TC-008728, TC-008728 (step 2), TC-008729, TC-008730, TC-008731, TC-008733, TC-008734, TC-008735, TC-008737, TC-008738, TC-008742, TC-008743, TC-008744, TC-008745, TC-008746, TC-008747, TC-008748, TC-008748 (step 2), TC-008749, TC-008749 (step 2), TC-008750, TC-008750 (step 2), TC-008750 (step 3), TC-008751, TC-008751 (step 2), TC-008751 (step 3), TC-008752, TC-008752 (step 2), TC-008753, TC-008753 (step 2), TC-008754, TC-008755, TC-008755 (step 2), TC-008755 (step 3), TC-008756, TC-008756 (step 2), TC-008757, TC-008757 (step 2), TC-008758, TC-008760, TC-008760 (step 2), TC-008762, TC-008764, TC-008765, TC-008766, TC-008767, TC-008768, TC-008770, TC-008771, TC-008772, TC-008774, TC-008775, TC-008779, TC-008780, TC-008781, TC-008782, TC-008782 (step 2), TC-008783, TC-008783 (step 2), TC-008784, TC-008784 (step 2), TC-008784 (step 3), TC-008785, TC-008785 (step 2), TC-008785 (step 3), TC-008786, TC-008786 (step 2), TC-008787, TC-008787 (step 2), TC-008788, TC-008789, TC-008789 (step 2), TC-008789 (step 3), TC-008790, TC-008790 (step 2), TC-008791, TC-008791 (step 2), TC-008792, TC-008794, TC-008794 (step 2), TC-008795, TC-008796, TC-008798, TC-008831, TC-008833, TC-008834, TC-008835, TC-008837, TC-008838, TC-008842, TC-008843, TC-008844, TC-008845, TC-008846, TC-008846 (step 2), TC-008847, TC-008847 (step 2), TC-008848, TC-008848 (step 2), TC-008848 (step 3), TC-008849, TC-008849 (step 2), TC-008849 (step 3), TC-008850, TC-008850 (step 2), TC-008851, TC-008851 (step 2), TC-008852, TC-008853, TC-008853 (step 2), TC-008853 (step 3), TC-008854, TC-008854 (step 2), TC-008855, TC-008855 (step 2), TC-008856, TC-008858, TC-008858 (step 2), TC-008859, TC-008860, TC-008862, TC-008863, TC-008864, TC-008866, TC-008866 (step 2), TC-008867, TC-008868, TC-008869, TC-008873, TC-008874, TC-008875, TC-008888, TC-008889, TC-008891, TC-008892, TC-008893, TC-008897, TC-008898, TC-008899, TC-008900, TC-008901, TC-008903, TC-008904, TC-008905, TC-008909, TC-008910, TC-008911, TC-008936, TC-008937, TC-008939, TC-008940, TC-008941, TC-008945, TC-008946, TC-008947</td></tr></tbody></table>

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

**112 test cases · 161 test data files** (95 positive / 17 negative)<br>**DEV status of these test cases:** `pending_sme` 112 · `needs_client_input` 59 · `requires_review` 110<br>**Example:** **TC-008697**<br>**Test case IDs:** TC-008686..TC-008695, TC-008697..TC-008706, TC-008708, TC-008731, TC-008733..TC-008735, TC-008737..TC-008738, TC-008742..TC-008758, TC-008760, TC-008762, TC-008764..TC-008768, TC-008770..TC-008772, TC-008774..TC-008775, TC-008779..TC-008792, TC-008794..TC-008796, TC-008798, TC-008863..TC-008864, TC-008866..TC-008869, TC-008876..TC-008877, TC-008879..TC-008881, TC-008888..TC-008889, TC-008891..TC-008893, TC-008900..TC-008901, TC-008903..TC-008905, TC-008912..TC-008913, TC-008915..TC-008917, TC-008924..TC-008925, TC-008927..TC-008929, TC-008936..TC-008937, TC-008939..TC-008941, TC-008950..TC-008951<br>

<details><summary>All 112 test cases (ID - name)</summary>

• TC-008686 (BR24_TS1_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-008687 (BR24_TS1_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-008688 (BR24_TS1_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008689 (BR24_TS1_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-008690 (BR24_TS1_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-008691 (BR24_TS1_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-008692 (BR24_TS1_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-008693 (BR24_TS1_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008694 (BR24_TS1_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008695 (BR24_TS1_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• **TC-008697** (BR24_TS2_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008698 (BR24_TS2_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008699 (BR24_TS2_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008700 (BR24_TS2_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008701 (BR24_TS2_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008702 (BR24_TS2_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008703 (BR24_TS2_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008704 (BR24_TS2_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008705 (BR24_TS2_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008706 (BR24_TS2_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008708 (BR24_TS2_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008731 (BR24_TS5_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-008733 (BR24_TS5_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-008734 (BR24_TS5_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-008735 (BR24_TS5_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-008737 (BR24_TS5_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-008738 (BR24_TS5_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-008742 (BR24_TS5_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-008743 (BR24_TS5_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-008744 (BR24_TS5_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-008745 (BR24_TS5_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-008746 (BR24_TS5_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-008747 (BR24_TS5_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-008748 (BR24_TS5_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-008749 (BR24_TS5_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-008750 (BR24_TS5_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008751 (BR24_TS5_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008752 (BR24_TS5_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-008753 (BR24_TS5_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-008754 (BR24_TS5_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-008755 (BR24_TS5_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-008756 (BR24_TS5_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-008757 (BR24_TS5_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008758 (BR24_TS5_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-008760 (BR24_TS5_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-008762 (BR24_TS5_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-008764 (BR24_TS5_TC26) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-008765 (BR24_TS5_TC27) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-008766 (BR24_TS5_TC28) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-008767 (BR24_TS5_TC29) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-008768 (BR24_TS6_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008770 (BR24_TS6_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008771 (BR24_TS6_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008772 (BR24_TS6_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008774 (BR24_TS6_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008775 (BR24_TS6_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008779 (BR24_TS6_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008780 (BR24_TS6_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008781 (BR24_TS6_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008782 (BR24_TS6_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008783 (BR24_TS6_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008784 (BR24_TS6_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008785 (BR24_TS6_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008786 (BR24_TS6_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008787 (BR24_TS6_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008788 (BR24_TS6_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008789 (BR24_TS6_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008790 (BR24_TS6_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008791 (BR24_TS6_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008792 (BR24_TS6_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008794 (BR24_TS6_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008795 (BR24_TS6_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008796 (BR24_TS6_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008798 (BR24_TS6_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008863 (BR24_TS9_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-008864 (BR24_TS9_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-008866 (BR24_TS9_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-008867 (BR24_TS10_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008868 (BR24_TS10_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008869 (BR24_TS10_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008876 (BR24_TS13_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-008877 (BR24_TS13_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008879 (BR24_TS14_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-008880 (BR24_TS14_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008881 (BR24_TS14_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008888 (BR24_TS17_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-008889 (BR24_TS17_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-008891 (BR24_TS18_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-008892 (BR24_TS18_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008893 (BR24_TS18_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008900 (BR24_TS21_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-008901 (BR24_TS21_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-008903 (BR24_TS22_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-008904 (BR24_TS22_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008905 (BR24_TS22_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008912 (BR24_TS25_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-008913 (BR24_TS25_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-008915 (BR24_TS26_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-008916 (BR24_TS26_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008917 (BR24_TS26_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008924 (BR24_TS29_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-008925 (BR24_TS29_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008927 (BR24_TS30_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-008928 (BR24_TS30_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008929 (BR24_TS30_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008936 (BR24_TS33_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-008937 (BR24_TS33_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008939 (BR24_TS34_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-008940 (BR24_TS34_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008941 (BR24_TS34_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008950 (BR24_TS29_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card Required field Terminal Identifier omitted → declined<br>• TC-008951 (BR24_TS33_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-008697** (BR24_TS2_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008697.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008697.json>))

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
      "AccountNumber": "996498862709206400268173",
      "CardDiscretionaryBlockData": "336851986618612507928523023124567321232529790989790",  // ❌ ACTUAL "336851986618612507928523023124567321232529790989790" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "3EADB26576CCC80B5908E70EFA47824C6A26",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "086971",
      "ApprovalNumber": "D4AFO0",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `336851986618612507928523023124567321232529790989790` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-008697.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008697.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 161 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>003545187866315020491029012114430121959087052864872</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008686, TC-008687</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>008426405908274490735917723638421905834637352514413</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008689, TC-008689 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>019628693725412949421529222183473375314940902808182</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008754 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>036111979592845176040433457792547501787419465696365</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008767</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>074774964914396457274904965823717878807277443619854</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008789, TC-008789 (step 2), TC-008789 (step 3)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>080069273454818809629257846266197818644520655199393</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008756, TC-008756 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>083561663812448973759361661037449980297315601589506</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008748, TC-008748 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>087866901688154217126237764117127627495137766358987</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008694, TC-008694 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>102894713758760962674606847542152319148791475688359</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008888</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>129999976529610212420787165988878258422550089180350</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008867, TC-008869</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>134503869407107682547768534604089923570507523860196</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008765</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>150783531513987705668687978919832484709474522300196</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008868</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>159360286938850126431052759596632518163925127669668</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008940</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>160259007152858318592143531829420402144477557794327</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008705, TC-008705 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>173348594280610608923415765705810601553750535773418</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008700, TC-008700 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>176144317253724231236847990319565708955295954063484</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-008731, TC-008733, TC-008734, TC-008735, TC-008737, TC-008738, TC-008742, TC-008743, TC-008744, TC-008745, TC-008746, TC-008747, TC-008762, TC-008764</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>211817136013257610167604484220374099342418472211332</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008782, TC-008782 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>214741069196026935486368455929627902192556725018327</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008913</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>242402940821030535676431068865140397961042077117927</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008766</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>244968542420890664259067353936209317870086894467845</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008912</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>288892677806697145606344277612707026746942101281548</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-008703, TC-008703 (step 2), TC-008703 (step 3), TC-008703 (step 4)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>289851419193952473743764518321757065316121016594573</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008760, TC-008760 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>291909128378467194290171736295758413457037490754990</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008936</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>313403458853641006410864819624017450190559647762023</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008892</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>333635104807461755569329878989985701296892506402322</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008788 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>336851986618612507928523023124567321232529790989790</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008697, TC-008698, TC-008708</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>357104757681279766636420953109604678292821963289013</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008939, TC-008941</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>358313220276572234133825469170188365779604022211375</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008702, TC-008702 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>376336210206702564888897770727504890196337376664890</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008750, TC-008750 (step 2), TC-008750 (step 3)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>378016877756813278799947453349020814662381995151727</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008866, TC-008866 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>410332205934612369016863002883997870900492407244834</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008751, TC-008751 (step 2), TC-008751 (step 3)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>429922127940703807965335736236407376234552329076427</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008891, TC-008893</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>454647995170965320704708948494375894137092126203205</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008788</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>456639706308209290219521722462302569506481149260884</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008792</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>466824670382051670103663522175313120048907675705840</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008693, TC-008693 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>468648899456300300678065535927690769999568974974785</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008790, TC-008790 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>470669373909084181112826607779522923195312131633715</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008877</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>499174257302178283378541670107443871139640074142370</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008701, TC-008701 (step 2), TC-008701 (step 3)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>504586497385010028377855773756666933363771527119893</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008928</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>536446688020901700463282863252109872097869079681411</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008880</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>543473230736084181310485160119893643380160597665348</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008915, TC-008917</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>552096727816910402275977913989221439096544834705542</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008749, TC-008749 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>556965571149069556336668894468293112065869810459185</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008787, TC-008787 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>562622200431232922056177894149241841502357928180313</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008794, TC-008794 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>565892157258657015122465251260117866399600854802169</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008903, TC-008905</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>593086247773063747659185071119626548562000213396137</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008927, TC-008929</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>596726085478747144178690552978516247260043837103988</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-008692, TC-008692 (step 2), TC-008692 (step 3), TC-008692 (step 4)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>616691208691525843236927197600403815080430935005297</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008876</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>622943990104971799821656756540777307656142624176631</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008784, TC-008784 (step 2), TC-008784 (step 3)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>634811361190623779228915310114593070078359429426249</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008937</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>643215859701710641308864843502930167054273198916623</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008752, TC-008752 (step 2)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>657744866861382235485812402820581674385166500429766</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008690, TC-008690 (step 2), TC-008690 (step 3)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>659809107479556643448274513176439471671624170748661</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008791, TC-008791 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>665651271429113668649505521772557781588519465656521</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008863</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>702473885439201117778536875867663148771412700790230</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008924</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>708779231568267573596297111588311018119705823413805</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008757, TC-008757 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>734739150378426869836998075444662928634674006146679</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008916</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>754768113369844477220466063615435838772350814357655</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008951</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>760064746462314915951198627730415496492905933013508</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008786, TC-008786 (step 2)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>762631803322267107839940388890757443052239276065088</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008691, TC-008691 (step 2)</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>763845038202385341301596788480892633046415772121114</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008695</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>768882175936789049232492082507884562533821076468246</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008925</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>773424493231352915987373967465683389356265304114599</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008879, TC-008881</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>775609044999783345394107615221270846569443399938449</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008783, TC-008783 (step 2)</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>786954769146982715293229345800114395002426136695806</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008706</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>790036064427932311888271302058685026607263093549816</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-008768, TC-008770, TC-008771, TC-008772, TC-008774, TC-008775, TC-008779, TC-008780, TC-008781, TC-008795, TC-008796, TC-008798</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>795975259664444825242792931281676783709028632081866</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008785, TC-008785 (step 2), TC-008785 (step 3)</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>798950313656054878998925004088040861172072589050783</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-008755, TC-008755 (step 2), TC-008755 (step 3)</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>805090008175065730351804499293043780154758336127746</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008900</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>812527010378056963830446241277051639031177952984816</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008901</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>812741253136236020238646448539196518936783971248057</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008699, TC-008699 (step 2)</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>872036167716906873988147900781260777455986439470613</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008889</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>886602826168279955706692195689592980196324965479646</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008950</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>896078151861855072172144886459333338483495139103125</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008864</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>923434317357931400282244561920773614562089671989595</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008904</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>958711877126809334482095358122436498983325300201004</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008754</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>960956360558193194144277470137036540380597822309339</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008688, TC-008688 (step 2)</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>970359614306334501839860993561257639449380644398939</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-008758</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>972527955442847666660150150135653750013613618204426</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008704, TC-008704 (step 2)</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>980617708121316146193552686551211228852775776543635</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-008753, TC-008753 (step 2)</td></tr></tbody></table>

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

**52 test cases · 52 test data files** (52 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 37 · `requires_review` 52<br>**Example:** **TC-008693**<br>**Test case IDs:** TC-008693..TC-008695, TC-008704..TC-008706, TC-008716..TC-008718, TC-008727..TC-008729, TC-008756..TC-008758, TC-008790..TC-008792, TC-008822..TC-008824, TC-008854..TC-008856, TC-008864, TC-008868, TC-008871, TC-008874, TC-008877, TC-008880, TC-008883, TC-008886, TC-008889, TC-008892, TC-008895, TC-008898, TC-008901, TC-008904, TC-008907, TC-008910, TC-008913, TC-008916, TC-008919, TC-008922, TC-008925, TC-008928, TC-008931, TC-008934, TC-008937, TC-008940, TC-008943, TC-008946<br>

<details><summary>All 52 test cases (ID - name)</summary>

• **TC-008693** (BR24_TS1_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008694 (BR24_TS1_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008695 (BR24_TS1_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008704 (BR24_TS2_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008705 (BR24_TS2_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008706 (BR24_TS2_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008716 (BR24_TS3_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008717 (BR24_TS3_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008718 (BR24_TS3_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008727 (BR24_TS4_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008728 (BR24_TS4_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008729 (BR24_TS4_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008756 (BR24_TS5_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-008757 (BR24_TS5_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008758 (BR24_TS5_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-008790 (BR24_TS6_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008791 (BR24_TS6_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008792 (BR24_TS6_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008822 (BR24_TS7_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008823 (BR24_TS7_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008824 (BR24_TS7_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008854 (BR24_TS8_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008855 (BR24_TS8_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008856 (BR24_TS8_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008864 (BR24_TS9_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-008868 (BR24_TS10_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008871 (BR24_TS11_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008874 (BR24_TS12_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008877 (BR24_TS13_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008880 (BR24_TS14_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008883 (BR24_TS15_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008886 (BR24_TS16_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008889 (BR24_TS17_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-008892 (BR24_TS18_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008895 (BR24_TS19_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008898 (BR24_TS20_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008901 (BR24_TS21_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-008904 (BR24_TS22_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008907 (BR24_TS23_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008910 (BR24_TS24_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008913 (BR24_TS25_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-008916 (BR24_TS26_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008919 (BR24_TS27_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008922 (BR24_TS28_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008925 (BR24_TS29_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008928 (BR24_TS30_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008931 (BR24_TS31_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008934 (BR24_TS32_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008937 (BR24_TS33_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008940 (BR24_TS34_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008943 (BR24_TS35_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008946 (BR24_TS36_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-008693** (BR24_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008693.step1.purchase.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008693.step1.purchase.json>))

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
      "AccountNumber": "832502200829937647036774",
      "CardDiscretionaryBlockData": "466824670382051670103663522175313120048907675705840",
      "EncryptedPINBlockData": "3FD6DBCD6E5D9C6F82E87070B83BB6472776",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "086931",
      "ApprovalNumber": "TLC9HG",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-008693.step2.reversal.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008693.step2.reversal.json>))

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
      "AccountNumber": "832502200829937647036774",
      "CardDiscretionaryBlockData": "466824670382051670103663522175313120048907675705840",
      "EncryptedPINBlockData": "7EEC1CC5707EA5CAFC0061D6BE401CC47AFA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "086931",
      "ApprovalNumber": "62UQOU",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-008693.step3.totals.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008693.step3.totals.json>))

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
      "HardwareVersion": "WGU23H6D",
      "SoftwareVersion": "EK5010IH",
      "FirmwareVersion": "SYZG9O7X",
      "SequenceNumber": "086932",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-008693.step3.totals.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008693.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 52 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>52</td><td>TC-008693 (step 3), TC-008694 (step 3), TC-008695 (step 2), TC-008704 (step 3), TC-008705 (step 3), TC-008706 (step 2), TC-008716 (step 3), TC-008717 (step 3), TC-008718 (step 2), TC-008727 (step 3), TC-008728 (step 3), TC-008729 (step 2), TC-008756 (step 3), TC-008757 (step 3), TC-008758 (step 2), TC-008790 (step 3), TC-008791 (step 3), TC-008792 (step 2), TC-008822 (step 3), TC-008823 (step 3), TC-008824 (step 2), TC-008854 (step 3), TC-008855 (step 3), TC-008856 (step 2), TC-008864 (step 2), TC-008868 (step 2), TC-008871 (step 2), TC-008874 (step 2), TC-008877 (step 2), TC-008880 (step 2), TC-008883 (step 2), TC-008886 (step 2), TC-008889 (step 2), TC-008892 (step 2), TC-008895 (step 2), TC-008898 (step 2), TC-008901 (step 2), TC-008904 (step 2), TC-008907 (step 2), TC-008910 (step 2), TC-008913 (step 2), TC-008916 (step 2), TC-008919 (step 2), TC-008922 (step 2), TC-008925 (step 2), TC-008928 (step 2), TC-008931 (step 2), TC-008934 (step 2), TC-008937 (step 2), TC-008940 (step 2), TC-008943 (step 2), TC-008946 (step 2)</td></tr></tbody></table>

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

**44 test cases · 48 test data files** (41 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 44 · `needs_client_input` 19 · `requires_review` 44<br>**Example:** **TC-008686**<br>**Test case IDs:** TC-008686..TC-008695, TC-008697..TC-008706, TC-008708..TC-008730, TC-008765<br>

<details><summary>All 44 test cases (ID - name)</summary>

• **TC-008686** (BR24_TS1_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-008687 (BR24_TS1_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-008688 (BR24_TS1_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008689 (BR24_TS1_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-008690 (BR24_TS1_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-008691 (BR24_TS1_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-008692 (BR24_TS1_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-008693 (BR24_TS1_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008694 (BR24_TS1_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008695 (BR24_TS1_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008697 (BR24_TS2_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008698 (BR24_TS2_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008699 (BR24_TS2_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008700 (BR24_TS2_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008701 (BR24_TS2_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008702 (BR24_TS2_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008703 (BR24_TS2_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008704 (BR24_TS2_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008705 (BR24_TS2_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008706 (BR24_TS2_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008708 (BR24_TS2_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008709 (BR24_TS3_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008710 (BR24_TS3_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008711 (BR24_TS3_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008712 (BR24_TS3_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008713 (BR24_TS3_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008714 (BR24_TS3_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008715 (BR24_TS3_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008716 (BR24_TS3_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008717 (BR24_TS3_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008718 (BR24_TS3_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008719 (BR24_TS3_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008720 (BR24_TS4_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008721 (BR24_TS4_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008722 (BR24_TS4_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008723 (BR24_TS4_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008724 (BR24_TS4_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008725 (BR24_TS4_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008726 (BR24_TS4_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008727 (BR24_TS4_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008728 (BR24_TS4_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008729 (BR24_TS4_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008730 (BR24_TS4_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008765 (BR24_TS5_TC27) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-008686** (BR24_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008686.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008686.json>))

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
      "AccountNumber": "549806453373265388612393",
      "CardDiscretionaryBlockData": "003545187866315020491029012114430121959087052864872",
      "EncryptedPINBlockData": "8810932183C4021E96AAACE859A7F3F18273",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "086861",
      "ApprovalNumber": "6R83Y5",  // ❌ ACTUAL "6R83Y5" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `6R83Y5` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-008686.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008686.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 48 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1LDV9G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008712</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1P2LTN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008690</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3BKI66</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008695</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>53V57Y</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008720, TC-008721, TC-008730</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>689XSN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008701</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6R83Y5</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-008686, TC-008687</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7CMO8P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008699</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B06GKD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008706</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BLIMOB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008692</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BROGYA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008689</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BTML14</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008717</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BZE1GH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008701 (step 3)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CJ7U1V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008716</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CV5P3X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008700</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D4AFO0</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008697, TC-008698, TC-008708</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DUJU4P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008694</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FZAQHD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008722</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GF6PH4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008715</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H7W6F2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008724</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IT7TY8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008703</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JFQZQ9</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008709, TC-008710, TC-008719</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KHPCIA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008729</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L5JYWT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008725</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M572TN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008713</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OAEYVE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008705</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OOH1AZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008765</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PBQGFU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008713 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QL35PY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008688</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RDGT54</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008714</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RF4FFO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008691</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SYC7IS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008704</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T5SUVK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008711</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TLC9HG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008693</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TT97V6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008718</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UTVPEK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008728</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V1G2X6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008726</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VDMJWG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008690 (step 3)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VP7Z0S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008723</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VZX0TC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008727</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X4Q01I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008724 (step 3)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X7WF28</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008702</td></tr></tbody></table>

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-008757**<br>**Test case IDs:** TC-008757, TC-008791, TC-008823, TC-008855, TC-008877, TC-008880, TC-008883, TC-008886<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-008757** (BR24_TS5_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008791 (BR24_TS6_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008823 (BR24_TS7_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008855 (BR24_TS8_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008877 (BR24_TS13_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008880 (BR24_TS14_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008883 (BR24_TS15_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008886 (BR24_TS16_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-008757** (BR24_TS5_TC22) · Positive · running_total<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008757.step1.auth-only.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008757.step1.auth-only.json>))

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
      "AccountNumber": "659050791888099456517452",
      "CardDiscretionaryBlockData": "708779231568267573596297111588311018119705823413805",
      "EncryptedPINBlockData": "75E483BD0B103FFCABCA3049A2B22339D12C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "087571",
      "ApprovalNumber": "TQNIZH",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-008757.step2.completion.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008757.step2.completion.json>))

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
      "AccountNumber": "659050791888099456517452",
      "CardDiscretionaryBlockData": "708779231568267573596297111588311018119705823413805",
      "EncryptedPINBlockData": "67FEB17A4433B65F29E4B610C6FB67285A18",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "087571",
      "ApprovalNumber": "QU71FL",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-008757.step3.totals.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008757.step3.totals.json>))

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
      "HardwareVersion": "A8S7ON41",
      "SoftwareVersion": "VB3QSHAD",
      "FirmwareVersion": "RTEF80UZ",
      "SequenceNumber": "087572",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "9300",  // ❌ ACTUAL "9300" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `9300` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '9300' is not a Card Label code<br><br>**Check by hand:** [TD-TC-008757.step3.totals.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008757.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1944</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008883 (step 2)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>3151</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008877 (step 2)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8537</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008823 (step 3)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9300</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008757 (step 3)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9336</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008791 (step 3)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9441</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008855 (step 3)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9603</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008880 (step 2)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9804</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-008886 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-008764**<br>**Test case IDs:** TC-008764, TC-008798, TC-008830, TC-008862<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-008764** (BR24_TS5_TC26) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-008798 (BR24_TS6_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008830 (BR24_TS7_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008862 (BR24_TS8_TC26) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-008764** (BR24_TS5_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008764.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008764.json>))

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
      "AccountNumber": "142116703630496256321577",
      "CardDiscretionaryBlockData": "176144317253724231236847990319565708955295954063484",
      "EncryptedPINBlockData": "CBD18B23D800C9F0C8CB94966BA69DED3FF1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "087641",
      "ApprovalNumber": "OOH1AZ",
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
          "VariableInformation": "9573"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-008764.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008764.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-008764, TC-008798, TC-008830, TC-008862</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-008845**<br>**Test case IDs:** TC-008845<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-008845** (BR24_TS8_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-008845** (BR24_TS8_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008845.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008845.json>))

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
      "AccountNumber": "534712032828246077177656",
      "CardDiscretionaryBlockData": "536645448069067794773282698253156387412997779683787",
      "EncryptedPINBlockData": "CEA9B2890BE613FE56CF618B2FDE8F4511B7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "088451",
      "ApprovalNumber": "XZ6GKV",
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
      "TokenPANSuffix": "5930",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-008845.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008845.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-008845</td></tr></tbody></table>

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-008765**<br>**Test case IDs:** TC-008765..TC-008767<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-008765** (BR24_TS5_TC27) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-008766 (BR24_TS5_TC28) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-008767 (BR24_TS5_TC29) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-014` · High

</td>
<td align="left" valign="top">

**Test cases for stored value card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for stored value card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Stored value test cases use Mail/Phone (6/B) and Account Verification (A, listed only for InComm), which 10.7.3 (p.128) does not list.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following point-of-sale transactions are supported for SVC processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following customer-activated transactions are supported for SVC processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)

</td>
<td align="left" valign="top">

**Worked example - TC-008765** (BR24_TS5_TC27) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-008765.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008765.json>))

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
      "AccountNumber": "719440646263981121372547",
      "CardDiscretionaryBlockData": "134503869407107682547768534604089923570507523860196",
      "EncryptedPINBlockData": "A834C0E150DB0DB6F5FA28D12DE0DE4F46C2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "087651",
      "ApprovalNumber": "OOH1AZ",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for stored value card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.128](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=128>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-014 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-008765</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-008767</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for stored value card processing</td><td>1</td><td>TC-008766</td></tr></tbody></table>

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

**189 test cases · 214 test data files** (155 positive / 34 negative)<br>**DEV status of these test cases:** `pending_sme` 189 · `needs_client_input` 130 · `requires_review` 189<br>**Example:** **TC-008731**<br>**Test case IDs:** TC-008688, TC-008693, TC-008699, TC-008704, TC-008711, TC-008716, TC-008722, TC-008727, TC-008731, TC-008733..TC-008735, TC-008737..TC-008738, TC-008742..TC-008758, TC-008760, TC-008762, TC-008764..TC-008768, TC-008770..TC-008772, TC-008774..TC-008775, TC-008779..TC-008792, TC-008794..TC-008796, TC-008798..TC-008799, TC-008801..TC-008803, TC-008805..TC-008806, TC-008810..TC-008824, TC-008826..TC-008828, TC-008830..TC-008831, TC-008833..TC-008835, TC-008837..TC-008838, TC-008842..TC-008856, TC-008858..TC-008860, TC-008862..TC-008864, TC-008866..TC-008877, TC-008879..TC-008889, TC-008891..TC-008901, TC-008903..TC-008913, TC-008915..TC-008925, TC-008927..TC-008937, TC-008939..TC-008947<br>

<details><summary>All 189 test cases (ID - name)</summary>

• TC-008688 (BR24_TS1_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008693 (BR24_TS1_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008699 (BR24_TS2_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008704 (BR24_TS2_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008711 (BR24_TS3_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008716 (BR24_TS3_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008722 (BR24_TS4_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008727 (BR24_TS4_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-008731** (BR24_TS5_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-008733 (BR24_TS5_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-008734 (BR24_TS5_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-008735 (BR24_TS5_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-008737 (BR24_TS5_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-008738 (BR24_TS5_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-008742 (BR24_TS5_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-008743 (BR24_TS5_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-008744 (BR24_TS5_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-008745 (BR24_TS5_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-008746 (BR24_TS5_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-008747 (BR24_TS5_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-008748 (BR24_TS5_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-008749 (BR24_TS5_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-008750 (BR24_TS5_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008751 (BR24_TS5_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-008752 (BR24_TS5_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-008753 (BR24_TS5_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-008754 (BR24_TS5_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-008755 (BR24_TS5_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-008756 (BR24_TS5_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-008757 (BR24_TS5_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008758 (BR24_TS5_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-008760 (BR24_TS5_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-008762 (BR24_TS5_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-008764 (BR24_TS5_TC26) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-008765 (BR24_TS5_TC27) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-008766 (BR24_TS5_TC28) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-008767 (BR24_TS5_TC29) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-008768 (BR24_TS6_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008770 (BR24_TS6_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008771 (BR24_TS6_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008772 (BR24_TS6_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008774 (BR24_TS6_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008775 (BR24_TS6_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008779 (BR24_TS6_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008780 (BR24_TS6_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008781 (BR24_TS6_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008782 (BR24_TS6_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008783 (BR24_TS6_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008784 (BR24_TS6_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008785 (BR24_TS6_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008786 (BR24_TS6_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008787 (BR24_TS6_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008788 (BR24_TS6_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008789 (BR24_TS6_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008790 (BR24_TS6_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008791 (BR24_TS6_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008792 (BR24_TS6_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008794 (BR24_TS6_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008795 (BR24_TS6_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008796 (BR24_TS6_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008798 (BR24_TS6_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008799 (BR24_TS7_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008801 (BR24_TS7_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008802 (BR24_TS7_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008803 (BR24_TS7_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008805 (BR24_TS7_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008806 (BR24_TS7_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008810 (BR24_TS7_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008811 (BR24_TS7_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008812 (BR24_TS7_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008813 (BR24_TS7_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-008814 (BR24_TS7_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008815 (BR24_TS7_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008816 (BR24_TS7_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008817 (BR24_TS7_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008818 (BR24_TS7_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008819 (BR24_TS7_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008820 (BR24_TS7_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008821 (BR24_TS7_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008822 (BR24_TS7_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008823 (BR24_TS7_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008824 (BR24_TS7_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008826 (BR24_TS7_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008827 (BR24_TS7_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008828 (BR24_TS7_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008830 (BR24_TS7_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008831 (BR24_TS8_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-008833 (BR24_TS8_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-008834 (BR24_TS8_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-008835 (BR24_TS8_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-008837 (BR24_TS8_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008838 (BR24_TS8_TC7) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-008842 (BR24_TS8_TC8) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-008843 (BR24_TS8_TC9) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-008844 (BR24_TS8_TC10) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-008845 (BR24_TS8_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-008846 (BR24_TS8_TC12) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-008847 (BR24_TS8_TC13) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-008848 (BR24_TS8_TC14) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008849 (BR24_TS8_TC15) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-008850 (BR24_TS8_TC16) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-008851 (BR24_TS8_TC17) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-008852 (BR24_TS8_TC18) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-008853 (BR24_TS8_TC19) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-008854 (BR24_TS8_TC20) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008855 (BR24_TS8_TC21) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008856 (BR24_TS8_TC22) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008858 (BR24_TS8_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-008859 (BR24_TS8_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008860 (BR24_TS8_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008862 (BR24_TS8_TC26) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-008863 (BR24_TS9_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-008864 (BR24_TS9_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-008866 (BR24_TS9_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-008867 (BR24_TS10_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008868 (BR24_TS10_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008869 (BR24_TS10_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008870 (BR24_TS11_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008871 (BR24_TS11_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008872 (BR24_TS11_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008873 (BR24_TS12_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-008874 (BR24_TS12_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008875 (BR24_TS12_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008876 (BR24_TS13_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-008877 (BR24_TS13_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-008879 (BR24_TS14_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-008880 (BR24_TS14_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008881 (BR24_TS14_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008882 (BR24_TS15_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-008883 (BR24_TS15_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008884 (BR24_TS15_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008885 (BR24_TS16_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-008886 (BR24_TS16_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008887 (BR24_TS16_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-008888 (BR24_TS17_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-008889 (BR24_TS17_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-008891 (BR24_TS18_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-008892 (BR24_TS18_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008893 (BR24_TS18_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008894 (BR24_TS19_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-008895 (BR24_TS19_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008896 (BR24_TS19_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008897 (BR24_TS20_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-008898 (BR24_TS20_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008899 (BR24_TS20_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008900 (BR24_TS21_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-008901 (BR24_TS21_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-008903 (BR24_TS22_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-008904 (BR24_TS22_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008905 (BR24_TS22_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008906 (BR24_TS23_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-008907 (BR24_TS23_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008908 (BR24_TS23_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008909 (BR24_TS24_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-008910 (BR24_TS24_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008911 (BR24_TS24_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008912 (BR24_TS25_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-008913 (BR24_TS25_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-008915 (BR24_TS26_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-008916 (BR24_TS26_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008917 (BR24_TS26_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008918 (BR24_TS27_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-008919 (BR24_TS27_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008920 (BR24_TS27_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008921 (BR24_TS28_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-008922 (BR24_TS28_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008923 (BR24_TS28_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-008924 (BR24_TS29_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-008925 (BR24_TS29_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008927 (BR24_TS30_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-008928 (BR24_TS30_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008929 (BR24_TS30_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008930 (BR24_TS31_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-008931 (BR24_TS31_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008932 (BR24_TS31_TC4) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008933 (BR24_TS32_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-008934 (BR24_TS32_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008935 (BR24_TS32_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-008936 (BR24_TS33_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-008937 (BR24_TS33_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-008939 (BR24_TS34_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-008940 (BR24_TS34_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008941 (BR24_TS34_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008942 (BR24_TS35_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-008943 (BR24_TS35_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008944 (BR24_TS35_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008945 (BR24_TS36_TC1) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-008946 (BR24_TS36_TC2) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008947 (BR24_TS36_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-008731** (BR24_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008731.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008731.json>))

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
      "AccountNumber": "142116703630496256321577",
      "CardDiscretionaryBlockData": "176144317253724231236847990319565708955295954063484",
      "EncryptedPINBlockData": "CBD18B23D800C9F0C8CB94966BA69DED3FF1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "087311",
      "ApprovalNumber": "OOH1AZ",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-008731.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008731.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 214 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>214</td><td>TC-008688 (step 2), TC-008693 (step 2), TC-008699 (step 2), TC-008704 (step 2), TC-008711 (step 2), TC-008716 (step 2), TC-008722 (step 2), TC-008727 (step 2), TC-008731, TC-008733, TC-008734, TC-008735, TC-008737, TC-008738, TC-008742, TC-008743, TC-008744, TC-008745, TC-008746, TC-008747, TC-008748, TC-008748 (step 2), TC-008749, TC-008750, TC-008750 (step 3), TC-008751, TC-008752, TC-008753, TC-008754, TC-008754 (step 2), TC-008755, TC-008755 (step 2), TC-008755 (step 3), TC-008756, TC-008756 (step 2), TC-008757, TC-008758, TC-008760, TC-008762, TC-008764, TC-008765, TC-008766, TC-008767, TC-008768, TC-008770, TC-008771, TC-008772, TC-008774, TC-008775, TC-008779, TC-008780, TC-008781, TC-008782, TC-008782 (step 2), TC-008783, TC-008784, TC-008784 (step 3), TC-008785, TC-008786, TC-008787, TC-008788, TC-008788 (step 2), TC-008789, TC-008789 (step 2), TC-008789 (step 3), TC-008790, TC-008790 (step 2), TC-008791, TC-008792, TC-008794, TC-008795, TC-008796, TC-008798, TC-008799, TC-008801, TC-008802, TC-008803, TC-008805, TC-008806, TC-008810, TC-008811, TC-008812, TC-008813, TC-008814, TC-008814 (step 2), TC-008815, TC-008816, TC-008816 (step 3), TC-008817, TC-008818, TC-008819, TC-008820, TC-008820 (step 2), TC-008821, TC-008821 (step 2), TC-008821 (step 3), TC-008822, TC-008822 (step 2), TC-008823, TC-008824, TC-008826, TC-008827, TC-008828, TC-008830, TC-008831, TC-008833, TC-008834, TC-008835, TC-008837, TC-008838, TC-008842, TC-008843, TC-008844, TC-008845, TC-008846, TC-008846 (step 2), TC-008847, TC-008848, TC-008848 (step 3), TC-008849, TC-008850, TC-008851, TC-008852, TC-008852 (step 2), TC-008853, TC-008853 (step 2), TC-008853 (step 3), TC-008854, TC-008854 (step 2), TC-008855, TC-008856, TC-008858, TC-008859, TC-008860, TC-008862, TC-008863, TC-008864, TC-008866, TC-008866 (step 2), TC-008867, TC-008868, TC-008869, TC-008870, TC-008871, TC-008872, TC-008873, TC-008874, TC-008875, TC-008876, TC-008877, TC-008879, TC-008880, TC-008881, TC-008882, TC-008883, TC-008884, TC-008885, TC-008886, TC-008887, TC-008888, TC-008889, TC-008891, TC-008892, TC-008893, TC-008894, TC-008895, TC-008896, TC-008897, TC-008898, TC-008899, TC-008900, TC-008901, TC-008903, TC-008904, TC-008905, TC-008906, TC-008907, TC-008908, TC-008909, TC-008910, TC-008911, TC-008912, TC-008913, TC-008915, TC-008916, TC-008917, TC-008918, TC-008919, TC-008920, TC-008921, TC-008922, TC-008923, TC-008924, TC-008925, TC-008927, TC-008928, TC-008929, TC-008930, TC-008931, TC-008932, TC-008933, TC-008934, TC-008935, TC-008936, TC-008937, TC-008939, TC-008940, TC-008941, TC-008942, TC-008943, TC-008944, TC-008945, TC-008946, TC-008947</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-008762**<br>**Test case IDs:** TC-008762, TC-008796, TC-008828, TC-008860<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-008762** (BR24_TS5_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-008796 (BR24_TS6_TC23) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008828 (BR24_TS7_TC24) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-008860 (BR24_TS8_TC25) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-008762** (BR24_TS5_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008762.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008762.json>))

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
      "AccountNumber": "142116703630496256321577",
      "CardDiscretionaryBlockData": "176144317253724231236847990319565708955295954063484",
      "EncryptedPINBlockData": "CBD18B23D800C9F0C8CB94966BA69DED3FF1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "087621",
      "ApprovalNumber": "OOH1AZ",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-008762.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008762.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-008762, TC-008796, TC-008828, TC-008860</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-008737**<br>**Test case IDs:** TC-008737, TC-008805, TC-008837<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-008737** (BR24_TS5_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-008805 (BR24_TS7_TC5) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-008837 (BR24_TS8_TC6) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-008737** (BR24_TS5_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008737.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008737.json>))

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
      "AccountNumber": "142116703630496256321577",
      "CardDiscretionaryBlockData": "176144317253724231236847990319565708955295954063484",
      "EncryptedPINBlockData": "CBD18B23D800C9F0C8CB94966BA69DED3FF1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "087371",
      "ApprovalNumber": "OOH1AZ",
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
          "VariableInformation": "25885836"  // ❌ ACTUAL "25885836" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `25885836` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '25885836' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-008737.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008737.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>25885836</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-008737</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51767289</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-008805</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>74846352</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-008837</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-008845**<br>**Test case IDs:** TC-008845<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-008845** (BR24_TS8_TC11) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-008845** (BR24_TS8_TC11) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008845.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008845.json>))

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
      "AccountNumber": "534712032828246077177656",
      "CardDiscretionaryBlockData": "536645448069067794773282698253156387412997779683787",
      "EncryptedPINBlockData": "CEA9B2890BE613FE56CF618B2FDE8F4511B7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "088451",
      "ApprovalNumber": "XZ6GKV",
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
      "TokenPANSuffix": "5930",  // ❌ ACTUAL "5930" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `5930` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-008845.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008845.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>5930</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-008845</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-008866**<br>**Test case IDs:** TC-008866<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-008866** (BR24_TS9_TC3) - BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-008866** (BR24_TS9_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-008866.step1.return.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008866.step1.return.json>))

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
      "AccountNumber": "675444558254711973645023",
      "CardDiscretionaryBlockData": "378016877756813278799947453349020814662381995151727",
      "EncryptedPINBlockData": "031878428EDE590271FAA849788C40B17E19",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "088661",
      "ApprovalNumber": "E3P3ND",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-008866.step2.void-return.json](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008866.step2.void-return.json>))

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
      "AccountNumber": "675444558254711973645023",
      "CardDiscretionaryBlockData": "378016877756813278799947453349020814662381995151727",
      "EncryptedPINBlockData": "68CD173F062950393250F7481D2F8A700C64",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "088661",
      "ApprovalNumber": "ZHDHPR",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/esi_loyalty_canada_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-008866 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: intended violation of a negative test class<br>• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011458Z` · 2026-12-13 01:15 UTC
