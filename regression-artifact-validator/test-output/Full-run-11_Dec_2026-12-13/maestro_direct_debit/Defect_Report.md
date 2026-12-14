# Full-run-11_Dec - maestro_direct_debit (BR40 BUYPASS ATL105 Maestro Direct Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/maestro_direct_debit](<../../../Full-run-11_Dec/maestro_direct_debit>) - BR `maestro_direct_debit` (BR40 BUYPASS ATL105 Maestro Direct Debit, build `full-atl105-7d0c00a36b`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

398 TCs (356 positive / 42 negative; 178 multi-step) · 648 test data files · 174 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 398; **status_reasons:** `pending_sme` 398 · `needs_client_input` 226 · `requires_review` 389 (of 398 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 398 of these test cases (status_reasons: `pending_sme` 398 · `needs_client_input` 226 · `requires_review` 389).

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

Rules on 100%: 648/648 test data files and 398/398 test cases evaluated by 112 rules; AI review: 26/26 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**11 defects** (9 test data · 2 test design · 0 BR / scenario) in 398 test cases and 648 test data files; High 6 · Medium 4 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>398</td><td>594</td></tr>
<tr><td>2</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>206</td><td>212</td></tr>
<tr><td>3</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>158</td><td>164</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>54</td><td>54</td></tr>
<tr><td>5</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>6</td><td>6</td></tr>
<tr><td>6</td><td><code>D-PRG-004</code> EMV request sent for a transaction type not supported for EMV</td><td>Test design defect</td><td>High</td><td>3</td><td>3</td></tr>
<tr><td>7</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>202</td><td>226</td></tr>
<tr><td>8</td><td><code>D-LIF-008</code> Follow-up POS entry mode does not persist from the original transaction</td><td>Test data defect</td><td>Medium</td><td>10</td><td>11</td></tr>
<tr><td>9</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>5</td><td>5</td></tr>
<tr><td>10</td><td><code>D-EMV-011</code> EMV Additional Information must use indicator 001 with EMVYES or EMVNOT</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>11</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>12</td><td>0</td></tr>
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

**398 test cases · 594 test data files** (356 positive / 42 negative)<br>**DEV status of these test cases:** `pending_sme` 398 · `needs_client_input` 226 · `requires_review` 389<br>**Example:** **TC-013186**<br>**Test case IDs:** TC-013186..TC-013226, TC-013228..TC-013270, TC-013272..TC-013277, TC-013279..TC-013283, TC-013285..TC-013286, TC-013293..TC-013309, TC-013312, TC-013314..TC-013317, TC-013319..TC-013323, TC-013325..TC-013326, TC-013333..TC-013349, TC-013351..TC-013352, TC-013354..TC-013357, TC-013359..TC-013363, TC-013365..TC-013366, TC-013373..TC-013389, TC-013391..TC-013392, TC-013394..TC-013397, TC-013399..TC-013403, TC-013405..TC-013406, TC-013413..TC-013430, TC-013432..TC-013433, TC-013435..TC-013455, TC-013457..TC-013476, TC-013478..TC-013494, TC-013496..TC-013556, TC-013558..TC-013564, TC-013566..TC-013571, TC-013573..TC-013598, TC-013600..TC-013604, TC-013606..TC-013609, TC-013611..TC-013627, TC-013629..TC-013636<br>

<details><summary>All 398 test cases (ID - name)</summary>

• **TC-013186** (BR40_TS1_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-013187 (BR40_TS1_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013188 (BR40_TS1_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013189 (BR40_TS1_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-013190 (BR40_TS1_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-013191 (BR40_TS1_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013192 (BR40_TS1_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013193 (BR40_TS1_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013194 (BR40_TS1_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-013195 (BR40_TS1_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-013196 (BR40_TS1_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013197 (BR40_TS1_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-013198 (BR40_TS1_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-013199 (BR40_TS1_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-013200 (BR40_TS1_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013201 (BR40_TS1_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-013202 (BR40_TS1_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-013203 (BR40_TS1_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-013204 (BR40_TS1_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-013205 (BR40_TS1_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013206 (BR40_TS1_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-013207 (BR40_TS1_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-013208 (BR40_TS1_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-013209 (BR40_TS1_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-013210 (BR40_TS1_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-013211 (BR40_TS1_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-013212 (BR40_TS1_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-013213 (BR40_TS1_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-013214 (BR40_TS1_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-013215 (BR40_TS1_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-013216 (BR40_TS1_TC32) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013217 (BR40_TS1_TC33) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013218 (BR40_TS1_TC34) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013219 (BR40_TS1_TC35) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013220 (BR40_TS1_TC36) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013221 (BR40_TS1_TC37) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013222 (BR40_TS1_TC38) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013223 (BR40_TS1_TC39) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013224 (BR40_TS1_TC40) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013225 (BR40_TS1_TC41) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013226 (BR40_TS1_TC42) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-013228 (BR40_TS1_TC43) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013229 (BR40_TS1_TC44) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-013230 (BR40_TS1_TC45) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013231 (BR40_TS1_TC46) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-013232 (BR40_TS1_TC47) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-013233 (BR40_TS1_TC48) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-013234 (BR40_TS2_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-013235 (BR40_TS2_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013236 (BR40_TS2_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013237 (BR40_TS2_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-013238 (BR40_TS2_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-013239 (BR40_TS2_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013240 (BR40_TS2_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013241 (BR40_TS2_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013242 (BR40_TS2_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-013243 (BR40_TS2_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-013244 (BR40_TS2_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013245 (BR40_TS2_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-013246 (BR40_TS2_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-013247 (BR40_TS2_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-013248 (BR40_TS2_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013249 (BR40_TS2_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-013250 (BR40_TS2_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-013251 (BR40_TS2_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-013252 (BR40_TS2_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013253 (BR40_TS2_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-013254 (BR40_TS2_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-013255 (BR40_TS2_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-013256 (BR40_TS2_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-013257 (BR40_TS2_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-013258 (BR40_TS2_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-013259 (BR40_TS2_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-013260 (BR40_TS2_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013261 (BR40_TS2_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013262 (BR40_TS2_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013263 (BR40_TS2_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013264 (BR40_TS2_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013265 (BR40_TS2_TC32) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013266 (BR40_TS2_TC33) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013267 (BR40_TS2_TC34) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013268 (BR40_TS2_TC35) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013269 (BR40_TS2_TC36) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013270 (BR40_TS2_TC37) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-013272 (BR40_TS2_TC38) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013273 (BR40_TS2_TC39) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-013274 (BR40_TS2_TC40) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013275 (BR40_TS3_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-013276 (BR40_TS3_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013277 (BR40_TS3_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013279 (BR40_TS3_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-013280 (BR40_TS3_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013281 (BR40_TS3_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013282 (BR40_TS3_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013283 (BR40_TS3_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-013285 (BR40_TS3_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013286 (BR40_TS3_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-013293 (BR40_TS3_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013294 (BR40_TS3_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved<br>• TC-013295 (BR40_TS3_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-013296 (BR40_TS3_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-013297 (BR40_TS3_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-013298 (BR40_TS3_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-013299 (BR40_TS3_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-013300 (BR40_TS3_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013301 (BR40_TS3_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013302 (BR40_TS3_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013303 (BR40_TS3_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013304 (BR40_TS3_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013305 (BR40_TS3_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013306 (BR40_TS3_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013307 (BR40_TS3_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013308 (BR40_TS3_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013309 (BR40_TS3_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013312 (BR40_TS3_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013314 (BR40_TS3_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013315 (BR40_TS4_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013316 (BR40_TS4_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013317 (BR40_TS4_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013319 (BR40_TS4_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013320 (BR40_TS4_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013321 (BR40_TS4_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013322 (BR40_TS4_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013323 (BR40_TS4_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013325 (BR40_TS4_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013326 (BR40_TS4_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013333 (BR40_TS4_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013334 (BR40_TS4_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-013335 (BR40_TS4_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013336 (BR40_TS4_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013337 (BR40_TS4_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013338 (BR40_TS4_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013339 (BR40_TS4_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013340 (BR40_TS4_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013341 (BR40_TS4_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013342 (BR40_TS4_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013343 (BR40_TS4_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013344 (BR40_TS4_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013345 (BR40_TS4_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013346 (BR40_TS4_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013347 (BR40_TS4_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013348 (BR40_TS4_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013349 (BR40_TS4_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013351 (BR40_TS4_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013352 (BR40_TS4_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013354 (BR40_TS4_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013355 (BR40_TS5_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013356 (BR40_TS5_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013357 (BR40_TS5_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013359 (BR40_TS5_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013360 (BR40_TS5_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013361 (BR40_TS5_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013362 (BR40_TS5_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013363 (BR40_TS5_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013365 (BR40_TS5_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013366 (BR40_TS5_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013373 (BR40_TS5_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013374 (BR40_TS5_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-013375 (BR40_TS5_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013376 (BR40_TS5_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013377 (BR40_TS5_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013378 (BR40_TS5_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013379 (BR40_TS5_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013380 (BR40_TS5_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013381 (BR40_TS5_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013382 (BR40_TS5_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013383 (BR40_TS5_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013384 (BR40_TS5_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013385 (BR40_TS5_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013386 (BR40_TS5_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013387 (BR40_TS5_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013388 (BR40_TS5_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013389 (BR40_TS5_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013391 (BR40_TS5_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013392 (BR40_TS5_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013394 (BR40_TS5_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013395 (BR40_TS6_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013396 (BR40_TS6_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013397 (BR40_TS6_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013399 (BR40_TS6_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013400 (BR40_TS6_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013401 (BR40_TS6_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013402 (BR40_TS6_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013403 (BR40_TS6_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013405 (BR40_TS6_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013406 (BR40_TS6_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013413 (BR40_TS6_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013414 (BR40_TS6_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-013415 (BR40_TS6_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013416 (BR40_TS6_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013417 (BR40_TS6_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-013418 (BR40_TS6_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013419 (BR40_TS6_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013420 (BR40_TS6_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013421 (BR40_TS6_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013422 (BR40_TS6_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013423 (BR40_TS6_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013424 (BR40_TS6_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013425 (BR40_TS6_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013426 (BR40_TS6_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013427 (BR40_TS6_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013428 (BR40_TS6_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013429 (BR40_TS6_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013430 (BR40_TS6_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013432 (BR40_TS6_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013433 (BR40_TS6_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013435 (BR40_TS6_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013436 (BR40_TS7_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-013437 (BR40_TS7_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013438 (BR40_TS7_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013439 (BR40_TS7_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-013440 (BR40_TS7_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-013441 (BR40_TS7_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-013442 (BR40_TS7_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013443 (BR40_TS7_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013444 (BR40_TS7_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-013445 (BR40_TS7_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-013446 (BR40_TS7_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013447 (BR40_TS7_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013448 (BR40_TS7_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013449 (BR40_TS7_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013450 (BR40_TS7_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013451 (BR40_TS7_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013452 (BR40_TS7_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013453 (BR40_TS7_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013454 (BR40_TS7_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-013455 (BR40_TS7_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013457 (BR40_TS8_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-013458 (BR40_TS8_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013459 (BR40_TS8_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013460 (BR40_TS8_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-013461 (BR40_TS8_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-013462 (BR40_TS8_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-013463 (BR40_TS8_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013464 (BR40_TS8_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013465 (BR40_TS8_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-013466 (BR40_TS8_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-013467 (BR40_TS8_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013468 (BR40_TS8_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013469 (BR40_TS8_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013470 (BR40_TS8_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013471 (BR40_TS8_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013472 (BR40_TS8_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013473 (BR40_TS8_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013474 (BR40_TS8_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013475 (BR40_TS8_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-013476 (BR40_TS8_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013478 (BR40_TS9_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-013479 (BR40_TS9_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013480 (BR40_TS9_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013481 (BR40_TS9_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-013482 (BR40_TS9_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-013483 (BR40_TS9_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-013484 (BR40_TS9_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013485 (BR40_TS9_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013486 (BR40_TS9_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-013487 (BR40_TS9_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-013488 (BR40_TS9_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013489 (BR40_TS9_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013490 (BR40_TS9_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013491 (BR40_TS9_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013492 (BR40_TS9_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013493 (BR40_TS9_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013494 (BR40_TS9_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013496 (BR40_TS10_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013497 (BR40_TS10_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013498 (BR40_TS10_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013499 (BR40_TS10_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013500 (BR40_TS10_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013501 (BR40_TS10_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013502 (BR40_TS10_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013503 (BR40_TS10_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013504 (BR40_TS10_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013505 (BR40_TS10_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013506 (BR40_TS10_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013507 (BR40_TS10_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013508 (BR40_TS10_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013509 (BR40_TS10_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013510 (BR40_TS10_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013511 (BR40_TS10_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013512 (BR40_TS10_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013513 (BR40_TS10_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013514 (BR40_TS11_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013515 (BR40_TS11_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013516 (BR40_TS11_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013517 (BR40_TS11_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013518 (BR40_TS11_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013519 (BR40_TS11_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013520 (BR40_TS11_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013521 (BR40_TS11_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013522 (BR40_TS11_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013523 (BR40_TS11_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013524 (BR40_TS11_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013525 (BR40_TS11_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013526 (BR40_TS11_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013527 (BR40_TS11_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013528 (BR40_TS11_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013529 (BR40_TS11_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013530 (BR40_TS11_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013531 (BR40_TS11_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013532 (BR40_TS12_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013533 (BR40_TS12_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013534 (BR40_TS12_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013535 (BR40_TS12_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013536 (BR40_TS12_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013537 (BR40_TS12_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013538 (BR40_TS12_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013539 (BR40_TS12_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013540 (BR40_TS12_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013541 (BR40_TS12_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013542 (BR40_TS12_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013543 (BR40_TS12_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013544 (BR40_TS12_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013545 (BR40_TS12_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013546 (BR40_TS12_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013547 (BR40_TS12_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013548 (BR40_TS12_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013549 (BR40_TS12_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013550 (BR40_TS13_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-013551 (BR40_TS13_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-013552 (BR40_TS13_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-013553 (BR40_TS13_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013554 (BR40_TS13_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013555 (BR40_TS13_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013556 (BR40_TS13_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-013558 (BR40_TS14_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-013559 (BR40_TS14_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-013560 (BR40_TS14_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-013561 (BR40_TS14_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013562 (BR40_TS14_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013563 (BR40_TS14_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013564 (BR40_TS14_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-013566 (BR40_TS15_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-013567 (BR40_TS15_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-013568 (BR40_TS15_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-013569 (BR40_TS15_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013570 (BR40_TS15_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013571 (BR40_TS15_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013573 (BR40_TS16_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-013574 (BR40_TS16_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013575 (BR40_TS16_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013576 (BR40_TS16_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013577 (BR40_TS16_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013578 (BR40_TS16_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013579 (BR40_TS16_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013580 (BR40_TS17_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-013581 (BR40_TS17_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013582 (BR40_TS17_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013583 (BR40_TS17_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013584 (BR40_TS17_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013585 (BR40_TS17_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013586 (BR40_TS17_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013587 (BR40_TS18_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-013588 (BR40_TS18_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013589 (BR40_TS18_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013590 (BR40_TS18_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013591 (BR40_TS18_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013592 (BR40_TS18_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013593 (BR40_TS18_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013594 (BR40_TS19_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved<br>• TC-013595 (BR40_TS19_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 012]<br>• TC-013596 (BR40_TS19_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 013]<br>• TC-013597 (BR40_TS19_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013598 (BR40_TS19_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-013600 (BR40_TS20_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved<br>• TC-013601 (BR40_TS20_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 012]<br>• TC-013602 (BR40_TS20_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 013]<br>• TC-013603 (BR40_TS20_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013604 (BR40_TS20_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-013606 (BR40_TS21_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-013607 (BR40_TS21_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-013608 (BR40_TS21_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-013609 (BR40_TS21_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013611 (BR40_TS22_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-013612 (BR40_TS22_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-013613 (BR40_TS22_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-013614 (BR40_TS22_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013615 (BR40_TS22_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-013616 (BR40_TS23_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved (support to confirm)<br>• TC-013617 (BR40_TS23_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-013618 (BR40_TS23_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-013619 (BR40_TS23_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013620 (BR40_TS23_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-013621 (BR40_TS24_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-013622 (BR40_TS24_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-013623 (BR40_TS24_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-013624 (BR40_TS24_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013625 (BR40_TS24_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-013626 (BR40_TS8_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined<br>• TC-013627 (BR40_TS3_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture Required field Prompt Code omitted → declined<br>• TC-013629 (BR40_TS19_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Account Number omitted → declined<br>• TC-013630 (BR40_TS13_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-013631 (BR40_TS14_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Card Sequence Number one byte over its documented maximum length (3) → declined<br>• TC-013632 (BR40_TS19_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Terminal Identifier sent empty → declined<br>• TC-013633 (BR40_TS1_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined<br>• TC-013634 (BR40_TS8_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number one byte over its documented maximum length (6) → declined<br>• TC-013635 (BR40_TS20_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Local Date and Local Time one byte over its documented maximum length (10) → declined<br>• TC-013636 (BR40_TS7_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-013186** (BR40_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-013186.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013186.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",  // ❌ ACTUAL "165" → ✅ EXPECTED: 183  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "182920352564221819307914",
      "CardDiscretionaryBlockData": "055947840053969237306789160575766910695135635257386",
      "EncryptedPINBlockData": "6A07E76ECB6306E770315837F9D03B65B27C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "131861",
      "ApprovalNumber": "1AWCJT",
      "LocalDateandLocalTime": "0615251430",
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
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601179C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E666CDC99D3FBDEB9F2701809F3303E0F0C89F34034203009F3501229F360289DB9F37040A212DC79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-013186.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013186.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 594 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>1</td><td>TC-013629</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>128</code></td><td>146</td><td>1</td><td>TC-013632</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-013626</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>145</code></td><td>163</td><td>3</td><td>TC-013630, TC-013631, TC-013636</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>152</code></td><td>170</td><td>2</td><td>TC-013634, TC-013635</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>4</td><td>TC-013218 (step 2), TC-013262 (step 2), TC-013447 (step 2), TC-013468 (step 2)</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>10</td><td>TC-013594, TC-013595, TC-013596, TC-013597, TC-013598, TC-013600, TC-013601, TC-013602, TC-013603, TC-013604</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>144</td><td>TC-013186, TC-013187, TC-013188, TC-013189, TC-013190, TC-013191, TC-013192, TC-013193, TC-013194, TC-013195, TC-013196, TC-013197, TC-013198, TC-013199, TC-013200, TC-013201, TC-013202, TC-013203, TC-013204, TC-013205, TC-013206, TC-013207, TC-013208, TC-013209, TC-013210, TC-013211, TC-013212, TC-013213, TC-013214, TC-013215, TC-013216, TC-013217, TC-013218, TC-013219, TC-013220, TC-013220 (step 3), TC-013221, TC-013222, TC-013223, TC-013224, TC-013225, TC-013226, TC-013228, TC-013229, TC-013230, TC-013231, TC-013232, TC-013233, TC-013234, TC-013235, TC-013236, TC-013237, TC-013238, TC-013239, TC-013240, TC-013241, TC-013242, TC-013243, TC-013244, TC-013245, TC-013246, TC-013247, TC-013248, TC-013249, TC-013250, TC-013251, TC-013252, TC-013253, TC-013254, TC-013255, TC-013256, TC-013257, TC-013258, TC-013259, TC-013260, TC-013261, TC-013262, TC-013263, TC-013264, TC-013264 (step 3), TC-013265, TC-013266, TC-013267, TC-013268, TC-013269, TC-013270, TC-013272, TC-013273, TC-013274, TC-013436, TC-013437, TC-013438, TC-013439, TC-013440, TC-013441, TC-013442, TC-013443, TC-013444, TC-013445, TC-013446, TC-013447, TC-013448, TC-013449, TC-013450, TC-013451, TC-013452, TC-013453, TC-013454, TC-013455, TC-013457, TC-013458, TC-013459, TC-013460, TC-013461, TC-013462, TC-013463, TC-013464, TC-013465, TC-013466, TC-013467, TC-013468, TC-013469, TC-013470, TC-013471, TC-013472, TC-013473, TC-013474, TC-013475, TC-013476, TC-013550, TC-013551, TC-013552, TC-013553, TC-013554, TC-013555, TC-013556, TC-013558, TC-013559, TC-013560, TC-013561, TC-013562, TC-013563, TC-013564, TC-013633</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-013627</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>8</td><td>TC-013302 (step 2), TC-013342 (step 2), TC-013382 (step 2), TC-013423 (step 2), TC-013489 (step 2), TC-013507 (step 2), TC-013525 (step 2), TC-013543 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>19</td><td>TC-013606, TC-013607, TC-013608, TC-013609, TC-013611, TC-013612, TC-013613, TC-013614, TC-013615, TC-013616, TC-013617, TC-013618, TC-013619, TC-013620, TC-013621, TC-013622, TC-013623, TC-013624, TC-013625</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>18</td><td>TC-013216 (step 2), TC-013217 (step 2), TC-013260 (step 2), TC-013261 (step 2), TC-013300 (step 2), TC-013301 (step 2), TC-013340 (step 2), TC-013341 (step 2), TC-013380 (step 2), TC-013381 (step 2), TC-013421 (step 2), TC-013422 (step 2), TC-013446 (step 2), TC-013467 (step 2), TC-013488 (step 2), TC-013506 (step 2), TC-013524 (step 2), TC-013542 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>382</td><td>TC-013214 (step 2), TC-013215 (step 2), TC-013219 (step 2), TC-013219 (step 3), TC-013220 (step 2), TC-013221 (step 2), TC-013222 (step 2), TC-013222 (step 3), TC-013222 (step 4), TC-013223 (step 2), TC-013224 (step 2), TC-013258 (step 2), TC-013259 (step 2), TC-013263 (step 2), TC-013263 (step 3), TC-013264 (step 2), TC-013265 (step 2), TC-013266 (step 2), TC-013266 (step 3), TC-013266 (step 4), TC-013267 (step 2), TC-013268 (step 2), TC-013275, TC-013276, TC-013277, TC-013279, TC-013280, TC-013281, TC-013282, TC-013283, TC-013285, TC-013286, TC-013293, TC-013294, TC-013295, TC-013296, TC-013297, TC-013298, TC-013298 (step 2), TC-013299, TC-013299 (step 2), TC-013300, TC-013301, TC-013302, TC-013303, TC-013303 (step 2), TC-013303 (step 3), TC-013304, TC-013304 (step 2), TC-013304 (step 3), TC-013305, TC-013305 (step 2), TC-013306, TC-013306 (step 2), TC-013306 (step 3), TC-013306 (step 4), TC-013307, TC-013307 (step 2), TC-013308, TC-013308 (step 2), TC-013309, TC-013312, TC-013314, TC-013315, TC-013316, TC-013317, TC-013319, TC-013320, TC-013321, TC-013322, TC-013323, TC-013325, TC-013326, TC-013333, TC-013334, TC-013335, TC-013336, TC-013337, TC-013338, TC-013338 (step 2), TC-013339, TC-013339 (step 2), TC-013340, TC-013341, TC-013342, TC-013343, TC-013343 (step 2), TC-013343 (step 3), TC-013344, TC-013344 (step 2), TC-013344 (step 3), TC-013345, TC-013345 (step 2), TC-013346, TC-013346 (step 2), TC-013346 (step 3), TC-013346 (step 4), TC-013347, TC-013347 (step 2), TC-013348, TC-013348 (step 2), TC-013349, TC-013351, TC-013352, TC-013354, TC-013355, TC-013356, TC-013357, TC-013359, TC-013360, TC-013361, TC-013362, TC-013363, TC-013365, TC-013366, TC-013373, TC-013374, TC-013375, TC-013376, TC-013377, TC-013378, TC-013378 (step 2), TC-013379, TC-013379 (step 2), TC-013380, TC-013381, TC-013382, TC-013383, TC-013383 (step 2), TC-013383 (step 3), TC-013384, TC-013384 (step 2), TC-013384 (step 3), TC-013385, TC-013385 (step 2), TC-013386, TC-013386 (step 2), TC-013386 (step 3), TC-013386 (step 4), TC-013387, TC-013387 (step 2), TC-013388, TC-013388 (step 2), TC-013389, TC-013391, TC-013392, TC-013394, TC-013395, TC-013396, TC-013397, TC-013399, TC-013400, TC-013401, TC-013402, TC-013403, TC-013405, TC-013406, TC-013413, TC-013414, TC-013415, TC-013416, TC-013417, TC-013418, TC-013419, TC-013419 (step 2), TC-013420, TC-013420 (step 2), TC-013421, TC-013422, TC-013423, TC-013424, TC-013424 (step 2), TC-013424 (step 3), TC-013425, TC-013425 (step 2), TC-013425 (step 3), TC-013426, TC-013426 (step 2), TC-013427, TC-013427 (step 2), TC-013427 (step 3), TC-013427 (step 4), TC-013428, TC-013428 (step 2), TC-013429, TC-013429 (step 2), TC-013430, TC-013432, TC-013433, TC-013435, TC-013440 (step 2), TC-013441 (step 2), TC-013442 (step 2), TC-013442 (step 3), TC-013443 (step 2), TC-013443 (step 3), TC-013444 (step 2), TC-013445 (step 2), TC-013448 (step 2), TC-013449 (step 2), TC-013450 (step 2), TC-013450 (step 3), TC-013451 (step 2), TC-013452 (step 2), TC-013455 (step 2), TC-013461 (step 2), TC-013462 (step 2), TC-013463 (step 2), TC-013463 (step 3), TC-013464 (step 2), TC-013464 (step 3), TC-013465 (step 2), TC-013466 (step 2), TC-013469 (step 2), TC-013470 (step 2), TC-013471 (step 2), TC-013471 (step 3), TC-013472 (step 2), TC-013473 (step 2), TC-013476 (step 2), TC-013478, TC-013479, TC-013480, TC-013481, TC-013482, TC-013482 (step 2), TC-013483, TC-013483 (step 2), TC-013484, TC-013484 (step 2), TC-013484 (step 3), TC-013485, TC-013485 (step 2), TC-013485 (step 3), TC-013486, TC-013486 (step 2), TC-013487, TC-013487 (step 2), TC-013488, TC-013489, TC-013490, TC-013490 (step 2), TC-013490 (step 3), TC-013491, TC-013491 (step 2), TC-013492, TC-013492 (step 2), TC-013493, TC-013494, TC-013494 (step 2), TC-013496, TC-013497, TC-013498, TC-013499, TC-013500, TC-013500 (step 2), TC-013501, TC-013501 (step 2), TC-013502, TC-013502 (step 2), TC-013502 (step 3), TC-013503, TC-013503 (step 2), TC-013503 (step 3), TC-013504, TC-013504 (step 2), TC-013505, TC-013505 (step 2), TC-013506, TC-013507, TC-013508, TC-013508 (step 2), TC-013508 (step 3), TC-013509, TC-013509 (step 2), TC-013510, TC-013510 (step 2), TC-013511, TC-013512, TC-013512 (step 2), TC-013513, TC-013514, TC-013515, TC-013516, TC-013517, TC-013518, TC-013518 (step 2), TC-013519, TC-013519 (step 2), TC-013520, TC-013520 (step 2), TC-013520 (step 3), TC-013521, TC-013521 (step 2), TC-013521 (step 3), TC-013522, TC-013522 (step 2), TC-013523, TC-013523 (step 2), TC-013524, TC-013525, TC-013526, TC-013526 (step 2), TC-013526 (step 3), TC-013527, TC-013527 (step 2), TC-013528, TC-013528 (step 2), TC-013529, TC-013530, TC-013530 (step 2), TC-013531, TC-013532, TC-013533, TC-013534, TC-013535, TC-013536, TC-013536 (step 2), TC-013537, TC-013537 (step 2), TC-013538, TC-013538 (step 2), TC-013538 (step 3), TC-013539, TC-013539 (step 2), TC-013539 (step 3), TC-013540, TC-013540 (step 2), TC-013541, TC-013541 (step 2), TC-013542, TC-013543, TC-013544, TC-013544 (step 2), TC-013544 (step 3), TC-013545, TC-013545 (step 2), TC-013546, TC-013546 (step 2), TC-013547, TC-013548, TC-013548 (step 2), TC-013549, TC-013553 (step 2), TC-013554 (step 2), TC-013561 (step 2), TC-013562 (step 2), TC-013566, TC-013567, TC-013568, TC-013569, TC-013569 (step 2), TC-013570, TC-013570 (step 2), TC-013571, TC-013573, TC-013574, TC-013575, TC-013576, TC-013576 (step 2), TC-013577, TC-013577 (step 2), TC-013578, TC-013579, TC-013580, TC-013581, TC-013582, TC-013583, TC-013583 (step 2), TC-013584, TC-013584 (step 2), TC-013585, TC-013586, TC-013587, TC-013588, TC-013589, TC-013590, TC-013590 (step 2), TC-013591, TC-013591 (step 2), TC-013592, TC-013593</td></tr></tbody></table>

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

**206 test cases · 212 test data files** (194 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 206 · `needs_client_input` 105 · `requires_review` 206<br>**Example:** **TC-013186**<br>**Test case IDs:** TC-013186..TC-013226, TC-013228..TC-013231, TC-013234..TC-013270, TC-013272..TC-013277, TC-013279..TC-013283, TC-013285..TC-013286, TC-013293..TC-013309, TC-013312, TC-013314..TC-013317, TC-013319..TC-013323, TC-013325..TC-013326, TC-013333..TC-013349, TC-013351..TC-013352, TC-013354..TC-013357, TC-013359..TC-013363, TC-013365..TC-013366, TC-013373..TC-013389, TC-013391..TC-013392, TC-013394..TC-013397, TC-013399..TC-013403, TC-013405..TC-013406, TC-013413..TC-013430, TC-013432..TC-013433, TC-013435, TC-013633<br>

<details><summary>All 206 test cases (ID - name)</summary>

• **TC-013186** (BR40_TS1_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-013187 (BR40_TS1_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013188 (BR40_TS1_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013189 (BR40_TS1_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-013190 (BR40_TS1_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-013191 (BR40_TS1_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013192 (BR40_TS1_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013193 (BR40_TS1_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013194 (BR40_TS1_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-013195 (BR40_TS1_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-013196 (BR40_TS1_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013197 (BR40_TS1_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-013198 (BR40_TS1_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-013199 (BR40_TS1_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-013200 (BR40_TS1_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013201 (BR40_TS1_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-013202 (BR40_TS1_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-013203 (BR40_TS1_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-013204 (BR40_TS1_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-013205 (BR40_TS1_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013206 (BR40_TS1_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-013207 (BR40_TS1_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-013208 (BR40_TS1_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-013209 (BR40_TS1_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-013210 (BR40_TS1_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-013211 (BR40_TS1_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-013212 (BR40_TS1_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-013213 (BR40_TS1_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-013214 (BR40_TS1_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-013215 (BR40_TS1_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-013216 (BR40_TS1_TC32) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013217 (BR40_TS1_TC33) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013218 (BR40_TS1_TC34) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013219 (BR40_TS1_TC35) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013220 (BR40_TS1_TC36) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013221 (BR40_TS1_TC37) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013222 (BR40_TS1_TC38) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013223 (BR40_TS1_TC39) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013224 (BR40_TS1_TC40) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013225 (BR40_TS1_TC41) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013226 (BR40_TS1_TC42) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-013228 (BR40_TS1_TC43) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013229 (BR40_TS1_TC44) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-013230 (BR40_TS1_TC45) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013231 (BR40_TS1_TC46) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-013234 (BR40_TS2_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-013235 (BR40_TS2_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013236 (BR40_TS2_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013237 (BR40_TS2_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-013238 (BR40_TS2_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-013239 (BR40_TS2_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013240 (BR40_TS2_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013241 (BR40_TS2_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013242 (BR40_TS2_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-013243 (BR40_TS2_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-013244 (BR40_TS2_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013245 (BR40_TS2_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-013246 (BR40_TS2_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-013247 (BR40_TS2_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-013248 (BR40_TS2_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013249 (BR40_TS2_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-013250 (BR40_TS2_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-013251 (BR40_TS2_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-013252 (BR40_TS2_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013253 (BR40_TS2_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-013254 (BR40_TS2_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-013255 (BR40_TS2_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-013256 (BR40_TS2_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-013257 (BR40_TS2_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-013258 (BR40_TS2_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-013259 (BR40_TS2_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-013260 (BR40_TS2_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013261 (BR40_TS2_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013262 (BR40_TS2_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013263 (BR40_TS2_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013264 (BR40_TS2_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013265 (BR40_TS2_TC32) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013266 (BR40_TS2_TC33) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013267 (BR40_TS2_TC34) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013268 (BR40_TS2_TC35) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013269 (BR40_TS2_TC36) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013270 (BR40_TS2_TC37) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-013272 (BR40_TS2_TC38) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013273 (BR40_TS2_TC39) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-013274 (BR40_TS2_TC40) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013275 (BR40_TS3_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-013276 (BR40_TS3_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013277 (BR40_TS3_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013279 (BR40_TS3_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-013280 (BR40_TS3_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013281 (BR40_TS3_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013282 (BR40_TS3_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013283 (BR40_TS3_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-013285 (BR40_TS3_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013286 (BR40_TS3_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-013293 (BR40_TS3_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013294 (BR40_TS3_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved<br>• TC-013295 (BR40_TS3_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-013296 (BR40_TS3_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-013297 (BR40_TS3_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-013298 (BR40_TS3_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-013299 (BR40_TS3_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-013300 (BR40_TS3_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013301 (BR40_TS3_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013302 (BR40_TS3_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013303 (BR40_TS3_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013304 (BR40_TS3_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013305 (BR40_TS3_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013306 (BR40_TS3_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013307 (BR40_TS3_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013308 (BR40_TS3_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013309 (BR40_TS3_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013312 (BR40_TS3_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013314 (BR40_TS3_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013315 (BR40_TS4_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013316 (BR40_TS4_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013317 (BR40_TS4_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013319 (BR40_TS4_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013320 (BR40_TS4_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013321 (BR40_TS4_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013322 (BR40_TS4_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013323 (BR40_TS4_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013325 (BR40_TS4_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013326 (BR40_TS4_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013333 (BR40_TS4_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013334 (BR40_TS4_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-013335 (BR40_TS4_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013336 (BR40_TS4_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013337 (BR40_TS4_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013338 (BR40_TS4_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013339 (BR40_TS4_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013340 (BR40_TS4_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013341 (BR40_TS4_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013342 (BR40_TS4_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013343 (BR40_TS4_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013344 (BR40_TS4_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013345 (BR40_TS4_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013346 (BR40_TS4_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013347 (BR40_TS4_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013348 (BR40_TS4_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013349 (BR40_TS4_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013351 (BR40_TS4_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013352 (BR40_TS4_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013354 (BR40_TS4_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013355 (BR40_TS5_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013356 (BR40_TS5_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013357 (BR40_TS5_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013359 (BR40_TS5_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013360 (BR40_TS5_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013361 (BR40_TS5_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013362 (BR40_TS5_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013363 (BR40_TS5_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013365 (BR40_TS5_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013366 (BR40_TS5_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013373 (BR40_TS5_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013374 (BR40_TS5_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-013375 (BR40_TS5_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013376 (BR40_TS5_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013377 (BR40_TS5_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013378 (BR40_TS5_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013379 (BR40_TS5_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013380 (BR40_TS5_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013381 (BR40_TS5_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013382 (BR40_TS5_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013383 (BR40_TS5_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013384 (BR40_TS5_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013385 (BR40_TS5_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013386 (BR40_TS5_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013387 (BR40_TS5_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013388 (BR40_TS5_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013389 (BR40_TS5_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013391 (BR40_TS5_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013392 (BR40_TS5_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013394 (BR40_TS5_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013395 (BR40_TS6_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013396 (BR40_TS6_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013397 (BR40_TS6_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013399 (BR40_TS6_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013400 (BR40_TS6_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013401 (BR40_TS6_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013402 (BR40_TS6_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013403 (BR40_TS6_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013405 (BR40_TS6_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013406 (BR40_TS6_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013413 (BR40_TS6_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013414 (BR40_TS6_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-013415 (BR40_TS6_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013416 (BR40_TS6_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013417 (BR40_TS6_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-013418 (BR40_TS6_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013419 (BR40_TS6_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013420 (BR40_TS6_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013421 (BR40_TS6_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013422 (BR40_TS6_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013423 (BR40_TS6_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013424 (BR40_TS6_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013425 (BR40_TS6_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013426 (BR40_TS6_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013427 (BR40_TS6_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013428 (BR40_TS6_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013429 (BR40_TS6_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013430 (BR40_TS6_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013432 (BR40_TS6_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013433 (BR40_TS6_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013435 (BR40_TS6_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013633 (BR40_TS1_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-013186** (BR40_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-013186.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013186.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "182920352564221819307914",
      "CardDiscretionaryBlockData": "055947840053969237306789160575766910695135635257386",
      "EncryptedPINBlockData": "6A07E76ECB6306E770315837F9D03B65B27C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "131861",
      "ApprovalNumber": "1AWCJT",  // ❌ ACTUAL "1AWCJT" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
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
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601179C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E666CDC99D3FBDEB9F2701809F3303E0F0C89F34034203009F3501229F360289DB9F37040A212DC79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `1AWCJT` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-013186.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013186.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 212 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1AWCJT</code></td><td>(not populated on an original Purchase request)</td><td>34</td><td>TC-013186, TC-013187, TC-013188, TC-013189, TC-013190, TC-013191, TC-013192, TC-013193, TC-013194, TC-013195, TC-013196, TC-013197, TC-013198, TC-013199, TC-013200, TC-013201, TC-013202, TC-013203, TC-013204, TC-013205, TC-013206, TC-013207, TC-013208, TC-013209, TC-013210, TC-013211, TC-013212, TC-013213, TC-013226, TC-013228, TC-013229, TC-013230, TC-013231, TC-013633</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1CFLG5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013216</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1VSD0Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013264 (step 3)</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>517WZ7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013266</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5MPCWE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013219</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>752Z40</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013222</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7T95A8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013268</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A9UIB9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013221</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BOL52S</code></td><td>(not populated on an original Purchase request)</td><td>28</td><td>TC-013234, TC-013235, TC-013236, TC-013237, TC-013238, TC-013239, TC-013240, TC-013241, TC-013242, TC-013243, TC-013244, TC-013245, TC-013246, TC-013247, TC-013248, TC-013249, TC-013250, TC-013251, TC-013252, TC-013253, TC-013254, TC-013255, TC-013256, TC-013257, TC-013270, TC-013272, TC-013273, TC-013274</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BRK3PP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013220</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DHQXS2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013224</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DUMLC2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013215</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EKP7YV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013217</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FJ96DT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013225</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H0OBO0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013220 (step 3)</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I3PHPH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013214</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KTB4CH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013223</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LFMAV8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013261</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LZ8XV7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013269</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M2OY8H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013262</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MTB8D9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013267</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SO7DN2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013218</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TDVQUZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013265</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U0YVM1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013260</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UR89TX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013259</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W4LJBC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013264</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZLKULX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013258</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZT552N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013263</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>041QYT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013300</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>18C5NA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013344 (step 3)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1AJZ0D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013389</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1KH58G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013349</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>26RY3G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013384 (step 3)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>28MP2B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013299</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3ICE4H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013386</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3IFS12</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013385</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4UKFYU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013298</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>62TBB2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013345</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6CUANJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013306</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6GOL3U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013338</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>75OAWP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013347</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8SQCIN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013343</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9VLHS1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013382</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AMU4J6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013425</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B1X5HA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013426</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C313WR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013387</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C63HRF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013348</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CA5JX7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013344</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CTLTBK</code></td><td>(not populated on an original Purchase request)</td><td>19</td><td>TC-013395, TC-013396, TC-013397, TC-013399, TC-013400, TC-013401, TC-013402, TC-013403, TC-013405, TC-013406, TC-013413, TC-013414, TC-013415, TC-013416, TC-013417, TC-013418, TC-013432, TC-013433, TC-013435</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D0DXVL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013383</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EF7OC1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013342</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EVB1BA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013388</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F7Q6ED</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013305</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FFKLB2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013379</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FTTG0R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013430</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GUDZQR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013339</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HDLDE9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013303</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I7TGRK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013419</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ITG16M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013304 (step 3)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J5UAVU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013381</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K36ML9</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-013355, TC-013356, TC-013357, TC-013359, TC-013360, TC-013361, TC-013362, TC-013363, TC-013365, TC-013366, TC-013373, TC-013374, TC-013375, TC-013376, TC-013377, TC-013391, TC-013392, TC-013394</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K3HKSM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013346</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LE3CKS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013378</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LHK8ED</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013428</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LRQ4FS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013421</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MEX202</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013424</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MXPY13</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013301</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N89G7Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013341</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NC1KPE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013422</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O4WB5G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013308</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ORKTSG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013423</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QFX5F9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013307</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RAR1Z8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013427</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RH4ZYA</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-013275, TC-013276, TC-013277, TC-013279, TC-013280, TC-013281, TC-013282, TC-013283, TC-013285, TC-013286, TC-013293, TC-013294, TC-013295, TC-013296, TC-013297, TC-013312, TC-013314</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SL6RIV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013384</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TPK2JK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013309</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U91WHD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013429</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VE6GVA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013420</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VVU96Q</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-013315, TC-013316, TC-013317, TC-013319, TC-013320, TC-013321, TC-013322, TC-013323, TC-013325, TC-013326, TC-013333, TC-013334, TC-013335, TC-013336, TC-013337, TC-013351, TC-013352, TC-013354</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WF19O6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013304</td></tr><tr><td>81</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WZK0JR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013425 (step 3)</td></tr><tr><td>82</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XD4JBG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013302</td></tr><tr><td>83</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YDYTIC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013380</td></tr><tr><td>84</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZA925E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013340</td></tr></tbody></table>

</details>

---

## Defect 3: EMV Chip Data Length must equal the byte length of EMV Chip Data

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

**158 test cases · 164 test data files** (143 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 158 · `needs_client_input` 67 · `requires_review` 151<br>**Example:** **TC-013186**<br>**Test case IDs:** TC-013186..TC-013226, TC-013228..TC-013270, TC-013272..TC-013274, TC-013436..TC-013455, TC-013457..TC-013476, TC-013550..TC-013556, TC-013558..TC-013564, TC-013594..TC-013598, TC-013600..TC-013604, TC-013626, TC-013629..TC-013632, TC-013634..TC-013635<br>

<details><summary>All 158 test cases (ID - name)</summary>

• **TC-013186** (BR40_TS1_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-013187 (BR40_TS1_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013188 (BR40_TS1_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013189 (BR40_TS1_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-013190 (BR40_TS1_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-013191 (BR40_TS1_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013192 (BR40_TS1_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013193 (BR40_TS1_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013194 (BR40_TS1_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-013195 (BR40_TS1_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-013196 (BR40_TS1_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013197 (BR40_TS1_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-013198 (BR40_TS1_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-013199 (BR40_TS1_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-013200 (BR40_TS1_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013201 (BR40_TS1_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-013202 (BR40_TS1_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-013203 (BR40_TS1_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-013204 (BR40_TS1_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-013205 (BR40_TS1_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013206 (BR40_TS1_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-013207 (BR40_TS1_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-013208 (BR40_TS1_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-013209 (BR40_TS1_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-013210 (BR40_TS1_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-013211 (BR40_TS1_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-013212 (BR40_TS1_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-013213 (BR40_TS1_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-013214 (BR40_TS1_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-013215 (BR40_TS1_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-013216 (BR40_TS1_TC32) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013217 (BR40_TS1_TC33) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013218 (BR40_TS1_TC34) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013219 (BR40_TS1_TC35) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013220 (BR40_TS1_TC36) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013221 (BR40_TS1_TC37) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013222 (BR40_TS1_TC38) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013223 (BR40_TS1_TC39) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013224 (BR40_TS1_TC40) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013225 (BR40_TS1_TC41) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013226 (BR40_TS1_TC42) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-013228 (BR40_TS1_TC43) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013229 (BR40_TS1_TC44) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-013230 (BR40_TS1_TC45) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013231 (BR40_TS1_TC46) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-013232 (BR40_TS1_TC47) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-013233 (BR40_TS1_TC48) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-013234 (BR40_TS2_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-013235 (BR40_TS2_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013236 (BR40_TS2_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013237 (BR40_TS2_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-013238 (BR40_TS2_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-013239 (BR40_TS2_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013240 (BR40_TS2_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013241 (BR40_TS2_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013242 (BR40_TS2_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-013243 (BR40_TS2_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-013244 (BR40_TS2_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013245 (BR40_TS2_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-013246 (BR40_TS2_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-013247 (BR40_TS2_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-013248 (BR40_TS2_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013249 (BR40_TS2_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-013250 (BR40_TS2_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-013251 (BR40_TS2_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-013252 (BR40_TS2_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013253 (BR40_TS2_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-013254 (BR40_TS2_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-013255 (BR40_TS2_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-013256 (BR40_TS2_TC23) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-013257 (BR40_TS2_TC24) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-013258 (BR40_TS2_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-013259 (BR40_TS2_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-013260 (BR40_TS2_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013261 (BR40_TS2_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013262 (BR40_TS2_TC29) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013263 (BR40_TS2_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013264 (BR40_TS2_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013265 (BR40_TS2_TC32) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013266 (BR40_TS2_TC33) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013267 (BR40_TS2_TC34) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013268 (BR40_TS2_TC35) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013269 (BR40_TS2_TC36) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013270 (BR40_TS2_TC37) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-013272 (BR40_TS2_TC38) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013273 (BR40_TS2_TC39) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-013274 (BR40_TS2_TC40) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013436 (BR40_TS7_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-013437 (BR40_TS7_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013438 (BR40_TS7_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013439 (BR40_TS7_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-013440 (BR40_TS7_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-013441 (BR40_TS7_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-013442 (BR40_TS7_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013443 (BR40_TS7_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013444 (BR40_TS7_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-013445 (BR40_TS7_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-013446 (BR40_TS7_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013447 (BR40_TS7_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013448 (BR40_TS7_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013449 (BR40_TS7_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013450 (BR40_TS7_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013451 (BR40_TS7_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013452 (BR40_TS7_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013453 (BR40_TS7_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013454 (BR40_TS7_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-013455 (BR40_TS7_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013457 (BR40_TS8_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-013458 (BR40_TS8_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013459 (BR40_TS8_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013460 (BR40_TS8_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-013461 (BR40_TS8_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-013462 (BR40_TS8_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-013463 (BR40_TS8_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013464 (BR40_TS8_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013465 (BR40_TS8_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-013466 (BR40_TS8_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-013467 (BR40_TS8_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013468 (BR40_TS8_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013469 (BR40_TS8_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013470 (BR40_TS8_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013471 (BR40_TS8_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013472 (BR40_TS8_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013473 (BR40_TS8_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013474 (BR40_TS8_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013475 (BR40_TS8_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-013476 (BR40_TS8_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013550 (BR40_TS13_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-013551 (BR40_TS13_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-013552 (BR40_TS13_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-013553 (BR40_TS13_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013554 (BR40_TS13_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013555 (BR40_TS13_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013556 (BR40_TS13_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-013558 (BR40_TS14_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-013559 (BR40_TS14_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-013560 (BR40_TS14_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-013561 (BR40_TS14_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013562 (BR40_TS14_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013563 (BR40_TS14_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013564 (BR40_TS14_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-013594 (BR40_TS19_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved<br>• TC-013595 (BR40_TS19_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 012]<br>• TC-013596 (BR40_TS19_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 013]<br>• TC-013597 (BR40_TS19_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013598 (BR40_TS19_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-013600 (BR40_TS20_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved<br>• TC-013601 (BR40_TS20_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 012]<br>• TC-013602 (BR40_TS20_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 013]<br>• TC-013603 (BR40_TS20_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013604 (BR40_TS20_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-013626 (BR40_TS8_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined<br>• TC-013629 (BR40_TS19_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Account Number omitted → declined<br>• TC-013630 (BR40_TS13_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-013631 (BR40_TS14_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Card Sequence Number one byte over its documented maximum length (3) → declined<br>• TC-013632 (BR40_TS19_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Terminal Identifier sent empty → declined<br>• TC-013634 (BR40_TS8_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number one byte over its documented maximum length (6) → declined<br>• TC-013635 (BR40_TS20_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-013186** (BR40_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-013186.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013186.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "182920352564221819307914",
      "CardDiscretionaryBlockData": "055947840053969237306789160575766910695135635257386",
      "EncryptedPINBlockData": "6A07E76ECB6306E770315837F9D03B65B27C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "131861",
      "ApprovalNumber": "1AWCJT",
      "LocalDateandLocalTime": "0615251430",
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
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",  // ❌ ACTUAL "294" → ✅ EXPECTED: 147  [D-EMV-003]
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601179C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E666CDC99D3FBDEB9F2701809F3303E0F0C89F34034203009F3501229F360289DB9F37040A212DC79F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `294` ❌<br>• **Expected** = 147 ✅<br>• **Corrected value** = `147`<br>• **Note**: EMV Chip Data has 294 hex characters = 147 bytes<br><br>**Check by hand:** [TD-TC-013186.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013186.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 164 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>294</code></td><td>147</td><td>164</td><td>TC-013186, TC-013187, TC-013188, TC-013189, TC-013190, TC-013191, TC-013192, TC-013193, TC-013194, TC-013195, TC-013196, TC-013197, TC-013198, TC-013199, TC-013200, TC-013201, TC-013202, TC-013203, TC-013204, TC-013205, TC-013206, TC-013207, TC-013208, TC-013209, TC-013210, TC-013211, TC-013212, TC-013213, TC-013214, TC-013215, TC-013216, TC-013217, TC-013218, TC-013218 (step 2), TC-013219, TC-013220, TC-013220 (step 3), TC-013221, TC-013222, TC-013223, TC-013224, TC-013225, TC-013226, TC-013228, TC-013229, TC-013230, TC-013231, TC-013232, TC-013233, TC-013234, TC-013235, TC-013236, TC-013237, TC-013238, TC-013239, TC-013240, TC-013241, TC-013242, TC-013243, TC-013244, TC-013245, TC-013246, TC-013247, TC-013248, TC-013249, TC-013250, TC-013251, TC-013252, TC-013253, TC-013254, TC-013255, TC-013256, TC-013257, TC-013258, TC-013259, TC-013260, TC-013261, TC-013262, TC-013262 (step 2), TC-013263, TC-013264, TC-013264 (step 3), TC-013265, TC-013266, TC-013267, TC-013268, TC-013269, TC-013270, TC-013272, TC-013273, TC-013274, TC-013436, TC-013437, TC-013438, TC-013439, TC-013440, TC-013441, TC-013442, TC-013443, TC-013444, TC-013445, TC-013446, TC-013447, TC-013447 (step 2), TC-013448, TC-013449, TC-013450, TC-013451, TC-013452, TC-013453, TC-013454, TC-013455, TC-013457, TC-013458, TC-013459, TC-013460, TC-013461, TC-013462, TC-013463, TC-013464, TC-013465, TC-013466, TC-013467, TC-013468, TC-013468 (step 2), TC-013469, TC-013470, TC-013471, TC-013472, TC-013473, TC-013474, TC-013475, TC-013476, TC-013550, TC-013551, TC-013552, TC-013553, TC-013554, TC-013555, TC-013556, TC-013558, TC-013559, TC-013560, TC-013561, TC-013562, TC-013563, TC-013564, TC-013594, TC-013595, TC-013596, TC-013597, TC-013598, TC-013600, TC-013601, TC-013602, TC-013603, TC-013604, TC-013626, TC-013629, TC-013630, TC-013631, TC-013632, TC-013634, TC-013635</td></tr></tbody></table>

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

**54 test cases · 54 test data files** (54 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 54 · `needs_client_input` 29 · `requires_review` 54<br>**Example:** **TC-013223**<br>**Test case IDs:** TC-013223..TC-013225, TC-013267..TC-013269, TC-013307..TC-013309, TC-013347..TC-013349, TC-013387..TC-013389, TC-013428..TC-013430, TC-013451..TC-013453, TC-013472..TC-013474, TC-013491..TC-013493, TC-013509..TC-013511, TC-013527..TC-013529, TC-013545..TC-013547, TC-013554..TC-013555, TC-013562..TC-013563, TC-013570..TC-013571, TC-013577..TC-013578, TC-013584..TC-013585, TC-013591..TC-013592, TC-013597, TC-013603, TC-013609, TC-013614, TC-013619, TC-013624<br>

<details><summary>All 54 test cases (ID - name)</summary>

• **TC-013223** (BR40_TS1_TC39) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013224 (BR40_TS1_TC40) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013225 (BR40_TS1_TC41) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013267 (BR40_TS2_TC34) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013268 (BR40_TS2_TC35) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013269 (BR40_TS2_TC36) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013307 (BR40_TS3_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013308 (BR40_TS3_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013309 (BR40_TS3_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013347 (BR40_TS4_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013348 (BR40_TS4_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013349 (BR40_TS4_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013387 (BR40_TS5_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013388 (BR40_TS5_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013389 (BR40_TS5_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013428 (BR40_TS6_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013429 (BR40_TS6_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013430 (BR40_TS6_TC28) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013451 (BR40_TS7_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013452 (BR40_TS7_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013453 (BR40_TS7_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013472 (BR40_TS8_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013473 (BR40_TS8_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013474 (BR40_TS8_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013491 (BR40_TS9_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013492 (BR40_TS9_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013493 (BR40_TS9_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013509 (BR40_TS10_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013510 (BR40_TS10_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013511 (BR40_TS10_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013527 (BR40_TS11_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013528 (BR40_TS11_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013529 (BR40_TS11_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013545 (BR40_TS12_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013546 (BR40_TS12_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013547 (BR40_TS12_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013554 (BR40_TS13_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013555 (BR40_TS13_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013562 (BR40_TS14_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013563 (BR40_TS14_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013570 (BR40_TS15_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013571 (BR40_TS15_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013577 (BR40_TS16_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013578 (BR40_TS16_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013584 (BR40_TS17_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013585 (BR40_TS17_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013591 (BR40_TS18_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013592 (BR40_TS18_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013597 (BR40_TS19_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013603 (BR40_TS20_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013609 (BR40_TS21_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013614 (BR40_TS22_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013619 (BR40_TS23_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013624 (BR40_TS24_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-013223** (BR40_TS1_TC39) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-013223.step1.purchase.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013223.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "807970287655740625031141",
      "CardDiscretionaryBlockData": "093707656149775657425229891711269214550396356752555",
      "EncryptedPINBlockData": "E5165F412AB287D238FA763F52A2557DAEA7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "132231",
      "ApprovalNumber": "KTB4CH",
      "LocalDateandLocalTime": "0615251430",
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
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601089C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608AE7A882A700AB17C9F2701809F3303E0F0C89F34034203009F3501229F3602BC2A9F37041613196B9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-013223.step2.reversal.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013223.step2.reversal.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "807970287655740625031141",
      "CardDiscretionaryBlockData": "093707656149775657425229891711269214550396356752555",
      "EncryptedPINBlockData": "F927AEEDF99FBC3913CAD42269DC79500248",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "132231",
      "ApprovalNumber": "E80RKN",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-013223.step3.totals.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013223.step3.totals.json>))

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
      "HardwareVersion": "6RL23MMJ",
      "SoftwareVersion": "DEEL335W",
      "FirmwareVersion": "KTVHXZ9K",
      "SequenceNumber": "132232",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-013223.step3.totals.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013223.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 54 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>54</td><td>TC-013223 (step 3), TC-013224 (step 3), TC-013225 (step 2), TC-013267 (step 3), TC-013268 (step 3), TC-013269 (step 2), TC-013307 (step 3), TC-013308 (step 3), TC-013309 (step 2), TC-013347 (step 3), TC-013348 (step 3), TC-013349 (step 2), TC-013387 (step 3), TC-013388 (step 3), TC-013389 (step 2), TC-013428 (step 3), TC-013429 (step 3), TC-013430 (step 2), TC-013451 (step 3), TC-013452 (step 3), TC-013453 (step 2), TC-013472 (step 3), TC-013473 (step 3), TC-013474 (step 2), TC-013491 (step 3), TC-013492 (step 3), TC-013493 (step 2), TC-013509 (step 3), TC-013510 (step 3), TC-013511 (step 2), TC-013527 (step 3), TC-013528 (step 3), TC-013529 (step 2), TC-013545 (step 3), TC-013546 (step 3), TC-013547 (step 2), TC-013554 (step 3), TC-013555 (step 2), TC-013562 (step 3), TC-013563 (step 2), TC-013570 (step 3), TC-013571 (step 2), TC-013577 (step 3), TC-013578 (step 2), TC-013584 (step 3), TC-013585 (step 2), TC-013591 (step 3), TC-013592 (step 2), TC-013597 (step 2), TC-013603 (step 2), TC-013609 (step 2), TC-013614 (step 2), TC-013619 (step 2), TC-013624 (step 2)</td></tr></tbody></table>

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

**6 test cases · 6 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 6 · `requires_review` 6<br>**Example:** **TC-013230**<br>**Test case IDs:** TC-013230, TC-013274, TC-013314, TC-013354, TC-013394, TC-013435<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-013230** (BR40_TS1_TC45) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013274 (BR40_TS2_TC40) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013314 (BR40_TS3_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013354 (BR40_TS4_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013394 (BR40_TS5_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013435 (BR40_TS6_TC31) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-013230** (BR40_TS1_TC45) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-013230.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013230.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "182920352564221819307914",
      "CardDiscretionaryBlockData": "055947840053969237306789160575766910695135635257386",
      "EncryptedPINBlockData": "6A07E76ECB6306E770315837F9D03B65B27C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "132301",
      "ApprovalNumber": "1AWCJT",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "052",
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
          "VariableInformationIndicator": "004",
          "VariableInformationLength": "002",  // ❌ ACTUAL "002" → ✅ EXPECTED: 004  [D-VI-002]
          "VariableInformation": "8678"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601099C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A3BC85FC425E37439F2701809F3303E0F0C89F34034203009F3501229F3602FA269F3704509ECFDD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-013230.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013230.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>2</td><td>TC-013230, TC-013274</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-013314, TC-013354, TC-013394, TC-013435</td></tr></tbody></table>

</details>

---

## Defect 6: EMV request sent for a transaction type not supported for EMV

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-013231**<br>**Test case IDs:** TC-013231..TC-013233<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-013231** (BR40_TS1_TC46) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-013232 (BR40_TS1_TC47) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-013233 (BR40_TS1_TC48) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-004` · High

</td>
<td align="left" valign="top">

**An EMV Financial Transaction Request may carry only transaction types supported for EMV: Purchase/Capture, Authorization Only, Merchandise Return, Purchase Reversal, Balance Inquiry, Cancellation and Time-out Reversal.**<br><br>**Why this is a defect:** ATL105 2026-5 section 10.14.2.4 lists the transactions supported for EMV card processing; mail/phone transactions, void of merchandise return and account verification are not listed.<br><br>**Effect:** The host does not support the EMV request for that transaction type.<br><br>**Fix:** Send the step as a Financial Transaction Request without EMV data, or use a transaction type supported for EMV.<br><br>**Review:** ❌ confirmed - A mail/phone or account-verification transaction type is sent as an EMV chip-read request, which section 10.14 does not list as an EMV point-of-sale transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.161 (10-82)**, 10.14.2.4 Supported Transaction Types: "The following point-of-sale transactions are supported for EMV card processing: • Purchase • Purchase/Capture • Authorization Only • Merchandise Return • Purchase Reversal • Balance Inquiry • Cancellation • Time-out Reversal (TOR)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=161>)

</td>
<td align="left" valign="top">

**Worked example - TC-013231** (BR40_TS1_TC46) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 moto_purchase (Transaction Type 6, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - moto_purchase - EMV Financial Transaction Request** ([TD-TC-013231.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013231.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",  // ❌ ACTUAL "6 (Mail/Phone Purchase)" → ✅ EXPECTED: a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)  [D-PRG-004]
        "CardType": "011"
      },
      "AccountNumber": "010757238917407599846077",
      "CardDiscretionaryBlockData": "431663104005675468195815132381927599455482510732713",
      "EncryptedPINBlockData": "2EEAF29272AA3B7890AB76530452B57984E8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "132311",
      "ApprovalNumber": "1AWCJT",
      "LocalDateandLocalTime": "0615251430",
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
          "VariableInformation": "0102100004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601039C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260896778F171B47B41A9F2701809F3303E0F0C89F34034203009F3501229F3602CB739F37045A490A1E9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → TransactionType**<br>• **Actual** = `6 (Mail/Phone Purchase)` ❌<br>• **Expected** = a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z) ✅<br>• **Note**: EMV Financial Transaction Request at step 1<br><br>**Check by hand:** [TD-TC-013231.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013231.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType` → [PDF p.161](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=161>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-004 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>6 (Mail/Phone Purchase)</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-013231</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>A (Account Verification)</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-013233</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>B (Mail/Phone Authorization Only)</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-013232</td></tr></tbody></table>

</details>

---

## Defect 7: Local Date and Local Time sent on a transaction that does not carry it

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

**202 test cases · 226 test data files** (181 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 202 · `needs_client_input` 129 · `requires_review` 202<br>**Example:** **TC-013436**<br>**Test case IDs:** TC-013214, TC-013216, TC-013223, TC-013231..TC-013233, TC-013258, TC-013260, TC-013267, TC-013298, TC-013300, TC-013307, TC-013338, TC-013340, TC-013347, TC-013378, TC-013380, TC-013387, TC-013419, TC-013421, TC-013428, TC-013436..TC-013455, TC-013457..TC-013476, TC-013478..TC-013494, TC-013496..TC-013556, TC-013558..TC-013564, TC-013566..TC-013571, TC-013573..TC-013598, TC-013600..TC-013604, TC-013606..TC-013609, TC-013611..TC-013625<br>

<details><summary>All 202 test cases (ID - name)</summary>

• TC-013214 (BR40_TS1_TC30) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-013216 (BR40_TS1_TC32) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013223 (BR40_TS1_TC39) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013231 (BR40_TS1_TC46) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-013232 (BR40_TS1_TC47) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-013233 (BR40_TS1_TC48) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-013258 (BR40_TS2_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-013260 (BR40_TS2_TC27) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013267 (BR40_TS2_TC34) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013298 (BR40_TS3_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-013300 (BR40_TS3_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013307 (BR40_TS3_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013338 (BR40_TS4_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013340 (BR40_TS4_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013347 (BR40_TS4_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013378 (BR40_TS5_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013380 (BR40_TS5_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013387 (BR40_TS5_TC25) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013419 (BR40_TS6_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013421 (BR40_TS6_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013428 (BR40_TS6_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-013436** (BR40_TS7_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-013437 (BR40_TS7_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013438 (BR40_TS7_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013439 (BR40_TS7_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-013440 (BR40_TS7_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-013441 (BR40_TS7_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-013442 (BR40_TS7_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013443 (BR40_TS7_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013444 (BR40_TS7_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-013445 (BR40_TS7_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-013446 (BR40_TS7_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013447 (BR40_TS7_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013448 (BR40_TS7_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013449 (BR40_TS7_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-013450 (BR40_TS7_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013451 (BR40_TS7_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013452 (BR40_TS7_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013453 (BR40_TS7_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013454 (BR40_TS7_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-013455 (BR40_TS7_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013457 (BR40_TS8_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-013458 (BR40_TS8_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013459 (BR40_TS8_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013460 (BR40_TS8_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-013461 (BR40_TS8_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-013462 (BR40_TS8_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-013463 (BR40_TS8_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013464 (BR40_TS8_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013465 (BR40_TS8_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-013466 (BR40_TS8_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-013467 (BR40_TS8_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013468 (BR40_TS8_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013469 (BR40_TS8_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013470 (BR40_TS8_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-013471 (BR40_TS8_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013472 (BR40_TS8_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013473 (BR40_TS8_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013474 (BR40_TS8_TC20) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013475 (BR40_TS8_TC21) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-013476 (BR40_TS8_TC22) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013478 (BR40_TS9_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-013479 (BR40_TS9_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013480 (BR40_TS9_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013481 (BR40_TS9_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-013482 (BR40_TS9_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-013483 (BR40_TS9_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-013484 (BR40_TS9_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013485 (BR40_TS9_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013486 (BR40_TS9_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-013487 (BR40_TS9_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-013488 (BR40_TS9_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013489 (BR40_TS9_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013490 (BR40_TS9_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013491 (BR40_TS9_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013492 (BR40_TS9_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013493 (BR40_TS9_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013494 (BR40_TS9_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013496 (BR40_TS10_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013497 (BR40_TS10_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013498 (BR40_TS10_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013499 (BR40_TS10_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013500 (BR40_TS10_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013501 (BR40_TS10_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013502 (BR40_TS10_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013503 (BR40_TS10_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013504 (BR40_TS10_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013505 (BR40_TS10_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013506 (BR40_TS10_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013507 (BR40_TS10_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013508 (BR40_TS10_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013509 (BR40_TS10_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013510 (BR40_TS10_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013511 (BR40_TS10_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013512 (BR40_TS10_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013513 (BR40_TS10_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013514 (BR40_TS11_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013515 (BR40_TS11_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013516 (BR40_TS11_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013517 (BR40_TS11_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013518 (BR40_TS11_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013519 (BR40_TS11_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013520 (BR40_TS11_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013521 (BR40_TS11_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013522 (BR40_TS11_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013523 (BR40_TS11_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013524 (BR40_TS11_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013525 (BR40_TS11_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013526 (BR40_TS11_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013527 (BR40_TS11_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013528 (BR40_TS11_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013529 (BR40_TS11_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013530 (BR40_TS11_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013531 (BR40_TS11_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013532 (BR40_TS12_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013533 (BR40_TS12_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013534 (BR40_TS12_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013535 (BR40_TS12_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013536 (BR40_TS12_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013537 (BR40_TS12_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013538 (BR40_TS12_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013539 (BR40_TS12_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013540 (BR40_TS12_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013541 (BR40_TS12_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013542 (BR40_TS12_TC11) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013543 (BR40_TS12_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013544 (BR40_TS12_TC13) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013545 (BR40_TS12_TC14) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013546 (BR40_TS12_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013547 (BR40_TS12_TC16) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013548 (BR40_TS12_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013549 (BR40_TS12_TC18) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013550 (BR40_TS13_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-013551 (BR40_TS13_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-013552 (BR40_TS13_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-013553 (BR40_TS13_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013554 (BR40_TS13_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013555 (BR40_TS13_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013556 (BR40_TS13_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-013558 (BR40_TS14_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-013559 (BR40_TS14_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-013560 (BR40_TS14_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-013561 (BR40_TS14_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013562 (BR40_TS14_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013563 (BR40_TS14_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013564 (BR40_TS14_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-013566 (BR40_TS15_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-013567 (BR40_TS15_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-013568 (BR40_TS15_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-013569 (BR40_TS15_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013570 (BR40_TS15_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013571 (BR40_TS15_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013573 (BR40_TS16_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-013574 (BR40_TS16_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013575 (BR40_TS16_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013576 (BR40_TS16_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013577 (BR40_TS16_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013578 (BR40_TS16_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013579 (BR40_TS16_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013580 (BR40_TS17_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-013581 (BR40_TS17_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013582 (BR40_TS17_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013583 (BR40_TS17_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013584 (BR40_TS17_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013585 (BR40_TS17_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013586 (BR40_TS17_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013587 (BR40_TS18_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-013588 (BR40_TS18_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013589 (BR40_TS18_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013590 (BR40_TS18_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013591 (BR40_TS18_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013592 (BR40_TS18_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013593 (BR40_TS18_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013594 (BR40_TS19_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved<br>• TC-013595 (BR40_TS19_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 012]<br>• TC-013596 (BR40_TS19_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 013]<br>• TC-013597 (BR40_TS19_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013598 (BR40_TS19_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-013600 (BR40_TS20_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved<br>• TC-013601 (BR40_TS20_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 012]<br>• TC-013602 (BR40_TS20_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 013]<br>• TC-013603 (BR40_TS20_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013604 (BR40_TS20_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-013606 (BR40_TS21_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-013607 (BR40_TS21_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-013608 (BR40_TS21_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-013609 (BR40_TS21_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-013611 (BR40_TS22_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-013612 (BR40_TS22_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-013613 (BR40_TS22_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-013614 (BR40_TS22_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013615 (BR40_TS22_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-013616 (BR40_TS23_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved (support to confirm)<br>• TC-013617 (BR40_TS23_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-013618 (BR40_TS23_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-013619 (BR40_TS23_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013620 (BR40_TS23_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-013621 (BR40_TS24_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-013622 (BR40_TS24_TC2) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-013623 (BR40_TS24_TC3) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-013624 (BR40_TS24_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013625 (BR40_TS24_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-013436** (BR40_TS7_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-013436.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013436.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "282539449633601344850325",
      "CardDiscretionaryBlockData": "540147811613385155832985332463583338949628930531881",
      "EncryptedPINBlockData": "EF5E4DCC152A7D9CBB2F9FB4AAEBD0F36134",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "134361",
      "ApprovalNumber": "AA3Z1C",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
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
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601199C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26083794F7287D0D2AC39F2701809F3303E0F0C89F34034203009F3501229F3602BE159F3704B5B0D3EB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-013436.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013436.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 226 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>69</td><td>TC-013231, TC-013232, TC-013233, TC-013436, TC-013437, TC-013438, TC-013439, TC-013440, TC-013441, TC-013442, TC-013443, TC-013444, TC-013445, TC-013446, TC-013447, TC-013447 (step 2), TC-013448, TC-013449, TC-013450, TC-013451, TC-013452, TC-013453, TC-013454, TC-013455, TC-013457, TC-013458, TC-013459, TC-013460, TC-013461, TC-013462, TC-013463, TC-013464, TC-013465, TC-013466, TC-013467, TC-013468, TC-013468 (step 2), TC-013469, TC-013470, TC-013471, TC-013472, TC-013473, TC-013474, TC-013475, TC-013476, TC-013550, TC-013551, TC-013552, TC-013553, TC-013554, TC-013555, TC-013556, TC-013558, TC-013559, TC-013560, TC-013561, TC-013562, TC-013563, TC-013564, TC-013594, TC-013595, TC-013596, TC-013597, TC-013598, TC-013600, TC-013601, TC-013602, TC-013603, TC-013604</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>157</td><td>TC-013214 (step 2), TC-013216 (step 2), TC-013223 (step 2), TC-013258 (step 2), TC-013260 (step 2), TC-013267 (step 2), TC-013298 (step 2), TC-013300 (step 2), TC-013307 (step 2), TC-013338 (step 2), TC-013340 (step 2), TC-013347 (step 2), TC-013378 (step 2), TC-013380 (step 2), TC-013387 (step 2), TC-013419 (step 2), TC-013421 (step 2), TC-013428 (step 2), TC-013442 (step 3), TC-013463 (step 3), TC-013478, TC-013479, TC-013480, TC-013481, TC-013482, TC-013483, TC-013484, TC-013484 (step 3), TC-013485, TC-013486, TC-013487, TC-013488, TC-013489, TC-013489 (step 2), TC-013490, TC-013491, TC-013492, TC-013493, TC-013494, TC-013496, TC-013497, TC-013498, TC-013499, TC-013500, TC-013501, TC-013502, TC-013502 (step 3), TC-013503, TC-013504, TC-013505, TC-013506, TC-013507, TC-013507 (step 2), TC-013508, TC-013509, TC-013510, TC-013511, TC-013512, TC-013513, TC-013514, TC-013515, TC-013516, TC-013517, TC-013518, TC-013519, TC-013520, TC-013520 (step 3), TC-013521, TC-013522, TC-013523, TC-013524, TC-013525, TC-013525 (step 2), TC-013526, TC-013527, TC-013528, TC-013529, TC-013530, TC-013531, TC-013532, TC-013533, TC-013534, TC-013535, TC-013536, TC-013537, TC-013538, TC-013538 (step 3), TC-013539, TC-013540, TC-013541, TC-013542, TC-013543, TC-013543 (step 2), TC-013544, TC-013545, TC-013546, TC-013547, TC-013548, TC-013549, TC-013553 (step 2), TC-013554 (step 2), TC-013561 (step 2), TC-013562 (step 2), TC-013566, TC-013567, TC-013568, TC-013569, TC-013569 (step 2), TC-013570, TC-013570 (step 2), TC-013571, TC-013573, TC-013574, TC-013575, TC-013576, TC-013576 (step 2), TC-013577, TC-013577 (step 2), TC-013578, TC-013579, TC-013580, TC-013581, TC-013582, TC-013583, TC-013583 (step 2), TC-013584, TC-013584 (step 2), TC-013585, TC-013586, TC-013587, TC-013588, TC-013589, TC-013590, TC-013590 (step 2), TC-013591, TC-013591 (step 2), TC-013592, TC-013593, TC-013606, TC-013607, TC-013608, TC-013609, TC-013611, TC-013612, TC-013613, TC-013614, TC-013615, TC-013616, TC-013617, TC-013618, TC-013619, TC-013620, TC-013621, TC-013622, TC-013623, TC-013624, TC-013625</td></tr></tbody></table>

</details>

---

## Defect 8: Follow-up POS entry mode does not persist from the original transaction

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-013483**<br>**Test case IDs:** TC-013298, TC-013300, TC-013307, TC-013483..TC-013487, TC-013492, TC-013494<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-013298 (BR40_TS3_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-013300 (BR40_TS3_TC19) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013307 (BR40_TS3_TC26) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-013483** (BR40_TS9_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-013484 (BR40_TS9_TC7) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013485 (BR40_TS9_TC8) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013486 (BR40_TS9_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-013487 (BR40_TS9_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-013492 (BR40_TS9_TC15) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013494 (BR40_TS9_TC17) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-013483** (BR40_TS9_TC6) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-013483.step1.auth-only.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013483.step1.auth-only.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "582685005934140155115895",
      "CardDiscretionaryBlockData": "797903814581568407397935518569045876839079721080491",
      "EncryptedPINBlockData": "D06A2338A39B6959C6597EF73B355F50B797",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "134831",
      "ApprovalNumber": "PB8U4J",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-013483.step2.completion.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013483.step2.completion.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "582685005934140155115895",
      "CardDiscretionaryBlockData": "797903814581568407397935518569045876839079721080491",
      "EncryptedPINBlockData": "C4F81789B2FDD1C2B1DA1AED58D9F5EF2F3F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "134831",
      "ApprovalNumber": "GS6AY3",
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
          "VariableInformation": "901"  // ❌ ACTUAL "901" → ✅ EXPECTED: 021  [D-LIF-008]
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-013483.step2.completion.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013483.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-013298 (step 2), TC-013300 (step 2), TC-013307 (step 2), TC-013483 (step 2), TC-013484 (step 2), TC-013484 (step 3), TC-013485 (step 2), TC-013486 (step 2), TC-013487 (step 2), TC-013492 (step 2), TC-013494 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 9: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 5 · `requires_review` 5<br>**Example:** **TC-013196**<br>**Test case IDs:** TC-013196, TC-013285, TC-013325, TC-013365, TC-013405<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-013196** (BR40_TS1_TC12) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013285 (BR40_TS3_TC10) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013325 (BR40_TS4_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013365 (BR40_TS5_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013405 (BR40_TS6_TC9) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-013196** (BR40_TS1_TC12) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-013196.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013196.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "182920352564221819307914",
      "CardDiscretionaryBlockData": "055947840053969237306789160575766910695135635257386",
      "EncryptedPINBlockData": "6A07E76ECB6306E770315837F9D03B65B27C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "131961",
      "ApprovalNumber": "1AWCJT",
      "LocalDateandLocalTime": "0615251430",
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
          "VariableInformation": "97911497"  // ❌ ACTUAL "97911497" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601179C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A0DCA4709F6C97139F2701809F3303E0F0C89F34034203009F3501229F360213999F37044F0092EC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `97911497` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '97911497' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-013196.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013196.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>97911497</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-013196</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>06581390</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-013365</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>72743891</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-013405</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>87499180</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-013285</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>87899672</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-013325</td></tr></tbody></table>

</details>

---

## Defect 10: EMV Additional Information must use indicator 001 with EMVYES or EMVNOT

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1<br>**Example:** **TC-013636**<br>**Test case IDs:** TC-013636<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-013636** (BR40_TS7_TC1) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-011` · Medium

</td>
<td align="left" valign="top">

**Segment 130 carries the EMV Additional Information Section; each repetition has Indicator 001 (EMV table data) and then Information EMVYES or EMVNOT.**<br><br>**Why this is a defect:** 2026-5 marks the indicator, length and information fields as required, lists 001 (EMV table data) as the indicator value, and lists EMVYES and EMVNOT as the EMV table data values sent in a request.<br><br>**Effect:** A missing section, an unknown indicator or an unknown table value cannot be interpreted by the host, so the device's EMV table-data capability is not exercised.<br><br>**Fix:** Send Indicator 001 with EMVYES (device can receive EMV table data) or EMVNOT (it cannot).<br><br>**Review:** ❌ confirmed - With EMV Additional Information Indicator 001 (EMV table data, p.479) the request value must be EMVYES or EMVNOT (Appendix T, p.701, maximum length 6); the DEV sent a 984-character synthesized string (format_synthesis, marked EMV_PROFILE_MISSING), which is not a request value in any program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.271 (12-54)**, 12.20 EMV Request Data Segment: "7 191 EMV Additional Information Indicator 3 R Identifies the type of EMV additional information being transmitted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.479 (13-139)**, 13.2 Element 191 EMV Additional Information Indicator: "Valid Codes/Values: Code Description 001 EMV table data" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=479>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.701 (T-1)**, Appendix T EMV Additional Information Data Layouts: "EMVYES This code indicates that the device is able to receive EMV Table Data. It is only sent in an EMV Transaction request. EMVNOT This code indicates that the device is unable to receive EMV Table Data. It is only sent in an EMV Transaction request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=701>)

</td>
<td align="left" valign="top">

**Worked example - TC-013636** (BR40_TS7_TC1) · Negative · N-C2 · negative class length_exceeded<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-013636.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013636.json>)) 🎯 negative target: EMV Request Data Segment/EMVChipData

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "145",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "187000304661624094603667",
      "CardDiscretionaryBlockData": "943673928180636753987945949955740700709487963345379",
      "EncryptedPINBlockData": "1A4655E15D66BD385A763E2EF659914D7A52",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "136361",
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
      "SegmentLength": "1535",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "500",
      "EMVChipData": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "ON37G3CALBX19HV9Z2PT5VRJ8HRQVDUGZ011QEW2AEWWCN0EF2WU0ZIFPEP8BVMR6DHVD29QURXOS44AGS9MLE0XRRSCPJ5QMJ5BRGK8K4QCQQOB5YRFOLZJH9RY2JGU1CPR4AOX8474DDX4OSEX7MJMKXBHICIAAEA7CVCBYCI3SOO5811HAIUO5L9Q6WYLHJJTTGOB29H5A8E4LJARERJ0SVPOE7S6QPPB1QKWNIZZ8H6JAHCKYVGL2H6Z5VG1CAV7L3A71E317Z20VN868NANRU9SS010MNHCDUQLS2UXRFVL78HGAPELC6UNZS3KTXQ6ZHH8CAHD64QO55AZVC2FGOMGIS0VNNPWEMTRX5AFZR0ZOWUIYOLLEGD6DUGTWXSJSBDGAW6CCGN51HMWN9JJGJYXSD39YCXYSA19QW3EWMTJGOSV9MCH4UKBLZ5W6KLYVRZLY3OXAQQBTYR06LN43BC58CQT89GDJBENDVLMDAJ3ZQU51ANVYWEH47TLPLO16H0BNV78QHWIAVOH22WPZPBQXADMDDMRVEJ0BECLSF3CD9I77H917HZW3J9DPHLIVAUX7YOET70FSI246LG9K13ZHEPIUSGPG2TNSZSKPVAKXDM0WTL0B5ZZP4O5NNWU5VSK9EDDK17R27BYVX5CEFU9F8YU0LVATFSSLS5BRZ0N5K18MZMN4OSH1VVQT5Z9VZHWT06YYY3L7UBJIY4KCY7EY0YYVIGT0DB6MD9J84Z0QR7ZVK9TMIZUW6MR4OFAP59D0HMZ2RUWZI0Z1VPYSOIJS0YIAXUJN6874CG6M41WQBUVVLHZSRLQ1H1ZJFW5HN5D8KVUW5CZZYR1E3CZ6JAQN8YOTF4GXRXAYRU4WUNCAT95GCE9240I4CO9YYRBW71E2RXDAS6NCRMNJVXS9OG91N5INOI6DFGD0V685EMA7AL1E723UNTVMO72H16M5DXZ0W831HHCOLITP382"  // ❌ ACTUAL "ON37G3CALBX19HV9Z2PT5VRJ8HRQVDUGZ011QEW2AEWWCN0EF2WU0ZIFPEP8BVMR6DHVD29QURXOS44AGS9MLE0XRRSCPJ5QMJ5BRGK8K4QCQQOB5YRFOLZJH9RY2JGU1CPR4AOX8474DDX4OSEX7MJMKXBHICIAAEA7CVCBYCI3SOO5811HAIUO5L9Q6WYLHJJTTGOB29H5A8E4LJARERJ0SVPOE7S6QPPB1QKWNIZZ8H6JAHCKYVGL2H6Z5VG1CAV7L3A71E317Z20VN868NANRU9SS010MNHCDUQLS2UXRFVL78HGAPELC6UNZS3KTXQ6ZHH8CAHD64QO55AZVC2FGOMGIS0VNNPWEMTRX5AFZR0ZOWUIYOLLEGD6DUGTWXSJSBDGAW6CCGN51HMWN9JJGJYXSD39YCXYSA19QW3EWMTJGOSV9MCH4UKBLZ5W6KLYVRZLY3OXAQQBTYR06LN43BC58CQT89GDJBENDVLMDAJ3ZQU51ANVYWEH47TLPLO16H0BNV78QHWIAVOH22WPZPBQXADMDDMRVEJ0BECLSF3CD9I77H917HZW3J9DPHLIVAUX7YOET70FSI246LG9K13ZHEPIUSGPG2TNSZSKPVAKXDM0WTL0B5ZZP4O5NNWU5VSK9EDDK17R27BYVX5CEFU9F8YU0LVATFSSLS5BRZ0N5K18MZMN4OSH1VVQT5Z9VZHWT06YYY3L7UBJIY4KCY7EY0YYVIGT0DB6MD9J84Z0QR7ZVK9TMIZUW6MR4OFAP59D0HMZ2RUWZI0Z1VPYSOIJS0YIAXUJN6874CG6M41WQBUVVLHZSRLQ1H1ZJFW5HN5D8KVUW5CZZYR1E3CZ6JAQN8YOTF4GXRXAYRU4WUNCAT95GCE9240I4CO9YYRBW71E2RXDAS6NCRMNJVXS9OG91N5INOI6DFGD0V685EMA7AL1E723UNTVMO72H16M5DXZ0W831HHCOLITP382" → ✅ EXPECTED: EMVYES or EMVNOT  [D-EMV-011]
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVAdditionalInformation**<br>• **Actual** = `ON37G3CALBX19HV9Z2PT5VRJ8HRQVDUGZ011QEW2AEWWCN0EF2WU0ZIFPEP8BVMR6DHVD29QURXOS44AGS9MLE0XRRSCPJ5QMJ5BRGK8K4QCQQOB5YRFOLZJH9RY2JGU1CPR4AOX8474DDX4OSEX7MJMKXBHICIAAEA7CVCBYCI3SOO5811HAIUO5L9Q6WYLHJJTTGOB29H5A8E4LJARERJ0SVPOE7S6QPPB1QKWNIZZ8H6JAHCKYVGL2H6Z5VG1CAV7L3A71E317Z20VN868NANRU9SS010MNHCDUQLS2UXRFVL78HGAPELC6UNZS3KTXQ6ZHH8CAHD64QO55AZVC2FGOMGIS0VNNPWEMTRX5AFZR0ZOWUIYOLLEGD6DUGTWXSJSBDGAW6CCGN51HMWN9JJGJYXSD39YCXYSA19QW3EWMTJGOSV9MCH4UKBLZ5W6KLYVRZLY3OXAQQBTYR06LN43BC58CQT89GDJBENDVLMDAJ3ZQU51ANVYWEH47TLPLO16H0BNV78QHWIAVOH22WPZPBQXADMDDMRVEJ0BECLSF3CD9I77H917HZW3J9DPHLIVAUX7YOET70FSI246LG9K13ZHEPIUSGPG2TNSZSKPVAKXDM0WTL0B5ZZP4O5NNWU5VSK9EDDK17R27BYVX5CEFU9F8YU0LVATFSSLS5BRZ0N5K18MZMN4OSH1VVQT5Z9VZHWT06YYY3L7UBJIY4KCY7EY0YYVIGT0DB6MD9J84Z0QR7ZVK9TMIZUW6MR4OFAP59D0HMZ2RUWZI0Z1VPYSOIJS0YIAXUJN6874CG6M41WQBUVVLHZSRLQ1H1ZJFW5HN5D8KVUW5CZZYR1E3CZ6JAQN8YOTF4GXRXAYRU4WUNCAT95GCE9240I4CO9YYRBW71E2RXDAS6NCRMNJVXS9OG91N5INOI6DFGD0V685EMA7AL1E723UNTVMO72H16M5DXZ0W831HHCOLITP382` ❌<br>• **Expected** = EMVYES or EMVNOT ✅<br><br>**Check by hand:** [TD-TC-013636.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013636.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation` → [PDF p.271](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-EMV-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>ON37G3CALBX19HV9Z2PT5VRJ8HRQVDUGZ011QEW2AEWWCN0EF2WU0ZIFPEP8BVMR6DHVD29QURXOS44AGS9MLE0XRRSCPJ5QMJ5BRGK8K4QCQQOB5YRFOLZJH9RY2JGU1CPR4AOX8474DDX4OSEX7MJMKXBHICIAAEA7CVCBYCI3SOO5811HAIUO5L9Q6WYLHJJTTGOB29H5A8E4LJARERJ0SVPOE7S6QPPB1QKWNIZZ8H6JAHCKYVGL2H6Z5VG1CAV7L3A71E317Z20VN868NANRU9SS010MNHCDUQLS2UXRFVL78HGAPELC6UNZS3KTXQ6ZHH8CAHD64QO55AZVC2FGOMGIS0VNNPWEMTRX5AFZR0ZOWUIYOLLEGD6DUGTWXSJSBDGAW6CCGN51HMWN9JJGJYXSD39YCXYSA19QW3EWMTJGOSV9MCH4UKBLZ5W6KLYVRZLY3OXAQQBTYR06LN43BC58CQT89GDJBENDVLMDAJ3ZQU51ANVYWEH47TLPLO16H0BNV78QHWIAVOH22WPZPBQXADMDDMRVEJ0BECLSF3CD9I77H917HZW3J9DPHLIVAUX7YOET70FSI246LG9K13ZHEPIUSGPG2TNSZSKPVAKXDM0WTL0B5ZZP4O5NNWU5VSK9EDDK17R27BYVX5CEFU9F8YU0LVATFSSLS5BRZ0N5K18MZMN4OSH1VVQT5Z9VZHWT06YYY3L7UBJIY4KCY7EY0YYVIGT0DB6MD9J84Z0QR7ZVK9TMIZUW6MR4OFAP59D0HMZ2RUWZI0Z1VPYSOIJS0YIAXUJN6874CG6M41WQBUVVLHZSRLQ1H1ZJFW5HN5D8KVUW5CZZYR1E3CZ6JAQN8YOTF4GXRXAYRU4WUNCAT95GCE9240I4CO9YYRBW71E2RXDAS6NCRMNJVXS9OG91N5INOI6DFGD0V685EMA7AL1E723UNTVMO72H16M5DXZ0W831HHCOLITP382</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-013636</td></tr></tbody></table>

</details>

---

## Defect 11: Step message label does not match the transaction actually sent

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

**12 test cases · 0 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 7 · `requires_review` 12<br>**Example:** **TC-013553**<br>**Test case IDs:** TC-013553..TC-013554, TC-013561..TC-013562, TC-013569..TC-013570, TC-013576..TC-013577, TC-013583..TC-013584, TC-013590..TC-013591<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-013553** (BR40_TS13_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013554 (BR40_TS13_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013561 (BR40_TS14_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013562 (BR40_TS14_TC6) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013569 (BR40_TS15_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-013570 (BR40_TS15_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-013576 (BR40_TS16_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013577 (BR40_TS16_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013583 (BR40_TS17_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013584 (BR40_TS17_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013590 (BR40_TS18_TC4) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-013591 (BR40_TS18_TC5) - BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-013553** (BR40_TS13_TC5) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

```jsonc
{
  "step": 2,
  "category": "VOID_RETURN",
  "category_label": "Void of a Merchandise Return",
  "role": "void_return",
  "message": "Purchase Reversal",  // ❌ ACTUAL "Purchase Reversal" → ✅ EXPECTED: Void of a Merchandise Return  [D-DSN-002]
  "code": "U",
  "prompt_code": null,
  "entry_code": "05",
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

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-013553.step1.return.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013553.step1.return.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "865146381678725100095256",
      "CardDiscretionaryBlockData": "366555287444509158810670281136769935848359690242187",
      "EncryptedPINBlockData": "7AE82F25C19AC4753570BCD70D8994765DFE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "135531",
      "ApprovalNumber": "Y7YGB5",
      "LocalDateandLocalTime": "0615251430",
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
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000043060950580000080009A032601249C01099F02060000000015039F03060000000000019F0607A00000000430609F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608CD0239C3213B5DC09F2701809F3303E0F0C89F34034203009F3501229F36026E6B9F370456571D8F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-013553.step2.void-return.json](<../../../Full-run-11_Dec/maestro_direct_debit/test_data/TD-TC-013553.step2.void-return.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "865146381678725100095256",
      "CardDiscretionaryBlockData": "366555287444509158810670281136769935848359690242187",
      "EncryptedPINBlockData": "7764A17C2FEC3463AB414287D4F785947B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "135531",
      "ApprovalNumber": "L78X2Y",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/maestro_direct_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>12</td><td>TC-013553 (step 2), TC-013554 (step 2), TC-013561 (step 2), TC-013562 (step 2), TC-013569 (step 2), TC-013570 (step 2), TC-013576 (step 2), TC-013577 (step 2), TC-013583 (step 2), TC-013584 (step 2), TC-013590 (step 2), TC-013591 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 9 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T233047Z` · 2026-12-12 23:34 UTC
