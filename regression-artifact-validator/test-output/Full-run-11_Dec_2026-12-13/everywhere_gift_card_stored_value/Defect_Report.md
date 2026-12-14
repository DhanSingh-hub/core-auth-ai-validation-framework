# Full-run-11_Dec - everywhere_gift_card_stored_value (BR25 BUYPASS ATL105 Everywhere Gift Card Stored Value): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/everywhere_gift_card_stored_value](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value>) - BR `everywhere_gift_card_stored_value` (BR25 BUYPASS ATL105 Everywhere Gift Card Stored Value, build `full-atl105-168c5457e9`), validated only from this run's own files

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

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 228; **status_reasons:** `pending_sme` 228 · `needs_client_input` 150 · `requires_review` 224 (of 228 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 224 of these test cases (status_reasons: `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224).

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

Rules on 100%: 377/377 test data files and 228/228 test cases evaluated by 112 rules; AI review: 25/25 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**8 defects** (7 test data · 1 test design · 0 BR / scenario) in 224 test cases and 373 test data files; High 5 · Medium 2 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>2</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>52</td><td>52</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>44</td><td>48</td></tr>
<tr><td>4</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>8</td><td>8</td></tr>
<tr><td>5</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>6</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>189</td><td>214</td></tr>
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

**224 test cases · 321 test data files** (187 positive / 37 negative)<br>**DEV status of these test cases:** `pending_sme` 224 · `needs_client_input` 147 · `requires_review` 224<br>**Example:** **TC-008952**<br>**Test case IDs:** TC-008952..TC-008961, TC-008963..TC-008972, TC-008974..TC-008997, TC-008999..TC-009001, TC-009003..TC-009004, TC-009008..TC-009024, TC-009026, TC-009028, TC-009030..TC-009034, TC-009036..TC-009038, TC-009040..TC-009041, TC-009045..TC-009058, TC-009060..TC-009062, TC-009064..TC-009065, TC-009067..TC-009069, TC-009071..TC-009072, TC-009076..TC-009090, TC-009092..TC-009094, TC-009096..TC-009097, TC-009099..TC-009101, TC-009103..TC-009104, TC-009108..TC-009122, TC-009124..TC-009126, TC-009128..TC-009130, TC-009132..TC-009143, TC-009145..TC-009155, TC-009157..TC-009167, TC-009169..TC-009179, TC-009181..TC-009191, TC-009193..TC-009203, TC-009205..TC-009213<br>

<details><summary>All 224 test cases (ID - name)</summary>

• **TC-008952** (BR25_TS1_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-008953 (BR25_TS1_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-008954 (BR25_TS1_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008955 (BR25_TS1_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-008956 (BR25_TS1_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-008957 (BR25_TS1_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-008958 (BR25_TS1_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-008959 (BR25_TS1_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008960 (BR25_TS1_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008961 (BR25_TS1_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008963 (BR25_TS2_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008964 (BR25_TS2_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008965 (BR25_TS2_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008966 (BR25_TS2_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008967 (BR25_TS2_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008968 (BR25_TS2_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008969 (BR25_TS2_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008970 (BR25_TS2_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008971 (BR25_TS2_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008972 (BR25_TS2_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008974 (BR25_TS2_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008975 (BR25_TS3_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008976 (BR25_TS3_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008977 (BR25_TS3_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008978 (BR25_TS3_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008979 (BR25_TS3_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008980 (BR25_TS3_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008981 (BR25_TS3_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008982 (BR25_TS3_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008983 (BR25_TS3_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008984 (BR25_TS3_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008985 (BR25_TS3_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008986 (BR25_TS4_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008987 (BR25_TS4_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008988 (BR25_TS4_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008989 (BR25_TS4_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008990 (BR25_TS4_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008991 (BR25_TS4_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008992 (BR25_TS4_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008993 (BR25_TS4_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008994 (BR25_TS4_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008995 (BR25_TS4_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008996 (BR25_TS4_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008997 (BR25_TS5_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-008999 (BR25_TS5_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-009000 (BR25_TS5_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-009001 (BR25_TS5_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-009003 (BR25_TS5_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-009004 (BR25_TS5_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-009008 (BR25_TS5_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-009009 (BR25_TS5_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-009010 (BR25_TS5_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-009011 (BR25_TS5_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-009012 (BR25_TS5_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-009013 (BR25_TS5_TC12) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-009014 (BR25_TS5_TC13) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-009015 (BR25_TS5_TC14) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-009016 (BR25_TS5_TC15) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-009017 (BR25_TS5_TC16) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-009018 (BR25_TS5_TC17) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-009019 (BR25_TS5_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-009020 (BR25_TS5_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-009021 (BR25_TS5_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-009022 (BR25_TS5_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-009023 (BR25_TS5_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-009024 (BR25_TS5_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-009026 (BR25_TS5_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-009028 (BR25_TS5_TC25) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-009030 (BR25_TS5_TC26) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-009031 (BR25_TS5_TC27) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-009032 (BR25_TS5_TC28) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-009033 (BR25_TS5_TC29) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-009034 (BR25_TS6_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-009036 (BR25_TS6_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-009037 (BR25_TS6_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-009038 (BR25_TS6_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-009040 (BR25_TS6_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-009041 (BR25_TS6_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-009045 (BR25_TS6_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-009046 (BR25_TS6_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-009047 (BR25_TS6_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-009048 (BR25_TS6_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-009049 (BR25_TS6_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-009050 (BR25_TS6_TC12) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009051 (BR25_TS6_TC13) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009052 (BR25_TS6_TC14) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-009053 (BR25_TS6_TC15) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-009054 (BR25_TS6_TC16) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-009055 (BR25_TS6_TC17) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-009056 (BR25_TS6_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009057 (BR25_TS6_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009058 (BR25_TS6_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009060 (BR25_TS6_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-009061 (BR25_TS6_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009062 (BR25_TS6_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-009064 (BR25_TS6_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-009065 (BR25_TS7_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-009067 (BR25_TS7_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-009068 (BR25_TS7_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-009069 (BR25_TS7_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-009071 (BR25_TS7_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-009072 (BR25_TS7_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-009076 (BR25_TS7_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-009077 (BR25_TS7_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-009078 (BR25_TS7_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-009079 (BR25_TS7_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-009080 (BR25_TS7_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-009081 (BR25_TS7_TC12) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-009082 (BR25_TS7_TC13) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009083 (BR25_TS7_TC14) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009084 (BR25_TS7_TC15) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-009085 (BR25_TS7_TC16) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-009086 (BR25_TS7_TC17) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-009087 (BR25_TS7_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-009088 (BR25_TS7_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009089 (BR25_TS7_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009090 (BR25_TS7_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009092 (BR25_TS7_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-009093 (BR25_TS7_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009094 (BR25_TS7_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-009096 (BR25_TS7_TC25) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-009097 (BR25_TS8_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-009099 (BR25_TS8_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-009100 (BR25_TS8_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-009101 (BR25_TS8_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-009103 (BR25_TS8_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-009104 (BR25_TS8_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-009108 (BR25_TS8_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-009109 (BR25_TS8_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-009110 (BR25_TS8_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-009111 (BR25_TS8_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-009112 (BR25_TS8_TC12) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-009113 (BR25_TS8_TC13) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-009114 (BR25_TS8_TC14) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009115 (BR25_TS8_TC15) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009116 (BR25_TS8_TC16) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-009117 (BR25_TS8_TC17) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-009118 (BR25_TS8_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-009119 (BR25_TS8_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-009120 (BR25_TS8_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009121 (BR25_TS8_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009122 (BR25_TS8_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009124 (BR25_TS8_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-009125 (BR25_TS8_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009126 (BR25_TS8_TC25) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-009128 (BR25_TS8_TC26) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-009129 (BR25_TS9_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-009130 (BR25_TS9_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-009132 (BR25_TS9_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-009133 (BR25_TS10_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-009134 (BR25_TS10_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009135 (BR25_TS10_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009136 (BR25_TS11_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-009137 (BR25_TS11_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009138 (BR25_TS11_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009139 (BR25_TS12_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-009140 (BR25_TS12_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009141 (BR25_TS12_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009142 (BR25_TS13_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-009143 (BR25_TS13_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-009145 (BR25_TS14_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-009146 (BR25_TS14_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009147 (BR25_TS14_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-009148 (BR25_TS15_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-009149 (BR25_TS15_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009150 (BR25_TS15_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-009151 (BR25_TS16_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-009152 (BR25_TS16_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009153 (BR25_TS16_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-009154 (BR25_TS17_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-009155 (BR25_TS17_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-009157 (BR25_TS18_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-009158 (BR25_TS18_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009159 (BR25_TS18_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009160 (BR25_TS19_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-009161 (BR25_TS19_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009162 (BR25_TS19_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009163 (BR25_TS20_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-009164 (BR25_TS20_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009165 (BR25_TS20_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009166 (BR25_TS21_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-009167 (BR25_TS21_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-009169 (BR25_TS22_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-009170 (BR25_TS22_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009171 (BR25_TS22_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009172 (BR25_TS23_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-009173 (BR25_TS23_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009174 (BR25_TS23_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009175 (BR25_TS24_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-009176 (BR25_TS24_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009177 (BR25_TS24_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009178 (BR25_TS25_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-009179 (BR25_TS25_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-009181 (BR25_TS26_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-009182 (BR25_TS26_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009183 (BR25_TS26_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-009184 (BR25_TS27_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-009185 (BR25_TS27_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009186 (BR25_TS27_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-009187 (BR25_TS28_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-009188 (BR25_TS28_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009189 (BR25_TS28_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-009190 (BR25_TS29_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-009191 (BR25_TS29_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-009193 (BR25_TS30_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-009194 (BR25_TS30_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009195 (BR25_TS30_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-009196 (BR25_TS31_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-009197 (BR25_TS31_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009198 (BR25_TS31_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-009199 (BR25_TS32_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-009200 (BR25_TS32_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009201 (BR25_TS32_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-009202 (BR25_TS33_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-009203 (BR25_TS33_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-009205 (BR25_TS34_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-009206 (BR25_TS34_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009207 (BR25_TS34_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009208 (BR25_TS35_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-009209 (BR25_TS35_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009210 (BR25_TS35_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009211 (BR25_TS36_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-009212 (BR25_TS36_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009213 (BR25_TS36_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-008952** (BR25_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008952.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008952.json>))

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
      "AccountNumber": "111910251430102321419956",
      "CardDiscretionaryBlockData": "417397344877697360546138419124448281635192852206940",
      "EncryptedPINBlockData": "9A0624EFF1B81304C9610607565631A21FD8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "089521",
      "ApprovalNumber": "WROCCX",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-008952.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008952.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 321 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-009086 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>9</td><td>TC-009148, TC-009149, TC-009150, TC-009184, TC-009185, TC-009186, TC-009196, TC-009197, TC-009198</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>71</td><td>TC-008975, TC-008976, TC-008977, TC-008977 (step 2), TC-008978, TC-008978 (step 2), TC-008979, TC-008979 (step 2), TC-008979 (step 3), TC-008980, TC-008980 (step 2), TC-008981, TC-008981 (step 2), TC-008981 (step 3), TC-008981 (step 4), TC-008982, TC-008982 (step 2), TC-008983, TC-008983 (step 2), TC-008984, TC-008985, TC-009065, TC-009067, TC-009068, TC-009069, TC-009071, TC-009072, TC-009076, TC-009077, TC-009078, TC-009079, TC-009080, TC-009080 (step 2), TC-009081, TC-009081 (step 2), TC-009082, TC-009082 (step 2), TC-009082 (step 3), TC-009083, TC-009083 (step 2), TC-009083 (step 3), TC-009084, TC-009084 (step 2), TC-009085, TC-009085 (step 2), TC-009086, TC-009087, TC-009087 (step 2), TC-009087 (step 3), TC-009088, TC-009088 (step 2), TC-009089, TC-009089 (step 2), TC-009090, TC-009092, TC-009092 (step 2), TC-009093, TC-009094, TC-009096, TC-009136, TC-009137, TC-009138, TC-009160, TC-009161, TC-009162, TC-009172, TC-009173, TC-009174, TC-009208, TC-009209, TC-009210</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-009020 (step 2), TC-009054 (step 2), TC-009118 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>24</td><td>TC-009142, TC-009143, TC-009145, TC-009146, TC-009147, TC-009151, TC-009152, TC-009153, TC-009178, TC-009179, TC-009181, TC-009182, TC-009183, TC-009187, TC-009188, TC-009189, TC-009190, TC-009191, TC-009193, TC-009194, TC-009195, TC-009199, TC-009200, TC-009201</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>213</td><td>TC-008952, TC-008953, TC-008954, TC-008954 (step 2), TC-008955, TC-008955 (step 2), TC-008956, TC-008956 (step 2), TC-008956 (step 3), TC-008957, TC-008957 (step 2), TC-008958, TC-008958 (step 2), TC-008958 (step 3), TC-008958 (step 4), TC-008959, TC-008959 (step 2), TC-008960, TC-008960 (step 2), TC-008961, TC-008963, TC-008964, TC-008965, TC-008965 (step 2), TC-008966, TC-008966 (step 2), TC-008967, TC-008967 (step 2), TC-008967 (step 3), TC-008968, TC-008968 (step 2), TC-008969, TC-008969 (step 2), TC-008969 (step 3), TC-008969 (step 4), TC-008970, TC-008970 (step 2), TC-008971, TC-008971 (step 2), TC-008972, TC-008974, TC-008986, TC-008987, TC-008988, TC-008988 (step 2), TC-008989, TC-008989 (step 2), TC-008990, TC-008990 (step 2), TC-008990 (step 3), TC-008991, TC-008991 (step 2), TC-008992, TC-008992 (step 2), TC-008992 (step 3), TC-008992 (step 4), TC-008993, TC-008993 (step 2), TC-008994, TC-008994 (step 2), TC-008995, TC-008996, TC-008997, TC-008999, TC-009000, TC-009001, TC-009003, TC-009004, TC-009008, TC-009009, TC-009010, TC-009011, TC-009012, TC-009013, TC-009014, TC-009014 (step 2), TC-009015, TC-009015 (step 2), TC-009016, TC-009016 (step 2), TC-009016 (step 3), TC-009017, TC-009017 (step 2), TC-009017 (step 3), TC-009018, TC-009018 (step 2), TC-009019, TC-009019 (step 2), TC-009020, TC-009021, TC-009021 (step 2), TC-009021 (step 3), TC-009022, TC-009022 (step 2), TC-009023, TC-009023 (step 2), TC-009024, TC-009026, TC-009026 (step 2), TC-009028, TC-009030, TC-009031, TC-009032, TC-009033, TC-009034, TC-009036, TC-009037, TC-009038, TC-009040, TC-009041, TC-009045, TC-009046, TC-009047, TC-009048, TC-009048 (step 2), TC-009049, TC-009049 (step 2), TC-009050, TC-009050 (step 2), TC-009050 (step 3), TC-009051, TC-009051 (step 2), TC-009051 (step 3), TC-009052, TC-009052 (step 2), TC-009053, TC-009053 (step 2), TC-009054, TC-009055, TC-009055 (step 2), TC-009055 (step 3), TC-009056, TC-009056 (step 2), TC-009057, TC-009057 (step 2), TC-009058, TC-009060, TC-009060 (step 2), TC-009061, TC-009062, TC-009064, TC-009097, TC-009099, TC-009100, TC-009101, TC-009103, TC-009104, TC-009108, TC-009109, TC-009110, TC-009111, TC-009112, TC-009112 (step 2), TC-009113, TC-009113 (step 2), TC-009114, TC-009114 (step 2), TC-009114 (step 3), TC-009115, TC-009115 (step 2), TC-009115 (step 3), TC-009116, TC-009116 (step 2), TC-009117, TC-009117 (step 2), TC-009118, TC-009119, TC-009119 (step 2), TC-009119 (step 3), TC-009120, TC-009120 (step 2), TC-009121, TC-009121 (step 2), TC-009122, TC-009124, TC-009124 (step 2), TC-009125, TC-009126, TC-009128, TC-009129, TC-009130, TC-009132, TC-009132 (step 2), TC-009133, TC-009134, TC-009135, TC-009139, TC-009140, TC-009141, TC-009154, TC-009155, TC-009157, TC-009158, TC-009159, TC-009163, TC-009164, TC-009165, TC-009166, TC-009167, TC-009169, TC-009170, TC-009171, TC-009175, TC-009176, TC-009177, TC-009202, TC-009203, TC-009205, TC-009206, TC-009207, TC-009211, TC-009212, TC-009213</td></tr></tbody></table>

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

**52 test cases · 52 test data files** (52 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 37 · `requires_review` 52<br>**Example:** **TC-008959**<br>**Test case IDs:** TC-008959..TC-008961, TC-008970..TC-008972, TC-008982..TC-008984, TC-008993..TC-008995, TC-009022..TC-009024, TC-009056..TC-009058, TC-009088..TC-009090, TC-009120..TC-009122, TC-009130, TC-009134, TC-009137, TC-009140, TC-009143, TC-009146, TC-009149, TC-009152, TC-009155, TC-009158, TC-009161, TC-009164, TC-009167, TC-009170, TC-009173, TC-009176, TC-009179, TC-009182, TC-009185, TC-009188, TC-009191, TC-009194, TC-009197, TC-009200, TC-009203, TC-009206, TC-009209, TC-009212<br>

<details><summary>All 52 test cases (ID - name)</summary>

• **TC-008959** (BR25_TS1_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008960 (BR25_TS1_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008961 (BR25_TS1_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008970 (BR25_TS2_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008971 (BR25_TS2_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008972 (BR25_TS2_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008982 (BR25_TS3_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008983 (BR25_TS3_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008984 (BR25_TS3_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008993 (BR25_TS4_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008994 (BR25_TS4_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008995 (BR25_TS4_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009022 (BR25_TS5_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-009023 (BR25_TS5_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-009024 (BR25_TS5_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-009056 (BR25_TS6_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009057 (BR25_TS6_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009058 (BR25_TS6_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009088 (BR25_TS7_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009089 (BR25_TS7_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009090 (BR25_TS7_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009120 (BR25_TS8_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009121 (BR25_TS8_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009122 (BR25_TS8_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009130 (BR25_TS9_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-009134 (BR25_TS10_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009137 (BR25_TS11_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009140 (BR25_TS12_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009143 (BR25_TS13_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-009146 (BR25_TS14_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009149 (BR25_TS15_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009152 (BR25_TS16_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009155 (BR25_TS17_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-009158 (BR25_TS18_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009161 (BR25_TS19_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009164 (BR25_TS20_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009167 (BR25_TS21_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-009170 (BR25_TS22_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009173 (BR25_TS23_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009176 (BR25_TS24_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009179 (BR25_TS25_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-009182 (BR25_TS26_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009185 (BR25_TS27_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009188 (BR25_TS28_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009191 (BR25_TS29_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-009194 (BR25_TS30_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009197 (BR25_TS31_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009200 (BR25_TS32_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009203 (BR25_TS33_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-009206 (BR25_TS34_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009209 (BR25_TS35_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009212 (BR25_TS36_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-008959** (BR25_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008959.step1.purchase.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008959.step1.purchase.json>))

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
      "AccountNumber": "108848337697872041547128",
      "CardDiscretionaryBlockData": "332958885087885174496950098099498484809318303209150",
      "EncryptedPINBlockData": "3414467C865A2A10257F91BE985DD49ABF6D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "089591",
      "ApprovalNumber": "ZHGYMY",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-008959.step2.reversal.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008959.step2.reversal.json>))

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
      "AccountNumber": "108848337697872041547128",
      "CardDiscretionaryBlockData": "332958885087885174496950098099498484809318303209150",
      "EncryptedPINBlockData": "0A05D866C09895E7CC3A4134A9B5204D8B4B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "089591",
      "ApprovalNumber": "DJUI85",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-008959.step3.totals.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008959.step3.totals.json>))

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
      "HardwareVersion": "NW53BEJY",
      "SoftwareVersion": "VUK2CQ49",
      "FirmwareVersion": "5DH4O942",
      "SequenceNumber": "089592",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-008959.step3.totals.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008959.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 52 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>52</td><td>TC-008959 (step 3), TC-008960 (step 3), TC-008961 (step 2), TC-008970 (step 3), TC-008971 (step 3), TC-008972 (step 2), TC-008982 (step 3), TC-008983 (step 3), TC-008984 (step 2), TC-008993 (step 3), TC-008994 (step 3), TC-008995 (step 2), TC-009022 (step 3), TC-009023 (step 3), TC-009024 (step 2), TC-009056 (step 3), TC-009057 (step 3), TC-009058 (step 2), TC-009088 (step 3), TC-009089 (step 3), TC-009090 (step 2), TC-009120 (step 3), TC-009121 (step 3), TC-009122 (step 2), TC-009130 (step 2), TC-009134 (step 2), TC-009137 (step 2), TC-009140 (step 2), TC-009143 (step 2), TC-009146 (step 2), TC-009149 (step 2), TC-009152 (step 2), TC-009155 (step 2), TC-009158 (step 2), TC-009161 (step 2), TC-009164 (step 2), TC-009167 (step 2), TC-009170 (step 2), TC-009173 (step 2), TC-009176 (step 2), TC-009179 (step 2), TC-009182 (step 2), TC-009185 (step 2), TC-009188 (step 2), TC-009191 (step 2), TC-009194 (step 2), TC-009197 (step 2), TC-009200 (step 2), TC-009203 (step 2), TC-009206 (step 2), TC-009209 (step 2), TC-009212 (step 2)</td></tr></tbody></table>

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

**44 test cases · 48 test data files** (41 positive / 3 negative)<br>**DEV status of these test cases:** `pending_sme` 44 · `needs_client_input` 19 · `requires_review` 44<br>**Example:** **TC-008952**<br>**Test case IDs:** TC-008952..TC-008961, TC-008963..TC-008972, TC-008974..TC-008996, TC-009031<br>

<details><summary>All 44 test cases (ID - name)</summary>

• **TC-008952** (BR25_TS1_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-008953 (BR25_TS1_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-008954 (BR25_TS1_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008955 (BR25_TS1_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-008956 (BR25_TS1_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-008957 (BR25_TS1_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-008958 (BR25_TS1_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-008959 (BR25_TS1_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008960 (BR25_TS1_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008961 (BR25_TS1_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-008963 (BR25_TS2_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008964 (BR25_TS2_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008965 (BR25_TS2_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008966 (BR25_TS2_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008967 (BR25_TS2_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008968 (BR25_TS2_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008969 (BR25_TS2_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008970 (BR25_TS2_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008971 (BR25_TS2_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008972 (BR25_TS2_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008974 (BR25_TS2_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008975 (BR25_TS3_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008976 (BR25_TS3_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008977 (BR25_TS3_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008978 (BR25_TS3_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008979 (BR25_TS3_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008980 (BR25_TS3_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008981 (BR25_TS3_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008982 (BR25_TS3_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008983 (BR25_TS3_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008984 (BR25_TS3_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008985 (BR25_TS3_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-008986 (BR25_TS4_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-008987 (BR25_TS4_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-008988 (BR25_TS4_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008989 (BR25_TS4_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-008990 (BR25_TS4_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-008991 (BR25_TS4_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-008992 (BR25_TS4_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-008993 (BR25_TS4_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008994 (BR25_TS4_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008995 (BR25_TS4_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008996 (BR25_TS4_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009031 (BR25_TS5_TC27) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-008952** (BR25_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-008952.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008952.json>))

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
      "AccountNumber": "111910251430102321419956",
      "CardDiscretionaryBlockData": "417397344877697360546138419124448281635192852206940",
      "EncryptedPINBlockData": "9A0624EFF1B81304C9610607565631A21FD8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "089521",
      "ApprovalNumber": "WROCCX",  // ❌ ACTUAL "WROCCX" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `WROCCX` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-008952.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008952.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 48 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1Z6Y1N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008992</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2H9TUX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008968</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3K2YZQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008970</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>786NLG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008981</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>85LNBH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008956 (step 3)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8MCH7Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008965</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>936GJ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008954</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9WMXS8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008955</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A2DNC3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008979 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ADJSZR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008972</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ARLQCK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008967 (step 3)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B4X9I5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008980</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C74082</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008958</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C7F1HI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008957</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ERC2YD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008961</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FFASIB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008956</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FNJTWK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008991</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GYG99K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008994</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HBYZQZ</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008975, TC-008976, TC-008985</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HRG5VL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008990</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HWIE1S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008979</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JMMT9O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008984</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KSRBXS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008989</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KYPEOI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008995</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L6G952</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008971</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LFK3AQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008983</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O7WKXE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008969</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QJMLC5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008966</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R4UXBJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008977</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RQDEST</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008967</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RVX2HM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008960</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SLAF02</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008978</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SZ4EC2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008990 (step 3)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TKY8BY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008982</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U371UC</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008963, TC-008964, TC-008974</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WPXPWQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-009031</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WROCCX</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-008952, TC-008953</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XCIC5L</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-008986, TC-008987, TC-008996</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XKDWAA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008988</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZHGYMY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008959</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZV2QG0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-008993</td></tr></tbody></table>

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

**8 test cases · 8 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>**Example:** **TC-009023**<br>**Test case IDs:** TC-009023, TC-009057, TC-009089, TC-009121, TC-009143, TC-009146, TC-009149, TC-009152<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-009023** (BR25_TS5_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-009057 (BR25_TS6_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009089 (BR25_TS7_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009121 (BR25_TS8_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009143 (BR25_TS13_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-009146 (BR25_TS14_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009149 (BR25_TS15_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009152 (BR25_TS16_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-009023** (BR25_TS5_TC22) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-009023.step1.auth-only.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009023.step1.auth-only.json>))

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
      "AccountNumber": "002903986121946559091314",
      "CardDiscretionaryBlockData": "761661463339751086781729215805855341824100250847116",
      "EncryptedPINBlockData": "41368FBFFBDBDAA88935A8C3B0FBDE0B6B20",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "090231",
      "ApprovalNumber": "CS4LX1",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-009023.step2.completion.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009023.step2.completion.json>))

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
      "AccountNumber": "002903986121946559091314",
      "CardDiscretionaryBlockData": "761661463339751086781729215805855341824100250847116",
      "EncryptedPINBlockData": "7CA4F0AB14DB0D9593DAB65397D92E2F43A5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "090231",
      "ApprovalNumber": "BC897A",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-009023.step3.totals.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009023.step3.totals.json>))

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
      "HardwareVersion": "ERLRHAP0",
      "SoftwareVersion": "6NKO55WI",
      "FirmwareVersion": "Q6M7I1DT",
      "SequenceNumber": "090232",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "0804",  // ❌ ACTUAL "0804" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `0804` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '0804' is not a Card Label code<br><br>**Check by hand:** [TD-TC-009023.step3.totals.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009023.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0804</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-009023 (step 3)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2373</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-009121 (step 3)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>3135</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-009143 (step 2)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4249</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-009152 (step 2)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5768</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-009149 (step 2)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6207</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-009089 (step 3)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8687</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-009146 (step 2)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9154</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-009057 (step 3)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-009030**<br>**Test case IDs:** TC-009030, TC-009064, TC-009096, TC-009128<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-009030** (BR25_TS5_TC26) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-009064 (BR25_TS6_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-009096 (BR25_TS7_TC25) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-009128 (BR25_TS8_TC26) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-009030** (BR25_TS5_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-009030.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009030.json>))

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
      "AccountNumber": "618803957292318676982118",
      "CardDiscretionaryBlockData": "941762667482392492696385533078638476768232983064592",
      "EncryptedPINBlockData": "E6B9FB48C0EFFBCDF26B714841D743FCD611",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "090301",
      "ApprovalNumber": "WPXPWQ",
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
          "VariableInformation": "7815"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-009030.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009030.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-009030, TC-009064, TC-009096, TC-009128</td></tr></tbody></table>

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

**189 test cases · 214 test data files** (155 positive / 34 negative)<br>**DEV status of these test cases:** `pending_sme` 189 · `needs_client_input` 130 · `requires_review` 189<br>**Example:** **TC-008997**<br>**Test case IDs:** TC-008954, TC-008959, TC-008965, TC-008970, TC-008977, TC-008982, TC-008988, TC-008993, TC-008997, TC-008999..TC-009001, TC-009003..TC-009004, TC-009008..TC-009024, TC-009026, TC-009028, TC-009030..TC-009034, TC-009036..TC-009038, TC-009040..TC-009041, TC-009045..TC-009058, TC-009060..TC-009062, TC-009064..TC-009065, TC-009067..TC-009069, TC-009071..TC-009072, TC-009076..TC-009090, TC-009092..TC-009094, TC-009096..TC-009097, TC-009099..TC-009101, TC-009103..TC-009104, TC-009108..TC-009122, TC-009124..TC-009126, TC-009128..TC-009130, TC-009132..TC-009143, TC-009145..TC-009155, TC-009157..TC-009167, TC-009169..TC-009179, TC-009181..TC-009191, TC-009193..TC-009203, TC-009205..TC-009213<br>

<details><summary>All 189 test cases (ID - name)</summary>

• TC-008954 (BR25_TS1_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-008959 (BR25_TS1_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-008965 (BR25_TS2_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008970 (BR25_TS2_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008977 (BR25_TS3_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008982 (BR25_TS3_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-008988 (BR25_TS4_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-008993 (BR25_TS4_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-008997** (BR25_TS5_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-008999 (BR25_TS5_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-009000 (BR25_TS5_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-009001 (BR25_TS5_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-009003 (BR25_TS5_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-009004 (BR25_TS5_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-009008 (BR25_TS5_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-009009 (BR25_TS5_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-009010 (BR25_TS5_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-009011 (BR25_TS5_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-009012 (BR25_TS5_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-009013 (BR25_TS5_TC12) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-009014 (BR25_TS5_TC13) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-009015 (BR25_TS5_TC14) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-009016 (BR25_TS5_TC15) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-009017 (BR25_TS5_TC16) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-009018 (BR25_TS5_TC17) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-009019 (BR25_TS5_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-009020 (BR25_TS5_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm)<br>• TC-009021 (BR25_TS5_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-009022 (BR25_TS5_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-009023 (BR25_TS5_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-009024 (BR25_TS5_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-009026 (BR25_TS5_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-009028 (BR25_TS5_TC25) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-009030 (BR25_TS5_TC26) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-009031 (BR25_TS5_TC27) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-009032 (BR25_TS5_TC28) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-009033 (BR25_TS5_TC29) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-009034 (BR25_TS6_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-009036 (BR25_TS6_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-009037 (BR25_TS6_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-009038 (BR25_TS6_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-009040 (BR25_TS6_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-009041 (BR25_TS6_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-009045 (BR25_TS6_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-009046 (BR25_TS6_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-009047 (BR25_TS6_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-009048 (BR25_TS6_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-009049 (BR25_TS6_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-009050 (BR25_TS6_TC12) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009051 (BR25_TS6_TC13) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009052 (BR25_TS6_TC14) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-009053 (BR25_TS6_TC15) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-009054 (BR25_TS6_TC16) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-009055 (BR25_TS6_TC17) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-009056 (BR25_TS6_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009057 (BR25_TS6_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009058 (BR25_TS6_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009060 (BR25_TS6_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-009061 (BR25_TS6_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009062 (BR25_TS6_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-009064 (BR25_TS6_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-009065 (BR25_TS7_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-009067 (BR25_TS7_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-009068 (BR25_TS7_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-009069 (BR25_TS7_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-009071 (BR25_TS7_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-009072 (BR25_TS7_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-009076 (BR25_TS7_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-009077 (BR25_TS7_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-009078 (BR25_TS7_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-009079 (BR25_TS7_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-009080 (BR25_TS7_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-009081 (BR25_TS7_TC12) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-009082 (BR25_TS7_TC13) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009083 (BR25_TS7_TC14) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009084 (BR25_TS7_TC15) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-009085 (BR25_TS7_TC16) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-009086 (BR25_TS7_TC17) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-009087 (BR25_TS7_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-009088 (BR25_TS7_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009089 (BR25_TS7_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009090 (BR25_TS7_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009092 (BR25_TS7_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-009093 (BR25_TS7_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009094 (BR25_TS7_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-009096 (BR25_TS7_TC25) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-009097 (BR25_TS8_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-009099 (BR25_TS8_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-009100 (BR25_TS8_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-009101 (BR25_TS8_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-009103 (BR25_TS8_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-009104 (BR25_TS8_TC7) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-009108 (BR25_TS8_TC8) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-009109 (BR25_TS8_TC9) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-009110 (BR25_TS8_TC10) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-009111 (BR25_TS8_TC11) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-009112 (BR25_TS8_TC12) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-009113 (BR25_TS8_TC13) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-009114 (BR25_TS8_TC14) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009115 (BR25_TS8_TC15) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-009116 (BR25_TS8_TC16) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-009117 (BR25_TS8_TC17) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-009118 (BR25_TS8_TC18) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm)<br>• TC-009119 (BR25_TS8_TC19) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-009120 (BR25_TS8_TC20) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009121 (BR25_TS8_TC21) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009122 (BR25_TS8_TC22) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009124 (BR25_TS8_TC23) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-009125 (BR25_TS8_TC24) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009126 (BR25_TS8_TC25) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-009128 (BR25_TS8_TC26) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-009129 (BR25_TS9_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-009130 (BR25_TS9_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-009132 (BR25_TS9_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-009133 (BR25_TS10_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-009134 (BR25_TS10_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009135 (BR25_TS10_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009136 (BR25_TS11_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-009137 (BR25_TS11_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009138 (BR25_TS11_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009139 (BR25_TS12_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-009140 (BR25_TS12_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009141 (BR25_TS12_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009142 (BR25_TS13_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-009143 (BR25_TS13_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-009145 (BR25_TS14_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-009146 (BR25_TS14_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009147 (BR25_TS14_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-009148 (BR25_TS15_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-009149 (BR25_TS15_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009150 (BR25_TS15_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-009151 (BR25_TS16_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-009152 (BR25_TS16_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009153 (BR25_TS16_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-009154 (BR25_TS17_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved<br>• TC-009155 (BR25_TS17_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved<br>• TC-009157 (BR25_TS18_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm)<br>• TC-009158 (BR25_TS18_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009159 (BR25_TS18_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009160 (BR25_TS19_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm)<br>• TC-009161 (BR25_TS19_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009162 (BR25_TS19_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009163 (BR25_TS20_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm)<br>• TC-009164 (BR25_TS20_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009165 (BR25_TS20_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009166 (BR25_TS21_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved<br>• TC-009167 (BR25_TS21_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved<br>• TC-009169 (BR25_TS22_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm)<br>• TC-009170 (BR25_TS22_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009171 (BR25_TS22_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009172 (BR25_TS23_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm)<br>• TC-009173 (BR25_TS23_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009174 (BR25_TS23_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009175 (BR25_TS24_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm)<br>• TC-009176 (BR25_TS24_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009177 (BR25_TS24_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009178 (BR25_TS25_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved<br>• TC-009179 (BR25_TS25_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved<br>• TC-009181 (BR25_TS26_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm)<br>• TC-009182 (BR25_TS26_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009183 (BR25_TS26_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-009184 (BR25_TS27_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm)<br>• TC-009185 (BR25_TS27_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009186 (BR25_TS27_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-009187 (BR25_TS28_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm)<br>• TC-009188 (BR25_TS28_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009189 (BR25_TS28_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm)<br>• TC-009190 (BR25_TS29_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved<br>• TC-009191 (BR25_TS29_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved<br>• TC-009193 (BR25_TS30_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm)<br>• TC-009194 (BR25_TS30_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009195 (BR25_TS30_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-009196 (BR25_TS31_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm)<br>• TC-009197 (BR25_TS31_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009198 (BR25_TS31_TC4) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-009199 (BR25_TS32_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm)<br>• TC-009200 (BR25_TS32_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009201 (BR25_TS32_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm)<br>• TC-009202 (BR25_TS33_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved<br>• TC-009203 (BR25_TS33_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved<br>• TC-009205 (BR25_TS34_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm)<br>• TC-009206 (BR25_TS34_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009207 (BR25_TS34_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009208 (BR25_TS35_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm)<br>• TC-009209 (BR25_TS35_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009210 (BR25_TS35_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-009211 (BR25_TS36_TC1) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm)<br>• TC-009212 (BR25_TS36_TC2) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-009213 (BR25_TS36_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-008997** (BR25_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-008997.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008997.json>))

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
      "AccountNumber": "618803957292318676982118",
      "CardDiscretionaryBlockData": "941762667482392492696385533078638476768232983064592",
      "EncryptedPINBlockData": "E6B9FB48C0EFFBCDF26B714841D743FCD611",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "089971",
      "ApprovalNumber": "WPXPWQ",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-008997.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-008997.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 214 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>214</td><td>TC-008954 (step 2), TC-008959 (step 2), TC-008965 (step 2), TC-008970 (step 2), TC-008977 (step 2), TC-008982 (step 2), TC-008988 (step 2), TC-008993 (step 2), TC-008997, TC-008999, TC-009000, TC-009001, TC-009003, TC-009004, TC-009008, TC-009009, TC-009010, TC-009011, TC-009012, TC-009013, TC-009014, TC-009014 (step 2), TC-009015, TC-009016, TC-009016 (step 3), TC-009017, TC-009018, TC-009019, TC-009020, TC-009020 (step 2), TC-009021, TC-009021 (step 2), TC-009021 (step 3), TC-009022, TC-009022 (step 2), TC-009023, TC-009024, TC-009026, TC-009028, TC-009030, TC-009031, TC-009032, TC-009033, TC-009034, TC-009036, TC-009037, TC-009038, TC-009040, TC-009041, TC-009045, TC-009046, TC-009047, TC-009048, TC-009048 (step 2), TC-009049, TC-009050, TC-009050 (step 3), TC-009051, TC-009052, TC-009053, TC-009054, TC-009054 (step 2), TC-009055, TC-009055 (step 2), TC-009055 (step 3), TC-009056, TC-009056 (step 2), TC-009057, TC-009058, TC-009060, TC-009061, TC-009062, TC-009064, TC-009065, TC-009067, TC-009068, TC-009069, TC-009071, TC-009072, TC-009076, TC-009077, TC-009078, TC-009079, TC-009080, TC-009080 (step 2), TC-009081, TC-009082, TC-009082 (step 3), TC-009083, TC-009084, TC-009085, TC-009086, TC-009086 (step 2), TC-009087, TC-009087 (step 2), TC-009087 (step 3), TC-009088, TC-009088 (step 2), TC-009089, TC-009090, TC-009092, TC-009093, TC-009094, TC-009096, TC-009097, TC-009099, TC-009100, TC-009101, TC-009103, TC-009104, TC-009108, TC-009109, TC-009110, TC-009111, TC-009112, TC-009112 (step 2), TC-009113, TC-009114, TC-009114 (step 3), TC-009115, TC-009116, TC-009117, TC-009118, TC-009118 (step 2), TC-009119, TC-009119 (step 2), TC-009119 (step 3), TC-009120, TC-009120 (step 2), TC-009121, TC-009122, TC-009124, TC-009125, TC-009126, TC-009128, TC-009129, TC-009130, TC-009132, TC-009132 (step 2), TC-009133, TC-009134, TC-009135, TC-009136, TC-009137, TC-009138, TC-009139, TC-009140, TC-009141, TC-009142, TC-009143, TC-009145, TC-009146, TC-009147, TC-009148, TC-009149, TC-009150, TC-009151, TC-009152, TC-009153, TC-009154, TC-009155, TC-009157, TC-009158, TC-009159, TC-009160, TC-009161, TC-009162, TC-009163, TC-009164, TC-009165, TC-009166, TC-009167, TC-009169, TC-009170, TC-009171, TC-009172, TC-009173, TC-009174, TC-009175, TC-009176, TC-009177, TC-009178, TC-009179, TC-009181, TC-009182, TC-009183, TC-009184, TC-009185, TC-009186, TC-009187, TC-009188, TC-009189, TC-009190, TC-009191, TC-009193, TC-009194, TC-009195, TC-009196, TC-009197, TC-009198, TC-009199, TC-009200, TC-009201, TC-009202, TC-009203, TC-009205, TC-009206, TC-009207, TC-009208, TC-009209, TC-009210, TC-009211, TC-009212, TC-009213</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-009003**<br>**Test case IDs:** TC-009003, TC-009040, TC-009071, TC-009103<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-009003** (BR25_TS5_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-009040 (BR25_TS6_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-009071 (BR25_TS7_TC5) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-009103 (BR25_TS8_TC6) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-009003** (BR25_TS5_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-009003.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009003.json>))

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
      "AccountNumber": "618803957292318676982118",
      "CardDiscretionaryBlockData": "941762667482392492696385533078638476768232983064592",
      "EncryptedPINBlockData": "E6B9FB48C0EFFBCDF26B714841D743FCD611",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "090031",
      "ApprovalNumber": "WPXPWQ",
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
          "VariableInformation": "07529761"  // ❌ ACTUAL "07529761" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `07529761` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '07529761' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-009003.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009003.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>03701988</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-009040</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>07529761</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-009003</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>42239156</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-009103</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>45073893</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-009071</td></tr></tbody></table>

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-009132**<br>**Test case IDs:** TC-009132<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-009132** (BR25_TS9_TC3) - BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-009132** (BR25_TS9_TC3) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-009132.step1.return.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009132.step1.return.json>))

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
      "AccountNumber": "545759742652687067879024",
      "CardDiscretionaryBlockData": "849416586473409317034828155930358374551279756172890",
      "EncryptedPINBlockData": "1D5B99896C2EF0D33F2008DFEE9BE57901B3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "091321",
      "ApprovalNumber": "DNVJZO",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-009132.step2.void-return.json](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_data/TD-TC-009132.step2.void-return.json>))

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
      "AccountNumber": "545759742652687067879024",
      "CardDiscretionaryBlockData": "849416586473409317034828155930358374551279756172890",
      "EncryptedPINBlockData": "70AE0447F95D9D901306101916A0CF52C109",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "091321",
      "ApprovalNumber": "F66787",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/everywhere_gift_card_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-009132 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T232928Z` · 2026-12-12 23:34 UTC
