# Full-run-11_Dec - interlink_pinless_debit (BR55 BUYPASS ATL105 Interlink PINless POS Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/interlink_pinless_debit](<../../../Full-run-11_Dec/interlink_pinless_debit>) - BR `interlink_pinless_debit` (BR55 BUYPASS ATL105 Interlink PINless POS Debit, build `full-atl105-396807af4c`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

172 TCs (158 positive / 14 negative; 46 multi-step) · 0 test data files · 75 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 172; **status_reasons:** `pending_sme` 172 · `needs_client_input` 172 · `requires_review` 166 (of 172 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 158 of these test cases (status_reasons: `pending_sme` 158 · `needs_client_input` 158 · `requires_review` 158).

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

Rules on 100%: 0/0 test data files and 172/172 test cases evaluated by 142 rules; AI review: 7/7 failure patterns reviewed; 172 test case(s) have no test data file (readiness, not reported)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**2 defects** (0 test data · 2 test design · 0 BR / scenario) in 158 test cases and 0 test data files; High 2 · Medium 0 · Low 0. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-PRG-011</code> PINless POS Debit test case requests cash back</td><td>Test design defect</td><td>High</td><td>158</td><td>0</td></tr>
<tr><td>2</td><td><code>D-PRG-010</code> Transaction type not supported for PINless POS Debit card processing</td><td>Test design defect</td><td>High</td><td>6</td><td>0</td></tr>
</tbody>
</table>

---

## Defect 1: PINless POS Debit test case requests cash back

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

**158 test cases · 0 test data files** (158 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 158 · `needs_client_input` 158 · `requires_review` 158<br>**Example:** **TC-016155**<br>**Test case IDs:** TC-016155..TC-016168, TC-016170..TC-016180, TC-016182..TC-016209, TC-016211..TC-016229, TC-016231..TC-016240, TC-016242..TC-016275, TC-016277..TC-016303, TC-016305..TC-016310, TC-016312..TC-016314, TC-016316..TC-016317, TC-016320..TC-016321, TC-016323..TC-016324<br>

<details><summary>All 158 test cases (ID - name)</summary>

• **TC-016155** (BR55_TS1_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-016156 (BR55_TS1_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-016157 (BR55_TS1_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-016158 (BR55_TS1_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016159 (BR55_TS1_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-016160 (BR55_TS1_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-016161 (BR55_TS1_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016162 (BR55_TS1_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-016163 (BR55_TS1_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-016164 (BR55_TS1_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-016165 (BR55_TS1_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-016166 (BR55_TS1_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016167 (BR55_TS1_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-016168 (BR55_TS1_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-016170 (BR55_TS1_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-016171 (BR55_TS1_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-016172 (BR55_TS1_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016173 (BR55_TS1_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016174 (BR55_TS1_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016175 (BR55_TS1_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016176 (BR55_TS1_TC25) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016177 (BR55_TS1_TC26) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016178 (BR55_TS1_TC27) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016179 (BR55_TS1_TC28) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-016180 (BR55_TS1_TC29) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-016182 (BR55_TS1_TC30) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016183 (BR55_TS1_TC31) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-016184 (BR55_TS1_TC32) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016185 (BR55_TS2_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-016186 (BR55_TS2_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-016187 (BR55_TS2_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-016188 (BR55_TS2_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016189 (BR55_TS2_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-016190 (BR55_TS2_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-016191 (BR55_TS2_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016192 (BR55_TS2_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-016193 (BR55_TS2_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-016194 (BR55_TS2_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-016195 (BR55_TS2_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-016196 (BR55_TS2_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016197 (BR55_TS2_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-016198 (BR55_TS2_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-016199 (BR55_TS2_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-016200 (BR55_TS2_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-016201 (BR55_TS2_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016202 (BR55_TS2_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016203 (BR55_TS2_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016204 (BR55_TS2_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016205 (BR55_TS2_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016206 (BR55_TS2_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016207 (BR55_TS2_TC25) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016208 (BR55_TS2_TC26) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-016209 (BR55_TS2_TC27) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-016211 (BR55_TS2_TC28) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016212 (BR55_TS2_TC29) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-016213 (BR55_TS2_TC30) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016214 (BR55_TS3_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016215 (BR55_TS3_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-016216 (BR55_TS3_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016217 (BR55_TS3_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016218 (BR55_TS3_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016219 (BR55_TS3_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-016220 (BR55_TS3_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016221 (BR55_TS3_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016222 (BR55_TS3_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-016223 (BR55_TS3_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-016224 (BR55_TS3_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-016225 (BR55_TS3_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016226 (BR55_TS3_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016227 (BR55_TS3_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016228 (BR55_TS3_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016229 (BR55_TS3_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016231 (BR55_TS3_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016232 (BR55_TS3_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016233 (BR55_TS3_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016234 (BR55_TS3_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016235 (BR55_TS3_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016236 (BR55_TS3_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016237 (BR55_TS3_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016238 (BR55_TS3_TC25) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016239 (BR55_TS3_TC26) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-016240 (BR55_TS3_TC27) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved<br>• TC-016242 (BR55_TS3_TC28) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016243 (BR55_TS3_TC29) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-016244 (BR55_TS3_TC30) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016245 (BR55_TS3_TC31) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016246 (BR55_TS3_TC32) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016247 (BR55_TS3_TC33) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016248 (BR55_TS3_TC34) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-016249 (BR55_TS3_TC35) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016250 (BR55_TS3_TC36) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-016251 (BR55_TS3_TC37) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016252 (BR55_TS4_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016253 (BR55_TS4_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-016254 (BR55_TS4_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016255 (BR55_TS4_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016256 (BR55_TS4_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016257 (BR55_TS4_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-016258 (BR55_TS4_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016259 (BR55_TS4_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016260 (BR55_TS4_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-016261 (BR55_TS4_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-016262 (BR55_TS4_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-016263 (BR55_TS4_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016264 (BR55_TS4_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016265 (BR55_TS4_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016266 (BR55_TS4_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016267 (BR55_TS4_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016268 (BR55_TS4_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016269 (BR55_TS4_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016270 (BR55_TS4_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016271 (BR55_TS4_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016272 (BR55_TS4_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016273 (BR55_TS4_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016274 (BR55_TS4_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-016275 (BR55_TS4_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-016277 (BR55_TS4_TC26) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016278 (BR55_TS4_TC27) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-016279 (BR55_TS4_TC28) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016280 (BR55_TS5_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016281 (BR55_TS5_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-016282 (BR55_TS5_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016283 (BR55_TS5_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016284 (BR55_TS5_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016285 (BR55_TS5_TC6) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-016286 (BR55_TS5_TC7) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016287 (BR55_TS5_TC8) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016288 (BR55_TS5_TC9) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-016289 (BR55_TS5_TC10) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-016290 (BR55_TS5_TC11) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-016291 (BR55_TS5_TC12) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016292 (BR55_TS5_TC13) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016293 (BR55_TS5_TC14) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016294 (BR55_TS5_TC15) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016295 (BR55_TS5_TC16) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016296 (BR55_TS5_TC17) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016297 (BR55_TS5_TC18) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016298 (BR55_TS5_TC19) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016299 (BR55_TS5_TC20) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016300 (BR55_TS5_TC21) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016301 (BR55_TS5_TC22) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016302 (BR55_TS5_TC23) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-016303 (BR55_TS5_TC24) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-016305 (BR55_TS5_TC26) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016306 (BR55_TS5_TC27) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-016307 (BR55_TS5_TC28) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016308 (BR55_TS6_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-016309 (BR55_TS6_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016310 (BR55_TS6_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-016312 (BR55_TS7_TC3) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-016313 (BR55_TS7_TC4) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016314 (BR55_TS7_TC5) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-016316 (BR55_TS8_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016317 (BR55_TS8_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016320 (BR55_TS9_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016321 (BR55_TS9_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016323 (BR55_TS10_TC1) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016324 (BR55_TS10_TC2) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-011` · High

</td>
<td align="left" valign="top">

**PINless POS Debit test cases send no Cash Amount.**<br><br>**Why this is a defect:** 2026-5 excludes transactions with cashback from PINless POS Debit.<br><br>**Effect:** Every such request is a transaction the PINless program excludes, so the test cannot pass as designed.<br><br>**Fix:** Leave Cash Amount empty in PINless POS Debit test cases (or design a negative test expecting the exclusion).<br><br>**Review:** ❌ confirmed - Every PINless test case requests a Cash Amount, but transactions with cashback are excluded from PINless POS Debit (p.106).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following exclusions are applicable for PINless POS Debit transactions:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "Transactions with cashback" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-016155** (BR55_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /request/Standard Message Data Segment):**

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
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '0' of 'Information Byte' valid for PINLESS_DEBIT/INTERLINK? No promoted capability gate (element.Information Byte) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Information Byte='0' - Is QE-sample value '0' of 'Information Byte' valid for {'program': 'PINLESS_DEBIT', 'network': 'INTERLINK'}? No promoted capability gate (element.Information Byte) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Information Byte' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '0' of 'Information Byte' valid for PINLESS_DEBIT/INTERLINK? No promoted capability gate (element.Information Byte) decides it",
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
      "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)"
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
        "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)"
      ]
    },
    "awaiting_reason": "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)",
    "provisional_value": "6354",
    "provisional_basis": "format-only stand-in from the element's own layout; awaiting client/device value, not evidence"
  },
  "Account Number": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: client card profile for network INTERLINK, program PINLESS_DEBIT"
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
        "AWAITING_CLIENT_VALUE: client card profile for network INTERLINK, program PINLESS_DEBIT"
      ]
    },
    "awaiting_reason": "client card profile for network INTERLINK, program PINLESS_DEBIT",
    "provisional_value": "532812186533322052783735",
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
    "provisional_value": "063106714093069575388832018263830815627225447094678",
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
    "provisional_value": "58BD34A70536715D03B90691A43ACEF367CD",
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
    "value": "1",  // ❌ ACTUAL "1" → ✅ EXPECTED: (empty) - no cash back  [D-PRG-011]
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
    "value": "161551",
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
        "test_case": "TC-016155"
      }
    }
  },
  "Approval Number": {
    "value": "EZ7C1Y",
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
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '1' of 'Partial Approval Indicator' valid for PINLESS_DEBIT/INTERLINK? No promoted capability gate (element.Partial Approval Indicator) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Partial Approval Indicator='1' - Is QE-sample value '1' of 'Partial Approval Indicator' valid for {'program': 'PINLESS_DEBIT', 'network': 'INTERLINK'}? No promoted capability gate (element.Partial Approval Indicator) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Partial Approval Indicator' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '1' of 'Partial Approval Indicator' valid for PINLESS_DEBIT/INTERLINK? No promoted capability gate (element.Partial Approval Indicator) decides it",
    "element_no": "121",
    "data_ref": {
      "segment": "100",
      "element": "Partial Approval Indicator",
      "variant": "valid"
    }
  }
}
```

**What is wrong:** `/request/Standard Message Data Segment/Cash Amount/value`<br>• **Actual** = `1` ❌<br>• **Expected** = (empty) - no cash back ✅<br>• **Note**: PINless POS Debit: Cash Amount requested at request<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/interlink_pinless_debit/test_cases/test_cases.jsonl>) → `/request/Standard Message Data Segment/Cash Amount/value` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 158 occurrences of D-PRG-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/request/Standard Message Data Segment/Cash Amount/value</code></td><td><code>1</code></td><td>(empty) - no cash back</td><td>113</td><td>TC-016155, TC-016156, TC-016157, TC-016158, TC-016159, TC-016160, TC-016161, TC-016162, TC-016163, TC-016164, TC-016165, TC-016166, TC-016167, TC-016168, TC-016170, TC-016179, TC-016180, TC-016182, TC-016183, TC-016184, TC-016185, TC-016186, TC-016187, TC-016188, TC-016189, TC-016190, TC-016191, TC-016192, TC-016193, TC-016194, TC-016195, TC-016196, TC-016197, TC-016198, TC-016199, TC-016208, TC-016209, TC-016211, TC-016212, TC-016213, TC-016214, TC-016215, TC-016216, TC-016217, TC-016218, TC-016219, TC-016220, TC-016221, TC-016222, TC-016223, TC-016224, TC-016225, TC-016226, TC-016227, TC-016228, TC-016229, TC-016239, TC-016240, TC-016242, TC-016243, TC-016244, TC-016245, TC-016246, TC-016247, TC-016248, TC-016249, TC-016250, TC-016251, TC-016252, TC-016253, TC-016254, TC-016255, TC-016256, TC-016257, TC-016258, TC-016259, TC-016260, TC-016261, TC-016262, TC-016263, TC-016264, TC-016265, TC-016274, TC-016275, TC-016277, TC-016278, TC-016279, TC-016280, TC-016281, TC-016282, TC-016283, TC-016284, TC-016285, TC-016286, TC-016287, TC-016288, TC-016289, TC-016290, TC-016291, TC-016292, TC-016293, TC-016302, TC-016303, TC-016305, TC-016306, TC-016307, TC-016308, TC-016310, TC-016312, TC-016314, TC-016316, TC-016320, TC-016323</td></tr><tr><td>2</td><td><code>/steps/0/request/Standard Message Data Segment/Cash Amount/value</code></td><td><code>1</code></td><td>(empty) - no cash back</td><td>45</td><td>TC-016171, TC-016172, TC-016173, TC-016174, TC-016175, TC-016176, TC-016177, TC-016178, TC-016200, TC-016201, TC-016202, TC-016203, TC-016204, TC-016205, TC-016206, TC-016207, TC-016231, TC-016232, TC-016233, TC-016234, TC-016235, TC-016236, TC-016237, TC-016238, TC-016266, TC-016267, TC-016268, TC-016269, TC-016270, TC-016271, TC-016272, TC-016273, TC-016294, TC-016295, TC-016296, TC-016297, TC-016298, TC-016299, TC-016300, TC-016301, TC-016309, TC-016313, TC-016317, TC-016321, TC-016324</td></tr></tbody></table>

</details>

---

## Defect 2: Transaction type not supported for PINless POS Debit card processing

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 6 · `requires_review` 6<br>**Example:** **TC-016246**<br>**Test case IDs:** TC-016246..TC-016251<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-016246** (BR55_TS3_TC32) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016247 (BR55_TS3_TC33) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016248 (BR55_TS3_TC34) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-016249 (BR55_TS3_TC35) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016250 (BR55_TS3_TC36) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-016251 (BR55_TS3_TC37) - BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - PINless test cases use Authorization Only, Purchase Reversal, Balance Inquiry, Cancellation, Mail/Phone and Account Verification; 10.3.2 (p.106) supports only Purchase, Merchandise Return and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-016246** (BR55_TS3_TC32) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "Financial Transaction Request",
  "code": "3",  // ❌ ACTUAL "3" → ✅ EXPECTED: a transaction type supported for PINless POS Debit card processing  [D-PRG-010]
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
    "page": 47,
    "sme_blocked": true,
    "note": "outcome to confirm: the spec's support list omits this transaction - SME-blocked, no approval expected"
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/interlink_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-PRG-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-016246</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>8</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-016248</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-016251</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-016247</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-016250</td></tr><tr><td>6</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-016249</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 9 candidate(s) not reported: intended violation of a negative test class

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011530Z` · 2026-12-13 01:15 UTC
