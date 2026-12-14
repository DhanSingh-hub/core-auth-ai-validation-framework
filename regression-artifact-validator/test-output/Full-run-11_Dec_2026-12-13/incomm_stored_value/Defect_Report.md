# Full-run-11_Dec - incomm_stored_value (BR17 BUYPASS ATL105 InComm Stored Value): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/incomm_stored_value](<../../../Full-run-11_Dec/incomm_stored_value>) - BR `incomm_stored_value` (BR17 BUYPASS ATL105 InComm Stored Value, build `full-atl105-2410bba655`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

237 TCs (194 positive / 43 negative; 113 multi-step) · 390 test data files · 232 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 237; **status_reasons:** `pending_sme` 237 · `needs_client_input` 237 · `requires_review` 235 (of 237 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 235 of these test cases (status_reasons: `pending_sme` 235 · `needs_client_input` 235 · `requires_review` 235).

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

Rules on 100%: 390/390 test data files and 237/237 test cases evaluated by 112 rules; AI review: 25/25 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**8 defects** (7 test data · 1 test design · 0 BR / scenario) in 235 test cases and 388 test data files; High 5 · Medium 2 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>235</td><td>332</td></tr>
<tr><td>2</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>56</td><td>56</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>44</td><td>48</td></tr>
<tr><td>4</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>12</td><td>12</td></tr>
<tr><td>5</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>6</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>200</td><td>225</td></tr>
<tr><td>7</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>8</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**235 test cases · 332 test data files** (194 positive / 41 negative)<br>**DEV status of these test cases:** `pending_sme` 235 · `needs_client_input` 235 · `requires_review` 235<br>**Example:** **TC-006554**<br>**Test case IDs:** TC-006554..TC-006563, TC-006565..TC-006574, TC-006576..TC-006599, TC-006601..TC-006603, TC-006605..TC-006606, TC-006610..TC-006626, TC-006628, TC-006630, TC-006632..TC-006635, TC-006637..TC-006639, TC-006641..TC-006642, TC-006646..TC-006659, TC-006661..TC-006663, TC-006665..TC-006666, TC-006668..TC-006670, TC-006672..TC-006673, TC-006677..TC-006691, TC-006693..TC-006695, TC-006697..TC-006698, TC-006700..TC-006702, TC-006704..TC-006705, TC-006709..TC-006723, TC-006725..TC-006727, TC-006729..TC-006731, TC-006733..TC-006744, TC-006746..TC-006768, TC-006770..TC-006780, TC-006782..TC-006792, TC-006794..TC-006804, TC-006806..TC-006816, TC-006818..TC-006826<br>

<details><summary>All 235 test cases (ID - name)</summary>

• **TC-006554** (BR17_TS1_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-006555 (BR17_TS1_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-006556 (BR17_TS1_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-006557 (BR17_TS1_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-006558 (BR17_TS1_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-006559 (BR17_TS1_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-006560 (BR17_TS1_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-006561 (BR17_TS1_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-006562 (BR17_TS1_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-006563 (BR17_TS1_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-006565 (BR17_TS2_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-006566 (BR17_TS2_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-006567 (BR17_TS2_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006568 (BR17_TS2_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-006569 (BR17_TS2_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-006570 (BR17_TS2_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-006571 (BR17_TS2_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-006572 (BR17_TS2_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006573 (BR17_TS2_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006574 (BR17_TS2_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006576 (BR17_TS2_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006577 (BR17_TS3_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-006578 (BR17_TS3_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-006579 (BR17_TS3_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006580 (BR17_TS3_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-006581 (BR17_TS3_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-006582 (BR17_TS3_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-006583 (BR17_TS3_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-006584 (BR17_TS3_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006585 (BR17_TS3_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006586 (BR17_TS3_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006587 (BR17_TS3_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006588 (BR17_TS4_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-006589 (BR17_TS4_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-006590 (BR17_TS4_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006591 (BR17_TS4_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-006592 (BR17_TS4_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-006593 (BR17_TS4_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-006594 (BR17_TS4_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-006595 (BR17_TS4_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006596 (BR17_TS4_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006597 (BR17_TS4_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006598 (BR17_TS4_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006599 (BR17_TS5_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-006601 (BR17_TS5_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-006602 (BR17_TS5_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-006603 (BR17_TS5_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-006605 (BR17_TS5_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-006606 (BR17_TS5_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-006610 (BR17_TS5_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-006611 (BR17_TS5_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-006612 (BR17_TS5_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-006613 (BR17_TS5_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-006614 (BR17_TS5_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-006615 (BR17_TS5_TC12) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-006616 (BR17_TS5_TC13) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-006617 (BR17_TS5_TC14) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-006618 (BR17_TS5_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-006619 (BR17_TS5_TC16) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-006620 (BR17_TS5_TC17) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-006621 (BR17_TS5_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-006622 (BR17_TS5_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-006623 (BR17_TS5_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-006624 (BR17_TS5_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-006625 (BR17_TS5_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-006626 (BR17_TS5_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-006628 (BR17_TS5_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-006630 (BR17_TS5_TC25) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-006632 (BR17_TS5_TC26) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-006633 (BR17_TS5_TC27) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-006634 (BR17_TS5_TC28) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-006635 (BR17_TS6_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-006637 (BR17_TS6_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-006638 (BR17_TS6_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-006639 (BR17_TS6_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-006641 (BR17_TS6_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-006642 (BR17_TS6_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-006646 (BR17_TS6_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-006647 (BR17_TS6_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-006648 (BR17_TS6_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-006649 (BR17_TS6_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-006650 (BR17_TS6_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-006651 (BR17_TS6_TC12) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006652 (BR17_TS6_TC13) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006653 (BR17_TS6_TC14) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-006654 (BR17_TS6_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-006655 (BR17_TS6_TC16) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-006656 (BR17_TS6_TC17) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-006657 (BR17_TS6_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006658 (BR17_TS6_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006659 (BR17_TS6_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006661 (BR17_TS6_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-006662 (BR17_TS6_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006663 (BR17_TS6_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-006665 (BR17_TS6_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-006666 (BR17_TS7_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-006668 (BR17_TS7_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-006669 (BR17_TS7_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-006670 (BR17_TS7_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-006672 (BR17_TS7_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-006673 (BR17_TS7_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-006677 (BR17_TS7_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-006678 (BR17_TS7_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-006679 (BR17_TS7_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-006680 (BR17_TS7_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-006681 (BR17_TS7_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-006682 (BR17_TS7_TC12) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-006683 (BR17_TS7_TC13) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006684 (BR17_TS7_TC14) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006685 (BR17_TS7_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-006686 (BR17_TS7_TC16) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-006687 (BR17_TS7_TC17) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-006688 (BR17_TS7_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-006689 (BR17_TS7_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006690 (BR17_TS7_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006691 (BR17_TS7_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006693 (BR17_TS7_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-006694 (BR17_TS7_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006695 (BR17_TS7_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-006697 (BR17_TS7_TC25) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-006698 (BR17_TS8_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-006700 (BR17_TS8_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-006701 (BR17_TS8_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-006702 (BR17_TS8_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-006704 (BR17_TS8_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-006705 (BR17_TS8_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-006709 (BR17_TS8_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-006710 (BR17_TS8_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-006711 (BR17_TS8_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-006712 (BR17_TS8_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-006713 (BR17_TS8_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-006714 (BR17_TS8_TC12) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-006715 (BR17_TS8_TC13) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006716 (BR17_TS8_TC14) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006717 (BR17_TS8_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-006718 (BR17_TS8_TC16) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-006719 (BR17_TS8_TC17) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-006720 (BR17_TS8_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-006721 (BR17_TS8_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006722 (BR17_TS8_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006723 (BR17_TS8_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006725 (BR17_TS8_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-006726 (BR17_TS8_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006727 (BR17_TS8_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-006729 (BR17_TS8_TC25) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-006730 (BR17_TS9_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-006731 (BR17_TS9_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-006733 (BR17_TS9_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-006734 (BR17_TS10_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-006735 (BR17_TS10_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006736 (BR17_TS10_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006737 (BR17_TS11_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-006738 (BR17_TS11_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006739 (BR17_TS11_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006740 (BR17_TS12_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-006741 (BR17_TS12_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006742 (BR17_TS12_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006743 (BR17_TS13_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-006744 (BR17_TS13_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-006746 (BR17_TS14_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-006747 (BR17_TS14_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006748 (BR17_TS14_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-006749 (BR17_TS15_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-006750 (BR17_TS15_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006751 (BR17_TS15_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-006752 (BR17_TS16_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-006753 (BR17_TS16_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006754 (BR17_TS16_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-006755 (BR17_TS17_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification → approved (support to confirm)<br>• TC-006756 (BR17_TS17_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006757 (BR17_TS17_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm)<br>• TC-006758 (BR17_TS18_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved (support to confirm)<br>• TC-006759 (BR17_TS18_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006760 (BR17_TS18_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm)<br>• TC-006761 (BR17_TS19_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification → approved (support to confirm)<br>• TC-006762 (BR17_TS19_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006763 (BR17_TS19_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification (card issuer declines) → declined (support to confirm)<br>• TC-006764 (BR17_TS20_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved (support to confirm)<br>• TC-006765 (BR17_TS20_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006766 (BR17_TS20_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification (card issuer declines) → declined (support to confirm)<br>• TC-006767 (BR17_TS21_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-006768 (BR17_TS21_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-006770 (BR17_TS22_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-006771 (BR17_TS22_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006772 (BR17_TS22_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006773 (BR17_TS23_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-006774 (BR17_TS23_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006775 (BR17_TS23_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006776 (BR17_TS24_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-006777 (BR17_TS24_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006778 (BR17_TS24_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006779 (BR17_TS25_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-006780 (BR17_TS25_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-006782 (BR17_TS26_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-006783 (BR17_TS26_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006784 (BR17_TS26_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006785 (BR17_TS27_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-006786 (BR17_TS27_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006787 (BR17_TS27_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006788 (BR17_TS28_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-006789 (BR17_TS28_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006790 (BR17_TS28_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006791 (BR17_TS29_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-006792 (BR17_TS29_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-006794 (BR17_TS30_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-006795 (BR17_TS30_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006796 (BR17_TS30_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-006797 (BR17_TS31_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-006798 (BR17_TS31_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006799 (BR17_TS31_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-006800 (BR17_TS32_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-006801 (BR17_TS32_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006802 (BR17_TS32_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-006803 (BR17_TS33_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-006804 (BR17_TS33_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-006806 (BR17_TS34_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-006807 (BR17_TS34_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006808 (BR17_TS34_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-006809 (BR17_TS35_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-006810 (BR17_TS35_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006811 (BR17_TS35_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-006812 (BR17_TS36_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-006813 (BR17_TS36_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006814 (BR17_TS36_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-006815 (BR17_TS37_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-006816 (BR17_TS37_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-006818 (BR17_TS38_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-006819 (BR17_TS38_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006820 (BR17_TS38_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006821 (BR17_TS39_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-006822 (BR17_TS39_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006823 (BR17_TS39_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006824 (BR17_TS40_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-006825 (BR17_TS40_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006826 (BR17_TS40_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-006554** (BR17_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-006554.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006554.json>))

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
      "AccountNumber": "882850162643309518114462",
      "CardDiscretionaryBlockData": "385774939241705432477318593465829306564035726159012",
      "EncryptedPINBlockData": "81126420484809D11D35C2FE11D385591DA8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "065541",
      "ApprovalNumber": "TRG8GE",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-006554.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006554.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 332 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-006687 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>12</td><td>TC-006749, TC-006750, TC-006751, TC-006761, TC-006762, TC-006763, TC-006797, TC-006798, TC-006799, TC-006809, TC-006810, TC-006811</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>71</td><td>TC-006577, TC-006578, TC-006579, TC-006579 (step 2), TC-006580, TC-006580 (step 2), TC-006581, TC-006581 (step 2), TC-006581 (step 3), TC-006582, TC-006582 (step 2), TC-006583, TC-006583 (step 2), TC-006583 (step 3), TC-006583 (step 4), TC-006584, TC-006584 (step 2), TC-006585, TC-006585 (step 2), TC-006586, TC-006587, TC-006666, TC-006668, TC-006669, TC-006670, TC-006672, TC-006673, TC-006677, TC-006678, TC-006679, TC-006680, TC-006681, TC-006681 (step 2), TC-006682, TC-006682 (step 2), TC-006683, TC-006683 (step 2), TC-006683 (step 3), TC-006684, TC-006684 (step 2), TC-006684 (step 3), TC-006685, TC-006685 (step 2), TC-006686, TC-006686 (step 2), TC-006687, TC-006688, TC-006688 (step 2), TC-006688 (step 3), TC-006689, TC-006689 (step 2), TC-006690, TC-006690 (step 2), TC-006691, TC-006693, TC-006693 (step 2), TC-006694, TC-006695, TC-006697, TC-006737, TC-006738, TC-006739, TC-006773, TC-006774, TC-006775, TC-006785, TC-006786, TC-006787, TC-006821, TC-006822, TC-006823</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-006622 (step 2), TC-006655 (step 2), TC-006719 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>33</td><td>TC-006743, TC-006744, TC-006746, TC-006747, TC-006748, TC-006752, TC-006753, TC-006754, TC-006755, TC-006756, TC-006757, TC-006758, TC-006759, TC-006760, TC-006764, TC-006765, TC-006766, TC-006791, TC-006792, TC-006794, TC-006795, TC-006796, TC-006800, TC-006801, TC-006802, TC-006803, TC-006804, TC-006806, TC-006807, TC-006808, TC-006812, TC-006813, TC-006814</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>212</td><td>TC-006554, TC-006555, TC-006556, TC-006556 (step 2), TC-006557, TC-006557 (step 2), TC-006558, TC-006558 (step 2), TC-006558 (step 3), TC-006559, TC-006559 (step 2), TC-006560, TC-006560 (step 2), TC-006560 (step 3), TC-006560 (step 4), TC-006561, TC-006561 (step 2), TC-006562, TC-006562 (step 2), TC-006563, TC-006565, TC-006566, TC-006567, TC-006567 (step 2), TC-006568, TC-006568 (step 2), TC-006569, TC-006569 (step 2), TC-006569 (step 3), TC-006570, TC-006570 (step 2), TC-006571, TC-006571 (step 2), TC-006571 (step 3), TC-006571 (step 4), TC-006572, TC-006572 (step 2), TC-006573, TC-006573 (step 2), TC-006574, TC-006576, TC-006588, TC-006589, TC-006590, TC-006590 (step 2), TC-006591, TC-006591 (step 2), TC-006592, TC-006592 (step 2), TC-006592 (step 3), TC-006593, TC-006593 (step 2), TC-006594, TC-006594 (step 2), TC-006594 (step 3), TC-006594 (step 4), TC-006595, TC-006595 (step 2), TC-006596, TC-006596 (step 2), TC-006597, TC-006598, TC-006599, TC-006601, TC-006602, TC-006603, TC-006605, TC-006606, TC-006610, TC-006611, TC-006612, TC-006613, TC-006614, TC-006615, TC-006616, TC-006616 (step 2), TC-006617, TC-006617 (step 2), TC-006618, TC-006618 (step 2), TC-006618 (step 3), TC-006619, TC-006619 (step 2), TC-006619 (step 3), TC-006620, TC-006620 (step 2), TC-006621, TC-006621 (step 2), TC-006622, TC-006623, TC-006623 (step 2), TC-006623 (step 3), TC-006624, TC-006624 (step 2), TC-006625, TC-006625 (step 2), TC-006626, TC-006628, TC-006628 (step 2), TC-006630, TC-006632, TC-006633, TC-006634, TC-006635, TC-006637, TC-006638, TC-006639, TC-006641, TC-006642, TC-006646, TC-006647, TC-006648, TC-006649, TC-006649 (step 2), TC-006650, TC-006650 (step 2), TC-006651, TC-006651 (step 2), TC-006651 (step 3), TC-006652, TC-006652 (step 2), TC-006652 (step 3), TC-006653, TC-006653 (step 2), TC-006654, TC-006654 (step 2), TC-006655, TC-006656, TC-006656 (step 2), TC-006656 (step 3), TC-006657, TC-006657 (step 2), TC-006658, TC-006658 (step 2), TC-006659, TC-006661, TC-006661 (step 2), TC-006662, TC-006663, TC-006665, TC-006698, TC-006700, TC-006701, TC-006702, TC-006704, TC-006705, TC-006709, TC-006710, TC-006711, TC-006712, TC-006713, TC-006713 (step 2), TC-006714, TC-006714 (step 2), TC-006715, TC-006715 (step 2), TC-006715 (step 3), TC-006716, TC-006716 (step 2), TC-006716 (step 3), TC-006717, TC-006717 (step 2), TC-006718, TC-006718 (step 2), TC-006719, TC-006720, TC-006720 (step 2), TC-006720 (step 3), TC-006721, TC-006721 (step 2), TC-006722, TC-006722 (step 2), TC-006723, TC-006725, TC-006725 (step 2), TC-006726, TC-006727, TC-006729, TC-006730, TC-006731, TC-006733, TC-006733 (step 2), TC-006734, TC-006735, TC-006736, TC-006740, TC-006741, TC-006742, TC-006767, TC-006768, TC-006770, TC-006771, TC-006772, TC-006776, TC-006777, TC-006778, TC-006779, TC-006780, TC-006782, TC-006783, TC-006784, TC-006788, TC-006789, TC-006790, TC-006815, TC-006816, TC-006818, TC-006819, TC-006820, TC-006824, TC-006825, TC-006826</td></tr></tbody></table>

</details>

---

## Defect 2: Totals Request is sent without the merchant password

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

**56 test cases · 56 test data files** (56 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 56 · `needs_client_input` 56 · `requires_review` 56<br>**Example:** **TC-006561**<br>**Test case IDs:** TC-006561..TC-006563, TC-006572..TC-006574, TC-006584..TC-006586, TC-006595..TC-006597, TC-006624..TC-006626, TC-006657..TC-006659, TC-006689..TC-006691, TC-006721..TC-006723, TC-006731, TC-006735, TC-006738, TC-006741, TC-006744, TC-006747, TC-006750, TC-006753, TC-006756, TC-006759, TC-006762, TC-006765, TC-006768, TC-006771, TC-006774, TC-006777, TC-006780, TC-006783, TC-006786, TC-006789, TC-006792, TC-006795, TC-006798, TC-006801, TC-006804, TC-006807, TC-006810, TC-006813, TC-006816, TC-006819, TC-006822, TC-006825<br>

<details><summary>All 56 test cases (ID - name)</summary>

• **TC-006561** (BR17_TS1_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-006562 (BR17_TS1_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-006563 (BR17_TS1_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-006572 (BR17_TS2_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006573 (BR17_TS2_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006574 (BR17_TS2_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006584 (BR17_TS3_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006585 (BR17_TS3_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006586 (BR17_TS3_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006595 (BR17_TS4_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006596 (BR17_TS4_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006597 (BR17_TS4_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006624 (BR17_TS5_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-006625 (BR17_TS5_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-006626 (BR17_TS5_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-006657 (BR17_TS6_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006658 (BR17_TS6_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006659 (BR17_TS6_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006689 (BR17_TS7_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006690 (BR17_TS7_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006691 (BR17_TS7_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006721 (BR17_TS8_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006722 (BR17_TS8_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006723 (BR17_TS8_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006731 (BR17_TS9_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-006735 (BR17_TS10_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006738 (BR17_TS11_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006741 (BR17_TS12_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006744 (BR17_TS13_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-006747 (BR17_TS14_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006750 (BR17_TS15_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006753 (BR17_TS16_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006756 (BR17_TS17_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006759 (BR17_TS18_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006762 (BR17_TS19_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006765 (BR17_TS20_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006768 (BR17_TS21_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-006771 (BR17_TS22_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006774 (BR17_TS23_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006777 (BR17_TS24_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006780 (BR17_TS25_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-006783 (BR17_TS26_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006786 (BR17_TS27_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006789 (BR17_TS28_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006792 (BR17_TS29_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-006795 (BR17_TS30_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006798 (BR17_TS31_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006801 (BR17_TS32_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006804 (BR17_TS33_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-006807 (BR17_TS34_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006810 (BR17_TS35_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006813 (BR17_TS36_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006816 (BR17_TS37_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-006819 (BR17_TS38_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006822 (BR17_TS39_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006825 (BR17_TS40_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-006561** (BR17_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-006561.step1.purchase.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006561.step1.purchase.json>))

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
      "AccountNumber": "445682406389501817425206",
      "CardDiscretionaryBlockData": "241057785645840757496672300942101095634795317085143",
      "EncryptedPINBlockData": "D01D8251CB75DDB6BF8968C764A13ED12DCF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "065611",
      "ApprovalNumber": "YYQHG5",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-006561.step2.reversal.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006561.step2.reversal.json>))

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
      "AccountNumber": "445682406389501817425206",
      "CardDiscretionaryBlockData": "241057785645840757496672300942101095634795317085143",
      "EncryptedPINBlockData": "BEDE4B56DB194119A1B1132AE0BB01C27E04",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "065611",
      "ApprovalNumber": "X7O1PY",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-006561.step3.totals.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006561.step3.totals.json>))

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
      "HardwareVersion": "3Y016O87",
      "SoftwareVersion": "7YC66GG3",
      "FirmwareVersion": "UB7J75QD",
      "SequenceNumber": "065612",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-006561.step3.totals.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006561.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 56 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>56</td><td>TC-006561 (step 3), TC-006562 (step 3), TC-006563 (step 2), TC-006572 (step 3), TC-006573 (step 3), TC-006574 (step 2), TC-006584 (step 3), TC-006585 (step 3), TC-006586 (step 2), TC-006595 (step 3), TC-006596 (step 3), TC-006597 (step 2), TC-006624 (step 3), TC-006625 (step 3), TC-006626 (step 2), TC-006657 (step 3), TC-006658 (step 3), TC-006659 (step 2), TC-006689 (step 3), TC-006690 (step 3), TC-006691 (step 2), TC-006721 (step 3), TC-006722 (step 3), TC-006723 (step 2), TC-006731 (step 2), TC-006735 (step 2), TC-006738 (step 2), TC-006741 (step 2), TC-006744 (step 2), TC-006747 (step 2), TC-006750 (step 2), TC-006753 (step 2), TC-006756 (step 2), TC-006759 (step 2), TC-006762 (step 2), TC-006765 (step 2), TC-006768 (step 2), TC-006771 (step 2), TC-006774 (step 2), TC-006777 (step 2), TC-006780 (step 2), TC-006783 (step 2), TC-006786 (step 2), TC-006789 (step 2), TC-006792 (step 2), TC-006795 (step 2), TC-006798 (step 2), TC-006801 (step 2), TC-006804 (step 2), TC-006807 (step 2), TC-006810 (step 2), TC-006813 (step 2), TC-006816 (step 2), TC-006819 (step 2), TC-006822 (step 2), TC-006825 (step 2)</td></tr></tbody></table>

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

**44 test cases · 48 test data files** (41 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 44 · `needs_client_input` 44 · `requires_review` 44<br>**Example:** **TC-006554**<br>**Test case IDs:** TC-006554..TC-006563, TC-006565..TC-006574, TC-006576..TC-006598, TC-006633<br>

<details><summary>All 44 test cases (ID - name)</summary>

• **TC-006554** (BR17_TS1_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-006555 (BR17_TS1_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-006556 (BR17_TS1_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-006557 (BR17_TS1_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-006558 (BR17_TS1_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-006559 (BR17_TS1_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-006560 (BR17_TS1_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-006561 (BR17_TS1_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-006562 (BR17_TS1_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-006563 (BR17_TS1_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-006565 (BR17_TS2_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-006566 (BR17_TS2_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-006567 (BR17_TS2_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006568 (BR17_TS2_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-006569 (BR17_TS2_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-006570 (BR17_TS2_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-006571 (BR17_TS2_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-006572 (BR17_TS2_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006573 (BR17_TS2_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006574 (BR17_TS2_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006576 (BR17_TS2_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006577 (BR17_TS3_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-006578 (BR17_TS3_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-006579 (BR17_TS3_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006580 (BR17_TS3_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-006581 (BR17_TS3_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-006582 (BR17_TS3_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-006583 (BR17_TS3_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-006584 (BR17_TS3_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006585 (BR17_TS3_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006586 (BR17_TS3_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006587 (BR17_TS3_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006588 (BR17_TS4_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-006589 (BR17_TS4_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-006590 (BR17_TS4_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006591 (BR17_TS4_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-006592 (BR17_TS4_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-006593 (BR17_TS4_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-006594 (BR17_TS4_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-006595 (BR17_TS4_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006596 (BR17_TS4_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006597 (BR17_TS4_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006598 (BR17_TS4_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006633 (BR17_TS5_TC27) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-006554** (BR17_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-006554.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006554.json>))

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
      "AccountNumber": "882850162643309518114462",
      "CardDiscretionaryBlockData": "385774939241705432477318593465829306564035726159012",
      "EncryptedPINBlockData": "81126420484809D11D35C2FE11D385591DA8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "065541",
      "ApprovalNumber": "TRG8GE",  // ❌ ACTUAL "TRG8GE" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `TRG8GE` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-006554.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006554.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 48 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>09C7U4</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-006588, TC-006589, TC-006598</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0CYOPX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006592 (step 3)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1QKUF8</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-006565, TC-006566, TC-006576</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>60ER96</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006557</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6DG4GZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006560</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6UO4A6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006562</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>72HJA1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006570</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7PZ0VG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006585</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7RS1DE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006581 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>98UMOC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006597</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AGMCTY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006558</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BCJ2PY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006593</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BEXV95</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006572</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CZUAAT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006594</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F4ESSJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006586</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GH9YFQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006569</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H4CVCY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006559</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JNTS2Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006582</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JPZOW9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006568</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JXBPQT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006590</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KKCKY8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006558 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NN35JM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006596</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PE4NQL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006569 (step 3)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q2HL4T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006580</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QEPLH1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006584</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QNYO8T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006591</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QZG2NT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006633</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RAOD6Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006563</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>REFK0J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006595</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RKFMC4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006581</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RQCQ9D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006556</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TRG8GE</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-006554, TC-006555</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VP49YJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006567</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W6TKPA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006592</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WI3LFO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006579</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WYBESR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006574</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WZD514</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006571</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XV6LGK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006583</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YYQHG5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006561</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Z4I0PS</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-006577, TC-006578, TC-006587</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZACSZF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-006573</td></tr></tbody></table>

</details>

---

## Defect 4: Card Label is not a listed code of four characters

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

**12 test cases · 12 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 12 · `requires_review` 12<br>**Example:** **TC-006625**<br>**Test case IDs:** TC-006625, TC-006658, TC-006690, TC-006722, TC-006744, TC-006747, TC-006750, TC-006753, TC-006756, TC-006759, TC-006762, TC-006765<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-006625** (BR17_TS5_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-006658 (BR17_TS6_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006690 (BR17_TS7_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006722 (BR17_TS8_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006744 (BR17_TS13_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-006747 (BR17_TS14_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006750 (BR17_TS15_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006753 (BR17_TS16_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006756 (BR17_TS17_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006759 (BR17_TS18_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006762 (BR17_TS19_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006765 (BR17_TS20_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-006625** (BR17_TS5_TC22) · Positive · running_total<br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-006625.step1.auth-only.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006625.step1.auth-only.json>))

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
      "AccountNumber": "720319063399799455366257",
      "CardDiscretionaryBlockData": "537037251460381655561701963554456011547657045971595",
      "EncryptedPINBlockData": "57B19682CEAF151534554E3A22F5B43FB9FC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "066251",
      "ApprovalNumber": "1MCNPZ",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-006625.step2.completion.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006625.step2.completion.json>))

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
      "AccountNumber": "720319063399799455366257",
      "CardDiscretionaryBlockData": "537037251460381655561701963554456011547657045971595",
      "EncryptedPINBlockData": "844A12B6C93CE49A2AF8B1C45F6C4AFEDA73",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "066251",
      "ApprovalNumber": "75DQPU",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-006625.step3.totals.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006625.step3.totals.json>))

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
      "HardwareVersion": "X7EA38NF",
      "SoftwareVersion": "2WXU1UF2",
      "FirmwareVersion": "G2RYKYGJ",
      "SequenceNumber": "066252",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "1518",  // ❌ ACTUAL "1518" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `1518` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '1518' is not a Card Label code<br><br>**Check by hand:** [TD-TC-006625.step3.totals.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006625.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0972</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006762 (step 2)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1518</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006625 (step 3)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2038</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006759 (step 2)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2060</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006753 (step 2)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2416</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006722 (step 3)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2905</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006690 (step 3)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>3060</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006747 (step 2)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>3065</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006658 (step 3)</td></tr><tr><td>9</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>3128</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006750 (step 2)</td></tr><tr><td>10</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5022</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006756 (step 2)</td></tr><tr><td>11</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5939</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006765 (step 2)</td></tr><tr><td>12</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9441</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-006744 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-006632**<br>**Test case IDs:** TC-006632, TC-006665, TC-006697, TC-006729<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-006632** (BR17_TS5_TC26) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-006665 (BR17_TS6_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-006697 (BR17_TS7_TC25) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-006729 (BR17_TS8_TC25) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-006632** (BR17_TS5_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-006632.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006632.json>))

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
      "AccountNumber": "052680190489567832329689",
      "CardDiscretionaryBlockData": "858749838304432663838609638096347584519111835881917",
      "EncryptedPINBlockData": "643F77344EB69BAFAB80EE06FA06728D0ECC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "066321",
      "ApprovalNumber": "QZG2NT",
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
          "VariableInformation": "4889"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-006632.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006632.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-006632, TC-006665, TC-006697, TC-006729</td></tr></tbody></table>

</details>

---

## Defect 6: Local Date and Local Time sent on a transaction that does not carry it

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

**200 test cases · 225 test data files** (162 positive / 38 negative)<br>**DEV status of these test cases:** `pending_sme` 200 · `needs_client_input` 200 · `requires_review` 200<br>**Example:** **TC-006599**<br>**Test case IDs:** TC-006556, TC-006561, TC-006567, TC-006572, TC-006579, TC-006584, TC-006590, TC-006595, TC-006599, TC-006601..TC-006603, TC-006605..TC-006606, TC-006610..TC-006626, TC-006628, TC-006630, TC-006632..TC-006635, TC-006637..TC-006639, TC-006641..TC-006642, TC-006646..TC-006659, TC-006661..TC-006663, TC-006665..TC-006666, TC-006668..TC-006670, TC-006672..TC-006673, TC-006677..TC-006691, TC-006693..TC-006695, TC-006697..TC-006698, TC-006700..TC-006702, TC-006704..TC-006705, TC-006709..TC-006723, TC-006725..TC-006727, TC-006729..TC-006731, TC-006733..TC-006744, TC-006746..TC-006768, TC-006770..TC-006780, TC-006782..TC-006792, TC-006794..TC-006804, TC-006806..TC-006816, TC-006818..TC-006826<br>

<details><summary>All 200 test cases (ID - name)</summary>

• TC-006556 (BR17_TS1_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-006561 (BR17_TS1_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-006567 (BR17_TS2_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006572 (BR17_TS2_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006579 (BR17_TS3_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006584 (BR17_TS3_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006590 (BR17_TS4_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-006595 (BR17_TS4_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-006599** (BR17_TS5_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-006601 (BR17_TS5_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-006602 (BR17_TS5_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-006603 (BR17_TS5_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-006605 (BR17_TS5_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-006606 (BR17_TS5_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-006610 (BR17_TS5_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-006611 (BR17_TS5_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-006612 (BR17_TS5_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-006613 (BR17_TS5_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-006614 (BR17_TS5_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-006615 (BR17_TS5_TC12) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-006616 (BR17_TS5_TC13) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-006617 (BR17_TS5_TC14) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-006618 (BR17_TS5_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-006619 (BR17_TS5_TC16) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-006620 (BR17_TS5_TC17) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-006621 (BR17_TS5_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-006622 (BR17_TS5_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-006623 (BR17_TS5_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-006624 (BR17_TS5_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-006625 (BR17_TS5_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-006626 (BR17_TS5_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-006628 (BR17_TS5_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-006630 (BR17_TS5_TC25) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-006632 (BR17_TS5_TC26) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-006633 (BR17_TS5_TC27) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-006634 (BR17_TS5_TC28) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-006635 (BR17_TS6_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-006637 (BR17_TS6_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-006638 (BR17_TS6_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-006639 (BR17_TS6_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-006641 (BR17_TS6_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-006642 (BR17_TS6_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-006646 (BR17_TS6_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-006647 (BR17_TS6_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-006648 (BR17_TS6_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-006649 (BR17_TS6_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-006650 (BR17_TS6_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-006651 (BR17_TS6_TC12) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006652 (BR17_TS6_TC13) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006653 (BR17_TS6_TC14) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-006654 (BR17_TS6_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-006655 (BR17_TS6_TC16) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-006656 (BR17_TS6_TC17) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-006657 (BR17_TS6_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006658 (BR17_TS6_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006659 (BR17_TS6_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006661 (BR17_TS6_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-006662 (BR17_TS6_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006663 (BR17_TS6_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-006665 (BR17_TS6_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-006666 (BR17_TS7_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-006668 (BR17_TS7_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-006669 (BR17_TS7_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-006670 (BR17_TS7_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-006672 (BR17_TS7_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-006673 (BR17_TS7_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-006677 (BR17_TS7_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-006678 (BR17_TS7_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-006679 (BR17_TS7_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-006680 (BR17_TS7_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-006681 (BR17_TS7_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-006682 (BR17_TS7_TC12) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-006683 (BR17_TS7_TC13) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006684 (BR17_TS7_TC14) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006685 (BR17_TS7_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-006686 (BR17_TS7_TC16) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-006687 (BR17_TS7_TC17) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-006688 (BR17_TS7_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-006689 (BR17_TS7_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006690 (BR17_TS7_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006691 (BR17_TS7_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006693 (BR17_TS7_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-006694 (BR17_TS7_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006695 (BR17_TS7_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-006697 (BR17_TS7_TC25) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-006698 (BR17_TS8_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-006700 (BR17_TS8_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-006701 (BR17_TS8_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-006702 (BR17_TS8_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-006704 (BR17_TS8_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-006705 (BR17_TS8_TC6) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-006709 (BR17_TS8_TC7) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-006710 (BR17_TS8_TC8) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-006711 (BR17_TS8_TC9) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-006712 (BR17_TS8_TC10) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-006713 (BR17_TS8_TC11) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-006714 (BR17_TS8_TC12) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-006715 (BR17_TS8_TC13) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006716 (BR17_TS8_TC14) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-006717 (BR17_TS8_TC15) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-006718 (BR17_TS8_TC16) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-006719 (BR17_TS8_TC17) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-006720 (BR17_TS8_TC18) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-006721 (BR17_TS8_TC19) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006722 (BR17_TS8_TC20) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006723 (BR17_TS8_TC21) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006725 (BR17_TS8_TC22) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-006726 (BR17_TS8_TC23) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006727 (BR17_TS8_TC24) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-006729 (BR17_TS8_TC25) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-006730 (BR17_TS9_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-006731 (BR17_TS9_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-006733 (BR17_TS9_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-006734 (BR17_TS10_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-006735 (BR17_TS10_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006736 (BR17_TS10_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006737 (BR17_TS11_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-006738 (BR17_TS11_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006739 (BR17_TS11_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006740 (BR17_TS12_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-006741 (BR17_TS12_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006742 (BR17_TS12_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006743 (BR17_TS13_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-006744 (BR17_TS13_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-006746 (BR17_TS14_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-006747 (BR17_TS14_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006748 (BR17_TS14_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-006749 (BR17_TS15_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-006750 (BR17_TS15_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006751 (BR17_TS15_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-006752 (BR17_TS16_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-006753 (BR17_TS16_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006754 (BR17_TS16_TC4) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-006755 (BR17_TS17_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification → approved (support to confirm)<br>• TC-006756 (BR17_TS17_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006757 (BR17_TS17_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm)<br>• TC-006758 (BR17_TS18_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved (support to confirm)<br>• TC-006759 (BR17_TS18_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006760 (BR17_TS18_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm)<br>• TC-006761 (BR17_TS19_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification → approved (support to confirm)<br>• TC-006762 (BR17_TS19_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006763 (BR17_TS19_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification (card issuer declines) → declined (support to confirm)<br>• TC-006764 (BR17_TS20_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved (support to confirm)<br>• TC-006765 (BR17_TS20_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006766 (BR17_TS20_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification (card issuer declines) → declined (support to confirm)<br>• TC-006767 (BR17_TS21_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-006768 (BR17_TS21_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-006770 (BR17_TS22_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-006771 (BR17_TS22_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006772 (BR17_TS22_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006773 (BR17_TS23_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-006774 (BR17_TS23_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006775 (BR17_TS23_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006776 (BR17_TS24_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-006777 (BR17_TS24_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006778 (BR17_TS24_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006779 (BR17_TS25_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-006780 (BR17_TS25_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-006782 (BR17_TS26_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-006783 (BR17_TS26_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006784 (BR17_TS26_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006785 (BR17_TS27_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-006786 (BR17_TS27_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006787 (BR17_TS27_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006788 (BR17_TS28_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-006789 (BR17_TS28_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006790 (BR17_TS28_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006791 (BR17_TS29_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-006792 (BR17_TS29_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-006794 (BR17_TS30_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-006795 (BR17_TS30_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006796 (BR17_TS30_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-006797 (BR17_TS31_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-006798 (BR17_TS31_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006799 (BR17_TS31_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-006800 (BR17_TS32_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-006801 (BR17_TS32_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006802 (BR17_TS32_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-006803 (BR17_TS33_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-006804 (BR17_TS33_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-006806 (BR17_TS34_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-006807 (BR17_TS34_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006808 (BR17_TS34_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-006809 (BR17_TS35_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-006810 (BR17_TS35_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006811 (BR17_TS35_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-006812 (BR17_TS36_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-006813 (BR17_TS36_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006814 (BR17_TS36_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-006815 (BR17_TS37_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-006816 (BR17_TS37_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-006818 (BR17_TS38_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-006819 (BR17_TS38_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006820 (BR17_TS38_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006821 (BR17_TS39_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-006822 (BR17_TS39_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006823 (BR17_TS39_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-006824 (BR17_TS40_TC1) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-006825 (BR17_TS40_TC2) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-006826 (BR17_TS40_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-006599** (BR17_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-006599.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006599.json>))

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
      "AccountNumber": "052680190489567832329689",
      "CardDiscretionaryBlockData": "858749838304432663838609638096347584519111835881917",
      "EncryptedPINBlockData": "643F77344EB69BAFAB80EE06FA06728D0ECC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "065991",
      "ApprovalNumber": "QZG2NT",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-006599.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006599.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 225 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>225</td><td>TC-006556 (step 2), TC-006561 (step 2), TC-006567 (step 2), TC-006572 (step 2), TC-006579 (step 2), TC-006584 (step 2), TC-006590 (step 2), TC-006595 (step 2), TC-006599, TC-006601, TC-006602, TC-006603, TC-006605, TC-006606, TC-006610, TC-006611, TC-006612, TC-006613, TC-006614, TC-006615, TC-006616, TC-006616 (step 2), TC-006617, TC-006618, TC-006618 (step 3), TC-006619, TC-006620, TC-006621, TC-006622, TC-006622 (step 2), TC-006623, TC-006623 (step 2), TC-006623 (step 3), TC-006624, TC-006624 (step 2), TC-006625, TC-006626, TC-006628, TC-006630, TC-006632, TC-006633, TC-006634, TC-006635, TC-006637, TC-006638, TC-006639, TC-006641, TC-006642, TC-006646, TC-006647, TC-006648, TC-006649, TC-006649 (step 2), TC-006650, TC-006651, TC-006651 (step 3), TC-006652, TC-006653, TC-006654, TC-006655, TC-006655 (step 2), TC-006656, TC-006656 (step 2), TC-006656 (step 3), TC-006657, TC-006657 (step 2), TC-006658, TC-006659, TC-006661, TC-006662, TC-006663, TC-006665, TC-006666, TC-006668, TC-006669, TC-006670, TC-006672, TC-006673, TC-006677, TC-006678, TC-006679, TC-006680, TC-006681, TC-006681 (step 2), TC-006682, TC-006683, TC-006683 (step 3), TC-006684, TC-006685, TC-006686, TC-006687, TC-006687 (step 2), TC-006688, TC-006688 (step 2), TC-006688 (step 3), TC-006689, TC-006689 (step 2), TC-006690, TC-006691, TC-006693, TC-006694, TC-006695, TC-006697, TC-006698, TC-006700, TC-006701, TC-006702, TC-006704, TC-006705, TC-006709, TC-006710, TC-006711, TC-006712, TC-006713, TC-006713 (step 2), TC-006714, TC-006715, TC-006715 (step 3), TC-006716, TC-006717, TC-006718, TC-006719, TC-006719 (step 2), TC-006720, TC-006720 (step 2), TC-006720 (step 3), TC-006721, TC-006721 (step 2), TC-006722, TC-006723, TC-006725, TC-006726, TC-006727, TC-006729, TC-006730, TC-006731, TC-006733, TC-006733 (step 2), TC-006734, TC-006735, TC-006736, TC-006737, TC-006738, TC-006739, TC-006740, TC-006741, TC-006742, TC-006743, TC-006744, TC-006746, TC-006747, TC-006748, TC-006749, TC-006750, TC-006751, TC-006752, TC-006753, TC-006754, TC-006755, TC-006756, TC-006757, TC-006758, TC-006759, TC-006760, TC-006761, TC-006762, TC-006763, TC-006764, TC-006765, TC-006766, TC-006767, TC-006768, TC-006770, TC-006771, TC-006772, TC-006773, TC-006774, TC-006775, TC-006776, TC-006777, TC-006778, TC-006779, TC-006780, TC-006782, TC-006783, TC-006784, TC-006785, TC-006786, TC-006787, TC-006788, TC-006789, TC-006790, TC-006791, TC-006792, TC-006794, TC-006795, TC-006796, TC-006797, TC-006798, TC-006799, TC-006800, TC-006801, TC-006802, TC-006803, TC-006804, TC-006806, TC-006807, TC-006808, TC-006809, TC-006810, TC-006811, TC-006812, TC-006813, TC-006814, TC-006815, TC-006816, TC-006818, TC-006819, TC-006820, TC-006821, TC-006822, TC-006823, TC-006824, TC-006825, TC-006826</td></tr></tbody></table>

</details>

---

## Defect 7: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-006605**<br>**Test case IDs:** TC-006605, TC-006641, TC-006672, TC-006704<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-006605** (BR17_TS5_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-006641 (BR17_TS6_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-006672 (BR17_TS7_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-006704 (BR17_TS8_TC5) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-006605** (BR17_TS5_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-006605.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006605.json>))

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
      "AccountNumber": "052680190489567832329689",
      "CardDiscretionaryBlockData": "858749838304432663838609638096347584519111835881917",
      "EncryptedPINBlockData": "643F77344EB69BAFAB80EE06FA06728D0ECC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "066051",
      "ApprovalNumber": "QZG2NT",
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
          "VariableInformation": "01792527"  // ❌ ACTUAL "01792527" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `01792527` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '01792527' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-006605.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006605.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>01792527</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-006605</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>02731951</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-006704</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>21794036</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-006641</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>22660474</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-006672</td></tr></tbody></table>

</details>

---

## Defect 8: Step message label does not match the transaction actually sent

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-006733**<br>**Test case IDs:** TC-006733<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-006733** (BR17_TS9_TC3) - BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-006733** (BR17_TS9_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-006733.step1.return.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006733.step1.return.json>))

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
      "AccountNumber": "142434969192568420802879",
      "CardDiscretionaryBlockData": "325877725572358863984199904273209388209729800726861",
      "EncryptedPINBlockData": "F4F98DFAF2683716174309F42249A36F37A1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "067331",
      "ApprovalNumber": "1K7IOA",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-006733.step2.void-return.json](<../../../Full-run-11_Dec/incomm_stored_value/test_data/TD-TC-006733.step2.void-return.json>))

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
      "AccountNumber": "142434969192568420802879",
      "CardDiscretionaryBlockData": "325877725572358863984199904273209388209729800726861",
      "EncryptedPINBlockData": "D5974B3F9503DE882FAFFA34362EC8B0FC6E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "067331",
      "ApprovalNumber": "25GYUG",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/incomm_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-006733 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

None.

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233028Z` · 2026-12-12 23:34 UTC
