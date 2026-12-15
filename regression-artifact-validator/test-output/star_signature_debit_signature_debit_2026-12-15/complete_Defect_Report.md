# 17Brs_14_Dec: complete_Defect_Report - all BR defect sheets, BR1 to the last BR (Spec BUYPASS_Platform_ATL105_Message 2026-5)

Every per-BR defect sheet of this run in one document, ordered by BR number (BR1 to BR1). Each BR section is the BR's own <code>Defect_Report</code> copied verbatim - header, how to read, confirmation gates, defect numbers, every defect with its test cases and complete example test data, and "Not defects". 1 BRs: 1 with defects, 0 without; <b>8 BR-level defect entries</b> = <b>8 unique defect numbers</b> (a defect that repeats in several BRs appears in each of their sections); 162 test cases with defects.

## Index of BR defect sheets

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">BR folder</th>
<th align="left" valign="top">Program</th>
<th align="left" valign="top">Defects</th>
<th align="left" valign="top">Defect numbers (links to each defect)</th>
<th align="left" valign="top">Test cases with defects</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><a href="#star_signature_debit_signature_debit">BR1</a></td><td>star_signature_debit_signature_debit</td><td>SIGNATURE_DEBIT</td><td>8</td><td><a href="#star_signature_debit_signature_debit-D-EMV-003"><code>D-EMV-003</code></a> · <a href="#star_signature_debit_signature_debit-D-EMV-008"><code>D-EMV-008</code></a> · <a href="#star_signature_debit_signature_debit-D-TOT-008"><code>D-TOT-008</code></a> · <a href="#star_signature_debit_signature_debit-D-MSG-007"><code>D-MSG-007</code></a> · <a href="#star_signature_debit_signature_debit-D-PRG-012"><code>D-PRG-012</code></a> · <a href="#star_signature_debit_signature_debit-D-VI-034"><code>D-VI-034</code></a> · <a href="#star_signature_debit_signature_debit-D-VI-054"><code>D-VI-054</code></a> · <a href="#star_signature_debit_signature_debit-D-LIF-016"><code>D-LIF-016</code></a></td><td>162</td></tr>
<tr><td></td><td><b>Total</b></td><td><b>1 BRs</b></td><td></td><td><b>8</b></td><td><b>8 unique defect numbers</b></td><td><b>162</b></td></tr>
</tbody>
</table>

---

<a id="star_signature_debit_signature_debit"></a>

## BR1 BUYPASS ATL105 STAR Signature Debit Signature Debit · star_signature_debit_signature_debit - 8 defect(s)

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

[17Brs_14_Dec/star_signature_debit_signature_debit](<../../17Brs_14_Dec/star_signature_debit_signature_debit>) - BR `star_signature_debit_signature_debit` (BR1 BUYPASS ATL105 STAR Signature Debit Signature Debit, build `regen-star-signature-debit-signature-debit-2da94f9e48`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

305 TCs (277 positive / 28 negative; 151 multi-step) · 518 test data files · 105 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 304 · `blocked_no_test_data` 1; **status_reasons:** `pending_sme` 305 · `needs_client_input` 211 · `requires_review` 302 · `blocked_no_test_data` 1 (of 305 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 162 of these test cases (status_reasons: `pending_sme` 162 · `needs_client_input` 125 · `requires_review` 159).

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

Rules on 100%: 518/518 test data files and 305/305 test cases evaluated by 142 rules; AI review: 14/14 failure patterns reviewed; 1 test case(s) have no test data file (readiness, not reported)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**8 defects** (7 test data · 1 test design · 0 BR / scenario) in 162 test cases and 193 test data files; High 5 · Medium 2 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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

### Defect numbers in this sheet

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
<tr><td>1</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>92</td><td>96</td></tr>
<tr><td>2</td><td><code>D-EMV-008</code> EMV Chip Data must include tag 9F06 (AID) or tag 84</td><td>Test data defect</td><td>High</td><td>92</td><td>96</td></tr>
<tr><td>3</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>21</td><td>21</td></tr>
<tr><td>4</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>14</td><td>14</td></tr>
<tr><td>5</td><td><code>D-PRG-012</code> Transaction type not supported for Signature Debit card processing</td><td>Test design defect</td><td>High</td><td>5</td><td>0</td></tr>
<tr><td>6</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>7</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>8</td><td><code>D-LIF-016</code> Time-out reversal does not carry the terminal local date and time</td><td>Test data defect</td><td>Low</td><td>42</td><td>56</td></tr>
</tbody>
</table>

---

<a id="star_signature_debit_signature_debit-D-EMV-003"></a>
### Defect 1: EMV Chip Data Length must equal the byte length of EMV Chip Data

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

**92 test cases · 96 test data files** (84 positive / 8 negative)<br>**DEV status of these test cases:** `pending_sme` 92 · `needs_client_input` 92 · `requires_review` 89<br>**Example:** **TC-041286**<br>**Test case IDs:** TC-041286..TC-041312, TC-041314..TC-041341, TC-041343..TC-041344, TC-041489..TC-041504, TC-041506..TC-041521, TC-041595..TC-041596, TC-041598<br>

<details><summary>All 92 test cases (ID - name)</summary>

• **TC-041286** (BR1_TS1_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-041287 (BR1_TS1_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-041288 (BR1_TS1_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-041289 (BR1_TS1_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-041290 (BR1_TS1_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-041291 (BR1_TS1_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-041292 (BR1_TS1_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-041293 (BR1_TS1_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-041294 (BR1_TS1_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-041295 (BR1_TS1_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-041296 (BR1_TS1_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-041297 (BR1_TS1_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-041298 (BR1_TS1_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-041299 (BR1_TS1_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-041300 (BR1_TS1_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-041301 (BR1_TS1_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-041302 (BR1_TS1_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-041303 (BR1_TS1_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-041304 (BR1_TS1_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-041305 (BR1_TS1_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-041306 (BR1_TS1_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-041307 (BR1_TS1_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-041308 (BR1_TS1_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-041309 (BR1_TS1_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-041310 (BR1_TS1_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041311 (BR1_TS1_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-041312 (BR1_TS1_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-041314 (BR1_TS1_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-041315 (BR1_TS1_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-041316 (BR1_TS2_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-041317 (BR1_TS2_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-041318 (BR1_TS2_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-041319 (BR1_TS2_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-041320 (BR1_TS2_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-041321 (BR1_TS2_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-041322 (BR1_TS2_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-041323 (BR1_TS2_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-041324 (BR1_TS2_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-041325 (BR1_TS2_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-041326 (BR1_TS2_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-041327 (BR1_TS2_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-041328 (BR1_TS2_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-041329 (BR1_TS2_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-041330 (BR1_TS2_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-041331 (BR1_TS2_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-041332 (BR1_TS2_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-041333 (BR1_TS2_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-041334 (BR1_TS2_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-041335 (BR1_TS2_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-041336 (BR1_TS2_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-041337 (BR1_TS2_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-041338 (BR1_TS2_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-041339 (BR1_TS2_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041340 (BR1_TS2_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-041341 (BR1_TS2_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-041343 (BR1_TS2_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-041344 (BR1_TS2_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-041489 (BR1_TS8_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved<br>• TC-041490 (BR1_TS8_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-041491 (BR1_TS8_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-041492 (BR1_TS8_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-041493 (BR1_TS8_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041494 (BR1_TS8_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041495 (BR1_TS8_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-041496 (BR1_TS8_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-041497 (BR1_TS8_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-041498 (BR1_TS8_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-041499 (BR1_TS8_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-041500 (BR1_TS8_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-041501 (BR1_TS8_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041502 (BR1_TS8_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-041503 (BR1_TS8_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-041504 (BR1_TS8_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-041506 (BR1_TS9_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved<br>• TC-041507 (BR1_TS9_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-041508 (BR1_TS9_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-041509 (BR1_TS9_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-041510 (BR1_TS9_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041511 (BR1_TS9_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041512 (BR1_TS9_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-041513 (BR1_TS9_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-041514 (BR1_TS9_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-041515 (BR1_TS9_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-041516 (BR1_TS9_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-041517 (BR1_TS9_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-041518 (BR1_TS9_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041519 (BR1_TS9_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-041520 (BR1_TS9_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-041521 (BR1_TS9_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-041595 (BR1_TS2_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-041596 (BR1_TS8_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-041598 (BR1_TS8_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only Approval Number contains a character outside its character type (AN) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-041286** (BR1_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041286.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041286.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "412861",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",  // ❌ ACTUAL "248" → ✅ EXPECTED: 124  [D-EMV-003]
      "EMVChipData": "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `248` ❌<br>• **Expected** = 124 ✅<br>• **Corrected value** = `124`<br>• **Note**: EMV Chip Data has 248 hex characters = 124 bytes<br><br>**Check by hand:** [TD-TC-041286.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041286.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 96 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>248</code></td><td>124</td><td>96</td><td>TC-041286, TC-041287, TC-041288, TC-041289, TC-041290, TC-041291, TC-041292, TC-041293, TC-041294, TC-041295, TC-041296, TC-041297, TC-041298, TC-041299, TC-041300, TC-041301, TC-041302, TC-041303, TC-041304, TC-041305, TC-041305 (step 2), TC-041306, TC-041306 (step 3), TC-041307, TC-041308, TC-041309, TC-041310, TC-041311, TC-041312, TC-041314, TC-041315, TC-041316, TC-041317, TC-041318, TC-041319, TC-041320, TC-041321, TC-041322, TC-041323, TC-041324, TC-041325, TC-041326, TC-041327, TC-041328, TC-041329, TC-041330, TC-041331, TC-041332, TC-041333, TC-041334, TC-041334 (step 2), TC-041335, TC-041335 (step 3), TC-041336, TC-041337, TC-041338, TC-041339, TC-041340, TC-041341, TC-041343, TC-041344, TC-041489, TC-041490, TC-041491, TC-041492, TC-041493, TC-041494, TC-041495, TC-041496, TC-041497, TC-041498, TC-041499, TC-041500, TC-041501, TC-041502, TC-041503, TC-041504, TC-041506, TC-041507, TC-041508, TC-041509, TC-041510, TC-041511, TC-041512, TC-041513, TC-041514, TC-041515, TC-041516, TC-041517, TC-041518, TC-041519, TC-041520, TC-041521, TC-041595, TC-041596, TC-041598</td></tr></tbody></table>

</details>

---

<a id="star_signature_debit_signature_debit-D-EMV-008"></a>
### Defect 2: EMV Chip Data must include tag 9F06 (AID) or tag 84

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

**92 test cases · 96 test data files** (84 positive / 8 negative)<br>**DEV status of these test cases:** `pending_sme` 92 · `needs_client_input` 92 · `requires_review` 89<br>**Example:** **TC-041286**<br>**Test case IDs:** TC-041286..TC-041312, TC-041314..TC-041341, TC-041343..TC-041344, TC-041489..TC-041504, TC-041506..TC-041521, TC-041595..TC-041596, TC-041598<br>

<details><summary>All 92 test cases (ID - name)</summary>

• **TC-041286** (BR1_TS1_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-041287 (BR1_TS1_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-041288 (BR1_TS1_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-041289 (BR1_TS1_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-041290 (BR1_TS1_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-041291 (BR1_TS1_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-041292 (BR1_TS1_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-041293 (BR1_TS1_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-041294 (BR1_TS1_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-041295 (BR1_TS1_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-041296 (BR1_TS1_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-041297 (BR1_TS1_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-041298 (BR1_TS1_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-041299 (BR1_TS1_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-041300 (BR1_TS1_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-041301 (BR1_TS1_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-041302 (BR1_TS1_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-041303 (BR1_TS1_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-041304 (BR1_TS1_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-041305 (BR1_TS1_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-041306 (BR1_TS1_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-041307 (BR1_TS1_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-041308 (BR1_TS1_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-041309 (BR1_TS1_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-041310 (BR1_TS1_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041311 (BR1_TS1_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-041312 (BR1_TS1_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-041314 (BR1_TS1_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-041315 (BR1_TS1_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-041316 (BR1_TS2_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-041317 (BR1_TS2_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-041318 (BR1_TS2_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-041319 (BR1_TS2_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-041320 (BR1_TS2_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-041321 (BR1_TS2_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-041322 (BR1_TS2_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-041323 (BR1_TS2_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-041324 (BR1_TS2_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-041325 (BR1_TS2_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-041326 (BR1_TS2_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-041327 (BR1_TS2_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-041328 (BR1_TS2_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-041329 (BR1_TS2_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-041330 (BR1_TS2_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-041331 (BR1_TS2_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-041332 (BR1_TS2_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-041333 (BR1_TS2_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-041334 (BR1_TS2_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-041335 (BR1_TS2_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-041336 (BR1_TS2_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-041337 (BR1_TS2_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-041338 (BR1_TS2_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-041339 (BR1_TS2_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041340 (BR1_TS2_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-041341 (BR1_TS2_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-041343 (BR1_TS2_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-041344 (BR1_TS2_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-041489 (BR1_TS8_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved<br>• TC-041490 (BR1_TS8_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-041491 (BR1_TS8_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-041492 (BR1_TS8_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-041493 (BR1_TS8_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041494 (BR1_TS8_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041495 (BR1_TS8_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-041496 (BR1_TS8_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-041497 (BR1_TS8_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-041498 (BR1_TS8_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-041499 (BR1_TS8_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-041500 (BR1_TS8_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-041501 (BR1_TS8_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041502 (BR1_TS8_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-041503 (BR1_TS8_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-041504 (BR1_TS8_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-041506 (BR1_TS9_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved<br>• TC-041507 (BR1_TS9_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-041508 (BR1_TS9_TC3) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-041509 (BR1_TS9_TC4) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-041510 (BR1_TS9_TC5) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041511 (BR1_TS9_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041512 (BR1_TS9_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-041513 (BR1_TS9_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-041514 (BR1_TS9_TC9) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-041515 (BR1_TS9_TC10) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-041516 (BR1_TS9_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-041517 (BR1_TS9_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-041518 (BR1_TS9_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041519 (BR1_TS9_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-041520 (BR1_TS9_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-041521 (BR1_TS9_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-041595 (BR1_TS2_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-041596 (BR1_TS8_TC1) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-041598 (BR1_TS8_TC2) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only Approval Number contains a character outside its character type (AN) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-008` · High

</td>
<td align="left" valign="top">

**The TLV items in EMV Chip Data include the Application Identifier (tag 9F06) or the Dedicated File Name (tag 84).**<br><br>**Why this is a defect:** 2026-5 states that, for the EMV transaction to be processed properly, the AID TLV (tag 9F06) or the Dedicated File Name (tag 84) must be included in EMV Chip Data.<br><br>**Effect:** Without an application identifier the host cannot process the EMV transaction properly, so the intended chip flow is not exercised.<br><br>**Fix:** Add a 9F06 or 84 TLV item for the card application to EMV Chip Data and update the lengths.<br><br>**Review:** ❌ confirmed - The Signature Debit EMV request's EMV Chip Data has neither tag 9F06 nor tag 84; Element 190 (p.478) requires one of them for the EMV transaction to be processed properly, and 10.4.1 (p.108) and 10.14.2.3 (p.161) support contact and contactless chip for STAR Signature Debit.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-041286** (BR1_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041286.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041286.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "412861",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152",  // ❌ ACTUAL "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152" → ✅ EXPECTED: tag 9F06 or 84 present  [D-EMV-008]
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipData**<br>• **Actual** = `01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152` ❌<br>• **Expected** = tag 9F06 or 84 present ✅<br>• **Note**: tags present: 5F2A,82,95,9A,9C,9F02,9F03,9F10,9F1A,9F1E,9F26,9F27,9F33,9F34,9F35,9F36,9F37,9F41,9F53<br><br>**Check by hand:** [TD-TC-041286.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041286.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData` → [PDF p.478](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 96 occurrences of D-EMV-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601019C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081A16514C02832AAC9F2701809F3303E0F0C89F34035E03029F3501229F360224169F370429C9BA8C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041494</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601019C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089CCC6F63C8676C919F2701809F3303E0F0C89F34035E03029F3501229F36023BA19F37040C7EEA3F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041334</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601029C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088A8E0197F882D3A19F2701809F3303E0F0C89F34035E03029F3501229F36028E339F370403537B1B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041322</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260840655C12DFC738D79F2701809F3303E0F0C89F34035E03029F3501229F3602E1C59F37041613A69F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041489</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608558C8FE07B2A7B729F2701809F3303E0F0C89F34035E03029F3501229F3602562A9F370445CDA4E09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041308</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260861DB8B3228B66CAD9F2701809F3303E0F0C89F34035E03029F3501229F3602444B9F3704AAA30F7D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041286</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A501C06194C024989F2701809F3303E0F0C89F34035E03029F3501229F36021BFC9F370426810E139F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041336</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AA5D79C0759589CF9F2701809F3303E0F0C89F34035E03029F3501229F3602949E9F37048C5C52429F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041309</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B73B5EF8720FA7969F2701809F3303E0F0C89F34035E03029F3501229F3602044B9F3704B7E532059F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041329</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C20B25F65623583D9F2701809F3303E0F0C89F34035E03029F3501229F3602856C9F37047B604ED29F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041331</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D75708EE0F039B969F2701809F3303E0F0C89F34035E03029F3501229F3602F0989F3704CDF3899E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041506</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EDB1F6968261CCEF9F2701809F3303E0F0C89F34035E03029F3501229F3602C9989F3704E3E2C8309F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041295</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F419C3A02424F4DE9F2701809F3303E0F0C89F34035E03029F3501229F36029BD99F37040F486A809F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041288</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601049C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F6DAE4F76365FF4D9F2701809F3303E0F0C89F34035E03029F3501229F3602162D9F37043EC9FEE49F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041325</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082FB3E907295890BE9F2701809F3303E0F0C89F34035E03029F3501229F3602B0CE9F370430E1BF659F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041502</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260894B21532F7D2424D9F2701809F3303E0F0C89F34035E03029F3501229F3602D6869F3704155A87899F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041324</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C9868575E13DD4059F2701809F3303E0F0C89F34035E03029F3501229F360213B59F3704C07D78549F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041337</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260804A28FD6BF2844F79F2701809F3303E0F0C89F34035E03029F3501229F3602A8559F3704137A98359F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041498</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608233B63AC18A931AA9F2701809F3303E0F0C89F34035E03029F3501229F360238459F3704A3C07E2C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041311</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260839F65F54F51A438D9F2701809F3303E0F0C89F34035E03029F3501229F360254419F3704AFDFC74A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041513</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608955F65E419ABE8839F2701809F3303E0F0C89F34035E03029F3501229F360229BA9F3704BD7E79619F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041302</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089A2AB14DE558FD699F2701809F3303E0F0C89F34035E03029F3501229F3602306D9F3704B66065F79F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041338</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608EF97E4EBD5BB30FE9F2701809F3303E0F0C89F34035E03029F3501229F3602B7929F3704E01FE6DB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041598</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601079C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260864A1E816A3C0A5519F2701809F3303E0F0C89F34035E03029F3501229F360248359F37049EB3E7859F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041499</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601079C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A82F4B1A7348FE249F2701809F3303E0F0C89F34035E03029F3501229F36024EAE9F3704D32C67B19F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041327</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608449CB96409BD7C4C9F2701809F3303E0F0C89F34035E03029F3501229F36025B209F3704997BAFDF9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041319</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260851DFB14921614C149F2701809F3303E0F0C89F34035E03029F3501229F36021A159F370408A863F29F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041307</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608598E744EDCD856ED9F2701809F3303E0F0C89F34035E03029F3501229F3602FFAD9F37042E654EB39F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041318</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260881E6AACB6BDA473F9F2701809F3303E0F0C89F34035E03029F3501229F360204669F37044B55F4AC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041508</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A5064AD431CE5D729F2701809F3303E0F0C89F34035E03029F3501229F36025DF49F37044052B56C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041339</td></tr><tr><td>31</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C09109B6FE4229CD9F2701809F3303E0F0C89F34035E03029F3501229F36020EBC9F3704635868819F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041517</td></tr><tr><td>32</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DBA8511164996C689F2701809F3303E0F0C89F34035E03029F3501229F3602FBC19F3704428649AE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041300</td></tr><tr><td>33</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DC37FFF3B771AF169F2701809F3303E0F0C89F34035E03029F3501229F3602DC639F3704C8F30DA19F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041314</td></tr><tr><td>34</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608068E90E251F30F9C9F2701809F3303E0F0C89F34035E03029F3501229F36025BC29F3704E6CFBCFF9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041495</td></tr><tr><td>35</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608242BFAEBFB865BE99F2701809F3303E0F0C89F34035E03029F3501229F36026C599F3704C384DB969F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041497</td></tr><tr><td>36</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084F57FAD7E04E25E09F2701809F3303E0F0C89F34035E03029F3501229F3602788D9F370463A1A15B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041518</td></tr><tr><td>37</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088EE4A2BFE90661FA9F2701809F3303E0F0C89F34035E03029F3501229F3602AB059F37040ABE49BE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041343</td></tr><tr><td>38</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260894DC4892B7416AAB9F2701809F3303E0F0C89F34035E03029F3501229F360248B39F3704BA4F0AFF9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041516</td></tr><tr><td>39</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DCC912A2322D12439F2701809F3303E0F0C89F34035E03029F3501229F3602842D9F3704983F6F4A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041491</td></tr><tr><td>40</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601109C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FDA44F30427185D19F2701809F3303E0F0C89F34035E03029F3501229F360214479F370424537BC39F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041492</td></tr><tr><td>41</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089FF1BA5A0B46DA229F2701809F3303E0F0C89F34035E03029F3501229F36024E839F370497A5CEA69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041305 (step 2)</td></tr><tr><td>42</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601119C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608523E9A08B48078E89F2701809F3303E0F0C89F34035E03029F3501229F3602DB0C9F3704122952DE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041310</td></tr><tr><td>43</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608365DDC44D0EC4EF39F2701809F3303E0F0C89F34035E03029F3501229F360243979F3704E4720EFC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041326</td></tr><tr><td>44</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260878E31D44D2A79D6B9F2701809F3303E0F0C89F34035E03029F3501229F36023D9D9F37040FE4E30F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041287</td></tr><tr><td>45</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AF2B764F4943746D9F2701809F3303E0F0C89F34035E03029F3501229F36029D179F3704FD8BB7FE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041305</td></tr><tr><td>46</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C89C431D7641895A9F2701809F3303E0F0C89F34035E03029F3501229F36021A429F3704B6EC159D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041507</td></tr><tr><td>47</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601139C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CE566E09321863769F2701809F3303E0F0C89F34035E03029F3501229F360291129F37045DF83B399F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041504</td></tr><tr><td>48</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260876CE018267D121CD9F2701809F3303E0F0C89F34035E03029F3501229F360251EA9F370499BF18369F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041289</td></tr><tr><td>49</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089FE95AC9B8B889CA9F2701809F3303E0F0C89F34035E03029F3501229F36026DAC9F37046F1BACCF9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041515</td></tr><tr><td>50</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B14AC3508A9B45EA9F2701809F3303E0F0C89F34035E03029F3501229F3602A1E19F3704408588D49F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041511</td></tr><tr><td>51</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601149C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C5CD07C153A62DD59F2701809F3303E0F0C89F34035E03029F3501229F3602276B9F3704EC8E97899F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041306 (step 3)</td></tr><tr><td>52</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083A58124A75FD54CE9F2701809F3303E0F0C89F34035E03029F3501229F3602006A9F3704CF34F3D99F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041312</td></tr><tr><td>53</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601159C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084B6E94E98F16C4409F2701809F3303E0F0C89F34035E03029F3501229F36024B339F3704B966795E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041595</td></tr><tr><td>54</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084A70FFCDF5F788DC9F2701809F3303E0F0C89F34035E03029F3501229F36022BD69F3704C24336649F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041493</td></tr><tr><td>55</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260866F9B1DD15B72D179F2701809F3303E0F0C89F34035E03029F3501229F3602C5ED9F37048B83DCC49F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041596</td></tr><tr><td>56</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A2168432D59E95C89F2701809F3303E0F0C89F34035E03029F3501229F3602546D9F3704025681F79F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041344</td></tr><tr><td>57</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F22DBA5637ED88739F2701809F3303E0F0C89F34035E03029F3501229F36021C4A9F37042B145CFB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041521</td></tr><tr><td>58</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601169C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FFD330D1F8CFC29B9F2701809F3303E0F0C89F34035E03029F3501229F3602B43C9F37042A3244579F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041333</td></tr><tr><td>59</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601179C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C8024405A52340469F2701809F3303E0F0C89F34035E03029F3501229F36021CB79F37046E68D4DC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041341</td></tr><tr><td>60</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087AFD2A6BD85CCE3F9F2701809F3303E0F0C89F34035E03029F3501229F3602DA8A9F3704DF1511449F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041291</td></tr><tr><td>61</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608BCA4D71698F1D7C39F2701809F3303E0F0C89F34035E03029F3501229F360248389F3704D20303849F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041294</td></tr><tr><td>62</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E02B4D9776FD78879F2701809F3303E0F0C89F34035E03029F3501229F360264AC9F37048772CC3F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041323</td></tr><tr><td>63</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B7B89A74DD74BC159F2701809F3303E0F0C89F34035E03029F3501229F360280659F37046818BA9D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041316</td></tr><tr><td>64</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DDF79F67366F27259F2701809F3303E0F0C89F34035E03029F3501229F3602BDA39F37044FC150449F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041292</td></tr><tr><td>65</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081AF236CDE618353A9F2701809F3303E0F0C89F34035E03029F3501229F3602E4A59F37042D8668119F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041298</td></tr><tr><td>66</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086F0543E1815A09FA9F2701809F3303E0F0C89F34035E03029F3501229F3602E4AD9F37049FC8C7DC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041501</td></tr><tr><td>67</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082689037CBF60DC4F9F2701809F3303E0F0C89F34035E03029F3501229F36022F8D9F3704F0C4E00F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041303</td></tr><tr><td>68</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608C44DABAB843F0A599F2701809F3303E0F0C89F34035E03029F3501229F360227CD9F3704F2D80ACE9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041299</td></tr><tr><td>69</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601219C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CAE6D112142E18389F2701809F3303E0F0C89F34035E03029F3501229F3602F31E9F3704A388147B9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041500</td></tr><tr><td>70</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000007509F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260896A103F40F2546389F2701809F3303E0F0C89F34035E03029F3501229F3602C7069F3704481A68DA9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041334 (step 2)</td></tr><tr><td>71</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083ACF2FD22D43E0369F2701809F3303E0F0C89F34035E03029F3501229F3602F3E99F3704D5F72FD49F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041335</td></tr><tr><td>72</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087A3C62FA9CA79DE59F2701809F3303E0F0C89F34035E03029F3501229F360226E99F370453F38E5F9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041512</td></tr><tr><td>73</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608936759BF89D35C419F2701809F3303E0F0C89F34035E03029F3501229F3602A2AF9F37040F361F539F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041330</td></tr><tr><td>74</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608992778E6DE0CF7DC9F2701809F3303E0F0C89F34035E03029F3501229F36028CC49F3704835EA3799F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041293</td></tr><tr><td>75</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AEBC03252AF8032D9F2701809F3303E0F0C89F34035E03029F3501229F3602513B9F3704CD3043B69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041514</td></tr><tr><td>76</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601229C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D5AC9A8A6050B93A9F2701809F3303E0F0C89F34035E03029F3501229F3602257D9F370454226ECC9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041520</td></tr><tr><td>77</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260802B83868579F04509F2701809F3303E0F0C89F34035E03029F3501229F360235129F3704B03764E09F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041320</td></tr><tr><td>78</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260807F569231798BE1D9F2701809F3303E0F0C89F34035E03029F3501229F3602DE1E9F3704E482598A9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041340</td></tr><tr><td>79</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082C4649D28871951C9F2701809F3303E0F0C89F34035E03029F3501229F36020E5E9F3704E94525D69F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041306</td></tr><tr><td>80</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086A0CA9A3F2BE5A829F2701809F3303E0F0C89F34035E03029F3501229F3602C0819F370414B6EDDB9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041315</td></tr><tr><td>81</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260892700FD45C565B589F2701809F3303E0F0C89F34035E03029F3501229F360298C69F370414936B089F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041509</td></tr><tr><td>82</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601249C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CF246539ADC00C509F2701809F3303E0F0C89F34035E03029F3501229F3602E0739F37048A1326479F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041496</td></tr><tr><td>83</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081A956406D80327669F2701809F3303E0F0C89F34035E03029F3501229F36027EE29F37045950ED099F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041321</td></tr><tr><td>84</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260830AAF4B6B5E09B209F2701809F3303E0F0C89F34035E03029F3501229F3602F5819F3704CB9E1C099F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041519</td></tr><tr><td>85</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086EBF5BBF19B74E199F2701809F3303E0F0C89F34035E03029F3501229F3602490F9F3704ACB1386C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041296</td></tr><tr><td>86</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608704B51B96B605D709F2701809F3303E0F0C89F34035E03029F3501229F3602186B9F370431826F2E9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041332</td></tr><tr><td>87</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087D9A9C29E96F15AE9F2701809F3303E0F0C89F34035E03029F3501229F36026E189F370420D1DA149F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041304</td></tr><tr><td>88</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601259C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088894715C52A5D17C9F2701809F3303E0F0C89F34035E03029F3501229F36023E469F370412BDCF489F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041317</td></tr><tr><td>89</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601269C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608350B069AD2550DE89F2701809F3303E0F0C89F34035E03029F3501229F360270139F3704D96CDF3D9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041335 (step 3)</td></tr><tr><td>90</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082DDF405F5414FC779F2701809F3303E0F0C89F34035E03029F3501229F3602E5EA9F3704052035039F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041328</td></tr><tr><td>91</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260848F66F22F5E1160D9F2701809F3303E0F0C89F34035E03029F3501229F360288E99F3704A2548A319F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041301</td></tr><tr><td>92</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E2C2DBCF6CE574839F2701809F3303E0F0C89F34035E03029F3501229F360277BF9F37043F3CAF929F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041290</td></tr><tr><td>93</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601289C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260805FAEB7613D7066E9F2701809F3303E0F0C89F34035E03029F3501229F3602B9199F370413AE5AF19F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041297</td></tr><tr><td>94</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601289C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083B86BEE0E54E38259F2701809F3303E0F0C89F34035E03029F3501229F360290849F3704E55B43769F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041490</td></tr><tr><td>95</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601289C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608438DB6765361795C9F2701809F3303E0F0C89F34035E03029F3501229F360229C79F37049E14BF0C9F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041510</td></tr><tr><td>96</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData</code></td><td><code>01225F2A02084082025800950580000480009A032601289C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084B8FAB54057622149F2701809F3303E0F0C89F34035E03029F3501229F360234FC9F3704477DB3609F41030128509F530152</code></td><td>tag 9F06 or 84 present</td><td>1</td><td>TC-041503</td></tr></tbody></table>

</details>

---

<a id="star_signature_debit_signature_debit-D-TOT-008"></a>
### Defect 3: Card Label is not a listed code of four characters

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

**21 test cases · 21 test data files** (21 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 21 · `needs_client_input` 21 · `requires_review` 21<br>**Example:** **TC-041309**<br>**Test case IDs:** TC-041309..TC-041310, TC-041338..TC-041339, TC-041368..TC-041369, TC-041400..TC-041401, TC-041427..TC-041428, TC-041454..TC-041455, TC-041482..TC-041483, TC-041501, TC-041518, TC-041533, TC-041547, TC-041561, TC-041575, TC-041589<br>

<details><summary>All 21 test cases (ID - name)</summary>

• **TC-041309** (BR1_TS1_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-041310 (BR1_TS1_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041338 (BR1_TS2_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-041339 (BR1_TS2_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041368 (BR1_TS3_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-041369 (BR1_TS3_TC25) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041400 (BR1_TS4_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041401 (BR1_TS4_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041427 (BR1_TS5_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041428 (BR1_TS5_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041454 (BR1_TS6_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041455 (BR1_TS6_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041482 (BR1_TS7_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041483 (BR1_TS7_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041501 (BR1_TS8_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041518 (BR1_TS9_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041533 (BR1_TS10_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-041547 (BR1_TS11_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041561 (BR1_TS12_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041575 (BR1_TS13_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-041589 (BR1_TS14_TC11) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=237>)

</td>
<td align="left" valign="top">

**Worked example - TC-041309** (BR1_TS1_TC25) · Positive · running_total<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041309.step1.purchase.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041309.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "9999995974913225",
      "CardDiscretionaryBlockData": "270320183092891",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413091",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601039C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AA5D79C0759589CF9F2701809F3303E0F0C89F34035E03029F3501229F3602949E9F37048C5C52429F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-041309.step2.reversal.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041309.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "089",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "011"
      },
      "AccountNumber": "9999995974913225",
      "CardDiscretionaryBlockData": "270320183092891",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413091",
      "ApprovalNumber": "EPDYUL",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-041309.step3.totals.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041309.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "107",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "123456",
      "TotalsDate": "111111",
      "HardwareVersion": "SKR7F1P2",
      "SoftwareVersion": "175JOP6X",
      "FirmwareVersion": "DMOHSCIO",
      "SequenceNumber": "413092",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "8818",  // ❌ ACTUAL "8818" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `8818` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '8818' is not a Card Label code<br><br>**Check by hand:** [TD-TC-041309.step3.totals.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041309.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 21 occurrences of D-TOT-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>0662</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041338 (step 3)</td></tr><tr><td>2</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>1901</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041454 (step 3)</td></tr><tr><td>3</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2205</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041401 (step 2)</td></tr><tr><td>4</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>2725</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041339 (step 2)</td></tr><tr><td>5</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>3740</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041368 (step 3)</td></tr><tr><td>6</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4253</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041427 (step 3)</td></tr><tr><td>7</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4264</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041547 (step 3)</td></tr><tr><td>8</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4567</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041400 (step 3)</td></tr><tr><td>9</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>4826</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041428 (step 2)</td></tr><tr><td>10</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5432</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041310 (step 2)</td></tr><tr><td>11</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>5973</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041501 (step 3)</td></tr><tr><td>12</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>6792</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041483 (step 2)</td></tr><tr><td>13</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8063</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041575 (step 3)</td></tr><tr><td>14</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8081</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041533 (step 3)</td></tr><tr><td>15</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8114</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041455 (step 2)</td></tr><tr><td>16</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8289</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041369 (step 2)</td></tr><tr><td>17</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8376</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041561 (step 3)</td></tr><tr><td>18</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8818</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041309 (step 3)</td></tr><tr><td>19</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>8824</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041482 (step 3)</td></tr><tr><td>20</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9056</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041518 (step 3)</td></tr><tr><td>21</td><td><code>/Totals Request/Totals Data Segment/CardLabel</code></td><td><code>9298</code></td><td>one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4</td><td>1</td><td>TC-041589 (step 3)</td></tr></tbody></table>

</details>

---

<a id="star_signature_debit_signature_debit-D-MSG-007"></a>
### Defect 4: Standard Message Data Segment length does not match its fields and separators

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

**14 test cases · 14 test data files** (14 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 14 · `needs_client_input` 6 · `requires_review` 14<br>**Example:** **TC-041298**<br>**Test case IDs:** TC-041298, TC-041311, TC-041328, TC-041340, TC-041357, TC-041370, TC-041391, TC-041402, TC-041418, TC-041429, TC-041445, TC-041456, TC-041472, TC-041484<br>

<details><summary>All 14 test cases (ID - name)</summary>

• **TC-041298** (BR1_TS1_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-041311 (BR1_TS1_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-041328 (BR1_TS2_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-041340 (BR1_TS2_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-041357 (BR1_TS3_TC13) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-041370 (BR1_TS3_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-041391 (BR1_TS4_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-041402 (BR1_TS4_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-041418 (BR1_TS5_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-041429 (BR1_TS5_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-041445 (BR1_TS6_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-041456 (BR1_TS6_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-041472 (BR1_TS7_TC12) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-041484 (BR1_TS7_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-041298** (BR1_TS1_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041298.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041298.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "101",  // ❌ ACTUAL "101" → ✅ EXPECTED: 119  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "6EB81A7E68259EC94ED958B0ECCD3A21C570",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "412981",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601209C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081AF236CDE618353A9F2701809F3303E0F0C89F34035E03029F3501229F3602E4A59F37042D8668119F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `101` ❌<br>• **Expected** = 119 ✅<br>• **Corrected value** = `119`<br>• **Note**: fields+separators=119; field data only=102<br><br>**Check by hand:** [TD-TC-041298.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041298.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 14 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>101</code></td><td>119</td><td>4</td><td>TC-041298, TC-041311, TC-041328, TC-041340</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>090</code></td><td>108</td><td>4</td><td>TC-041418, TC-041429, TC-041445, TC-041456</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>101</code></td><td>119</td><td>6</td><td>TC-041357, TC-041370, TC-041391, TC-041402, TC-041472, TC-041484</td></tr></tbody></table>

</details>

---

<a id="star_signature_debit_signature_debit-D-PRG-012"></a>
### Defect 5: Transaction type not supported for Signature Debit card processing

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-041375**<br>**Test case IDs:** TC-041375..TC-041379<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-041375** (BR1_TS3_TC30) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-041376 (BR1_TS3_TC31) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-041377 (BR1_TS3_TC32) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME<br>• TC-041378 (BR1_TS3_TC33) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-041379 (BR1_TS3_TC34) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-012` · High

</td>
<td align="left" valign="top">

**Test cases for Signature Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for Signature Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Signature Debit test cases use Mail/Phone, Merchandise Return, Balance Inquiry and Account Verification, which 10.4.2 and 10.4.3 (p.108) do not support.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.2 Supported Transaction Types: "The following point-of-sale transactions are supported for Signature Debit card processing:" ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=108>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.3 Restrictions for Processing STAR Single and Dual Message: "Recharge, Activate, or Inquiry transactions are not supported" ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=108>)

</td>
<td align="left" valign="top">

**Worked example - TC-041375** (BR1_TS3_TC30) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-041375.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041375.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "020"
      },
      "AccountNumber": "9999997753982157",
      "CardDiscretionaryBlockData": "280410190233923",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413751",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for Signature Debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.108](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=108>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-041375</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>7</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-041377</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-041379</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-041376</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for Signature Debit card processing</td><td>1</td><td>TC-041378</td></tr></tbody></table>

</details>

---

<a id="star_signature_debit_signature_debit-D-VI-034"></a>
### Defect 6: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-041292**<br>**Test case IDs:** TC-041292, TC-041322, TC-041351, TC-041386, TC-041413, TC-041440, TC-041467<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-041292** (BR1_TS1_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-041322 (BR1_TS2_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-041351 (BR1_TS3_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-041386 (BR1_TS4_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-041413 (BR1_TS5_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-041440 (BR1_TS6_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-041467 (BR1_TS7_TC7) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-041292** (BR1_TS1_TC8) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041292.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041292.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "412921",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "056",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "039",
          "VariableInformationLength": "008",
          "VariableInformation": "26662749"  // ❌ ACTUAL "26662749" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601199C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DDF79F67366F27259F2701809F3303E0F0C89F34035E03029F3501229F3602BDA39F37044FC150449F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `26662749` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '26662749' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-041292.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041292.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.582](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>26662749</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-041292</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>40417934</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-041322</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>10142361</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-041413</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>12625560</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-041386</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>70756484</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-041351</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>95513479</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-041440</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>98319159</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-041467</td></tr></tbody></table>

</details>

---

<a id="star_signature_debit_signature_debit-D-VI-054"></a>
### Defect 7: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 3 · `requires_review` 7<br>**Example:** **TC-041314**<br>**Test case IDs:** TC-041314, TC-041343, TC-041373, TC-041405, TC-041432, TC-041459, TC-041487<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-041314** (BR1_TS1_TC29) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-041343 (BR1_TS2_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-041373 (BR1_TS3_TC28) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-041405 (BR1_TS4_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-041432 (BR1_TS5_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-041459 (BR1_TS6_TC26) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-041487 (BR1_TS7_TC27) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-041314** (BR1_TS1_TC29) · Positive · response_check<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041314.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041314.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "9999999084554986",
      "CardDiscretionaryBlockData": "310720104223712",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413141",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "089",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "029",
          "VariableInformationLength": "041",
          "VariableInformation": "51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG"  // ❌ ACTUAL "51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG" → ✅ EXPECTED: no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)  [D-VI-054]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601089C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608DC37FFF3B771AF169F2701809F3303E0F0C89F34035E03029F3501229F3602DC639F3704C8F30DA19F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-041314.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041314.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.567](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-041314, TC-041343</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>5</td><td>TC-041373, TC-041405, TC-041432, TC-041459, TC-041487</td></tr></tbody></table>

</details>

---

<a id="star_signature_debit_signature_debit-D-LIF-016"></a>
### Defect 8: Time-out reversal does not carry the terminal local date and time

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

**42 test cases · 56 test data files** (42 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 42 · `needs_client_input` 22 · `requires_review` 42<br>**Example:** **TC-041302**<br>**Test case IDs:** TC-041302, TC-041304, TC-041306..TC-041308, TC-041331, TC-041333, TC-041335..TC-041337, TC-041361, TC-041363, TC-041365..TC-041367, TC-041393, TC-041395, TC-041397..TC-041399, TC-041420, TC-041422, TC-041424..TC-041426, TC-041447, TC-041449, TC-041451..TC-041453, TC-041475, TC-041477, TC-041479..TC-041481, TC-041494, TC-041511, TC-041528, TC-041542, TC-041556, TC-041570, TC-041584<br>

<details><summary>All 42 test cases (ID - name)</summary>

• **TC-041302** (BR1_TS1_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-041304 (BR1_TS1_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-041306 (BR1_TS1_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-041307 (BR1_TS1_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-041308 (BR1_TS1_TC24) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-041331 (BR1_TS2_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-041333 (BR1_TS2_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-041335 (BR1_TS2_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-041336 (BR1_TS2_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-041337 (BR1_TS2_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-041361 (BR1_TS3_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]<br>• TC-041363 (BR1_TS3_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-041365 (BR1_TS3_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-041366 (BR1_TS3_TC22) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]<br>• TC-041367 (BR1_TS3_TC23) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-041393 (BR1_TS4_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-041395 (BR1_TS4_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-041397 (BR1_TS4_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-041398 (BR1_TS4_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-041399 (BR1_TS4_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-041420 (BR1_TS5_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-041422 (BR1_TS5_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-041424 (BR1_TS5_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-041425 (BR1_TS5_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-041426 (BR1_TS5_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-041447 (BR1_TS6_TC14) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-041449 (BR1_TS6_TC16) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-041451 (BR1_TS6_TC18) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-041452 (BR1_TS6_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-041453 (BR1_TS6_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-041475 (BR1_TS7_TC15) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm)<br>• TC-041477 (BR1_TS7_TC17) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-041479 (BR1_TS7_TC19) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-041480 (BR1_TS7_TC20) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm)<br>• TC-041481 (BR1_TS7_TC21) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-041494 (BR1_TS8_TC8) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041511 (BR1_TS9_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041528 (BR1_TS10_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041542 (BR1_TS11_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-041556 (BR1_TS12_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-041570 (BR1_TS13_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-041584 (BR1_TS14_TC6) - BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-016` · Low

</td>
<td align="left" valign="top">

**A time-out reversal should carry the terminal Local Date and Local Time.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says merchants should also send terminal local date and time for Time-out Reversal transactions.<br><br>**Effect:** The host cannot pass the reversal's local date and time to the card association.<br><br>**Fix:** Populate Local Date and Local Time (MMDDYYHHMM) on the time-out reversal step.<br><br>**Review:** ❌ confirmed - The Signature Debit time-out reversal leaves Local Date and Local Time empty; Element 49 (p.388) says merchants should also send the terminal local date and time for Time out Reversal transactions, as BUYPASS otherwise cannot send it to the associations, and 10.4.2 (p.108) lists the Time-out Reversal as a supported Signature Debit transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-041302** (BR1_TS1_TC18) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-041302.step1.purchase.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041302.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "9999995588510888",
      "CardDiscretionaryBlockData": "290820165875737",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413021",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601069C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608955F65E419ABE8839F2701809F3303E0F0C89F34035E03029F3501229F360229BA9F3704BD7E79619F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - timeout_reversal - Financial Transaction Request** ([TD-TC-041302.step2.timeout-reversal.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041302.step2.timeout-reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "083",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "Z",
        "CardType": "011"
      },
      "AccountNumber": "9999995588510888",
      "CardDiscretionaryBlockData": "290820165875737",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "413021",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the terminal local date and time (MMDDYYHHMM)  [D-LIF-016]
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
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

**What is wrong:** Step 2 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the terminal local date and time (MMDDYYHHMM) ✅<br>• **Note**: time-out reversal at step 2<br><br>**Check by hand:** [TD-TC-041302.step2.timeout-reversal.json](<../../17Brs_14_Dec/star_signature_debit_signature_debit/test_data/TD-TC-041302.step2.timeout-reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 56 occurrences of D-LIF-016 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>(empty)</code></td><td>the terminal local date and time (MMDDYYHHMM)</td><td>56</td><td>TC-041302 (step 2), TC-041304 (step 2), TC-041306 (step 2), TC-041307 (step 2), TC-041308 (step 2), TC-041308 (step 3), TC-041308 (step 4), TC-041331 (step 2), TC-041333 (step 2), TC-041335 (step 2), TC-041336 (step 2), TC-041337 (step 2), TC-041337 (step 3), TC-041337 (step 4), TC-041361 (step 2), TC-041363 (step 2), TC-041365 (step 2), TC-041366 (step 2), TC-041367 (step 2), TC-041367 (step 3), TC-041367 (step 4), TC-041393 (step 2), TC-041395 (step 2), TC-041397 (step 2), TC-041398 (step 2), TC-041399 (step 2), TC-041399 (step 3), TC-041399 (step 4), TC-041420 (step 2), TC-041422 (step 2), TC-041424 (step 2), TC-041425 (step 2), TC-041426 (step 2), TC-041426 (step 3), TC-041426 (step 4), TC-041447 (step 2), TC-041449 (step 2), TC-041451 (step 2), TC-041452 (step 2), TC-041453 (step 2), TC-041453 (step 3), TC-041453 (step 4), TC-041475 (step 2), TC-041477 (step 2), TC-041479 (step 2), TC-041480 (step 2), TC-041481 (step 2), TC-041481 (step 3), TC-041481 (step 4), TC-041494 (step 3), TC-041511 (step 3), TC-041528 (step 3), TC-041542 (step 3), TC-041556 (step 3), TC-041570 (step 3), TC-041584 (step 3)</td></tr></tbody></table>

</details>

---

### Not defects (recorded, not counted)

• 2 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)<br>• 95 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261215T143256Z` · 2026-12-15 14:35 UTC
