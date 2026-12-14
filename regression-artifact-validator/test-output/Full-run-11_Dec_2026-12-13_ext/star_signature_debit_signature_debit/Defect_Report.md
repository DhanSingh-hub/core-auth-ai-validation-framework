# Full-run-11_Dec - star_signature_debit_signature_debit (BR88 BUYPASS ATL105 STAR Signature Debit Signature Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/star_signature_debit_signature_debit](<../../../Full-run-11_Dec/star_signature_debit_signature_debit>) - BR `star_signature_debit_signature_debit` (BR88 BUYPASS ATL105 STAR Signature Debit Signature Debit, build `full-atl105-f07621c0c5`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

334 TCs (304 positive / 30 negative; 158 multi-step) · 0 test data files · 105 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 334; **status_reasons:** `pending_sme` 334 · `needs_client_input` 334 · `requires_review` 329 (of 334 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 304 of these test cases (status_reasons: `pending_sme` 304 · `needs_client_input` 304 · `requires_review` 304).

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

Rules on 100%: 0/0 test data files and 334/334 test cases evaluated by 142 rules; AI review: 6/6 failure patterns reviewed; 334 test case(s) have no test data file (readiness, not reported)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**2 defects** (0 test data · 2 test design · 0 BR / scenario) in 304 test cases and 0 test data files; High 2 · Medium 0 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-PRG-013</code> Signature Debit test case requests cash back</td><td>Test design defect</td><td>High</td><td>304</td><td>0</td></tr>
<tr><td>2</td><td><code>D-PRG-012</code> Transaction type not supported for Signature Debit card processing</td><td>Test design defect</td><td>High</td><td>5</td><td>0</td></tr>
</tbody>
</table>

---

## Defect 1: Signature Debit test case requests cash back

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

**304 test cases · 0 test data files** (304 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 304 · `needs_client_input` 304 · `requires_review` 304<br>**Example:** **TC-023415**<br>**Test case IDs:** TC-023415..TC-023428, TC-023430..TC-023443, TC-023445..TC-023475, TC-023477..TC-023495, TC-023497..TC-023509, TC-023511..TC-023545, TC-023547..TC-023577, TC-023579..TC-023608, TC-023610..TC-023640, TC-023642..TC-023654, TC-023656..TC-023659, TC-023662..TC-023671, TC-023673..TC-023676, TC-023679..TC-023686, TC-023688..TC-023690, TC-023693..TC-023700, TC-023702..TC-023704, TC-023707..TC-023714, TC-023716..TC-023718, TC-023721..TC-023728, TC-023730..TC-023732, TC-023735..TC-023742, TC-023744..TC-023746<br>

<details><summary>All 304 test cases (ID - name)</summary>

• **TC-023415** (BR88_TS1_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-023416 (BR88_TS1_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-023417 (BR88_TS1_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-023418 (BR88_TS1_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023419 (BR88_TS1_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-023420 (BR88_TS1_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-023421 (BR88_TS1_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023422 (BR88_TS1_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-023423 (BR88_TS1_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-023424 (BR88_TS1_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-023425 (BR88_TS1_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-023426 (BR88_TS1_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023427 (BR88_TS1_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-023428 (BR88_TS1_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-023430 (BR88_TS1_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-023431 (BR88_TS1_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-023432 (BR88_TS1_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-023433 (BR88_TS1_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023434 (BR88_TS1_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023435 (BR88_TS1_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023436 (BR88_TS1_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023437 (BR88_TS1_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023438 (BR88_TS1_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023439 (BR88_TS1_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023440 (BR88_TS1_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023441 (BR88_TS1_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023442 (BR88_TS1_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-023443 (BR88_TS1_TC31) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-023445 (BR88_TS1_TC32) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023446 (BR88_TS1_TC33) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-023447 (BR88_TS1_TC34) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023448 (BR88_TS2_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-023449 (BR88_TS2_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-023450 (BR88_TS2_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-023451 (BR88_TS2_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023452 (BR88_TS2_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-023453 (BR88_TS2_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-023454 (BR88_TS2_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023455 (BR88_TS2_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-023456 (BR88_TS2_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-023457 (BR88_TS2_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-023458 (BR88_TS2_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-023459 (BR88_TS2_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023460 (BR88_TS2_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-023461 (BR88_TS2_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-023462 (BR88_TS2_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-023463 (BR88_TS2_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-023464 (BR88_TS2_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-023465 (BR88_TS2_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023466 (BR88_TS2_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023467 (BR88_TS2_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023468 (BR88_TS2_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023469 (BR88_TS2_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023470 (BR88_TS2_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023471 (BR88_TS2_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023472 (BR88_TS2_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023473 (BR88_TS2_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023474 (BR88_TS2_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-023475 (BR88_TS2_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-023477 (BR88_TS2_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023478 (BR88_TS2_TC31) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-023479 (BR88_TS2_TC32) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023480 (BR88_TS3_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-023481 (BR88_TS3_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-023482 (BR88_TS3_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-023483 (BR88_TS3_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-023484 (BR88_TS3_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-023485 (BR88_TS3_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-023486 (BR88_TS3_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-023487 (BR88_TS3_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-023488 (BR88_TS3_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-023489 (BR88_TS3_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-023490 (BR88_TS3_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-023491 (BR88_TS3_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-023492 (BR88_TS3_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-023493 (BR88_TS3_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-023494 (BR88_TS3_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-023495 (BR88_TS3_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-023497 (BR88_TS3_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-023498 (BR88_TS3_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-023499 (BR88_TS3_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-023500 (BR88_TS3_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-023501 (BR88_TS3_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-023502 (BR88_TS3_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-023503 (BR88_TS3_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-023504 (BR88_TS3_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-023505 (BR88_TS3_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023506 (BR88_TS3_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-023507 (BR88_TS3_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023508 (BR88_TS3_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-023509 (BR88_TS3_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved<br>• TC-023511 (BR88_TS3_TC31) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-023512 (BR88_TS3_TC32) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-023513 (BR88_TS3_TC33) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-023514 (BR88_TS3_TC34) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023515 (BR88_TS3_TC35) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023516 (BR88_TS3_TC36) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-023517 (BR88_TS3_TC37) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-023518 (BR88_TS3_TC38) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-023519 (BR88_TS4_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023520 (BR88_TS4_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-023521 (BR88_TS4_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023522 (BR88_TS4_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023523 (BR88_TS4_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023524 (BR88_TS4_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-023525 (BR88_TS4_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023526 (BR88_TS4_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023527 (BR88_TS4_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-023528 (BR88_TS4_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-023529 (BR88_TS4_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-023530 (BR88_TS4_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023531 (BR88_TS4_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023532 (BR88_TS4_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023533 (BR88_TS4_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023534 (BR88_TS4_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023535 (BR88_TS4_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023536 (BR88_TS4_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023537 (BR88_TS4_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023538 (BR88_TS4_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023539 (BR88_TS4_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023540 (BR88_TS4_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023541 (BR88_TS4_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023542 (BR88_TS4_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023543 (BR88_TS4_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023544 (BR88_TS4_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-023545 (BR88_TS4_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-023547 (BR88_TS4_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023548 (BR88_TS4_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-023549 (BR88_TS4_TC31) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023550 (BR88_TS5_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023551 (BR88_TS5_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-023552 (BR88_TS5_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023553 (BR88_TS5_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023554 (BR88_TS5_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023555 (BR88_TS5_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-023556 (BR88_TS5_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023557 (BR88_TS5_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023558 (BR88_TS5_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-023559 (BR88_TS5_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-023560 (BR88_TS5_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-023561 (BR88_TS5_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023562 (BR88_TS5_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023563 (BR88_TS5_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023564 (BR88_TS5_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-023565 (BR88_TS5_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023566 (BR88_TS5_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023567 (BR88_TS5_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023568 (BR88_TS5_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023569 (BR88_TS5_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023570 (BR88_TS5_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023571 (BR88_TS5_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023572 (BR88_TS5_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023573 (BR88_TS5_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023574 (BR88_TS5_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023575 (BR88_TS5_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023576 (BR88_TS5_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-023577 (BR88_TS5_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-023579 (BR88_TS5_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023580 (BR88_TS5_TC31) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-023581 (BR88_TS5_TC32) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023582 (BR88_TS6_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023583 (BR88_TS6_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-023584 (BR88_TS6_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023585 (BR88_TS6_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023586 (BR88_TS6_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023587 (BR88_TS6_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-023588 (BR88_TS6_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023589 (BR88_TS6_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023590 (BR88_TS6_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-023591 (BR88_TS6_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-023592 (BR88_TS6_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-023593 (BR88_TS6_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023594 (BR88_TS6_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023595 (BR88_TS6_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023596 (BR88_TS6_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023597 (BR88_TS6_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023598 (BR88_TS6_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023599 (BR88_TS6_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023600 (BR88_TS6_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023601 (BR88_TS6_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023602 (BR88_TS6_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023603 (BR88_TS6_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023604 (BR88_TS6_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023605 (BR88_TS6_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023606 (BR88_TS6_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023607 (BR88_TS6_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-023608 (BR88_TS6_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-023610 (BR88_TS6_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023611 (BR88_TS6_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-023612 (BR88_TS6_TC31) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023613 (BR88_TS7_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-023614 (BR88_TS7_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-023615 (BR88_TS7_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-023616 (BR88_TS7_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-023617 (BR88_TS7_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-023618 (BR88_TS7_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-023619 (BR88_TS7_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-023620 (BR88_TS7_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-023621 (BR88_TS7_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-023622 (BR88_TS7_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-023623 (BR88_TS7_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-023624 (BR88_TS7_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-023625 (BR88_TS7_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-023626 (BR88_TS7_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-023627 (BR88_TS7_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-023628 (BR88_TS7_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-023629 (BR88_TS7_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-023630 (BR88_TS7_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-023631 (BR88_TS7_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-023632 (BR88_TS7_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-023633 (BR88_TS7_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-023634 (BR88_TS7_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-023635 (BR88_TS7_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-023636 (BR88_TS7_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023637 (BR88_TS7_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023638 (BR88_TS7_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023639 (BR88_TS7_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-023640 (BR88_TS7_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-023642 (BR88_TS7_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-023643 (BR88_TS7_TC31) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-023644 (BR88_TS7_TC32) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-023645 (BR88_TS8_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved<br>• TC-023646 (BR88_TS8_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-023647 (BR88_TS8_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-023648 (BR88_TS8_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-023649 (BR88_TS8_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023650 (BR88_TS8_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023651 (BR88_TS8_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-023652 (BR88_TS8_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-023653 (BR88_TS8_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-023654 (BR88_TS8_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-023656 (BR88_TS8_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023657 (BR88_TS8_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023658 (BR88_TS8_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023659 (BR88_TS8_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-023662 (BR88_TS9_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved<br>• TC-023663 (BR88_TS9_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-023664 (BR88_TS9_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-023665 (BR88_TS9_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-023666 (BR88_TS9_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023667 (BR88_TS9_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023668 (BR88_TS9_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-023669 (BR88_TS9_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-023670 (BR88_TS9_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-023671 (BR88_TS9_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-023673 (BR88_TS9_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023674 (BR88_TS9_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023675 (BR88_TS9_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023676 (BR88_TS9_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-023679 (BR88_TS10_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved<br>• TC-023680 (BR88_TS10_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-023681 (BR88_TS10_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-023682 (BR88_TS10_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-023683 (BR88_TS10_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023684 (BR88_TS10_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-023685 (BR88_TS10_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-023686 (BR88_TS10_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-023688 (BR88_TS10_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-023689 (BR88_TS10_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-023690 (BR88_TS10_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-023693 (BR88_TS11_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm)<br>• TC-023694 (BR88_TS11_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023695 (BR88_TS11_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023696 (BR88_TS11_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023697 (BR88_TS11_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023698 (BR88_TS11_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023699 (BR88_TS11_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023700 (BR88_TS11_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023702 (BR88_TS11_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023703 (BR88_TS11_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023704 (BR88_TS11_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023707 (BR88_TS12_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm)<br>• TC-023708 (BR88_TS12_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023709 (BR88_TS12_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023710 (BR88_TS12_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023711 (BR88_TS12_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023712 (BR88_TS12_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023713 (BR88_TS12_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023714 (BR88_TS12_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023716 (BR88_TS12_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023717 (BR88_TS12_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023718 (BR88_TS12_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023721 (BR88_TS13_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (support to confirm)<br>• TC-023722 (BR88_TS13_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023723 (BR88_TS13_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023724 (BR88_TS13_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023725 (BR88_TS13_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023726 (BR88_TS13_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023727 (BR88_TS13_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023728 (BR88_TS13_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023730 (BR88_TS13_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023731 (BR88_TS13_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023732 (BR88_TS13_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023735 (BR88_TS14_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm)<br>• TC-023736 (BR88_TS14_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-023737 (BR88_TS14_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-023738 (BR88_TS14_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-023739 (BR88_TS14_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023740 (BR88_TS14_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-023741 (BR88_TS14_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-023742 (BR88_TS14_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-023744 (BR88_TS14_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023745 (BR88_TS14_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-023746 (BR88_TS14_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-013` · High

</td>
<td align="left" valign="top">

**STAR Signature Debit test cases send no Cash Amount.**<br><br>**Why this is a defect:** 2026-5 lists 'Cash back is not supported' among the restrictions for STAR Signature Debit processing.<br><br>**Effect:** Every such request is a transaction the program does not support, so the test cannot pass as designed.<br><br>**Fix:** Leave Cash Amount empty in Signature Debit test cases (or design a negative test expecting the restriction).<br><br>**Review:** ❌ confirmed - Signature Debit test cases request a Cash Amount although 'Cash back is not supported' (p.108).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.3 Restrictions for Processing STAR Single and Dual Message: "Cash back is not supported" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=108>)

</td>
<td align="left" valign="top">

**Worked example - TC-023415** (BR88_TS1_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /request/Standard Message Data Segment):**

```jsonc
{
  "Segment Type": {
    "value": "100",
    "method": "fixed_value",
    "source_page": 223,
    "flags": [],
    "element_no": "85",
    "data_ref": {
      "segment": "100",
      "element": "Segment Type",
      "variant": "valid"
    }
  },
  "Segment Length": {
    "value": null,
    "method": "derived_at_wire_encoding",
    "source_page": 223,
    "flags": [
      "SEGMENT_ROW_LENGTH: 'Segment Length' is limited to 3 by its own segment row (element maximum 4)",
      "DERIVED_AT_WIRE_ENCODING: 'Segment Length''s own spec text defines its value as computed from other rendered content (e.g. segment/element lengths), never synthesized"
    ],
    "element_no": "84",
    "data_ref": {
      "segment": "100",
      "element": "Segment Length",
      "variant": "valid"
    }
  },
  "Information Byte": {
    "value": "0",
    "method": "test_data_config_value",
    "source_page": 223,
    "flags": [
      "QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Information Byte' has QE example value(s); the client-entered value is used instead",
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '0' of 'Information Byte' valid for SIGNATURE_DEBIT/STAR_SIGNATURE_DEBIT? No promoted capability gate (element.Information Byte) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Information Byte='0' - Is QE-sample value '0' of 'Information Byte' valid for {'program': 'SIGNATURE_DEBIT', 'network': 'STAR_SIGNATURE_DEBIT'}? No promoted capability gate (element.Information Byte) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Information Byte' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '0' of 'Information Byte' valid for SIGNATURE_DEBIT/STAR_SIGNATURE_DEBIT? No promoted capability gate (element.Information Byte) decides it",
    "element_no": "44",
    "data_ref": {
      "segment": "100",
      "element": "Information Byte",
      "variant": "valid"
    }
  },
  "Terminal Identifier": {
    "value": "JX41894821001",
    "method": "realistic_terminal_id",
    "source_page": 223,
    "flags": [
      "TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)"
    ],
    "element_no": "102",
    "data_ref": {
      "segment": "100",
      "element": "Terminal Identifier",
      "variant": "valid"
    },
    "value_basis": {
      "source": "realistic_terminal_id",
      "status": "generated",
      "evidence": [
        "TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)"
      ]
    }
  },
  "Prompt Code": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 223,
    "flags": [
      "AWAITING_SME_VALUE: card_type - Appendix E 'Used in Financial Transaction Prompt Codes' prints no card type code naming STAR Signature Debit Signature Debit: which card type does the STAR Signature Debit Signature Debit test card send in Prompt Code? (another subject's code is never used)"
    ],
    "element_no": "78",
    "data_ref": {
      "segment": "100",
      "element": "Prompt Code",
      "variant": "missing"
    },
    "scenario_named": true,
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_SME_VALUE: card_type - Appendix E 'Used in Financial Transaction Prompt Codes' prints no card type code naming STAR Signature Debit Signature Debit: which card type does the STAR Signature Debit Signature Debit test card send in Prompt Code? (another subject's code is never used)"
      ]
    },
    "awaiting_reason": "AWAITING_SME_VALUE: card_type - Appendix E 'Used in Financial Transaction Prompt Codes' prints no card type code naming STAR Signature Debit Signature Debit: which card type does the STAR Signature Debit Signature Debit test card send in Prompt Code? (another subject's code is never used)",
    "provisional_value": "4082",
    "provisional_basis": "format-only stand-in from the element's own layout; awaiting client/device value, not evidence"
  },
  "Account Number": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: client card profile for network STAR_SIGNATURE_DEBIT, program SIGNATURE_DEBIT"
    ],
    "element_no": "2",
    "data_ref": {
      "segment": "100",
      "element": "Account Number",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: client card profile for network STAR_SIGNATURE_DEBIT, program SIGNATURE_DEBIT"
      ]
    },
    "awaiting_reason": "client card profile for network STAR_SIGNATURE_DEBIT, program SIGNATURE_DEBIT",
    "provisional_value": "976710485246996880925999",
    "provisional_basis": "format-only stand-in; client card profile required"
  },
  "Card Discretionary Block Data": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card"
    ],
    "element_no": "12",
    "data_ref": {
      "segment": "100",
      "element": "Card Discretionary Block Data",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card"
      ]
    },
    "awaiting_reason": "data read from the card (p.371) of the client's test card, together with its Account Number",
    "provisional_value": "553844855146511276131383818242293145904228361486281",
    "provisional_basis": "format-only stand-in; client card profile required"
  },
  "Encrypted PIN Block Data": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: Encrypted PIN Block Data is produced by the client's PIN device / test keys; a synthesized literal ('16') is never sent"
    ],
    "element_no": "33",
    "data_ref": {
      "segment": "100",
      "element": "Encrypted PIN Block Data",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: Encrypted PIN Block Data is produced by the client's PIN device / test keys; a synthesized literal ('16') is never sent"
      ]
    },
    "awaiting_reason": "value from the client's PIN encryption device / test key profile",
    "provisional_value": "9C10A38633A86EB8752FCC828DB0BD7A66F6",
    "provisional_basis": "format-only stand-in using content codec hex (the element's own description); awaiting client/device value, not evidence"
  },
  "Pump/Lane Number": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "79",
    "data_ref": {
      "segment": "100",
      "element": "Pump/Lane Number",
      "variant": "valid"
    }
  },
  "Fuel Purchase Amount": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "41",
    "data_ref": {
      "segment": "100",
      "element": "Fuel Purchase Amount",
      "variant": "valid"
    }
  },
  "Nonfuel Amount": {
    "value": "1500",
    "method": "scenario_parameter_literal",
    "source_page": 224,
    "flags": [],
    "element_no": "58",
    "data_ref": {
      "segment": "100",
      "element": "Nonfuel Amount",
      "variant": "valid"
    },
    "scenario_named": true
  },
  "Tax Amount": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "99",
    "data_ref": {
      "segment": "100",
      "element": "Tax Amount",
      "variant": "valid"
    }
  },
  "Cash Amount": {
    "value": "1",  // ❌ ACTUAL "1" → ✅ EXPECTED: (empty) - no cash back  [D-PRG-013]
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "17",
    "data_ref": {
      "segment": "100",
      "element": "Cash Amount",
      "variant": "valid"
    }
  },
  "Sequence Number": {
    "value": "234151",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)"
    ],
    "element_no": "86",
    "data_ref": {
      "segment": "100",
      "element": "Sequence Number",
      "variant": "valid"
    },
    "value_basis": {
      "source": "sequence_allocator",
      "status": "generated",
      "basis": "SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)",
      "context": {
        "test_case": "TC-023415"
      }
    }
  },
  "Approval Number": {
    "value": "6IL4EC",
    "method": "format_synthesis",
    "source_page": 224,
    "flags": [
      "UNTRUSTED_VALID_VALUES: attribute's valid_values_parsed skipped (heuristically/unstructured-parsed from narrative text)",
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "5",
    "data_ref": {
      "segment": "100",
      "element": "Approval Number",
      "variant": "valid"
    }
  },
  "Local Date and Local Time": {
    "value": "0615251430",
    "method": "qe_example_value",
    "source_page": 225,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "49",
    "data_ref": {
      "segment": "100",
      "element": "Local Date and Local Time",
      "variant": "valid"
    }
  },
  "Partial Approval Indicator": {
    "value": "1",
    "method": "test_data_config_value",
    "source_page": 225,
    "flags": [
      "QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Partial Approval Indicator' has QE example value(s); the client-entered value is used instead",
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '1' of 'Partial Approval Indicator' valid for SIGNATURE_DEBIT/STAR_SIGNATURE_DEBIT? No promoted capability gate (element.Partial Approval Indicator) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Partial Approval Indicator='1' - Is QE-sample value '1' of 'Partial Approval Indicator' valid for {'program': 'SIGNATURE_DEBIT', 'network': 'STAR_SIGNATURE_DEBIT'}? No promoted capability gate (element.Partial Approval Indicator) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Partial Approval Indicator' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '1' of 'Partial Approval Indicator' valid for SIGNATURE_DEBIT/STAR_SIGNATURE_DEBIT? No promoted capability gate (element.Partial Approval Indicator) decides it",
    "element_no": "121",
    "data_ref": {
      "segment": "100",
      "element": "Partial Approval Indicator",
      "variant": "valid"
    }
  }
}
```

**What is wrong:** `/request/Standard Message Data Segment/Cash Amount/value`<br>• **Actual** = `1` ❌<br>• **Expected** = (empty) - no cash back ✅<br>• **Note**: Signature Debit: Cash Amount requested at request<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/star_signature_debit_signature_debit/test_cases/test_cases.jsonl>) → `/request/Standard Message Data Segment/Cash Amount/value` → [PDF p.108](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=108>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 304 occurrences of D-PRG-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/request/Standard Message Data Segment/Cash Amount/value</code></td><td><code>1</code></td><td>(empty) - no cash back</td><td>160</td><td>TC-023415, TC-023416, TC-023417, TC-023418, TC-023419, TC-023420, TC-023421, TC-023422, TC-023423, TC-023424, TC-023425, TC-023426, TC-023427, TC-023428, TC-023430, TC-023442, TC-023443, TC-023445, TC-023446, TC-023447, TC-023448, TC-023449, TC-023450, TC-023451, TC-023452, TC-023453, TC-023454, TC-023455, TC-023456, TC-023457, TC-023458, TC-023459, TC-023460, TC-023461, TC-023462, TC-023474, TC-023475, TC-023477, TC-023478, TC-023479, TC-023480, TC-023481, TC-023482, TC-023483, TC-023484, TC-023485, TC-023486, TC-023487, TC-023488, TC-023489, TC-023490, TC-023491, TC-023492, TC-023493, TC-023494, TC-023495, TC-023508, TC-023509, TC-023511, TC-023512, TC-023513, TC-023514, TC-023515, TC-023516, TC-023517, TC-023518, TC-023519, TC-023520, TC-023521, TC-023522, TC-023523, TC-023524, TC-023525, TC-023526, TC-023527, TC-023528, TC-023529, TC-023530, TC-023531, TC-023532, TC-023544, TC-023545, TC-023547, TC-023548, TC-023549, TC-023550, TC-023551, TC-023552, TC-023553, TC-023554, TC-023555, TC-023556, TC-023557, TC-023558, TC-023559, TC-023560, TC-023561, TC-023562, TC-023563, TC-023564, TC-023576, TC-023577, TC-023579, TC-023580, TC-023581, TC-023582, TC-023583, TC-023584, TC-023585, TC-023586, TC-023587, TC-023588, TC-023589, TC-023590, TC-023591, TC-023592, TC-023593, TC-023594, TC-023595, TC-023607, TC-023608, TC-023610, TC-023611, TC-023612, TC-023613, TC-023614, TC-023615, TC-023616, TC-023617, TC-023618, TC-023619, TC-023620, TC-023621, TC-023622, TC-023623, TC-023624, TC-023625, TC-023626, TC-023627, TC-023639, TC-023640, TC-023642, TC-023643, TC-023644, TC-023645, TC-023646, TC-023659, TC-023662, TC-023663, TC-023676, TC-023679, TC-023680, TC-023693, TC-023694, TC-023707, TC-023708, TC-023721, TC-023722, TC-023735, TC-023736</td></tr><tr><td>2</td><td><code>/steps/0/request/Standard Message Data Segment/Cash Amount/value</code></td><td><code>1</code></td><td>(empty) - no cash back</td><td>144</td><td>TC-023431, TC-023432, TC-023433, TC-023434, TC-023435, TC-023436, TC-023437, TC-023438, TC-023439, TC-023440, TC-023441, TC-023463, TC-023464, TC-023465, TC-023466, TC-023467, TC-023468, TC-023469, TC-023470, TC-023471, TC-023472, TC-023473, TC-023497, TC-023498, TC-023499, TC-023500, TC-023501, TC-023502, TC-023503, TC-023504, TC-023505, TC-023506, TC-023507, TC-023533, TC-023534, TC-023535, TC-023536, TC-023537, TC-023538, TC-023539, TC-023540, TC-023541, TC-023542, TC-023543, TC-023565, TC-023566, TC-023567, TC-023568, TC-023569, TC-023570, TC-023571, TC-023572, TC-023573, TC-023574, TC-023575, TC-023596, TC-023597, TC-023598, TC-023599, TC-023600, TC-023601, TC-023602, TC-023603, TC-023604, TC-023605, TC-023606, TC-023628, TC-023629, TC-023630, TC-023631, TC-023632, TC-023633, TC-023634, TC-023635, TC-023636, TC-023637, TC-023638, TC-023647, TC-023648, TC-023649, TC-023650, TC-023651, TC-023652, TC-023653, TC-023654, TC-023656, TC-023657, TC-023658, TC-023664, TC-023665, TC-023666, TC-023667, TC-023668, TC-023669, TC-023670, TC-023671, TC-023673, TC-023674, TC-023675, TC-023681, TC-023682, TC-023683, TC-023684, TC-023685, TC-023686, TC-023688, TC-023689, TC-023690, TC-023695, TC-023696, TC-023697, TC-023698, TC-023699, TC-023700, TC-023702, TC-023703, TC-023704, TC-023709, TC-023710, TC-023711, TC-023712, TC-023713, TC-023714, TC-023716, TC-023717, TC-023718, TC-023723, TC-023724, TC-023725, TC-023726, TC-023727, TC-023728, TC-023730, TC-023731, TC-023732, TC-023737, TC-023738, TC-023739, TC-023740, TC-023741, TC-023742, TC-023744, TC-023745, TC-023746</td></tr></tbody></table>

</details>

---

## Defect 2: Transaction type not supported for Signature Debit card processing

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 5 · `requires_review` 5<br>**Example:** **TC-023514**<br>**Test case IDs:** TC-023514..TC-023518<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-023514** (BR88_TS3_TC34) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-023515 (BR88_TS3_TC35) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-023516 (BR88_TS3_TC36) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-023517 (BR88_TS3_TC37) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-023518 (BR88_TS3_TC38) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-012` · High

</td>
<td align="left" valign="top">

**Test cases for Signature Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for Signature Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Signature Debit test cases use Mail/Phone, Merchandise Return, Balance Inquiry and Account Verification, which 10.4.2 and 10.4.3 (p.108) do not support.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.2 Supported Transaction Types: "The following point-of-sale transactions are supported for Signature Debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=108>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.3 Restrictions for Processing STAR Single and Dual Message: "Recharge, Activate, or Inquiry transactions are not supported" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=108>)

</td>
<td align="left" valign="top">

**Worked example - TC-023514** (BR88_TS3_TC34) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for Signature Debit card processing  [D-PRG-012]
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for Signature Debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/star_signature_debit_signature_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.108](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=108>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-023514</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>7</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-023516</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-023518</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-023515</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-023517</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 25 candidate(s) not reported: intended violation of a negative test class

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011713Z` · 2026-12-13 01:17 UTC
