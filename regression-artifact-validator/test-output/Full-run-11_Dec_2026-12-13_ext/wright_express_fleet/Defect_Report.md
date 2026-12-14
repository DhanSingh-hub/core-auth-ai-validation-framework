# Full-run-11_Dec - wright_express_fleet (BR78 BUYPASS ATL105 Wright Express Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/wright_express_fleet](<../../../Full-run-11_Dec/wright_express_fleet>) - BR `wright_express_fleet` (BR78 BUYPASS ATL105 Wright Express Fleet, build `full-atl105-bc9cf21615`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

260 TCs (228 positive / 32 negative; 110 multi-step) · 391 test data files · 154 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 260; **status_reasons:** `pending_sme` 260 · `needs_client_input` 260 · `requires_review` 251 (of 260 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 260 of these test cases (status_reasons: `pending_sme` 260 · `needs_client_input` 260 · `requires_review` 251).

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

Rules on 100%: 391/391 test data files and 260/260 test cases evaluated by 142 rules; AI review: 41/41 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**22 defects** (18 test data · 4 test design · 0 BR / scenario) in 260 test cases and 391 test data files; High 13 · Medium 8 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>251</td><td>347</td></tr>
<tr><td>2</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>138</td><td>138</td></tr>
<tr><td>3</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>65</td><td>91</td></tr>
<tr><td>4</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>88</td><td>90</td></tr>
<tr><td>5</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>35</td><td>35</td></tr>
<tr><td>6</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>14</td><td>14</td></tr>
<tr><td>7</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>7</td><td>7</td></tr>
<tr><td>8</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>9</td><td><code>D-MSG-009</code> Loyalty Card Data Segment is sent without its Segment Type 108</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>10</td><td><code>D-PRS-007</code> Loyalty Program ID missing from the Loyalty Card Data Segment</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>11</td><td><code>D-LIF-013</code> Follow-up references an original transaction of the wrong type</td><td>Test design defect</td><td>High</td><td>14</td><td>0</td></tr>
<tr><td>12</td><td><code>D-PRG-004</code> EMV request sent for a transaction type not supported for EMV</td><td>Test design defect</td><td>High</td><td>3</td><td>3</td></tr>
<tr><td>13</td><td><code>D-DSN-005</code> Negative test does not actually break the constraint it targets</td><td>Test design defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>14</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>251</td><td>333</td></tr>
<tr><td>15</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>134</td><td>156</td></tr>
<tr><td>16</td><td><code>D-EMV-011</code> EMV Additional Information must use indicator 001 with EMVYES or EMVNOT</td><td>Test data defect</td><td>Medium</td><td>88</td><td>90</td></tr>
<tr><td>17</td><td><code>D-EMV-010</code> EMV Card Sequence Number must match tag 5F34, or be three spaces</td><td>Test data defect</td><td>Medium</td><td>87</td><td>89</td></tr>
<tr><td>18</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>19</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>20</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>6</td><td>6</td></tr>
<tr><td>21</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>22</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**251 test cases · 347 test data files** (228 positive / 23 negative)<br>**DEV status of these test cases:** `pending_sme` 251 · `needs_client_input` 251 · `requires_review` 251<br>**Example:** **TC-021081**<br>**Test case IDs:** TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153..TC-021154, TC-021156..TC-021159, TC-021161..TC-021162, TC-021168..TC-021171, TC-021174..TC-021178, TC-021182, TC-021184..TC-021185, TC-021187..TC-021190, TC-021192..TC-021193, TC-021198..TC-021201, TC-021204..TC-021208, TC-021211..TC-021212, TC-021214..TC-021215, TC-021217..TC-021220, TC-021222..TC-021223, TC-021229..TC-021232, TC-021235..TC-021240, TC-021243..TC-021244, TC-021246..TC-021247, TC-021249..TC-021252, TC-021254..TC-021255, TC-021260..TC-021263, TC-021266..TC-021270, TC-021273..TC-021274, TC-021276..TC-021277, TC-021279..TC-021282, TC-021284..TC-021285, TC-021290..TC-021293, TC-021296..TC-021301, TC-021304..TC-021305, TC-021307..TC-021318, TC-021320, TC-021322..TC-021333, TC-021335..TC-021342, TC-021344, TC-021346..TC-021363, TC-021365..TC-021391, TC-021393..TC-021398, TC-021400..TC-021403, TC-021405..TC-021424, TC-021432<br>

<details><summary>All 251 test cases (ID - name)</summary>

• **TC-021081** (BR78_TS1_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-021083 (BR78_TS1_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021084 (BR78_TS1_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021085 (BR78_TS1_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021086 (BR78_TS1_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-021088 (BR78_TS1_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021089 (BR78_TS1_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021095 (BR78_TS1_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021096 (BR78_TS1_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021097 (BR78_TS1_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021098 (BR78_TS1_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021099 (BR78_TS1_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-021100 (BR78_TS1_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021104 (BR78_TS1_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021105 (BR78_TS1_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021106 (BR78_TS1_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021107 (BR78_TS1_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021108 (BR78_TS1_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021109 (BR78_TS1_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021110 (BR78_TS1_TC21) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021114 (BR78_TS1_TC22) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021116 (BR78_TS1_TC23) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021117 (BR78_TS1_TC24) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021118 (BR78_TS1_TC25) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021119 (BR78_TS1_TC26) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-021120 (BR78_TS1_TC27) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME<br>• TC-021121 (BR78_TS1_TC28) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021122 (BR78_TS1_TC29) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-021123 (BR78_TS2_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-021125 (BR78_TS2_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021126 (BR78_TS2_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021127 (BR78_TS2_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021128 (BR78_TS2_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-021130 (BR78_TS2_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021131 (BR78_TS2_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021136 (BR78_TS2_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021137 (BR78_TS2_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021138 (BR78_TS2_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021139 (BR78_TS2_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021143 (BR78_TS2_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021144 (BR78_TS2_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021145 (BR78_TS2_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021146 (BR78_TS2_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021147 (BR78_TS2_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021151 (BR78_TS2_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021153 (BR78_TS2_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021154 (BR78_TS3_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021156 (BR78_TS3_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021157 (BR78_TS3_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021158 (BR78_TS3_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021159 (BR78_TS3_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021161 (BR78_TS3_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021162 (BR78_TS3_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021168 (BR78_TS3_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021169 (BR78_TS3_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021170 (BR78_TS3_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021171 (BR78_TS3_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021174 (BR78_TS3_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021175 (BR78_TS3_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021176 (BR78_TS3_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021177 (BR78_TS3_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021178 (BR78_TS3_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021182 (BR78_TS3_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021184 (BR78_TS3_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021185 (BR78_TS4_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021187 (BR78_TS4_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021188 (BR78_TS4_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021189 (BR78_TS4_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021190 (BR78_TS4_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021192 (BR78_TS4_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021193 (BR78_TS4_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021198 (BR78_TS4_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021199 (BR78_TS4_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021200 (BR78_TS4_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021201 (BR78_TS4_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021204 (BR78_TS4_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021205 (BR78_TS4_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021206 (BR78_TS4_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021207 (BR78_TS4_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021208 (BR78_TS4_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021211 (BR78_TS4_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021212 (BR78_TS4_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021214 (BR78_TS4_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021215 (BR78_TS5_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021217 (BR78_TS5_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021218 (BR78_TS5_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021219 (BR78_TS5_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021220 (BR78_TS5_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021222 (BR78_TS5_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021223 (BR78_TS5_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021229 (BR78_TS5_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021230 (BR78_TS5_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021231 (BR78_TS5_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021232 (BR78_TS5_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021235 (BR78_TS5_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021236 (BR78_TS5_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021237 (BR78_TS5_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021238 (BR78_TS5_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021239 (BR78_TS5_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021240 (BR78_TS5_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021243 (BR78_TS5_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021244 (BR78_TS5_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021246 (BR78_TS5_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021247 (BR78_TS6_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021249 (BR78_TS6_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021250 (BR78_TS6_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021251 (BR78_TS6_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021252 (BR78_TS6_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021254 (BR78_TS6_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021255 (BR78_TS6_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021260 (BR78_TS6_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021261 (BR78_TS6_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021262 (BR78_TS6_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021263 (BR78_TS6_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021266 (BR78_TS6_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021267 (BR78_TS6_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021268 (BR78_TS6_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021269 (BR78_TS6_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021270 (BR78_TS6_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021273 (BR78_TS6_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021274 (BR78_TS6_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021276 (BR78_TS6_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021277 (BR78_TS7_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021279 (BR78_TS7_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021280 (BR78_TS7_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021281 (BR78_TS7_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021282 (BR78_TS7_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021284 (BR78_TS7_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021285 (BR78_TS7_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021290 (BR78_TS7_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021291 (BR78_TS7_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021292 (BR78_TS7_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021293 (BR78_TS7_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021296 (BR78_TS7_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-021297 (BR78_TS7_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021298 (BR78_TS7_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021299 (BR78_TS7_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021300 (BR78_TS7_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021301 (BR78_TS7_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021304 (BR78_TS7_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021305 (BR78_TS7_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021307 (BR78_TS7_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021308 (BR78_TS8_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-021309 (BR78_TS8_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021310 (BR78_TS8_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021311 (BR78_TS8_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021312 (BR78_TS8_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021313 (BR78_TS8_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021314 (BR78_TS8_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021315 (BR78_TS8_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021316 (BR78_TS8_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021317 (BR78_TS8_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021318 (BR78_TS8_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021320 (BR78_TS8_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021322 (BR78_TS9_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-021323 (BR78_TS9_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021324 (BR78_TS9_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021325 (BR78_TS9_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021326 (BR78_TS9_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021327 (BR78_TS9_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021328 (BR78_TS9_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021329 (BR78_TS9_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021330 (BR78_TS9_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021331 (BR78_TS9_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021332 (BR78_TS9_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021333 (BR78_TS9_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021335 (BR78_TS10_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-021336 (BR78_TS10_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021337 (BR78_TS10_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021338 (BR78_TS10_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021339 (BR78_TS10_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021340 (BR78_TS10_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021341 (BR78_TS10_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021342 (BR78_TS10_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021344 (BR78_TS10_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021346 (BR78_TS11_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021347 (BR78_TS11_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021348 (BR78_TS11_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021349 (BR78_TS11_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021350 (BR78_TS11_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021351 (BR78_TS11_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021352 (BR78_TS11_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021353 (BR78_TS11_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021354 (BR78_TS11_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021355 (BR78_TS11_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021356 (BR78_TS12_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021357 (BR78_TS12_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021358 (BR78_TS12_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021359 (BR78_TS12_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021360 (BR78_TS12_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021361 (BR78_TS12_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021362 (BR78_TS12_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021363 (BR78_TS12_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021365 (BR78_TS12_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021366 (BR78_TS12_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021367 (BR78_TS13_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021368 (BR78_TS13_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021369 (BR78_TS13_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021370 (BR78_TS13_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021371 (BR78_TS13_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021372 (BR78_TS13_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021373 (BR78_TS13_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021374 (BR78_TS13_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021375 (BR78_TS13_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021376 (BR78_TS13_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021377 (BR78_TS14_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021378 (BR78_TS14_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021379 (BR78_TS14_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021380 (BR78_TS14_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021381 (BR78_TS14_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021382 (BR78_TS14_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021383 (BR78_TS14_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021384 (BR78_TS14_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021385 (BR78_TS14_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021386 (BR78_TS14_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021387 (BR78_TS15_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-021388 (BR78_TS15_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021389 (BR78_TS15_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021390 (BR78_TS15_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021391 (BR78_TS15_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021393 (BR78_TS15_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021394 (BR78_TS16_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-021395 (BR78_TS16_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021396 (BR78_TS16_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021397 (BR78_TS16_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021398 (BR78_TS16_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021400 (BR78_TS17_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021401 (BR78_TS17_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021402 (BR78_TS17_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021403 (BR78_TS17_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021405 (BR78_TS18_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021406 (BR78_TS18_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021407 (BR78_TS18_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021408 (BR78_TS18_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021409 (BR78_TS18_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021410 (BR78_TS19_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021411 (BR78_TS19_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021412 (BR78_TS19_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021413 (BR78_TS19_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021414 (BR78_TS19_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021415 (BR78_TS20_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021416 (BR78_TS20_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021417 (BR78_TS20_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021418 (BR78_TS20_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021419 (BR78_TS20_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021420 (BR78_TS21_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021421 (BR78_TS21_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021422 (BR78_TS21_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021423 (BR78_TS21_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021424 (BR78_TS21_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021432 (BR78_TS1_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-021081** (BR78_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",  // ❌ ACTUAL "165" → ✅ EXPECTED: 183  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "210811",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 347 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>2</td><td>TC-021108 (step 2), TC-021145 (step 2)</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>80</td><td>TC-021081, TC-021083, TC-021084, TC-021085, TC-021086, TC-021088, TC-021089, TC-021095, TC-021096, TC-021097, TC-021098, TC-021099, TC-021100, TC-021104, TC-021105, TC-021106, TC-021107, TC-021108, TC-021109, TC-021110, TC-021114, TC-021116, TC-021117, TC-021118, TC-021121, TC-021122, TC-021123, TC-021125, TC-021126, TC-021127, TC-021128, TC-021130, TC-021131, TC-021136, TC-021137, TC-021138, TC-021139, TC-021143, TC-021144, TC-021145, TC-021146, TC-021147, TC-021151, TC-021153, TC-021308, TC-021309, TC-021310, TC-021311, TC-021312, TC-021313, TC-021314, TC-021315, TC-021316, TC-021317, TC-021318, TC-021320, TC-021322, TC-021323, TC-021324, TC-021325, TC-021326, TC-021327, TC-021328, TC-021329, TC-021330, TC-021331, TC-021332, TC-021333, TC-021387, TC-021388, TC-021389, TC-021390, TC-021391, TC-021393, TC-021394, TC-021395, TC-021396, TC-021397, TC-021398, TC-021432</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>2</td><td>TC-021238 (step 2), TC-021268 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-021237 (step 2), TC-021267 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>91</td><td>TC-021215, TC-021217, TC-021218, TC-021219, TC-021220, TC-021222, TC-021223, TC-021229, TC-021230, TC-021231, TC-021232, TC-021235, TC-021236, TC-021236 (step 2), TC-021237, TC-021238, TC-021239, TC-021239 (step 2), TC-021240, TC-021243, TC-021244, TC-021246, TC-021247, TC-021249, TC-021250, TC-021251, TC-021252, TC-021254, TC-021255, TC-021260, TC-021261, TC-021262, TC-021263, TC-021266, TC-021266 (step 2), TC-021267, TC-021268, TC-021269, TC-021269 (step 2), TC-021270, TC-021273, TC-021274, TC-021276, TC-021356, TC-021357, TC-021358, TC-021358 (step 2), TC-021359, TC-021359 (step 2), TC-021359 (step 3), TC-021360, TC-021360 (step 2), TC-021361, TC-021361 (step 2), TC-021362, TC-021362 (step 2), TC-021363, TC-021365, TC-021365 (step 2), TC-021366, TC-021367, TC-021368, TC-021369, TC-021369 (step 2), TC-021370, TC-021370 (step 2), TC-021370 (step 3), TC-021371, TC-021371 (step 2), TC-021372, TC-021372 (step 2), TC-021373, TC-021373 (step 2), TC-021374, TC-021375, TC-021375 (step 2), TC-021376, TC-021410, TC-021411, TC-021411 (step 2), TC-021412, TC-021412 (step 2), TC-021413, TC-021414, TC-021415, TC-021416, TC-021416 (step 2), TC-021417, TC-021417 (step 2), TC-021418, TC-021419</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-021176 (step 2), TC-021206 (step 2), TC-021299 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>5</td><td>TC-021107 (step 2), TC-021144 (step 2), TC-021175 (step 2), TC-021205 (step 2), TC-021298 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>162</td><td>TC-021106 (step 2), TC-021109 (step 2), TC-021119, TC-021120, TC-021143 (step 2), TC-021146 (step 2), TC-021154, TC-021156, TC-021157, TC-021158, TC-021159, TC-021161, TC-021162, TC-021168, TC-021169, TC-021170, TC-021171, TC-021174, TC-021174 (step 2), TC-021175, TC-021176, TC-021177, TC-021177 (step 2), TC-021178, TC-021182, TC-021184, TC-021185, TC-021187, TC-021188, TC-021189, TC-021190, TC-021192, TC-021193, TC-021198, TC-021199, TC-021200, TC-021201, TC-021204, TC-021204 (step 2), TC-021205, TC-021206, TC-021207, TC-021207 (step 2), TC-021208, TC-021211, TC-021212, TC-021214, TC-021277, TC-021279, TC-021280, TC-021281, TC-021282, TC-021284, TC-021285, TC-021290, TC-021291, TC-021292, TC-021293, TC-021296, TC-021297, TC-021297 (step 2), TC-021298, TC-021299, TC-021300, TC-021300 (step 2), TC-021301, TC-021304, TC-021305, TC-021307, TC-021310 (step 2), TC-021311 (step 2), TC-021311 (step 3), TC-021312 (step 2), TC-021313 (step 2), TC-021314 (step 2), TC-021315 (step 2), TC-021316 (step 2), TC-021320 (step 2), TC-021324 (step 2), TC-021325 (step 2), TC-021325 (step 3), TC-021326 (step 2), TC-021327 (step 2), TC-021328 (step 2), TC-021329 (step 2), TC-021330 (step 2), TC-021333 (step 2), TC-021335, TC-021336, TC-021337, TC-021337 (step 2), TC-021338, TC-021338 (step 2), TC-021338 (step 3), TC-021339, TC-021339 (step 2), TC-021340, TC-021340 (step 2), TC-021341, TC-021341 (step 2), TC-021342, TC-021344, TC-021344 (step 2), TC-021346, TC-021347, TC-021348, TC-021348 (step 2), TC-021349, TC-021349 (step 2), TC-021349 (step 3), TC-021350, TC-021350 (step 2), TC-021351, TC-021351 (step 2), TC-021352, TC-021352 (step 2), TC-021353, TC-021354, TC-021354 (step 2), TC-021355, TC-021377, TC-021378, TC-021379, TC-021379 (step 2), TC-021380, TC-021380 (step 2), TC-021380 (step 3), TC-021381, TC-021381 (step 2), TC-021382, TC-021382 (step 2), TC-021383, TC-021383 (step 2), TC-021384, TC-021385, TC-021385 (step 2), TC-021386, TC-021388 (step 2), TC-021389 (step 2), TC-021393 (step 2), TC-021395 (step 2), TC-021396 (step 2), TC-021400, TC-021401, TC-021401 (step 2), TC-021402, TC-021402 (step 2), TC-021403, TC-021405, TC-021406, TC-021406 (step 2), TC-021407, TC-021407 (step 2), TC-021408, TC-021409, TC-021420, TC-021421, TC-021421 (step 2), TC-021422, TC-021422 (step 2), TC-021423, TC-021424</td></tr></tbody></table>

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

**138 test cases · 138 test data files** (131 positive / 7 negative)<br>**DEV status of these test cases:** `pending_sme` 138 · `needs_client_input` 138 · `requires_review` 138<br>**Example:** **TC-021081**<br>**Test case IDs:** TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021117, TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153..TC-021154, TC-021156..TC-021159, TC-021161..TC-021162, TC-021168..TC-021171, TC-021174..TC-021178, TC-021182, TC-021184..TC-021185, TC-021187..TC-021190, TC-021192..TC-021193, TC-021198..TC-021201, TC-021204..TC-021208, TC-021211..TC-021212, TC-021214..TC-021215, TC-021217..TC-021220, TC-021222..TC-021223, TC-021229..TC-021232, TC-021235..TC-021240, TC-021243..TC-021244, TC-021246..TC-021247, TC-021249..TC-021252, TC-021254..TC-021255, TC-021260..TC-021263, TC-021266..TC-021270, TC-021273..TC-021274, TC-021276..TC-021277, TC-021279..TC-021282, TC-021284..TC-021285, TC-021290..TC-021293, TC-021296..TC-021301, TC-021304..TC-021305, TC-021307, TC-021432<br>

<details><summary>All 138 test cases (ID - name)</summary>

• **TC-021081** (BR78_TS1_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-021083 (BR78_TS1_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021084 (BR78_TS1_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021085 (BR78_TS1_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021086 (BR78_TS1_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-021088 (BR78_TS1_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021089 (BR78_TS1_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021095 (BR78_TS1_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021096 (BR78_TS1_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021097 (BR78_TS1_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021098 (BR78_TS1_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021099 (BR78_TS1_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-021100 (BR78_TS1_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021104 (BR78_TS1_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021105 (BR78_TS1_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021106 (BR78_TS1_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021107 (BR78_TS1_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021108 (BR78_TS1_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021109 (BR78_TS1_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021110 (BR78_TS1_TC21) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021114 (BR78_TS1_TC22) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021116 (BR78_TS1_TC23) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021117 (BR78_TS1_TC24) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021123 (BR78_TS2_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-021125 (BR78_TS2_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021126 (BR78_TS2_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021127 (BR78_TS2_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021128 (BR78_TS2_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-021130 (BR78_TS2_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021131 (BR78_TS2_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021136 (BR78_TS2_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021137 (BR78_TS2_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021138 (BR78_TS2_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021139 (BR78_TS2_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021143 (BR78_TS2_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021144 (BR78_TS2_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021145 (BR78_TS2_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021146 (BR78_TS2_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021147 (BR78_TS2_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021151 (BR78_TS2_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021153 (BR78_TS2_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021154 (BR78_TS3_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021156 (BR78_TS3_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021157 (BR78_TS3_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021158 (BR78_TS3_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021159 (BR78_TS3_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021161 (BR78_TS3_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021162 (BR78_TS3_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021168 (BR78_TS3_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021169 (BR78_TS3_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021170 (BR78_TS3_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021171 (BR78_TS3_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021174 (BR78_TS3_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021175 (BR78_TS3_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021176 (BR78_TS3_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021177 (BR78_TS3_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021178 (BR78_TS3_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021182 (BR78_TS3_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021184 (BR78_TS3_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021185 (BR78_TS4_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021187 (BR78_TS4_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021188 (BR78_TS4_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021189 (BR78_TS4_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021190 (BR78_TS4_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021192 (BR78_TS4_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021193 (BR78_TS4_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021198 (BR78_TS4_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021199 (BR78_TS4_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021200 (BR78_TS4_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021201 (BR78_TS4_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021204 (BR78_TS4_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021205 (BR78_TS4_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021206 (BR78_TS4_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021207 (BR78_TS4_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021208 (BR78_TS4_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021211 (BR78_TS4_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021212 (BR78_TS4_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021214 (BR78_TS4_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021215 (BR78_TS5_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021217 (BR78_TS5_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021218 (BR78_TS5_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021219 (BR78_TS5_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021220 (BR78_TS5_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021222 (BR78_TS5_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021223 (BR78_TS5_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021229 (BR78_TS5_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021230 (BR78_TS5_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021231 (BR78_TS5_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021232 (BR78_TS5_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021235 (BR78_TS5_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021236 (BR78_TS5_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021237 (BR78_TS5_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021238 (BR78_TS5_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021239 (BR78_TS5_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021240 (BR78_TS5_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021243 (BR78_TS5_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021244 (BR78_TS5_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021246 (BR78_TS5_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021247 (BR78_TS6_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021249 (BR78_TS6_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021250 (BR78_TS6_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021251 (BR78_TS6_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021252 (BR78_TS6_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021254 (BR78_TS6_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021255 (BR78_TS6_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021260 (BR78_TS6_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021261 (BR78_TS6_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021262 (BR78_TS6_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021263 (BR78_TS6_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021266 (BR78_TS6_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021267 (BR78_TS6_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021268 (BR78_TS6_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021269 (BR78_TS6_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021270 (BR78_TS6_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021273 (BR78_TS6_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021274 (BR78_TS6_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021276 (BR78_TS6_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021277 (BR78_TS7_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021279 (BR78_TS7_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021280 (BR78_TS7_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021281 (BR78_TS7_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021282 (BR78_TS7_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021284 (BR78_TS7_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021285 (BR78_TS7_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021290 (BR78_TS7_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021291 (BR78_TS7_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021292 (BR78_TS7_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021293 (BR78_TS7_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021296 (BR78_TS7_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-021297 (BR78_TS7_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021298 (BR78_TS7_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021299 (BR78_TS7_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021300 (BR78_TS7_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021301 (BR78_TS7_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021304 (BR78_TS7_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021305 (BR78_TS7_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021307 (BR78_TS7_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021432 (BR78_TS1_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-021081** (BR78_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "210811",
      "ApprovalNumber": "NHX653",  // ❌ ACTUAL "NHX653" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `NHX653` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 138 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2TST7Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021110</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3MAZLG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021147</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8LN2ZP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021145</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8OYI2G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021106</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8PJZD6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021107</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HLCJ70</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021146</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NHX653</code></td><td>(not populated on an original Purchase request)</td><td>19</td><td>TC-021081, TC-021083, TC-021084, TC-021085, TC-021086, TC-021088, TC-021089, TC-021095, TC-021096, TC-021097, TC-021098, TC-021099, TC-021100, TC-021104, TC-021105, TC-021114, TC-021116, TC-021117, TC-021432</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NL4677</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021108</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QR9EIB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021109</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RJGWP5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021143</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TZP14Q</code></td><td>(not populated on an original Purchase request)</td><td>13</td><td>TC-021123, TC-021125, TC-021126, TC-021127, TC-021128, TC-021130, TC-021131, TC-021136, TC-021137, TC-021138, TC-021139, TC-021151, TC-021153</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UNRLHB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021144</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0HBSP8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021175</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0IT6RJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021237</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3GDIHB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021204</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3ZRJHG</code></td><td>(not populated on an original Purchase request)</td><td>13</td><td>TC-021154, TC-021156, TC-021157, TC-021158, TC-021159, TC-021161, TC-021162, TC-021168, TC-021169, TC-021170, TC-021171, TC-021182, TC-021184</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>41590C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021208</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4DSTZN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021238</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6GSZYZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021266</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>73H7UK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021174</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>95PGQC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021299</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AOEHE9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021301</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B5W6NY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021270</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E8QES1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021297</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ECVWZF</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-021215, TC-021217, TC-021218, TC-021219, TC-021220, TC-021222, TC-021223, TC-021229, TC-021230, TC-021231, TC-021232, TC-021235, TC-021243, TC-021244, TC-021246</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EF5JKD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021176</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GZIC87</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021239</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JZZQTI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021177</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KKIL0X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021268</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KM1OSO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021267</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LH9FG4</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-021277, TC-021279, TC-021280, TC-021281, TC-021282, TC-021284, TC-021285, TC-021290, TC-021291, TC-021292, TC-021293, TC-021296, TC-021304, TC-021305, TC-021307</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M3CBJ6</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-021185, TC-021187, TC-021188, TC-021189, TC-021190, TC-021192, TC-021193, TC-021198, TC-021199, TC-021200, TC-021201, TC-021211, TC-021212, TC-021214</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N9HKVO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021236</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RKSRWF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021269</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TBAC8E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021178</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TIAF0U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021300</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U5PO3S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021207</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UF9SNK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021240</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WCZVWM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021206</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WWWYEK</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-021247, TC-021249, TC-021250, TC-021251, TC-021252, TC-021254, TC-021255, TC-021260, TC-021261, TC-021262, TC-021263, TC-021273, TC-021274, TC-021276</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YUDCE0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021205</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZQMKU5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-021298</td></tr></tbody></table>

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

**65 test cases · 91 test data files** (60 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 65 · `needs_client_input` 65 · `requires_review` 65<br>**Example:** **TC-021185**<br>**Test case IDs:** TC-021154, TC-021156..TC-021159, TC-021161..TC-021162, TC-021168..TC-021171, TC-021174..TC-021178, TC-021182, TC-021184..TC-021185, TC-021187..TC-021190, TC-021192..TC-021193, TC-021198..TC-021201, TC-021204..TC-021208, TC-021211..TC-021212, TC-021214, TC-021335..TC-021342, TC-021344, TC-021346..TC-021355, TC-021400..TC-021403, TC-021405..TC-021409<br>

<details><summary>All 65 test cases (ID - name)</summary>

• TC-021154 (BR78_TS3_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021156 (BR78_TS3_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021157 (BR78_TS3_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021158 (BR78_TS3_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021159 (BR78_TS3_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021161 (BR78_TS3_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021162 (BR78_TS3_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021168 (BR78_TS3_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021169 (BR78_TS3_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021170 (BR78_TS3_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021171 (BR78_TS3_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021174 (BR78_TS3_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021175 (BR78_TS3_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021176 (BR78_TS3_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021177 (BR78_TS3_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021178 (BR78_TS3_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021182 (BR78_TS3_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021184 (BR78_TS3_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• **TC-021185** (BR78_TS4_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021187 (BR78_TS4_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021188 (BR78_TS4_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021189 (BR78_TS4_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021190 (BR78_TS4_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021192 (BR78_TS4_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021193 (BR78_TS4_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021198 (BR78_TS4_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021199 (BR78_TS4_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021200 (BR78_TS4_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021201 (BR78_TS4_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021204 (BR78_TS4_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021205 (BR78_TS4_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021206 (BR78_TS4_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021207 (BR78_TS4_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021208 (BR78_TS4_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021211 (BR78_TS4_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021212 (BR78_TS4_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021214 (BR78_TS4_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021335 (BR78_TS10_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-021336 (BR78_TS10_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021337 (BR78_TS10_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021338 (BR78_TS10_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021339 (BR78_TS10_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021340 (BR78_TS10_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021341 (BR78_TS10_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021342 (BR78_TS10_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021344 (BR78_TS10_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021346 (BR78_TS11_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021347 (BR78_TS11_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021348 (BR78_TS11_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021349 (BR78_TS11_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021350 (BR78_TS11_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021351 (BR78_TS11_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021352 (BR78_TS11_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021353 (BR78_TS11_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021354 (BR78_TS11_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021355 (BR78_TS11_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021400 (BR78_TS17_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021401 (BR78_TS17_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021402 (BR78_TS17_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021403 (BR78_TS17_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021405 (BR78_TS18_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021406 (BR78_TS18_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021407 (BR78_TS18_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021408 (BR78_TS18_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021409 (BR78_TS18_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-021185** (BR78_TS4_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021185.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021185.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "813446165138668423499886",
      "CardDiscretionaryBlockData": "748300939852501888546615321789440230313507544776964",  // ❌ ACTUAL "748300939852501888546615321789440230313507544776964" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "1A1117BD4C20F643CC18A5FF7E36C077AFAF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "211851",
      "ApprovalNumber": "M3CBJ6",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0756418458",
      "JobNumber": "0041170554",
      "DriverIdentificationNumber": "4140400095",
      "FleetEmployeeNumber": "4053699618",
      "License": "1262974457",
      "JobID": "809118105185",
      "Department": "880140112769",
      "CustomerData": "862506993785",
      "UserID": "627914739430",
      "VehicleID": "90989971",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `748300939852501888546615321789440230313507544776964` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-021185.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021185.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 91 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>017912613694462500016505621719326582464190777449971</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021338, TC-021338 (step 2), TC-021338 (step 3)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>056157772518679904089950843598853372448640137553241</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021352, TC-021352 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>058124344704126875608669315111969628702133825975758</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021339, TC-021339 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>071224103032028963775032283301016838055479450495855</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-021349, TC-021349 (step 2), TC-021349 (step 3)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>088585441153059886122782898635595125225253612143597</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021354, TC-021354 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>097736592370704502640085255837879424523968080930790</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021400</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>113869938237526621454645124712156736396733334990655</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021174, TC-021174 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>120456656135408571555315062672444696701690753368766</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-021154, TC-021156, TC-021157, TC-021158, TC-021159, TC-021161, TC-021162, TC-021168, TC-021169, TC-021170, TC-021182, TC-021184</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>121494543326591581577204998964352392140994380979658</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021350, TC-021350 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>133400684769168930286248472127392418771001319133854</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021205, TC-021205 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>136382314364149152704877368087495476893537992989707</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021344, TC-021344 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>152876641576768181075977353503645884232278354156905</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021351, TC-021351 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>178967606748895458317135160741132645951203729514045</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021204, TC-021204 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>212814413537165095557465848720097389941342387323999</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021408</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>248129509464356074849921841349979134528674220656684</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021176 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>274478746983043662465476881024802167663046912245385</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021407, TC-021407 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>357721881263513960873537748239029969693504138010847</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021336</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>414480941465621484325240808556065089399326359157069</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021403</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>426668263647245924044841346828206395010132047279453</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021171</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>443829621418510269554522088061211105499791851156580</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021342</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>458237373355919673486189594606766392068054336677157</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021347</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>468541570855116009675826378754997103243641079319551</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021175, TC-021175 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>476496350783931618341190067883216654359327969264298</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021337, TC-021337 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>504161862391601488902096464633543709821792532886461</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021206 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>520693389819345459683775921654143126846089701986787</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021335</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>524015557220840569705436742845595643589548076715243</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021341, TC-021341 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>530673838575109836877991205339634546918242697589766</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021348, TC-021348 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>550240736786831890370338213003184201925604932715950</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021178</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>550999191339444579059755550844833969521238491552093</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021176</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>571115574570898794792833257946873406493653726636199</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021206</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>576432468022645251909370207968841186138331080674197</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021201</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>586561891971310845650133370330068799491685248088519</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021177, TC-021177 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>623521068559053275830657930095649771057662872973312</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021207, TC-021207 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>636800245337306254196252113133404182319936437964658</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021402, TC-021402 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>727045962316847391546415393216529027149453069280640</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021208</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>748300939852501888546615321789440230313507544776964</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>13</td><td>TC-021185, TC-021187, TC-021188, TC-021189, TC-021190, TC-021192, TC-021193, TC-021198, TC-021199, TC-021200, TC-021211, TC-021212, TC-021214</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>776503902645734738162542483212586448768879311226909</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021406, TC-021406 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>786037660812548787271725921624222462325980816830981</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021346, TC-021355</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>888365861485035871898597555185264601702141131741988</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021401, TC-021401 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>893190149677239020440248939871968561189829195287867</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021405, TC-021409</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>933726273436341018980649368861178061609277461141189</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-021340, TC-021340 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>962220551337713502574980331468583720774259625157510</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-021353</td></tr></tbody></table>

</details>

---

## Defect 4: EMV Chip Data Length must equal the byte length of EMV Chip Data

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

**88 test cases · 90 test data files** (74 positive / 14 negative)<br>**DEV status of these test cases:** `pending_sme` 88 · `needs_client_input` 88 · `requires_review` 79<br>**Example:** **TC-021081**<br>**Test case IDs:** TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021118, TC-021121..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153, TC-021308..TC-021318, TC-021320, TC-021322..TC-021333, TC-021387..TC-021391, TC-021393..TC-021398, TC-021425..TC-021431, TC-021433..TC-021434<br>

<details><summary>All 88 test cases (ID - name)</summary>

• **TC-021081** (BR78_TS1_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-021083 (BR78_TS1_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021084 (BR78_TS1_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021085 (BR78_TS1_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021086 (BR78_TS1_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-021088 (BR78_TS1_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021089 (BR78_TS1_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021095 (BR78_TS1_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021096 (BR78_TS1_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021097 (BR78_TS1_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021098 (BR78_TS1_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021099 (BR78_TS1_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-021100 (BR78_TS1_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021104 (BR78_TS1_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021105 (BR78_TS1_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021106 (BR78_TS1_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021107 (BR78_TS1_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021108 (BR78_TS1_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021109 (BR78_TS1_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021110 (BR78_TS1_TC21) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021114 (BR78_TS1_TC22) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021116 (BR78_TS1_TC23) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021117 (BR78_TS1_TC24) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021118 (BR78_TS1_TC25) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021121 (BR78_TS1_TC28) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021122 (BR78_TS1_TC29) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-021123 (BR78_TS2_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-021125 (BR78_TS2_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021126 (BR78_TS2_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021127 (BR78_TS2_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021128 (BR78_TS2_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-021130 (BR78_TS2_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021131 (BR78_TS2_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021136 (BR78_TS2_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021137 (BR78_TS2_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021138 (BR78_TS2_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021139 (BR78_TS2_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021143 (BR78_TS2_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021144 (BR78_TS2_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021145 (BR78_TS2_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021146 (BR78_TS2_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021147 (BR78_TS2_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021151 (BR78_TS2_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021153 (BR78_TS2_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021308 (BR78_TS8_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-021309 (BR78_TS8_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021310 (BR78_TS8_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021311 (BR78_TS8_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021312 (BR78_TS8_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021313 (BR78_TS8_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021314 (BR78_TS8_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021315 (BR78_TS8_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021316 (BR78_TS8_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021317 (BR78_TS8_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021318 (BR78_TS8_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021320 (BR78_TS8_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021322 (BR78_TS9_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-021323 (BR78_TS9_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021324 (BR78_TS9_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021325 (BR78_TS9_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021326 (BR78_TS9_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021327 (BR78_TS9_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021328 (BR78_TS9_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021329 (BR78_TS9_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021330 (BR78_TS9_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021331 (BR78_TS9_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021332 (BR78_TS9_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021333 (BR78_TS9_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021387 (BR78_TS15_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-021388 (BR78_TS15_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021389 (BR78_TS15_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021390 (BR78_TS15_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021391 (BR78_TS15_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021393 (BR78_TS15_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021394 (BR78_TS16_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-021395 (BR78_TS16_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021396 (BR78_TS16_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021397 (BR78_TS16_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021398 (BR78_TS16_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021425 (BR78_TS9_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Product Code contains a character outside its character type (N) → declined<br>• TC-021426 (BR78_TS15_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined<br>• TC-021427 (BR78_TS93_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-021428 (BR78_TS92_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-021429 (BR78_TS106_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined<br>• TC-021430 (BR78_TS15_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-021431 (BR78_TS2_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-021433 (BR78_TS15_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined<br>• TC-021434 (BR78_TS92_TC2) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-021081** (BR78_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "210811",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",  // ❌ ACTUAL "266" → ✅ EXPECTED: 133  [D-EMV-003]
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `266` ❌<br>• **Expected** = 133 ✅<br>• **Corrected value** = `133`<br>• **Note**: EMV Chip Data has 266 hex characters = 133 bytes<br><br>**Check by hand:** [TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 90 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>266</code></td><td>133</td><td>90</td><td>TC-021081, TC-021083, TC-021084, TC-021085, TC-021086, TC-021088, TC-021089, TC-021095, TC-021096, TC-021097, TC-021098, TC-021099, TC-021100, TC-021104, TC-021105, TC-021106, TC-021107, TC-021108, TC-021108 (step 2), TC-021109, TC-021110, TC-021114, TC-021116, TC-021117, TC-021118, TC-021121, TC-021122, TC-021123, TC-021125, TC-021126, TC-021127, TC-021128, TC-021130, TC-021131, TC-021136, TC-021137, TC-021138, TC-021139, TC-021143, TC-021144, TC-021145, TC-021145 (step 2), TC-021146, TC-021147, TC-021151, TC-021153, TC-021308, TC-021309, TC-021310, TC-021311, TC-021312, TC-021313, TC-021314, TC-021315, TC-021316, TC-021317, TC-021318, TC-021320, TC-021322, TC-021323, TC-021324, TC-021325, TC-021326, TC-021327, TC-021328, TC-021329, TC-021330, TC-021331, TC-021332, TC-021333, TC-021387, TC-021388, TC-021389, TC-021390, TC-021391, TC-021393, TC-021394, TC-021395, TC-021396, TC-021397, TC-021398, TC-021425, TC-021426, TC-021427, TC-021428, TC-021429, TC-021430, TC-021431, TC-021433, TC-021434</td></tr></tbody></table>

</details>

---

## Defect 5: Totals Request is sent without the merchant password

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

**35 test cases · 35 test data files** (35 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 35 · `needs_client_input` 35 · `requires_review` 35<br>**Example:** **TC-021109**<br>**Test case IDs:** TC-021109..TC-021110, TC-021146..TC-021147, TC-021177..TC-021178, TC-021207..TC-021208, TC-021239..TC-021240, TC-021269..TC-021270, TC-021300..TC-021301, TC-021316..TC-021317, TC-021330..TC-021331, TC-021341..TC-021342, TC-021352..TC-021353, TC-021362..TC-021363, TC-021373..TC-021374, TC-021383..TC-021384, TC-021390, TC-021397, TC-021403, TC-021408, TC-021413, TC-021418, TC-021423<br>

<details><summary>All 35 test cases (ID - name)</summary>

• **TC-021109** (BR78_TS1_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021110 (BR78_TS1_TC21) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021146 (BR78_TS2_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021147 (BR78_TS2_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021177 (BR78_TS3_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021178 (BR78_TS3_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021207 (BR78_TS4_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021208 (BR78_TS4_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021239 (BR78_TS5_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021240 (BR78_TS5_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021269 (BR78_TS6_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021270 (BR78_TS6_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021300 (BR78_TS7_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021301 (BR78_TS7_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021316 (BR78_TS8_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021317 (BR78_TS8_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021330 (BR78_TS9_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021331 (BR78_TS9_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021341 (BR78_TS10_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021342 (BR78_TS10_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021352 (BR78_TS11_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021353 (BR78_TS11_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021362 (BR78_TS12_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021363 (BR78_TS12_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021373 (BR78_TS13_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021374 (BR78_TS13_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021383 (BR78_TS14_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021384 (BR78_TS14_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021390 (BR78_TS15_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021397 (BR78_TS16_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021403 (BR78_TS17_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021408 (BR78_TS18_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021413 (BR78_TS19_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021418 (BR78_TS20_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021423 (BR78_TS21_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-021109** (BR78_TS1_TC20) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021109.step1.purchase.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021109.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "155746596773101152507436",
      "CardDiscretionaryBlockData": "525966039724668898308857027760084088143116535315792",
      "EncryptedPINBlockData": "FBBB06A3933C77AD9363483A7B3E398D1BB9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "211091",
      "ApprovalNumber": "QR9EIB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2977869390",
      "JobNumber": "2103406652",
      "DriverIdentificationNumber": "4425506929",
      "FleetEmployeeNumber": "5486062971",
      "License": "8286108930",
      "JobID": "806495202910",
      "Department": "149433109780",
      "CustomerData": "127535548728",
      "UserID": "596308910477",
      "VehicleID": "30659309",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "X33AMSDTARHOB5VTHV3DVSBTTN0SNXF4DUU38GXR3GL0OT0S5FIIZBKTWLAZ5JOC2YL6PB7ZJGVPOXXBVKMP222XCU6BXPD3PCVLHVWGWWYJHYWW0LKSJHJFAQMOOXEVKTCBAYPA79EOZN06I0WSC5ID8RIJDKZR6D2D1VS2AYIEPRYG8B6R94UCT3IJK3JD8U4AWEHMOG1R3SG15H1C2GRAN5MLFQJBEVM1VP0JXJXKQEHLQO1I83QQUVJL8O3XML8BXC899DNHFVCUAF9DD8G3SKQOIDFVTCKPEC1OJSA12GUYA1MVGB8Y476JVRU5WAYKICKDAVD6F7KDJLFQSOCYNJBSTCHBOVUBYQJ757KA0MGMC82TMVHVXNIED6YQNECAWHOKDZ790RYI164SICWEYS1H6EGXU1X4RAHZB9PG7HVANMX2RPA36DCP3T48382HZR1UY6JAPGHZUW1KE8CENZJJCJETYPN3VABZAGZGUGTPCSK80LYQEFKVXO4CI3JUO5USNLGNWXN1YLXZWO0LF78UN1OIH66IFF7XJAUC4DOGS0BHK1E78E9OBS3630SCIZJWLQK7DKQWMO8QWWD4CR6HOFYYAY0F1QA65NUSHV6BN7P9SB2N3JFH087TAMUEZKXOMO8Q03MC55UKHL4URJDBWPDX06PU4VCFCY7OXJGCBVABJOF85MOE0EPFJAU3VVPSPJ2VUJWOL9DYBUFAJ9CM6ND0MQ7DIYDZ4NI6PHBODTG5JJ6GQ3K955CIN199CFKOJODGECDT8E2HHI05BU1OXA392JRH8VXDIMFIZNM8BHZYK7MI1P6W7TL2KT1QZEACDYL4QHZSCP5R9MP96OCMS1C4G0H0EXKRFD4BIZ98O36JQSVLNKBAJI5AIXNVYEAX3957BYM62J31UMK9R9D5MMYKJPANVBUDZQDXDD9UFB2EMWFET3T8PUN3QM3OCUASFYK8RR13J7MD8HDB"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-021109.step2.reversal.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021109.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "059"
      },
      "AccountNumber": "155746596773101152507436",
      "CardDiscretionaryBlockData": "525966039724668898308857027760084088143116535315792",
      "EncryptedPINBlockData": "81CD9E3C164E5D2B6BF1DB03657B5FACBF89",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "211091",
      "ApprovalNumber": "AJXIX8",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8730635363",
      "JobNumber": "2360199953",
      "DriverIdentificationNumber": "0090976905",
      "FleetEmployeeNumber": "9829352819",
      "License": "2835531117",
      "JobID": "593977124050",
      "Department": "461090551334",
      "CustomerData": "247068666513",
      "UserID": "456401078544",
      "VehicleID": "43788822",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-021109.step3.totals.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021109.step3.totals.json>))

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
      "HardwareVersion": "6QFZY2IK",
      "SoftwareVersion": "XJREU38W",
      "FirmwareVersion": "GVB6PM3U",
      "SequenceNumber": "211092",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-021109.step3.totals.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021109.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 35 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>35</td><td>TC-021109 (step 3), TC-021110 (step 2), TC-021146 (step 3), TC-021147 (step 2), TC-021177 (step 3), TC-021178 (step 2), TC-021207 (step 3), TC-021208 (step 2), TC-021239 (step 3), TC-021240 (step 2), TC-021269 (step 3), TC-021270 (step 2), TC-021300 (step 3), TC-021301 (step 2), TC-021316 (step 3), TC-021317 (step 2), TC-021330 (step 3), TC-021331 (step 2), TC-021341 (step 3), TC-021342 (step 2), TC-021352 (step 3), TC-021353 (step 2), TC-021362 (step 3), TC-021363 (step 2), TC-021373 (step 3), TC-021374 (step 2), TC-021383 (step 3), TC-021384 (step 2), TC-021390 (step 2), TC-021397 (step 2), TC-021403 (step 2), TC-021408 (step 2), TC-021413 (step 2), TC-021418 (step 2), TC-021423 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 6: Product amounts do not add up to the Standard Message amounts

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

**14 test cases · 14 test data files** (14 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 14 · `needs_client_input` 14 · `requires_review` 14<br>**Example:** **TC-021107**<br>**Test case IDs:** TC-021107..TC-021108, TC-021144..TC-021145, TC-021175..TC-021176, TC-021205..TC-021206, TC-021237..TC-021238, TC-021267..TC-021268, TC-021298..TC-021299<br>

<details><summary>All 14 test cases (ID - name)</summary>

• **TC-021107** (BR78_TS1_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021108 (BR78_TS1_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021144 (BR78_TS2_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021145 (BR78_TS2_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021175 (BR78_TS3_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021176 (BR78_TS3_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021205 (BR78_TS4_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021206 (BR78_TS4_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021237 (BR78_TS5_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021238 (BR78_TS5_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021267 (BR78_TS6_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021268 (BR78_TS6_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021298 (BR78_TS7_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021299 (BR78_TS7_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-021107** (BR78_TS1_TC18) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021107.step1.purchase.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021107.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "614777347798958722010732",
      "CardDiscretionaryBlockData": "075544530308419634042389269257677681940061393796488",
      "EncryptedPINBlockData": "4AF1988B91B81C387B801E5E33640A81952C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "211071",
      "ApprovalNumber": "8PJZD6",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "9426860606",
      "JobNumber": "0120961240",
      "DriverIdentificationNumber": "2906644057",
      "FleetEmployeeNumber": "3778355338",
      "License": "8942554579",
      "JobID": "396326982105",
      "Department": "734049293653",
      "CustomerData": "256429488279",
      "UserID": "410797610002",
      "VehicleID": "25385492",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "BTR0RF7NDMFRQAQTQCG8X3BVZHHODREUEIMGEEH9SPB0ZDZQ52SK82OYDDSDCUCTZYXJJWA2FZ51QB3LB59577JA8C3RFGFCV64ATPI3PXGLEVZCGB2JLKU0OZX9A4LMYIA83YCCR2AZ72ADXJH1WYSUEVZAZKT9GB23HR2DGHBMVJO7EQDP8WNACJ6SOSOG6OJ75BD0F9I54QM94QU1B4OO8GIOO4KV3CJ43Q8RSY4KIHXSS5EJ955RUTD84U0XOBDJU9CYBKEW80R8YWCDN1JKDRFWW7ZMEUJQEA4RDIJ8F8A0CQCWVX5K1GNRNRZ77TDMB1JXXLXHH0ARB1GYC6M714G04I9VDZ89AZA7H68DJ5HR69RVIA45O0LALL7R6115QIWCLVYFEXBCCYWF6DN5T0GHF9KCB6UH173NKYTUTQT4APK3QQZZYW5BY4S8HQMSBV8L76L4DZH0D60T0Y65EKGMTSUHNEXZ24COJUADX2Y6KX9FHMN0SLOZIPZNSDG5QPBE2HVM5T7ADQIK2JJ3P5FHB7VMLR2SD7CFGBZVK7VKMXRLLRV8SLG3W2BVTYNT5EO5GXB4VEDSOQT8G3HUKB2C9R0BD30ULR5LT2QQ9BNYGIMXQBEKTHOIXF9TP9WA70JZ1YTYG2Z23DJWKYDV7U2G9QLWVL1XKNVJ5HPPFWFWAO59DSFY0Y9QUY6S0UAANR3TSEFJR5UT83KN6IA9C8KYKA3Q5HZY3GS3182MT0WFUTZT2QCOZC0E80OSMEPSRQGI4LNSDUPJYA5PTVYTBJAQSY6PT0C8RJ2BE9DF3FYZ6GIIMVWRA2W5F5UGI1JL9OAHSXRZ11FZ4F63OP4IMPYW837BC1OB2O8WH7CMI3A8VW8CMOI9VOMB0RYWXDF47SI55DF7B0HFYYLNC3A9ZEB2CKMT8VHBD1IJLUQ8JAG1ETFKW9TKFN8VCM1ID5UJS69QKMNHB4Y7HEYXKHND"
    }
  }
}
```

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-021107.step2.void.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021107.step2.void.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "164",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "059"
      },
      "AccountNumber": "614777347798958722010732",
      "CardDiscretionaryBlockData": "075544530308419634042389269257677681940061393796488",
      "EncryptedPINBlockData": "FF1355DDD9F2043F237A902DF91138F14E28",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "211071",
      "ApprovalNumber": "YT2TX3",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1044167814",
      "JobNumber": "9341451442",
      "DriverIdentificationNumber": "5852005833",
      "FleetEmployeeNumber": "5993659205",
      "License": "5466666166",
      "JobID": "806813090023",
      "Department": "017892775419",
      "CustomerData": "400052781485",
      "UserID": "879582569558",
      "VehicleID": "79076983",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "027",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "2750",
      "ProductAmount": "750"  // ❌ ACTUAL "750" → ✅ EXPECTED: 753  [D-PRD-008]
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-021107.step2.void.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021107.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 14 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>2</td><td>TC-021108 (step 2), TC-021145 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>12</td><td>TC-021107 (step 2), TC-021144 (step 2), TC-021175 (step 2), TC-021176 (step 2), TC-021205 (step 2), TC-021206 (step 2), TC-021237 (step 2), TC-021238 (step 2), TC-021267 (step 2), TC-021268 (step 2), TC-021298 (step 2), TC-021299 (step 2)</td></tr></tbody></table>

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-021116**<br>**Test case IDs:** TC-021116, TC-021153, TC-021184, TC-021214, TC-021246, TC-021276, TC-021307<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-021116** (BR78_TS1_TC23) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021153 (BR78_TS2_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021184 (BR78_TS3_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021214 (BR78_TS4_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021246 (BR78_TS5_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021276 (BR78_TS6_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021307 (BR78_TS7_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-021116** (BR78_TS1_TC23) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021116.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021116.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "211161",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
          "VariableInformation": "3463"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-021116.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021116.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>2</td><td>TC-021116, TC-021153</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>5</td><td>TC-021184, TC-021214, TC-021246, TC-021276, TC-021307</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-021296**<br>**Test case IDs:** TC-021296<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021296** (BR78_TS7_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-021296** (BR78_TS7_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021296.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021296.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "266276788542912990105911",
      "CardDiscretionaryBlockData": "829312737757162128645442084945015639104952464570790",
      "EncryptedPINBlockData": "D765F3D3BC7345335F0A78F00E34C677FE7F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "212961",
      "ApprovalNumber": "LH9FG4",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8484170296",
      "JobNumber": "4551494219",
      "DriverIdentificationNumber": "0755046959",
      "FleetEmployeeNumber": "2682758195",
      "License": "9609612353",
      "JobID": "054371935149",
      "Department": "485307317693",
      "CustomerData": "624125517414",
      "UserID": "010766928368",
      "VehicleID": "18435807",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "TokenPANSuffix": "9878",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-021296.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021296.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-021296</td></tr></tbody></table>

</details>

---

## Defect 9: Loyalty Card Data Segment is sent without its Segment Type 108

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-021434**<br>**Test case IDs:** TC-021434<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021434** (BR78_TS92_TC2) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-009` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 108 is the required Segment Type with the fixed value 108.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 108 for the Loyalty Card Data Segment; an empty value does not identify the segment.<br><br>**Effect:** The loyalty data cannot be located, and a negative test that targets another loyalty field fails for this unintended reason instead.<br><br>**Fix:** Set Segment Type to 108; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - The Loyalty Card Data Segment is sent with an empty Segment Type; p.238 defines the fixed value 108 (the declared target of these negative tests is Payment Tender Type).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.238 (12-21)**, 12.7 Loyalty Card Data Segment: "This section describes Data Segment No. 108, Loyalty Card Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.238 (12-21)**, 12.7 Loyalty Card Data Segment: "Fixed value:  108" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)

</td>
<td align="left" valign="top">

**Worked example - TC-021434** (BR78_TS92_TC2) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-021434.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021434.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "06",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "127",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "626710237427089077957936",
      "CardDiscretionaryBlockData": "152968812150583606403026776748301343621428176120904",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "214341",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0636881144",
      "JobNumber": "2214817543",
      "DriverIdentificationNumber": "2699571931",
      "FleetEmployeeNumber": "7534732661",
      "License": "9602195677",
      "JobID": "778174625965",
      "Department": "276748618117",
      "CustomerData": "345863600897",
      "UserID": "023117689484",
      "VehicleID": "15592673",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "",  // ❌ ACTUAL "" → ✅ EXPECTED: 108  [D-MSG-009]
      "SegmentLength": "059",
      "LoyaltyProgramID": "",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "",
      "CouponID": "",
      "CouponAmount": "",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "",
      "LoyaltyTrack2Data": "12196969067196663122866306986315378415",
      "LoyaltyInformationVersion": "",
      "UnitofWork": ""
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "FOCPAJJ5KVD32UB4G7LCZILILVNSAL4VHN0XKCLF84Y4WHWLJ0ZO3OI3QRNJ0D4J11OXVDP2V95NYXT1TEYY50LQA2VOVYS1AAYKTU37NPR5MGHCEL43DINBL125RJXJY1V5CF5Y0MFKMX69HJMACDK27KHOL5TI6X3FWILC0XJRIOUPIUTI2EY1ALG0RLD5EFH4UXZZTV6EGIYELA2AWWJ2V4SLLN73WSWF4B13HPROKX87K57I96UBZVZHSKK2E7YQ6ANRAKM1M3O8SZQF9JTBW6Z45H2XOF6EWTHMBR3PUU7XYZWM7WUM57N5AH6RT9SZR3JF64PDDAV3MY7FZNN9RC2QZRDCYU0X8UO8JBJEIUQZTKCSF80SXHKLHOTLK35N2CBD42380JN1QC0FK1HJLZYJSXUBTYCKZ37KD8S0Z0WSONZLD2BO3D6FAEMRTFRA1MVQV3TI5HWV5BUPZM1ZAL3RV9LJJ1UF43R860LYCBRK78RSRRPPI5BJ89BLS3AAXW2N69DCDGRE3ZFY39ZDL28QWB1L3OWS3K6KJVEP84OFPK9FC25J5AANL97Q8D8DDIBCFVSJ1ZAVPCAMD02C0SPLVUE9O3B13VDBID7F0WREWRK9SHJ4VSLTYC7V3LFZ9YIYW6SN16PQ6E5YACEU6YSC6L4898XUXUSDDGA3QRA3BH2D1UEA7IUDX7E7WTXMJR84W3OD4WUDBUJ7F6ZA5LM94RALLG8NLNSNFOVH0DZSZU4T8GBGWYYFD481HZE2VL3JY6Q0AR3PE0KYRTADZ47UKKPP5KQUTUHSEKS6P0A4WNU6GP8XMNWPOHFV7IDQN4EMTGUJQILU3K1AAQVGAX65AG1MWVDQEMC4HPOUZCTE4CBF3ZRQK1XFHT0UQR85SH7ZB11XNAOXG7DVPHKB4ECKOC2EM0XD05T6ABOGT7WABQ0U4ZBS3658NYN10UWZWVTQ2CPVXE82HXDGYPLG"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 108 ✅<br>• **Corrected value** = `108`<br>• **Note**: Loyalty Card Data Segment (Data Segment No. 108)<br><br>**Check by hand:** [TD-TC-021434.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021434.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType` → [PDF p.238](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>108</td><td>1</td><td>TC-021434</td></tr></tbody></table>

</details>

---

## Defect 10: Loyalty Program ID missing from the Loyalty Card Data Segment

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-021434**<br>**Test case IDs:** TC-021434<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021434** (BR78_TS92_TC2) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-007` · High

</td>
<td align="left" valign="top">

**Every Loyalty Card Data Segment carries the loyalty card's program ID (up to 6 digits).**<br><br>**Why this is a defect:** 2026-5 marks Loyalty Program ID as required on all loyalty card transactions.<br><br>**Effect:** The host cannot identify the loyalty program; a negative test targeting another field fails for this unintended reason.<br><br>**Fix:** Send the loyalty program ID; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - Loyalty Program ID is empty although Element 138 is required on all loyalty card transactions (p.446); the declared target of these negative tests is Payment Tender Type.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.446 (13-106)**, 13.2 Element 138 Loyalty Program ID: "Identifies the loyalty card’s program ID." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.446 (13-106)**, 13.2 Element 138 Loyalty Program ID: "Required on all loyalty card transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)

</td>
<td align="left" valign="top">

**Worked example - TC-021434** (BR78_TS92_TC2) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-021434.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021434.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "06",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "127",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "626710237427089077957936",
      "CardDiscretionaryBlockData": "152968812150583606403026776748301343621428176120904",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "214341",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0636881144",
      "JobNumber": "2214817543",
      "DriverIdentificationNumber": "2699571931",
      "FleetEmployeeNumber": "7534732661",
      "License": "9602195677",
      "JobID": "778174625965",
      "Department": "276748618117",
      "CustomerData": "345863600897",
      "UserID": "023117689484",
      "VehicleID": "15592673",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "",
      "SegmentLength": "059",
      "LoyaltyProgramID": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the loyalty card's program ID (up to 6 digits; required)  [D-PRS-007]
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "",
      "CouponID": "",
      "CouponAmount": "",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "",
      "LoyaltyTrack2Data": "12196969067196663122866306986315378415",
      "LoyaltyInformationVersion": "",
      "UnitofWork": ""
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "FOCPAJJ5KVD32UB4G7LCZILILVNSAL4VHN0XKCLF84Y4WHWLJ0ZO3OI3QRNJ0D4J11OXVDP2V95NYXT1TEYY50LQA2VOVYS1AAYKTU37NPR5MGHCEL43DINBL125RJXJY1V5CF5Y0MFKMX69HJMACDK27KHOL5TI6X3FWILC0XJRIOUPIUTI2EY1ALG0RLD5EFH4UXZZTV6EGIYELA2AWWJ2V4SLLN73WSWF4B13HPROKX87K57I96UBZVZHSKK2E7YQ6ANRAKM1M3O8SZQF9JTBW6Z45H2XOF6EWTHMBR3PUU7XYZWM7WUM57N5AH6RT9SZR3JF64PDDAV3MY7FZNN9RC2QZRDCYU0X8UO8JBJEIUQZTKCSF80SXHKLHOTLK35N2CBD42380JN1QC0FK1HJLZYJSXUBTYCKZ37KD8S0Z0WSONZLD2BO3D6FAEMRTFRA1MVQV3TI5HWV5BUPZM1ZAL3RV9LJJ1UF43R860LYCBRK78RSRRPPI5BJ89BLS3AAXW2N69DCDGRE3ZFY39ZDL28QWB1L3OWS3K6KJVEP84OFPK9FC25J5AANL97Q8D8DDIBCFVSJ1ZAVPCAMD02C0SPLVUE9O3B13VDBID7F0WREWRK9SHJ4VSLTYC7V3LFZ9YIYW6SN16PQ6E5YACEU6YSC6L4898XUXUSDDGA3QRA3BH2D1UEA7IUDX7E7WTXMJR84W3OD4WUDBUJ7F6ZA5LM94RALLG8NLNSNFOVH0DZSZU4T8GBGWYYFD481HZE2VL3JY6Q0AR3PE0KYRTADZ47UKKPP5KQUTUHSEKS6P0A4WNU6GP8XMNWPOHFV7IDQN4EMTGUJQILU3K1AAQVGAX65AG1MWVDQEMC4HPOUZCTE4CBF3ZRQK1XFHT0UQR85SH7ZB11XNAOXG7DVPHKB4ECKOC2EM0XD05T6ABOGT7WABQ0U4ZBS3658NYN10UWZWVTQ2CPVXE82HXDGYPLG"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → LoyaltyProgramID**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the loyalty card's program ID (up to 6 digits; required) ✅<br>• **Note**: Loyalty Card Data Segment field 3<br><br>**Check by hand:** [TD-TC-021434.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021434.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/LoyaltyProgramID` → [PDF p.446](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Loyalty Card Data Segment/LoyaltyProgramID</code></td><td><code>(empty)</code></td><td>the loyalty card's program ID (up to 6 digits; required)</td><td>1</td><td>TC-021434</td></tr></tbody></table>

</details>

---

## Defect 11: Follow-up references an original transaction of the wrong type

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

**14 test cases · 0 test data files** (14 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 14 · `needs_client_input` 14 · `requires_review` 14<br>**Example:** **TC-021388**<br>**Test case IDs:** TC-021388..TC-021389, TC-021395..TC-021396, TC-021401..TC-021402, TC-021406..TC-021407, TC-021411..TC-021412, TC-021416..TC-021417, TC-021421..TC-021422<br>

<details><summary>All 14 test cases (ID - name)</summary>

• **TC-021388** (BR78_TS15_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021389 (BR78_TS15_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021395 (BR78_TS16_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021396 (BR78_TS16_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021401 (BR78_TS17_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021402 (BR78_TS17_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021406 (BR78_TS18_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021407 (BR78_TS18_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021411 (BR78_TS19_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021412 (BR78_TS19_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021416 (BR78_TS20_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021417 (BR78_TS20_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021421 (BR78_TS21_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021422 (BR78_TS21_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)

</td>
<td align="left" valign="top">

**Worked example - TC-021388** (BR78_TS15_TC5) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

```jsonc
{
  "step": 2,
  "category": "REVERSAL",
  "category_label": "Purchase Reversal",
  "role": "reversal",
  "message": "Purchase Reversal",
  "code": "8",  // ❌ ACTUAL "reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)" → ✅ EXPECTED: reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion  [D-LIF-013]
  "prompt_code": null,
  "entry_code": "05",
  "of": 1,
  "links": "gen:FLOW-EMV-RETURN-VOID:2",
  "amount": null,
  "follow_on": true,
  "independent": false,
  "required_segments": [
    "100",
    "102"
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
    "tier": "ASSERT",
    "page": 403,
    "response_code": "0",
    "note": "the operation's applicable approved Response Code"
  }
}
```

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-021388.step1.return.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021388.step1.return.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "059"
      },
      "AccountNumber": "466162326681875427448628",
      "CardDiscretionaryBlockData": "212634545424280175308511110657448454392990205325747",
      "EncryptedPINBlockData": "9F730A740E5DC81D7A07F1FD7119039810A7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "213881",
      "ApprovalNumber": "NZROW7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0576805820",
      "JobNumber": "1401085558",
      "DriverIdentificationNumber": "3583150749",
      "FleetEmployeeNumber": "3740627025",
      "License": "8447941563",
      "JobID": "956362498500",
      "Department": "958433797898",
      "CustomerData": "913242112281",
      "UserID": "875846478872",
      "VehicleID": "29436501",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "7PQRQ193SV8VAKML4P77UQPROVD3ESWICU5ZMZPFY2ITY6F4GA3QOSXM7FP3K9K65WLNMKRNBBCN4NB9QL4XC7IWORPK9ZVE3NEHPONC3AVH2PO0GS09MM0LHUI8QIB1WRN3U4YQUCVU7U9Q05C5VU7K71E0Q1CKDVVIJDATPQU2PMSE38M1FH8AY47KDEAGB3PBP40T190103MS42E5TBUWPDI61AUNAO03IK6Y0TLQHBMPWY5ZBSV6YGK9Z6WE9YQAUW9E8DS3HG2WFZJ52NVYD4N3RZHC7CJQ9UWDIVX6VQ9FMD9DEFVM4UKH0IY3L25WVGS218G7XT3IBSH91NGC4VA28MU97SP4Z6YPOEDLGCH02X8UJQ3AWGPS2T88BM6Y0BC8WAV0P9GEE0BWGUI82LRCN042P1VAIJZIN5S2AS9CX1HEOAAAL6NUFD9YIGKW2NKKBPR1748MSWENCLT0XKSVJ1G3Y1DACIQYFPMYW3B6YTITBIO1KFDCHI9ZTGHE0U7EVUBVGTJB5RWFYUHPZZ39LPWJGNVVJ0YIM5F5BBQ3T18FCU15665AXTSC1L6EFLRTMJT5JIZOBZEA56F8ZX2T9WTYV3Q6Z0HT1QCLG5NJ8QY00XKH607UHB5V1S1124AVLN9LI5HS96YLRI7K6NDD6C6RT38BMTC59N122ZJJM3GAMKLTAEMBSMRM8DE8OGIQN9Q9VWCDRIA7AW5WTUION2HFMTLGC0X3EDY6E7X8PH7QJUFIJ6H4OFHAD3HE8W1EMWCL1EGT5SD7JUT72Z2CZGAD4ACJ5J9FDMCWU6HAJ2Y4S0TPV7298CJUZCZHNYW6OVYCWR4NPDA27O5GIGV4OTPMYKQNH5D2JUMNT37U7ICJ32XLA0ZH9AHTQ6MB7ZAJMVZ54Y5ZEH8O31PBM6RTNURKD17RPIHEQZVZSQC39RDHJKNZEUGVCC7HVU7SA9N8ORZS5Q4C9IQEDGFE"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-021388.step2.reversal.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021388.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "059"
      },
      "AccountNumber": "466162326681875427448628",
      "CardDiscretionaryBlockData": "212634545424280175308511110657448454392990205325747",
      "EncryptedPINBlockData": "6501F757934CB44E90C60990D21481F6E9B1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "213881",
      "ApprovalNumber": "HYDGOE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "3199039888",
      "JobNumber": "7047524633",
      "DriverIdentificationNumber": "9860196607",
      "FleetEmployeeNumber": "3230474101",
      "License": "0094556845",
      "JobID": "623800134533",
      "Department": "621587696860",
      "CustomerData": "685895414084",
      "UserID": "561525377090",
      "VehicleID": "51418259",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wright_express_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 14 occurrences of D-LIF-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/code</code></td><td><code>reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)</code></td><td>reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion</td><td>14</td><td>TC-021388 (step 2), TC-021389 (step 2), TC-021395 (step 2), TC-021396 (step 2), TC-021401 (step 2), TC-021402 (step 2), TC-021406 (step 2), TC-021407 (step 2), TC-021411 (step 2), TC-021412 (step 2), TC-021416 (step 2), TC-021417 (step 2), TC-021421 (step 2), TC-021422 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 12: EMV request sent for a transaction type not supported for EMV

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-021117**<br>**Test case IDs:** TC-021117..TC-021118, TC-021122<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-021117** (BR78_TS1_TC24) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021118 (BR78_TS1_TC25) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021122 (BR78_TS1_TC29) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-004` · High

</td>
<td align="left" valign="top">

**An EMV Financial Transaction Request may carry only transaction types supported for EMV: Purchase/Capture, Authorization Only, Merchandise Return, Purchase Reversal, Balance Inquiry, Cancellation and Time-out Reversal.**<br><br>**Why this is a defect:** ATL105 2026-5 section 10.14.2.4 lists the transactions supported for EMV card processing; mail/phone transactions, void of merchandise return and account verification are not listed.<br><br>**Effect:** The host does not support the EMV request for that transaction type.<br><br>**Fix:** Send the step as a Financial Transaction Request without EMV data, or use a transaction type supported for EMV.<br><br>**Review:** ❌ confirmed - A mail/phone or account-verification transaction type is sent as an EMV chip-read request, which section 10.14 does not list as an EMV point-of-sale transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.161 (10-82)**, 10.14.2.4 Supported Transaction Types: "The following point-of-sale transactions are supported for EMV card processing: • Purchase • Purchase/Capture • Authorization Only • Merchandise Return • Purchase Reversal • Balance Inquiry • Cancellation • Time-out Reversal (TOR)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=161>)

</td>
<td align="left" valign="top">

**Worked example - TC-021117** (BR78_TS1_TC24) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 moto_purchase (Transaction Type 6, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - moto_purchase - EMV Financial Transaction Request** ([TD-TC-021117.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021117.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)  [D-PRG-004]
        "CardType": "059"
      },
      "AccountNumber": "488806578871243974755635",
      "CardDiscretionaryBlockData": "091518531321064717381667235323975884879490260529610",
      "EncryptedPINBlockData": "775D06858E16C7DD158E7486A24E707792C1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "211171",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5924668493",
      "JobNumber": "5485932052",
      "DriverIdentificationNumber": "1707025252",
      "FleetEmployeeNumber": "0019703461",
      "License": "7468932547",
      "JobID": "589769888270",
      "Department": "547478946516",
      "CustomerData": "194523648250",
      "UserID": "372228415558",
      "VehicleID": "26054760",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → TransactionType**<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z) ✅<br>• **Note**: EMV Financial Transaction Request at step 1: 6 (Mail/Phone Purchase)<br><br>**Check by hand:** [TD-TC-021117.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021117.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType` → [PDF p.161](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=161>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-004 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>6</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-021117</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>A</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-021122</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>B</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-021118</td></tr></tbody></table>

</details>

---

## Defect 13: Negative test does not actually break the constraint it targets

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-021429**<br>**Test case IDs:** TC-021429<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021429** (BR78_TS106_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-005` · High

</td>
<td align="left" valign="top">

**The value a negative test sends for its declared target must really break the declared 2026-5 constraint (length, empty, character type, missing field or missing segment).**<br><br>**Why this is a defect:** 2026-5 Chapter 13 fixes each element's character type and maximum length; a negative test only tests that limit if the sent value is outside it.<br><br>**Effect:** The negative test sends a valid request and cannot prove the host rejects the targeted violation.<br><br>**Fix:** Change the target value in the test data so it breaks the declared 2026-5 limit, or correct the declared violation.<br><br>**Review:** ❌ confirmed - The negative test's declared target is not present in the test data, so the test does not contain its own negative condition.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.361 (13-21)**, 13.2 element information legend: "Maximum data length in bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=361>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-021429** (BR78_TS106_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-021429.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021429.json>)) 🎯 negative target: Tax by Product Data Segment/ProductCode

```jsonc
{
  "EMV Financial Transaction Request": {  // ❌ MISSING  → ✅ EXPECTED: present and ""
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "127",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "059"
      },
      "AccountNumber": "005109695115714028288450",
      "CardDiscretionaryBlockData": "104865697719115046557692457839500673417064361797896",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "214291",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7667951577",
      "JobNumber": "3579072405",
      "DriverIdentificationNumber": "1457440305",
      "FleetEmployeeNumber": "0580482798",
      "License": "7041147828",
      "JobID": "525141526293",
      "Department": "416429950479",
      "CustomerData": "756192807946",
      "UserID": "957815703412",
      "VehicleID": "38785218",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "56HMS8QPVL96K3HHJC66ARRBCC7BUK823AFGL1ZZ37NYEMJ2I0LKVG7ZAX1D5WZOJ9C7KUBMY6DFULK3SSBV6ODYSQ31JK2945DYKVIDK7RGGVPEHPZ4CURBO9N3JST4SLM9DHOEFF88F7DBQ9JFW8NOSZ5F0UGJE43VSOTMNMENWGD00NMO2J4O6OXN1E0QXOA92F13YHWJQH5V5KR0LT80PAGJ8PCKLD2KW3TSGKAQ8GL36XEJ30OVG24GB59Y0L9PPL838CXZMNZRZV2J371DXFSJUD1Z7TFCHD8AB2GBLZK9N0OXE7AS39RD1KT97A4ZYBJJ2HJC9BM9OEG3JRXEA481EP1BRIFIH2FAASEMY3H3Z0KQ7F47BHH8RBRYAIPSAE0TMFIWF974WNNDITJBC8X7CNKSBB0DG0J26AK2LW1VJGXI2DKD1AEHTD6KOSZI5WD3FW3W5IE88F9XUIML4YEDDV8Y29V11YDWEAZNBDBDYYD9V3JIRSO5MWD8V5907P1Z3SEF1BZUJWJZ65E0PI3CDN33BSDWSOFFCTNBWG73G1UQ2M66JC8C4U72SYZ50DPSK7D5401686T2HTL7XLJ1HZXJEFTPM2B35Q0G4ZQDNY1QLZYCEH46LSND61TGOTRQ6UVZDRIIO7IEW8CV57Q2L011KCA925C832GIUOE68J5OGA4W4DNQPVOPDTXNED1JN30CTD99RZV46C8YZ5DXU6ONRE5FY44FSMGIT4EO14OFGI1D92561UFBA6PJ0O2B3UD9W51ZZJPOJLIK0GYCEZHW7XWOS6QP7GNSYI2OJAWRFXFLBJL6J9DC06XH4I378QRQH1NPN15CZVJF52ZTCF5QU33L1Z2ILEBCRQYYT329Q3V3CC8LDMMDFHH2ISO0P5OLHB3YH81718Y8I5Y6P4GVLNTEAQZP5AICL4MEZ9CEYZV837FS2G97MWW2HLTJIPQ019R477AG3JK3"
    }
  }
}
```

**What is wrong:** Step 1 ** → **<br>• **Actual** = `(absent)` ❌<br>• **Expected** = present and "" ✅<br>• **Note**: Product Code: declared deliberate_violation_empty is not present in the test data<br><br>**Check by hand:** [TD-TC-021429.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021429.json>) → `/EMV Financial Transaction Request/Tax by Product Data Segment` → [PDF p.361](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=361>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-005 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Tax by Product Data Segment</code></td><td><code>(absent)</code></td><td>present and ""</td><td>1</td><td>TC-021429</td></tr></tbody></table>

</details>

---

## Defect 14: Fuel product amounts do not add up to the Fuel Purchase Amount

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

**251 test cases · 333 test data files** (228 positive / 23 negative)<br>**DEV status of these test cases:** `pending_sme` 251 · `needs_client_input` 251 · `requires_review` 251<br>**Example:** **TC-021081**<br>**Test case IDs:** TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153..TC-021154, TC-021156..TC-021159, TC-021161..TC-021162, TC-021168..TC-021171, TC-021174..TC-021178, TC-021182, TC-021184..TC-021185, TC-021187..TC-021190, TC-021192..TC-021193, TC-021198..TC-021201, TC-021204..TC-021208, TC-021211..TC-021212, TC-021214..TC-021215, TC-021217..TC-021220, TC-021222..TC-021223, TC-021229..TC-021232, TC-021235..TC-021240, TC-021243..TC-021244, TC-021246..TC-021247, TC-021249..TC-021252, TC-021254..TC-021255, TC-021260..TC-021263, TC-021266..TC-021270, TC-021273..TC-021274, TC-021276..TC-021277, TC-021279..TC-021282, TC-021284..TC-021285, TC-021290..TC-021293, TC-021296..TC-021301, TC-021304..TC-021305, TC-021307..TC-021318, TC-021320, TC-021322..TC-021333, TC-021335..TC-021342, TC-021344, TC-021346..TC-021363, TC-021365..TC-021391, TC-021393..TC-021398, TC-021400..TC-021403, TC-021405..TC-021424, TC-021432<br>

<details><summary>All 251 test cases (ID - name)</summary>

• **TC-021081** (BR78_TS1_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-021083 (BR78_TS1_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021084 (BR78_TS1_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021085 (BR78_TS1_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021086 (BR78_TS1_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-021088 (BR78_TS1_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021089 (BR78_TS1_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021095 (BR78_TS1_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021096 (BR78_TS1_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021097 (BR78_TS1_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021098 (BR78_TS1_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021099 (BR78_TS1_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-021100 (BR78_TS1_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021104 (BR78_TS1_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021105 (BR78_TS1_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021106 (BR78_TS1_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021107 (BR78_TS1_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021108 (BR78_TS1_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021109 (BR78_TS1_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021110 (BR78_TS1_TC21) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021114 (BR78_TS1_TC22) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021116 (BR78_TS1_TC23) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021117 (BR78_TS1_TC24) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021118 (BR78_TS1_TC25) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021119 (BR78_TS1_TC26) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Time-out Reversal (support to confirm) → outcome awaits SME<br>• TC-021120 (BR78_TS1_TC27) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME<br>• TC-021121 (BR78_TS1_TC28) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021122 (BR78_TS1_TC29) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-021123 (BR78_TS2_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-021125 (BR78_TS2_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021126 (BR78_TS2_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021127 (BR78_TS2_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021128 (BR78_TS2_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-021130 (BR78_TS2_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021131 (BR78_TS2_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021136 (BR78_TS2_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021137 (BR78_TS2_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021138 (BR78_TS2_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021139 (BR78_TS2_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021143 (BR78_TS2_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021144 (BR78_TS2_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021145 (BR78_TS2_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021146 (BR78_TS2_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021147 (BR78_TS2_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021151 (BR78_TS2_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021153 (BR78_TS2_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021154 (BR78_TS3_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-021156 (BR78_TS3_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-021157 (BR78_TS3_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021158 (BR78_TS3_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021159 (BR78_TS3_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-021161 (BR78_TS3_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021162 (BR78_TS3_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-021168 (BR78_TS3_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021169 (BR78_TS3_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-021170 (BR78_TS3_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-021171 (BR78_TS3_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021174 (BR78_TS3_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021175 (BR78_TS3_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021176 (BR78_TS3_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021177 (BR78_TS3_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021178 (BR78_TS3_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021182 (BR78_TS3_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021184 (BR78_TS3_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021185 (BR78_TS4_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021187 (BR78_TS4_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021188 (BR78_TS4_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021189 (BR78_TS4_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021190 (BR78_TS4_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021192 (BR78_TS4_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021193 (BR78_TS4_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021198 (BR78_TS4_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021199 (BR78_TS4_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021200 (BR78_TS4_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021201 (BR78_TS4_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021204 (BR78_TS4_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021205 (BR78_TS4_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021206 (BR78_TS4_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021207 (BR78_TS4_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021208 (BR78_TS4_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021211 (BR78_TS4_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021212 (BR78_TS4_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021214 (BR78_TS4_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021215 (BR78_TS5_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021217 (BR78_TS5_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021218 (BR78_TS5_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021219 (BR78_TS5_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021220 (BR78_TS5_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021222 (BR78_TS5_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021223 (BR78_TS5_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021229 (BR78_TS5_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021230 (BR78_TS5_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021231 (BR78_TS5_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021232 (BR78_TS5_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021235 (BR78_TS5_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-021236 (BR78_TS5_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021237 (BR78_TS5_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021238 (BR78_TS5_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021239 (BR78_TS5_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021240 (BR78_TS5_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021243 (BR78_TS5_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021244 (BR78_TS5_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021246 (BR78_TS5_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021247 (BR78_TS6_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021249 (BR78_TS6_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021250 (BR78_TS6_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021251 (BR78_TS6_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021252 (BR78_TS6_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021254 (BR78_TS6_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021255 (BR78_TS6_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021260 (BR78_TS6_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021261 (BR78_TS6_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021262 (BR78_TS6_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021263 (BR78_TS6_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021266 (BR78_TS6_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021267 (BR78_TS6_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021268 (BR78_TS6_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021269 (BR78_TS6_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021270 (BR78_TS6_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021273 (BR78_TS6_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021274 (BR78_TS6_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021276 (BR78_TS6_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021277 (BR78_TS7_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-021279 (BR78_TS7_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-021280 (BR78_TS7_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021281 (BR78_TS7_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-021282 (BR78_TS7_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-021284 (BR78_TS7_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021285 (BR78_TS7_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-021290 (BR78_TS7_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-021291 (BR78_TS7_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-021292 (BR78_TS7_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-021293 (BR78_TS7_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021296 (BR78_TS7_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-021297 (BR78_TS7_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021298 (BR78_TS7_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021299 (BR78_TS7_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-021300 (BR78_TS7_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021301 (BR78_TS7_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021304 (BR78_TS7_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021305 (BR78_TS7_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021307 (BR78_TS7_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-021308 (BR78_TS8_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-021309 (BR78_TS8_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021310 (BR78_TS8_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021311 (BR78_TS8_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021312 (BR78_TS8_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021313 (BR78_TS8_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021314 (BR78_TS8_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021315 (BR78_TS8_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021316 (BR78_TS8_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021317 (BR78_TS8_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021318 (BR78_TS8_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021320 (BR78_TS8_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021322 (BR78_TS9_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-021323 (BR78_TS9_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021324 (BR78_TS9_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021325 (BR78_TS9_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021326 (BR78_TS9_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021327 (BR78_TS9_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021328 (BR78_TS9_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021329 (BR78_TS9_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021330 (BR78_TS9_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021331 (BR78_TS9_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021332 (BR78_TS9_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021333 (BR78_TS9_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021335 (BR78_TS10_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-021336 (BR78_TS10_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021337 (BR78_TS10_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021338 (BR78_TS10_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021339 (BR78_TS10_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021340 (BR78_TS10_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021341 (BR78_TS10_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021342 (BR78_TS10_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021344 (BR78_TS10_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021346 (BR78_TS11_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021347 (BR78_TS11_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021348 (BR78_TS11_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021349 (BR78_TS11_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021350 (BR78_TS11_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021351 (BR78_TS11_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021352 (BR78_TS11_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021353 (BR78_TS11_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021354 (BR78_TS11_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021355 (BR78_TS11_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021356 (BR78_TS12_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021357 (BR78_TS12_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021358 (BR78_TS12_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021359 (BR78_TS12_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021360 (BR78_TS12_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021361 (BR78_TS12_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021362 (BR78_TS12_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021363 (BR78_TS12_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021365 (BR78_TS12_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021366 (BR78_TS12_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021367 (BR78_TS13_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021368 (BR78_TS13_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021369 (BR78_TS13_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021370 (BR78_TS13_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021371 (BR78_TS13_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021372 (BR78_TS13_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021373 (BR78_TS13_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021374 (BR78_TS13_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021375 (BR78_TS13_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021376 (BR78_TS13_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021377 (BR78_TS14_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021378 (BR78_TS14_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021379 (BR78_TS14_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021380 (BR78_TS14_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021381 (BR78_TS14_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021382 (BR78_TS14_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021383 (BR78_TS14_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021384 (BR78_TS14_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021385 (BR78_TS14_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021386 (BR78_TS14_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021387 (BR78_TS15_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-021388 (BR78_TS15_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021389 (BR78_TS15_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021390 (BR78_TS15_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021391 (BR78_TS15_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021393 (BR78_TS15_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021394 (BR78_TS16_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-021395 (BR78_TS16_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021396 (BR78_TS16_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021397 (BR78_TS16_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021398 (BR78_TS16_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021400 (BR78_TS17_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021401 (BR78_TS17_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021402 (BR78_TS17_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021403 (BR78_TS17_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021405 (BR78_TS18_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021406 (BR78_TS18_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021407 (BR78_TS18_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021408 (BR78_TS18_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021409 (BR78_TS18_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021410 (BR78_TS19_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021411 (BR78_TS19_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021412 (BR78_TS19_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021413 (BR78_TS19_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021414 (BR78_TS19_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021415 (BR78_TS20_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021416 (BR78_TS20_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021417 (BR78_TS20_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021418 (BR78_TS20_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021419 (BR78_TS20_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021420 (BR78_TS21_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021421 (BR78_TS21_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021422 (BR78_TS21_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021423 (BR78_TS21_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021424 (BR78_TS21_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021432 (BR78_TS1_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-021081** (BR78_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "210811",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"  // ❌ ACTUAL "1503" → ✅ EXPECTED: 1  [D-PRD-009]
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>) → `/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 333 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>80</td><td>TC-021081, TC-021083, TC-021084, TC-021085, TC-021086, TC-021088, TC-021089, TC-021095, TC-021096, TC-021097, TC-021098, TC-021099, TC-021100, TC-021104, TC-021105, TC-021106, TC-021107, TC-021108, TC-021109, TC-021110, TC-021114, TC-021116, TC-021117, TC-021118, TC-021121, TC-021122, TC-021123, TC-021125, TC-021126, TC-021127, TC-021128, TC-021130, TC-021131, TC-021136, TC-021137, TC-021138, TC-021139, TC-021143, TC-021144, TC-021145, TC-021146, TC-021147, TC-021151, TC-021153, TC-021308, TC-021309, TC-021310, TC-021311, TC-021312, TC-021313, TC-021314, TC-021315, TC-021316, TC-021317, TC-021318, TC-021320, TC-021322, TC-021323, TC-021324, TC-021325, TC-021326, TC-021327, TC-021328, TC-021329, TC-021330, TC-021331, TC-021332, TC-021333, TC-021387, TC-021388, TC-021389, TC-021390, TC-021391, TC-021393, TC-021394, TC-021395, TC-021396, TC-021397, TC-021398, TC-021432</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>235</td><td>TC-021106 (step 2), TC-021109 (step 2), TC-021119, TC-021120, TC-021143 (step 2), TC-021146 (step 2), TC-021154, TC-021156, TC-021157, TC-021158, TC-021159, TC-021161, TC-021162, TC-021168, TC-021169, TC-021170, TC-021171, TC-021174, TC-021174 (step 2), TC-021175, TC-021176, TC-021177, TC-021177 (step 2), TC-021178, TC-021182, TC-021184, TC-021185, TC-021187, TC-021188, TC-021189, TC-021190, TC-021192, TC-021193, TC-021198, TC-021199, TC-021200, TC-021201, TC-021204, TC-021204 (step 2), TC-021205, TC-021206, TC-021207, TC-021207 (step 2), TC-021208, TC-021211, TC-021212, TC-021214, TC-021215, TC-021217, TC-021218, TC-021219, TC-021220, TC-021222, TC-021223, TC-021229, TC-021230, TC-021231, TC-021232, TC-021235, TC-021236, TC-021236 (step 2), TC-021237, TC-021238, TC-021239, TC-021239 (step 2), TC-021240, TC-021243, TC-021244, TC-021246, TC-021247, TC-021249, TC-021250, TC-021251, TC-021252, TC-021254, TC-021255, TC-021260, TC-021261, TC-021262, TC-021263, TC-021266, TC-021266 (step 2), TC-021267, TC-021268, TC-021269, TC-021269 (step 2), TC-021270, TC-021273, TC-021274, TC-021276, TC-021277, TC-021279, TC-021280, TC-021281, TC-021282, TC-021284, TC-021285, TC-021290, TC-021291, TC-021292, TC-021293, TC-021296, TC-021297, TC-021297 (step 2), TC-021298, TC-021299, TC-021300, TC-021300 (step 2), TC-021301, TC-021304, TC-021305, TC-021307, TC-021310 (step 2), TC-021311 (step 2), TC-021311 (step 3), TC-021316 (step 2), TC-021320 (step 2), TC-021324 (step 2), TC-021325 (step 2), TC-021325 (step 3), TC-021330 (step 2), TC-021333 (step 2), TC-021335, TC-021336, TC-021337, TC-021337 (step 2), TC-021338, TC-021338 (step 2), TC-021338 (step 3), TC-021339, TC-021340, TC-021341, TC-021341 (step 2), TC-021342, TC-021344, TC-021344 (step 2), TC-021346, TC-021347, TC-021348, TC-021348 (step 2), TC-021349, TC-021349 (step 2), TC-021349 (step 3), TC-021350, TC-021351, TC-021352, TC-021352 (step 2), TC-021353, TC-021354, TC-021354 (step 2), TC-021355, TC-021356, TC-021357, TC-021358, TC-021358 (step 2), TC-021359, TC-021359 (step 2), TC-021359 (step 3), TC-021360, TC-021361, TC-021362, TC-021362 (step 2), TC-021363, TC-021365, TC-021365 (step 2), TC-021366, TC-021367, TC-021368, TC-021369, TC-021369 (step 2), TC-021370, TC-021370 (step 2), TC-021370 (step 3), TC-021371, TC-021372, TC-021373, TC-021373 (step 2), TC-021374, TC-021375, TC-021375 (step 2), TC-021376, TC-021377, TC-021378, TC-021379, TC-021379 (step 2), TC-021380, TC-021380 (step 2), TC-021380 (step 3), TC-021381, TC-021382, TC-021383, TC-021383 (step 2), TC-021384, TC-021385, TC-021385 (step 2), TC-021386, TC-021388 (step 2), TC-021389 (step 2), TC-021393 (step 2), TC-021395 (step 2), TC-021396 (step 2), TC-021400, TC-021401, TC-021401 (step 2), TC-021402, TC-021402 (step 2), TC-021403, TC-021405, TC-021406, TC-021406 (step 2), TC-021407, TC-021407 (step 2), TC-021408, TC-021409, TC-021410, TC-021411, TC-021411 (step 2), TC-021412, TC-021412 (step 2), TC-021413, TC-021414, TC-021415, TC-021416, TC-021416 (step 2), TC-021417, TC-021417 (step 2), TC-021418, TC-021419, TC-021420, TC-021421, TC-021421 (step 2), TC-021422, TC-021422 (step 2), TC-021423, TC-021424</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>9</td><td>TC-021312 (step 2), TC-021314 (step 2), TC-021326 (step 2), TC-021328 (step 2), TC-021339 (step 2), TC-021350 (step 2), TC-021360 (step 2), TC-021371 (step 2), TC-021381 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>9</td><td>TC-021313 (step 2), TC-021315 (step 2), TC-021327 (step 2), TC-021329 (step 2), TC-021340 (step 2), TC-021351 (step 2), TC-021361 (step 2), TC-021372 (step 2), TC-021382 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 15: Local Date and Local Time sent on a transaction that does not carry it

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

15

</td>
<td align="left" valign="top">

**134 test cases · 156 test data files** (118 positive / 16 negative)<br>**DEV status of these test cases:** `pending_sme` 134 · `needs_client_input` 134 · `requires_review` 134<br>**Example:** **TC-021308**<br>**Test case IDs:** TC-021106..TC-021107, TC-021109, TC-021117..TC-021118, TC-021120..TC-021122, TC-021143..TC-021144, TC-021146, TC-021174..TC-021175, TC-021177, TC-021204..TC-021205, TC-021207, TC-021236..TC-021237, TC-021239, TC-021266..TC-021267, TC-021269, TC-021297..TC-021298, TC-021300, TC-021308..TC-021318, TC-021320, TC-021322..TC-021333, TC-021335..TC-021342, TC-021344, TC-021346..TC-021363, TC-021365..TC-021391, TC-021393..TC-021398, TC-021400..TC-021403, TC-021405..TC-021424<br>

<details><summary>All 134 test cases (ID - name)</summary>

• TC-021106 (BR78_TS1_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021107 (BR78_TS1_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021109 (BR78_TS1_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021117 (BR78_TS1_TC24) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021118 (BR78_TS1_TC25) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021120 (BR78_TS1_TC27) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME<br>• TC-021121 (BR78_TS1_TC28) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021122 (BR78_TS1_TC29) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-021143 (BR78_TS2_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021144 (BR78_TS2_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021146 (BR78_TS2_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021174 (BR78_TS3_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-021175 (BR78_TS3_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021177 (BR78_TS3_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021204 (BR78_TS4_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021205 (BR78_TS4_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021207 (BR78_TS4_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021236 (BR78_TS5_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021237 (BR78_TS5_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021239 (BR78_TS5_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021266 (BR78_TS6_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021267 (BR78_TS6_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021269 (BR78_TS6_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021297 (BR78_TS7_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-021298 (BR78_TS7_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-021300 (BR78_TS7_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-021308** (BR78_TS8_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-021309 (BR78_TS8_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021310 (BR78_TS8_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021311 (BR78_TS8_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021312 (BR78_TS8_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021313 (BR78_TS8_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021314 (BR78_TS8_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021315 (BR78_TS8_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021316 (BR78_TS8_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021317 (BR78_TS8_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021318 (BR78_TS8_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021320 (BR78_TS8_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021322 (BR78_TS9_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-021323 (BR78_TS9_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021324 (BR78_TS9_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021325 (BR78_TS9_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021326 (BR78_TS9_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021327 (BR78_TS9_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021328 (BR78_TS9_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021329 (BR78_TS9_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021330 (BR78_TS9_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021331 (BR78_TS9_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021332 (BR78_TS9_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021333 (BR78_TS9_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021335 (BR78_TS10_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-021336 (BR78_TS10_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021337 (BR78_TS10_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-021338 (BR78_TS10_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021339 (BR78_TS10_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-021340 (BR78_TS10_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-021341 (BR78_TS10_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021342 (BR78_TS10_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021344 (BR78_TS10_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021346 (BR78_TS11_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021347 (BR78_TS11_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021348 (BR78_TS11_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021349 (BR78_TS11_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021350 (BR78_TS11_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021351 (BR78_TS11_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021352 (BR78_TS11_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021353 (BR78_TS11_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021354 (BR78_TS11_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021355 (BR78_TS11_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021356 (BR78_TS12_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021357 (BR78_TS12_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021358 (BR78_TS12_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021359 (BR78_TS12_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021360 (BR78_TS12_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021361 (BR78_TS12_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021362 (BR78_TS12_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021363 (BR78_TS12_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021365 (BR78_TS12_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021366 (BR78_TS12_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021367 (BR78_TS13_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021368 (BR78_TS13_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021369 (BR78_TS13_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021370 (BR78_TS13_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021371 (BR78_TS13_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021372 (BR78_TS13_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021373 (BR78_TS13_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021374 (BR78_TS13_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021375 (BR78_TS13_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021376 (BR78_TS13_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021377 (BR78_TS14_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-021378 (BR78_TS14_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-021379 (BR78_TS14_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-021380 (BR78_TS14_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-021381 (BR78_TS14_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-021382 (BR78_TS14_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-021383 (BR78_TS14_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021384 (BR78_TS14_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021385 (BR78_TS14_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-021386 (BR78_TS14_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021387 (BR78_TS15_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-021388 (BR78_TS15_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021389 (BR78_TS15_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021390 (BR78_TS15_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021391 (BR78_TS15_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021393 (BR78_TS15_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021394 (BR78_TS16_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-021395 (BR78_TS16_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021396 (BR78_TS16_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021397 (BR78_TS16_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021398 (BR78_TS16_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021400 (BR78_TS17_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-021401 (BR78_TS17_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021402 (BR78_TS17_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021403 (BR78_TS17_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021405 (BR78_TS18_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021406 (BR78_TS18_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021407 (BR78_TS18_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021408 (BR78_TS18_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021409 (BR78_TS18_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021410 (BR78_TS19_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021411 (BR78_TS19_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021412 (BR78_TS19_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021413 (BR78_TS19_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021414 (BR78_TS19_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021415 (BR78_TS20_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021416 (BR78_TS20_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021417 (BR78_TS20_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021418 (BR78_TS20_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021419 (BR78_TS20_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-021420 (BR78_TS21_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-021421 (BR78_TS21_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-021422 (BR78_TS21_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-021423 (BR78_TS21_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-021424 (BR78_TS21_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-021308** (BR78_TS8_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-021308.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021308.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "059"
      },
      "AccountNumber": "219814696327418458953510",
      "CardDiscretionaryBlockData": "385770511349969798497326776079712105048425950170821",
      "EncryptedPINBlockData": "2E9BE35F69F2EF43439EE63B1E8194D043A3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "213081",
      "ApprovalNumber": "MY3PTM",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4037440424",
      "JobNumber": "6501935778",
      "DriverIdentificationNumber": "2053246497",
      "FleetEmployeeNumber": "9251609362",
      "License": "6325717551",
      "JobID": "429112690041",
      "Department": "415211709992",
      "CustomerData": "290244483612",
      "UserID": "544135511817",
      "VehicleID": "48515261",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "9SEYTIO466ICK6Q9IYR0213E9RL8X67RFBLQKFLQFYSZDG6MMG0TGV8N8JZ3KVBB97152XE4D52ABDL0QEM2O6A65PFGAOYRPDO0D7XQPWVITLMT9GEHTYS8ITY7XBY1XM5JOT1GFDRFE7E554EL0XTYJV1907TRKPV33ZWK72K42W4C1MVA1A8J2ZRK3SKJ6I5FQLCBAAND9O6YLE0O77TG05HRMACNPN0EFM7Q7LAY6UJB1T2J71UW28Y4XMJM6BCPLEZLPRC5W9DX9FN5BIRR587FNR8RNHT1AM99JIGXV1A72RZ0HBTPALTGP70AQJMRLK32F6HVBEEUXYV5T61N66DZ0BGHLGA8K8RM5JCX6CR4NT7GCLFP0LXERLWGKTDN4T33TZM76KE54Q1DC02L7ANOJYOP79MUL9M2XDYBS82MTZRUP7SVB24S74F6PVKU3EYO46OIOK19DCWR6P907LZSJRD77N2K74HL0VG9WMUJ82IU6FNPIG59SGOKBKMC43XWRIR27VBORMCLKQ2FBRLSDCI1LCMAMDQ5ON25MWVOBYMWJQD7IE34PJH6IC6M7ZKLYWE7AI2EW0QQW3G7QQP8KLAIZGKOIDTRHPXRYGT8VNPIPWHYIWGW4424UF5RB7EPJQE8CYQ0QIO099T8FP1H93DNQUYWFNRTNXD49WE6TCRJ0TCBTAC98H7MJ4B2ISVYYQEGFLG14I2PD3JUT243A1Q575KSN6UGDUR5BPXGW3JUC9OVL81KIN0WM2UWQ4DCADXS07VLOVBM722XZQ5H4RATGDQ8ADCSPGBT8MHNH95P681TLYPHIMHY4A9ROBJ9GIDY9T5HLZG07ISE9W3H29D3MBXJA4Z62EF6XC6AO1A20WCIMX3U9EOYUMS3XNU79FSZ86LY60F291Y6IA0C9J0FUZE7BXC0HU55BIHATJG803QBXWCK3F4AXUF88XMQ8U13F7BE9RZZ1BKQ"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-021308.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021308.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 156 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>39</td><td>TC-021117, TC-021118, TC-021121, TC-021122, TC-021308, TC-021309, TC-021310, TC-021311, TC-021312, TC-021313, TC-021314, TC-021315, TC-021316, TC-021317, TC-021318, TC-021320, TC-021322, TC-021323, TC-021324, TC-021325, TC-021326, TC-021327, TC-021328, TC-021329, TC-021330, TC-021331, TC-021332, TC-021333, TC-021387, TC-021388, TC-021389, TC-021390, TC-021391, TC-021393, TC-021394, TC-021395, TC-021396, TC-021397, TC-021398</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>117</td><td>TC-021106 (step 2), TC-021107 (step 2), TC-021109 (step 2), TC-021120, TC-021143 (step 2), TC-021144 (step 2), TC-021146 (step 2), TC-021174 (step 2), TC-021175 (step 2), TC-021177 (step 2), TC-021204 (step 2), TC-021205 (step 2), TC-021207 (step 2), TC-021236 (step 2), TC-021237 (step 2), TC-021239 (step 2), TC-021266 (step 2), TC-021267 (step 2), TC-021269 (step 2), TC-021297 (step 2), TC-021298 (step 2), TC-021300 (step 2), TC-021311 (step 3), TC-021325 (step 3), TC-021335, TC-021336, TC-021337, TC-021338, TC-021338 (step 3), TC-021339, TC-021340, TC-021341, TC-021342, TC-021344, TC-021346, TC-021347, TC-021348, TC-021349, TC-021349 (step 3), TC-021350, TC-021351, TC-021352, TC-021353, TC-021354, TC-021355, TC-021356, TC-021357, TC-021358, TC-021359, TC-021359 (step 3), TC-021360, TC-021361, TC-021362, TC-021363, TC-021365, TC-021366, TC-021367, TC-021368, TC-021369, TC-021370, TC-021370 (step 3), TC-021371, TC-021372, TC-021373, TC-021374, TC-021375, TC-021376, TC-021377, TC-021378, TC-021379, TC-021380, TC-021380 (step 3), TC-021381, TC-021382, TC-021383, TC-021384, TC-021385, TC-021386, TC-021388 (step 2), TC-021389 (step 2), TC-021393 (step 2), TC-021395 (step 2), TC-021396 (step 2), TC-021400, TC-021401, TC-021401 (step 2), TC-021402, TC-021402 (step 2), TC-021403, TC-021405, TC-021406, TC-021406 (step 2), TC-021407, TC-021407 (step 2), TC-021408, TC-021409, TC-021410, TC-021411, TC-021411 (step 2), TC-021412, TC-021412 (step 2), TC-021413, TC-021414, TC-021415, TC-021416, TC-021416 (step 2), TC-021417, TC-021417 (step 2), TC-021418, TC-021419, TC-021420, TC-021421, TC-021421 (step 2), TC-021422, TC-021422 (step 2), TC-021423, TC-021424</td></tr></tbody></table>

</details>

---

## Defect 16: EMV Additional Information must use indicator 001 with EMVYES or EMVNOT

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

16

</td>
<td align="left" valign="top">

**88 test cases · 90 test data files** (74 positive / 14 negative)<br>**DEV status of these test cases:** `pending_sme` 88 · `needs_client_input` 88 · `requires_review` 79<br>**Example:** **TC-021081**<br>**Test case IDs:** TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021118, TC-021121..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153, TC-021308..TC-021318, TC-021320, TC-021322..TC-021333, TC-021387..TC-021391, TC-021393..TC-021398, TC-021425..TC-021431, TC-021433..TC-021434<br>

<details><summary>All 88 test cases (ID - name)</summary>

• **TC-021081** (BR78_TS1_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-021083 (BR78_TS1_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021084 (BR78_TS1_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021085 (BR78_TS1_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021086 (BR78_TS1_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-021088 (BR78_TS1_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021089 (BR78_TS1_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021095 (BR78_TS1_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021096 (BR78_TS1_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021097 (BR78_TS1_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021098 (BR78_TS1_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021099 (BR78_TS1_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-021100 (BR78_TS1_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021104 (BR78_TS1_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021105 (BR78_TS1_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021106 (BR78_TS1_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021107 (BR78_TS1_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021108 (BR78_TS1_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021109 (BR78_TS1_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021110 (BR78_TS1_TC21) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021114 (BR78_TS1_TC22) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021116 (BR78_TS1_TC23) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021117 (BR78_TS1_TC24) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021118 (BR78_TS1_TC25) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021121 (BR78_TS1_TC28) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021122 (BR78_TS1_TC29) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-021123 (BR78_TS2_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-021125 (BR78_TS2_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021126 (BR78_TS2_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021127 (BR78_TS2_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021128 (BR78_TS2_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-021130 (BR78_TS2_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021131 (BR78_TS2_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021136 (BR78_TS2_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021137 (BR78_TS2_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021138 (BR78_TS2_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021139 (BR78_TS2_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021143 (BR78_TS2_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021144 (BR78_TS2_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021145 (BR78_TS2_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021146 (BR78_TS2_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021147 (BR78_TS2_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021151 (BR78_TS2_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021153 (BR78_TS2_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021308 (BR78_TS8_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-021309 (BR78_TS8_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021310 (BR78_TS8_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021311 (BR78_TS8_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021312 (BR78_TS8_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021313 (BR78_TS8_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021314 (BR78_TS8_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021315 (BR78_TS8_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021316 (BR78_TS8_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021317 (BR78_TS8_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021318 (BR78_TS8_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021320 (BR78_TS8_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021322 (BR78_TS9_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-021323 (BR78_TS9_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021324 (BR78_TS9_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021325 (BR78_TS9_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021326 (BR78_TS9_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021327 (BR78_TS9_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021328 (BR78_TS9_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021329 (BR78_TS9_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021330 (BR78_TS9_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021331 (BR78_TS9_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021332 (BR78_TS9_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021333 (BR78_TS9_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021387 (BR78_TS15_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-021388 (BR78_TS15_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021389 (BR78_TS15_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021390 (BR78_TS15_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021391 (BR78_TS15_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021393 (BR78_TS15_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021394 (BR78_TS16_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-021395 (BR78_TS16_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021396 (BR78_TS16_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021397 (BR78_TS16_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021398 (BR78_TS16_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021425 (BR78_TS9_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Product Code contains a character outside its character type (N) → declined<br>• TC-021426 (BR78_TS15_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined<br>• TC-021427 (BR78_TS93_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-021428 (BR78_TS92_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-021429 (BR78_TS106_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined<br>• TC-021430 (BR78_TS15_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-021431 (BR78_TS2_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-021433 (BR78_TS15_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined<br>• TC-021434 (BR78_TS92_TC2) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-011` · Medium

</td>
<td align="left" valign="top">

**Segment 130 carries the EMV Additional Information Section; each repetition has Indicator 001 (EMV table data) and then Information EMVYES or EMVNOT.**<br><br>**Why this is a defect:** 2026-5 marks the indicator, length and information fields as required, lists 001 (EMV table data) as the indicator value, and lists EMVYES and EMVNOT as the EMV table data values sent in a request.<br><br>**Effect:** A missing section, an unknown indicator or an unknown table value cannot be interpreted by the host, so the device's EMV table-data capability is not exercised.<br><br>**Fix:** Send Indicator 001 with EMVYES (device can receive EMV table data) or EMVNOT (it cannot).<br><br>**Review:** ❌ confirmed - With EMV Additional Information Indicator 001 (EMV table data, p.479) the request value must be EMVYES or EMVNOT (Appendix T, p.701, maximum length 6); the DEV sent a 984-character synthesized string (format_synthesis, marked EMV_PROFILE_MISSING), which is not a request value in any program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.271 (12-54)**, 12.20 EMV Request Data Segment: "7 191 EMV Additional Information Indicator 3 R Identifies the type of EMV additional information being transmitted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.479 (13-139)**, 13.2 Element 191 EMV Additional Information Indicator: "Valid Codes/Values: Code Description 001 EMV table data" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=479>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.701 (T-1)**, Appendix T EMV Additional Information Data Layouts: "EMVYES This code indicates that the device is able to receive EMV Table Data. It is only sent in an EMV Transaction request. EMVNOT This code indicates that the device is unable to receive EMV Table Data. It is only sent in an EMV Transaction request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=701>)

</td>
<td align="left" valign="top">

**Worked example - TC-021081** (BR78_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "210811",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"  // ❌ ACTUAL "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP" → ✅ EXPECTED: EMVYES or EMVNOT  [D-EMV-011]
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVAdditionalInformation**<br>• **Actual** = `O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP` ❌<br>• **Expected** = EMVYES or EMVNOT ✅<br><br>**Check by hand:** [TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation` → [PDF p.271](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 90 occurrences of D-EMV-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>0PROVKYLCBD0GO48B2NOJ8GN0CD7PN91MPOI32XAODICQKRRFAU7N160Q1WMG66VS3THM10DVO0N3OUZMGSEB2PJLZRC5KF2WHCYZE7IRZRHTJ8PR6VAIZ139VEEJB5XSRBKDEBW4CZMCNGPEAR0MAAAE7NZX0DX6UK0JKCHBYYX5B7GYQPXENPINPJ0I5QEBL5M44XGZC4XR25IISBA7TJ9HE92NM7CV70FGINBJ0WUHSCDTXMJ6VT7O8ELM30B5K1SJG1VUSDBGHOFDAPYQQ46MY4XA19ERCKQC2MCVD11BCU0QJMMK576I17LX85R481YSZV3SJVDT8KVUCJ9N3I1W5HQJQO0IBJCB2M3KFPD7FZEMZISIGS05EK0ZV7B8CG6RQWG0E0N15HR3J9VCSKKMAIDTCKIOH3LTNRAK25JR4PL2OSOLC4GRXBTHF0Y90F7ELJQLNNSKN8CTNA65GGJX22MVHCS6JZTZLE46NDBSURNGHSWPRRRJYP8ASOU3B2MEMDSYQGKEPJOXRDLEDKCXD9T9LVTWPCTSMTI68JYC9QFJEYYSDRRHAXY2H7C3DC4GZ52UOGHD0OAOUTNERBZI8R3EV08R9J1VQUP0VA3MNO09ZU0YDJC3QU0392TUVWQT09WCX5H9KFO47EPRDCIH2WOIGUT3OH9U927USHFCPSGTQ93N504BLT9PX4KZORMRT5FZFSD8U9TY9MVYQL01CM12AUQP9AQWE6YQPRJ8HAZCYTQYVW4TWKL4YRJ1LW6R4C1TI774G9O2DARSTOYP2D1WT2ZCGZUAGCPXFBZC28I4DEPSVGAFFM1ULRPU9PQUHTBX3S43I7L8VBXYLTOHL86TVPZ7XBYMQQ2BBEZJ2IRTF5RBW0P6IDYW0SEBOWAD0YFA2W2SWIEA38ST77115V1ZWLDKYM23L9LWBXYTARINDVFQAWWIYPM62MC1JL2ZTE2ECVIP32QAY5IQRW5</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021327</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>2NGY9BNXDLJ7G67LBWH6GG7JKYGBY25YBD436FSE7QLWY3ZDIKAZCK62CUL33MBGUB2AYQF2Y3Y670DGKHR5SA5DPMZN6MR2XSGYBUQZYLAH2BLZ8W1N85EFRP810T6YO2H17FUKXCZQ7USSULPFQ23KXVE80ZH8TMHDWXO3WLMO94D2O1I1LXE1LS939ZTD9TRUVUUITX29C08NFS5Y8DZTT0PINDRMOQIHLZPZM71WDE7DLE7RPXVJPG6NPPR6DE4KW1XJBNLE9FIXOLROPCQAF9OQ556ZZBXD2XF4IQCXASLJTGWNMJZ0SQQJ4L2JBFV2KXLURU04FABSL61QSS5K73NBGAOLZRQPD75JT6DYFPZWHJ6Y9CYDL0EFVW63SHRVV6UAY1SA5NLFNQBUQSBNB8I14TB3KZUSFA94KKM6B5WL3K0VI1Q2ZB5WPZ7BW47D3JR9STJ379YE7YOJIQERSI8B9VFSKB7NS2HG2WRDKKQH0P4G6EP1GW5XZWS41Z4P0IM8KAZ1ML7EU7WO6OGKGDLLBIISZY4OMQF1TG73ERD8TU6V23IULC0L5G35Y042B1F6CTP3BCY7SYQY00ZVA8J3EPREQH83L5QG48BJSE50PGTC4ZYS2T9QADIOM77IS9BWI2MNXD3P9GIP34GB8MXHH4FQPASNDKAT0TAAC0QVNXQE6030D49Q463F8268X6RJE4XXTWH6EBWZRUA20MXJL9T7OZGUVI9HSKNHB3OP45BJL49J61V2L7ZKJQDR7B1MHW3PMV4848ISCITBAIN3C2TYS38XNYIDD1MB4WYPJF2IS896QOBRJZK9ZWD1ZSVXO2N5GL83FYD831VNP4OH8RUE59LNTPLLHNEMF1WORAY2MGKGNAYJ2HH1XGD54UJ24YRQ9HHVXCUEACDY2ZGYSZSCE4DVFF5L1SLROF1BGCDRZMBYSK81UJH459P8XE1BUY67VOMEGEDBEIMU</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021329</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>3C1COKMHVHORYA6ELERCKTYZLG1WK92S4B1YWT2DE7SXBB2US70EMTK5YJAKBJD4D03KXWAUN0EZNN4SXISDDWNISK1ESQCHARKPXQBASOVCEEER1P7TURHAGZON1V5C1Z9MY7L386JNSPY5XWC8IBJ7FCVT6D8XB9ITPDX46X6SH57LV22JQI7IHRP1T9EJC71OGXFGW6TP7GNYDUDK7R92FGCITIPNAAG06VVQ3V98TAY0X36GDLFFU3CRJOWAE2DUXXOCZ70A87ZKLNZ1YELG25AVTQ5NM1N2U46NSZYD7J1H2ASKDJ7C9VRBZESC4RRGCCNCEWTQ5FDTX9RTK19MSYAJH01XN1POUBG0NRJCNTCI4GO1MIVED2AZR0XGTKMDPDY3AY9HYN5IJP5DAFJVGKKFQZ23SBQBXBBACDZZUBTM5RJ3UYRPJGH2HH0WC5C7LFCGMXXKYNKAI0RH19XRO54LJV7IEBFQIDX4KTHIODCDQ1549AX21KU4Y312K6RQ0VP8KRDUNRPDDGGYK01AY3QKUBLSU2AJLZ8BWO45VLN5NB85Q58C2KG1KLJ2JKG7AAIH7SD2ED79KFFB5PBG7ZJJ0KXTKDZR2BAAG34LS79NVY2WYOLO0IT1LDRIZQ5ZEMK26LS8ANY19LZB9HVMWO7GRCAV1ADNIIA02QPA8N03KSQI474LYINCMHR2TE811CQP1WHU3UEZ15J37TKASIUG6M4B40ZWEGIWX5KM9EFQGVSPA8BJWDAABIXJR8TZS8HH00N0PVI0PZ77GJLWFO6UDU7M0XSZIBQBCD8L8V69VHKOJN31SIXG34FLDNJ1Q7BKC3PN2HW72LZ2TSLZLEVAMCUGXFC8EUIVQLFVY2KRAOELWMAWTTZSGSO0WQBX7V5DGAGYJBDVNXIPUBEYQC7ED1GPUIQV1LDZG1MT16NM6C1QKUIVYTE66TXF1P0700SC3QFSFHVXWPPPT8RR</code></td><td>EMVYES or EMVNOT</td><td>14</td><td>TC-021123, TC-021125, TC-021126, TC-021127, TC-021128, TC-021130, TC-021131, TC-021136, TC-021137, TC-021138, TC-021139, TC-021151, TC-021153, TC-021431</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>3CY8H1Z2VJQ7W0JY8W7AF09ITYFWDNEKK9GUIV3213CVO9C4CQ4T4XX6YSF0W2ZAJ47UDPPYZ3F9VB9AYOC747D4HJKFDC6YOKKZYDLP8YM0YY9PA3355Q3J2SMFOQF5NL8AAH1UEZZZYKOU78UU58H5R8T0L658LHLHAKWK0FLK7JZFIIPGSU4EQQLZWKU001EOXSW4G2FJ5Q0SUEFTDHFCW66FAFRCOXM4A6TDR60R6KJ3K3YKRWYN0GLVNXZ3M28OUQI2VYTZGF7E9I4P6CXRLT2UBBGKF0LS7P9LY237M7R49JAAR9U1PDLAOTIOOPFQR01G8LWU5U3JZ8DPKUUIB1PFU1R8DVMBWR2YT6R5PC8DEVIADBZC0ZCKSHEERXX2G8A9G04YE5CC3HLMXX14CGM0B8M7GT758HHDW6DFY0ES295K46D7ML39D2INMED9MQUQ821ZZ66SAXVZAHJ076F6EJC3JN3NQHGD6KUDX3IDMFB68HS7KUUV1FCL35E9P664NJOQSA6DKI8Y3CLXMZ5DP9I0A4MV45RBBRB6WDQC15NR93FUSWBZNOFL4MGN3VE0408QZ1NXJC8L0BZOZNXRCZZRPD8IC4IA3VJJ8HTAHDP6MLT6Z3EYJBUZRCZ2Q1ZADPBFCAKM9C21TR7LPOSN107UGJY7OP6WCSG6G3NMAWXE0BF2WUV4Q5BOJE4FMODGZLNG8EBCV8EQB9TDBH1GQM32YXWXQANB09R5D03TNZFXRJW1I0W4BOBXSNSU52O5798J8QMQWGE7ZMP6L6B3FVJFUWXMYX9E5ZWYUJ5LXZADV0O7A7M0ESD2ZU62UYYG69095K83TYDZUB8189J90Y1OLBKAOGXMHS00CV304U0BPBEV3RWUO3O70PBOB9NF2VC69GTUBJATJS3D0L7FZGQ8VZ8HPZH60RTSEC13DLIMEUDFRMEV1I87CSST4Z43FL95E7DGYBLQT56R</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021331</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>4AIS7HDHDT2POOKO2JRJIUSTUX305CGCIJTOFDP2QARG2T8DEFG41T63TMP72XX10TU5ROT0IHKMLZRJGGUAOUSI4KBKLPSP5PQC13AMBFFYGADWIA5MQBTFYJQT62CF7MMQ1ZHI7WPDCF4PVC0AR7GD6ZEVWPIWGWJ1LOCR1SSU4ME59CRQSNGEFA9H8IZ0CPDZVUMDAQXREM81KIHK16YLIZUT3W25HCIJOT1JRNKHM49VAFWC6SHI1X77T83SC0E3YA6RCJFK9JAVQ9N15B2G80KHNC3T9I31FUN7TTKMDM3EHSBAQP135BWPOO6NK62ECOJ97ILRQ1HZ4M8WNN3TBX9N4YHC9X1VHH4YKJP70WMZKL4PU9X9FDETCU1OJK0K7SG34W3R3XJM1VLYQ3SEHN8MJ0XPF99RR8D0LC23IKVG6MNV2NCNDMTPW11LS0TYG0E4M06XLAP2X0Y7X3KC5M690NUJNJJNHFK0ZUVG9HRT3UW2LWJQY0MND6WIUFUKX5WY9BCBB25CUU5VGL07Z8PBM21BTUMI1VGSA0KJFVT7BTL117CX4P0Q5KKUUXF4P4J905EDV6BHYVFV4W3V9GH7KQ0BHKGABYBE6XIFYGEI73BR97QJOGRLZKK1JVMBRAEL7CCG8LQ2EDNCK5Y3NW0SN296ZNDKORXVZ0GAQ21LT1R22V9QPQ4QUBEPEMAW2SUGCVVO5IA7AOQO26OPXRRDHC574V7XA1V1SKAWLYVNRRMFEF3YPCOZEYFYWLIHNN0YOK3CJG7NA2K7XSCD7O7KTH6J3EWNM1OII47OJA5MM0IQ9Y3DCW6KK5RVQRAH9W4Z3WNG716AVBVJ67SGCOP2LPBT4R10ELW479NCDWZF1HWLAK94WI64XH3D476YBBGIMXE561D90NCPJA3CAEB0NLBKNJS0RO53OOTCEMOXX5NSAB2HJXJ5X2MO2NYBQFL7CBOYF5ZJ8I87ZSW6</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021320</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>4OF3Z42K5MJWRGKDHR609WQKBK6TB9RISQ71DDC8T9IKY3FOW506UWFS1ARJUY0D677YQSX5WYRGJU7IQM8AWMG104YTM9U62QUP4CEKXM1CNDGGQ2CQX81CVZN5EP9E18VP33PXVSHH6U08V5LMMLCG79PVR1VECLYBE8G0PO6S3O7EQ839JVU08E8ZD64WB1PBEDYIJEPDNM5Y7J3LI3GGVKHP5B7W0VRBCPRCVEWKSPFK0L1THYBQ7BGBMZDV5SLJHNTK8UD60QGDBMJWB3CQ3CPYBMUGOKGCS1EDFMJRYJ2YWPGA6FOB49DZISLC68LSK05J620SXHPAWBTB68J85H5SDRK19Q3PLTQJRTM5UZS5BUP1Z0XSLL4V6UMVI5XWO8RNAVFVCBH4486H18HNNDTMOTKO9WES3WVC25YYX649WGOTMQLR8N2B3FVNBVXJPC655GR1ZJTHN81Z52VKVB4GLH7JRWO4PKVDBF782JYBYDPL6ABG1NRP8LD2LOGTX3OOGLFKMFJAWYP3WX0YXZVBWS94AJIP2AKQZKP79PG8JKB209Q8619OEA51TALYOBTK7X1BQCLGMH7X303TJDXHBS8U6KCD68ACW5GLPLYCOB7Z1QQXUW2IZP5U9G65UCWKWJ0WS0VL6D4PYO8ZO7KBQSVYWJUBVVZIZVGZYZD13DKXW6LNROERR2WAUK63UU1KA5O6APOWZOYQ0KRFZULK3QXBLDC20LM2I1GY5EPPQBJADK51PCNRRVN5VXCUEEFEU9YYF2ANCYD3X6NFOSYSSA5GIUUCOREVA0DOBC1QK208L69PVZFHG2Z1B3NQYG5YYZRRPZFGXLBZZ1IUGSIX9B45OU445W45KJ1NL8QDKPT79EW1Q1WB7NOCK02R7CRPMDKVW22GX0KF6I5ZODBQJ9UUKMSFKDD67BDEN9WLD60NK1S3KNU9LJMZ68JS79UPOJVNMI69FKXKA8FT</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021397</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>56HMS8QPVL96K3HHJC66ARRBCC7BUK823AFGL1ZZ37NYEMJ2I0LKVG7ZAX1D5WZOJ9C7KUBMY6DFULK3SSBV6ODYSQ31JK2945DYKVIDK7RGGVPEHPZ4CURBO9N3JST4SLM9DHOEFF88F7DBQ9JFW8NOSZ5F0UGJE43VSOTMNMENWGD00NMO2J4O6OXN1E0QXOA92F13YHWJQH5V5KR0LT80PAGJ8PCKLD2KW3TSGKAQ8GL36XEJ30OVG24GB59Y0L9PPL838CXZMNZRZV2J371DXFSJUD1Z7TFCHD8AB2GBLZK9N0OXE7AS39RD1KT97A4ZYBJJ2HJC9BM9OEG3JRXEA481EP1BRIFIH2FAASEMY3H3Z0KQ7F47BHH8RBRYAIPSAE0TMFIWF974WNNDITJBC8X7CNKSBB0DG0J26AK2LW1VJGXI2DKD1AEHTD6KOSZI5WD3FW3W5IE88F9XUIML4YEDDV8Y29V11YDWEAZNBDBDYYD9V3JIRSO5MWD8V5907P1Z3SEF1BZUJWJZ65E0PI3CDN33BSDWSOFFCTNBWG73G1UQ2M66JC8C4U72SYZ50DPSK7D5401686T2HTL7XLJ1HZXJEFTPM2B35Q0G4ZQDNY1QLZYCEH46LSND61TGOTRQ6UVZDRIIO7IEW8CV57Q2L011KCA925C832GIUOE68J5OGA4W4DNQPVOPDTXNED1JN30CTD99RZV46C8YZ5DXU6ONRE5FY44FSMGIT4EO14OFGI1D92561UFBA6PJ0O2B3UD9W51ZZJPOJLIK0GYCEZHW7XWOS6QP7GNSYI2OJAWRFXFLBJL6J9DC06XH4I378QRQH1NPN15CZVJF52ZTCF5QU33L1Z2ILEBCRQYYT329Q3V3CC8LDMMDFHH2ISO0P5OLHB3YH81718Y8I5Y6P4GVLNTEAQZP5AICL4MEZ9CEYZV837FS2G97MWW2HLTJIPQ019R477AG3JK3</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021429</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>6BGTJUN58O9YA1TIX1WNMRKMYCY4L67DD7QUVNFJE6OJYJIY5AEXAQO3A1V5CSNI19TZUIK6O6VK5JK0GRAI5T5BRD3ZVNB5574WBJHA0SELK3NB086HKQMDR9GW20GMKTNS53CA66GR1OYRG34BVLK78BU147D65OIAVL6OTML46G9RBARJ505ZJ4F4WQ3E8IOWKIANAANWC8HEED3ZVKI9O7D92K5E7LHAQO913USLUZC9Q7IMZBBO5DUE1RR67QP6WE9GJIFSGI7D6QM7VFVDT6DVO1N9MIUXS0K3JG91UWGRRXNVZHNLWOETDD4S7NC9GMAZOEODC13GDQL874JHIHIRT2Z46S5OO2DHPTRIEG6Q7WFOOGLDB00O0QS0BXVLR3CJMUPYE74BGIUT3YSPGZCTK86Z0RH170IGDCZHF9NJE4LXAJN8Q7TUGF701CLM5YC3C3IZENLHRTW1CVD6C74HZRFS0IOKZ946194TYK2DFRFA3FJIUFU1U8WFK32E7HBNUCC98CQTDN66GY17L5OQUZAU5MOF8NECJSQRUFU5P6LP28GPEKN6IBYBQ2UDMLI9L7ICIYBPQDBINYSSQZ6YVPCNY2AVWHXVZPYAVQM5WDYK8XRYPOS13RWK7VYWKJDS08FDBJJLX2FN8QT8X0XRR96740X8OY1SCYJACBDGLEIO8GSB75WAGAS301Y4ZWUK49BYQQP0MQRIEI8ALL5KZ49AOIBQLHPDT8QNICRZDE5F2R7N1VKQWWY8TB7OOP80DHPXGD1AEEHY1ZXFF4J2ZRD2BFAC6ZR8B27SO8B27W5K7UC6KDLSJ2S4E85D8P3K2ODGTJJDL3NK49N7HCFTBV1MGTBIMJFJGKVQ4BKUA4P2U1B796YWQJMZYO7BHKTHMUEDHJOFRHX6NK0CTWK6JELTB44BS6F0S3RJN4FHCH5EMTHTKS2VP94OLA4KAUT3ULV3R8XZXPFKI63S</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021324</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>7PQRQ193SV8VAKML4P77UQPROVD3ESWICU5ZMZPFY2ITY6F4GA3QOSXM7FP3K9K65WLNMKRNBBCN4NB9QL4XC7IWORPK9ZVE3NEHPONC3AVH2PO0GS09MM0LHUI8QIB1WRN3U4YQUCVU7U9Q05C5VU7K71E0Q1CKDVVIJDATPQU2PMSE38M1FH8AY47KDEAGB3PBP40T190103MS42E5TBUWPDI61AUNAO03IK6Y0TLQHBMPWY5ZBSV6YGK9Z6WE9YQAUW9E8DS3HG2WFZJ52NVYD4N3RZHC7CJQ9UWDIVX6VQ9FMD9DEFVM4UKH0IY3L25WVGS218G7XT3IBSH91NGC4VA28MU97SP4Z6YPOEDLGCH02X8UJQ3AWGPS2T88BM6Y0BC8WAV0P9GEE0BWGUI82LRCN042P1VAIJZIN5S2AS9CX1HEOAAAL6NUFD9YIGKW2NKKBPR1748MSWENCLT0XKSVJ1G3Y1DACIQYFPMYW3B6YTITBIO1KFDCHI9ZTGHE0U7EVUBVGTJB5RWFYUHPZZ39LPWJGNVVJ0YIM5F5BBQ3T18FCU15665AXTSC1L6EFLRTMJT5JIZOBZEA56F8ZX2T9WTYV3Q6Z0HT1QCLG5NJ8QY00XKH607UHB5V1S1124AVLN9LI5HS96YLRI7K6NDD6C6RT38BMTC59N122ZJJM3GAMKLTAEMBSMRM8DE8OGIQN9Q9VWCDRIA7AW5WTUION2HFMTLGC0X3EDY6E7X8PH7QJUFIJ6H4OFHAD3HE8W1EMWCL1EGT5SD7JUT72Z2CZGAD4ACJ5J9FDMCWU6HAJ2Y4S0TPV7298CJUZCZHNYW6OVYCWR4NPDA27O5GIGV4OTPMYKQNH5D2JUMNT37U7ICJ32XLA0ZH9AHTQ6MB7ZAJMVZ54Y5ZEH8O31PBM6RTNURKD17RPIHEQZVZSQC39RDHJKNZEUGVCC7HVU7SA9N8ORZS5Q4C9IQEDGFE</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021388</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>7SUBLTLWKECQD7XR2EAVGOD6WLCIM4WE3W8AX6Q59FNMHA2LDNUA9VH12QB6F705M1GNZ1CL9NBC1EP1P8Y7XV9EAETTRSJIU9QI3PQYUCX3TXB9193GIDEYAUMCBB6J9TKGTMOJX0BKJMIEPCPY2UC6OOPKGLZRV436K1AB9O7DNMKJ2M7TH06CZOBD1Y70KB65VFY0SD41E0B7EY08NFBS1CMMU536JNPGYOM1PUC2BQJBC1CZRHMBJZOL1NBGZG7JYX6TYLCXP7EUF0F0V07DY4LGCDKIMV3E6THRXDNKPGC5PKWU34133QXCFKUVK2PLE0CR13RK9QNWG8ED7FA5MHG13WYSUB7UZV10QA2OCMSOIJO5T5BXFFDTIFASDR8W56GL72MSYPM64B426BUMAFZ9AUJQ1077F3M9GCEUZRAUKNZ9C0L5OPDEH6LTISWHSR63EUCSFPRS0LGPPC0O79VGLXI3DW622TGUDEANCB058A8K9RVQOECD69QDFIDD9CZAGXACN6FJSFGMXO8K2K2C6DHEJTQ7UCLKXQTVYA68D37S9PQ4YSVEJQZGKJ2ZU7FL3CLBUNGCC2XB83JCRCFBDE2FOWM2B4URT1O7B6S5AH0OSI1W7D78LKV1TFDW90KGZ9NZZBXCAI9H5CUKLHQKG755I5DXM0PDK69DYTXK4A63LRB36JU1V67G9ETZO82IQPADOEEUZWHBS5D6ZY8JQCQ8SIS2SKI2UKSUUQ4EIHZGUKQVC8RADP1P3VXP7AMQJWDRPYI957AAGV4WBKCKOZI5LNAWK8MEDDDYXSVYRPNRQF9KT74WIPSB0ZMNJZWQTC7T7BYLFA4ST88LISM4A47OOXVCL78CB0Q4QR9EY17BP6IFH8SBB7RGUX7BJTFL0BQMDNE6BYSVHU9QEY029H1F0XX8J3IVML866JB31W7RGJDGGONEU2IMMCHCXMLAJHM6AQ04CCOLN2JN</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021146</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>9RCFKFTP1Y6FOKY5BYKJOCPA5AJRM15PDQ3MUE7BRWE3LV7D2ZIF0F78T5ELYTCI44M07BYMJ09734VN6CK6VVBB2B4W0FLKIPSBKUMM6489ZL2HJ3YOL5W933OL5D1PSHO8S43MVKEUCGRRR5UP1LRGFF66LUUH195VOOU0QGNK6QNDCM1IV7H5XYUGS03L03XS7XUEHDLYWCK13ASXFPABA64L2ZK41ZGZT4Z719I6IEXZN9J43FLQCDF5LV6C7KZC9FMVZ2PA4FMITJNG75QI4URE0GZ3LQAJVJFHY3KENA5N96UK2300B0HOVFHJ4Y3LZNQIO7IIOEKJWZHUWJ81H9RZM88OIX42YBT12FOK1PL5UUWMND46BMW39KK44LWJDQ2CJ22SE798E8T5GJKEQ3E9GVE5702CBBE6UKSNRZ5UMYQB1ASEIR7A42MOVK2FDE8JRNQGGYLHXFB0YP7XPGZD5Z4DBYLX0PD02GGI1XNEWNM1537KDZ8FEJ4ZUS9EHUAVK57W6SQ044VJQQS44LE5GCXLD5XBI63KS53T6AUJG77DNXHA1ZNXNTUUWIDU7TNO9Y0QNWYCTAFE5LKH8HDF92S9MSUUXBFURXD211ZWRB7NLQ58FIL0FSVI20E65V4XHIXII2YINXG7AYBCTQEX2ISHOE1KAAT57PBOPBTFM9FSZ3ILNFOCB4LQVSZ7M9EF179D90VCL4HRAQ7CMY8NR41IIHOS1UROUEH1RIU80ORRDR6ZVEGWD2TX1339KH7RA5CDPRTZDX56FMM9ZA4WQJNIG7P0D7N81T1HVTSH8K5Q4VJFXEB6W6EULHGY4MC3TRFOVIO1MEFOBRAA992UIEKDQT9BFAA3UKH6ZMIPQYTJCD2KO8EMVPC9GOUWC5V0OC6PBRJ5AY5DL0X3PZGUANTZQ44XTKUN6GZEE7Q4CTZ3QVB8SZUY2WUK36176CXPSLVDWE8W9I04TFD4</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021393</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>9SEYTIO466ICK6Q9IYR0213E9RL8X67RFBLQKFLQFYSZDG6MMG0TGV8N8JZ3KVBB97152XE4D52ABDL0QEM2O6A65PFGAOYRPDO0D7XQPWVITLMT9GEHTYS8ITY7XBY1XM5JOT1GFDRFE7E554EL0XTYJV1907TRKPV33ZWK72K42W4C1MVA1A8J2ZRK3SKJ6I5FQLCBAAND9O6YLE0O77TG05HRMACNPN0EFM7Q7LAY6UJB1T2J71UW28Y4XMJM6BCPLEZLPRC5W9DX9FN5BIRR587FNR8RNHT1AM99JIGXV1A72RZ0HBTPALTGP70AQJMRLK32F6HVBEEUXYV5T61N66DZ0BGHLGA8K8RM5JCX6CR4NT7GCLFP0LXERLWGKTDN4T33TZM76KE54Q1DC02L7ANOJYOP79MUL9M2XDYBS82MTZRUP7SVB24S74F6PVKU3EYO46OIOK19DCWR6P907LZSJRD77N2K74HL0VG9WMUJ82IU6FNPIG59SGOKBKMC43XWRIR27VBORMCLKQ2FBRLSDCI1LCMAMDQ5ON25MWVOBYMWJQD7IE34PJH6IC6M7ZKLYWE7AI2EW0QQW3G7QQP8KLAIZGKOIDTRHPXRYGT8VNPIPWHYIWGW4424UF5RB7EPJQE8CYQ0QIO099T8FP1H93DNQUYWFNRTNXD49WE6TCRJ0TCBTAC98H7MJ4B2ISVYYQEGFLG14I2PD3JUT243A1Q575KSN6UGDUR5BPXGW3JUC9OVL81KIN0WM2UWQ4DCADXS07VLOVBM722XZQ5H4RATGDQ8ADCSPGBT8MHNH95P681TLYPHIMHY4A9ROBJ9GIDY9T5HLZG07ISE9W3H29D3MBXJA4Z62EF6XC6AO1A20WCIMX3U9EOYUMS3XNU79FSZ86LY60F291Y6IA0C9J0FUZE7BXC0HU55BIHATJG803QBXWCK3F4AXUF88XMQ8U13F7BE9RZZ1BKQ</code></td><td>EMVYES or EMVNOT</td><td>3</td><td>TC-021308, TC-021309, TC-021318</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>AF0DLR1NJ4DYV2JF44N1UW81477247E9E05MKM5G8Q9OAML9PWGLV0E3DU74F2CC8MQPY5XPXDVWRS38DKF8XYM2FJEKSPFCP5NWJIW4XXMLWJX4SGW1N2M950U2FC212WJOGGJQ92FGEVKF0LP1GF71BSHW2L256O8YU77CXO57EDBPIN9YJ6ZCAKGMKXDU23T8V30A71USM4MEB1SOI67LHRTQON2Y5S195T0PEPZRTZS8H40GHWGA1N5LMFVZC2B68EHSLDJ04OFMUKCXAZEQUC92R9RIFPZIC7JOE6CW9G1GMASY9C24P390UBMMNMGBVDBOZCC8EL1NFF14JZ73JKYBCOYECDVQLVCW7BPFE5OP8C37ASCCDU8K0PXH17F0DQ2C2DWRTXLDAA270WRMOP625EOACID0SULSQV7P8ULLO7MI3D5RBZ5MSRXOHDNVITNXOAQ20YLZ1B9U1BLVXS5GV4WZAMGR1DBIJIVKLHKDRFD9DPZ2BDIEZTY8FB54A6X2C8WA55N2E0IT3YRMWVF84S52KNDSCZCAAAR39OAR5H9I8D4YZWLQJXBQ8UHWNIEDEUVXIMSZ2DC2PEDE04IT99TIR9DNSQX1BKNQGSZP5HKX49MABSPFJRQ9YERHU2OTTKYWC1N5T8L3KA1QLFP9VCE6HFGAFPB6NKNWHGTK2M9SYXIRZH48LHM7TR6T7HXW5LA017T6ATEZ0DHYLBKZQMH450VM7NCM56R44BWZ5O050CPWRVT98RU46R8PS5QCM9M0GMVLFCFHQX4XGV63UZWWML71CIWC5DY0SHUXGGIOI4IUVRUW9226C1S6D09YTKY1Q77EL4LBSCWIAI00D5USOLEWASDFLAXDTPOBLBGDN00OCSFM4A3XO8XELLM9VLPWFV2IYYV094X3VK51Y1DKVJS7A23IPYPD08XP9GQAHCUHK1CCL3JWS37G726R4V6VJHT2LY8K7PRL</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021328</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>AKSM1LVDV1YGHVFB8TSSQS6ZWUD1AQJLNSFHLYPKIFFG923YK79MH5GIELB2TQX4G9R8QLVZEAF5QUCNBKAOI6ZC2LCK80IUP64CCQY52ZNCSV5I2YEOKVUVGJ7K11Q14CSCQGAVYIZD77V40IZVVJEN1EM0KBY2KI1VCP44VCHMEBU3LQ06PAH77DRHS7PUT1TIP0NT8NCFM7HWN5NJM8Y9M7R8BNVD3EUMDRSSP1UL2884PPGYW98SA4R9YADPLI1UVMHFHH2OKAKGN1B6E9E2WI0EBYZNQG6CMXIX1CBJBL2TUCH2Y9AM38OI1W7D6W38MSFD3148LB43Q2SA2KWKP84V9FL0WFD0MT12R5KJJMJGM54MKB8QNIHJ8W8KKPKB8WF0T9ZH2JQXLSR2COTIJZ1FU4Q3WXE3CLMEY2J9TABTDH190XH0R4R3MLA5XS1HXPSBJG0AQDWJNLDURG5BASBEFW0NRBB4Q6PL7VAV4MJTQDHQ9MSFIUAD4HE3F0G5B3ANHV0UE5T7A84W5R1UAHIY45DMTQJT507KQGN3W12907E9QCWEACW3QRCGBJQU7PGR4KVORNTRTZYUM1BRTGK81G1XCH49KHEVKJUY5W35NUUWYLE40609SUXS0BEUNOOC5P7H9V9QBI788150X4PRELPA7F3I0OVLWZ65JA734DEK00QW42ZKOZSJW59C1QLRFEFULRH25OITOH0JD07XGFJP02D1KNLNAMGWJRUKHQ5VVUD2DBP0DDU6L7D4BIS3NIGKFUNCXJU536M1LETAYGHOA74Q1J9UMZPHKPMH2DH43Y6MAMS82K459T8XQ43P7QWVX8AHMI7UPN0NAB2NR3V2QT2C2RYOZT58C4ZVB608T1ETUA12TABKPLYIQQIJI85KWNHVKKRHBZ5WSNBU146ZYFTY491XMGDFEZEU4E0TI6AM0MIV5O24U3GDM0HB9JBVU9J3JFLIN6X4</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021145 (step 2)</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>B53K30JA94MYS3FU2RXSJOU9V0Z9QJ0CR915DQ3YKXBQFKY2EKRFB9E0FYAS2GN5MADUOSKJ1AG6C7H5RO0U5NO7R66BR4SJFPE974I6TTA93JP041ALELQ53J0S08TLSDZDAMI296FAEY1UGYRD7NR8B9RMGSBI7RAOUM0ZB0GKB82K1DX5DQ9L7SCB9S25CX0UEBZ2I3GLDAGHQ32A38W02JLY1R6Y2LPHJSJ3NKHC7HRUBP8JFXCFCAKYR4F7DB5C71E8XXXQ65UBBSCKE1CW3NMCQ1S3OB5RIX18265U4JP7XKOK9BL21AVH94D6FAW4QDVXL90J1IPIXNBZV0W7MJ5TQJWCS0QWIXEGR438SZLOIQ1K37GCAMH8QEW5AE6V09GGWKLE9KXNT09Q1MMUD2TOBFHPD4YNL11IMTQPGD2REDQ9079FQ7RD00YR9S5ZPXEGPTJLYCVRB1XLPPYULFLS7TSJCD4L0Z9M6K4FJ1J2HFOZWF6M3DQDL7BKG087E9VC3BKXNNILOD1EW0HI62KBOZ5A12FRRSAHNPPIHMHAO9IM37ELT4JAB44KN6311PTDOPTDR8KMED3L3F7PKH06QXR04C8O53BCHC8S3JG850EF5XUC1EPK7EQ55CTJJ18ILXVSKGV80QO92N5N5EP3EUI72WBI8O6LC9O2R7WJKY1TWIO9SE37M8AX880ANVAC5XGHU1YM7GP3HZAQ3DQA0ZNLCA4VNCP8RZRM80GKDLEDV6CXIA5S4XKDYQOP077IC5K33H9AYORBV2IKX3K3PY989S9CH3HT5G39AVW8GRP7Z4M8YYOXHLATXSV85QKLTOJ7P6MJRRMHNKJ8K1XIAN9VSUMVSK9TKBPDDRLLA2NQNQL3DUC11KJIWM6EV6Y8PP7HNOUJAUIEOMATOITKT8T2YLZZCYI9TB9I6E6FLDFROVXLP8GBL6JWZIZJ7QO66DNSRRRXRWDZ5FHB</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021108 (step 2)</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BE07EAAXTDWQ5HS2W7UJMSBV6AY7SR1AE47Z3CTHPO2ZY81BT0H1O7J7122XCMP7EAR4OZWFUGFA5RBC91QR8OQX0BN96SXTZQH9PS6DAXAP0PLX3F4SS3PKFSRUCVFW97FZ7MP8FO2SPVVM055TPCY6SLL7SYA27BPLNCNJUJ2HB8QJMKG3I35QDQPLBU9JZD96D3B6U8S5AKH26TGFKT8VIY1EZTIL0ZUWCJX5DOV7BDUNVLGXPC78GY5Z7B3VILHFKYCARXBAJ1GNPAM4LHW5HZM41S5P5DHEUMQME68V2JBKHI884TQW8V21AABFH9GNCSAL80XOY9I6APG2JIFQKY0DGRBZBYE1BC9F43968NHHU6VNDB2NNVV624PRL32IF2FLVSA81KUXX6HZFMRKS50VSP89J6VML9AVWB6YEEZHAN3NAJULPRQ62MT0A5DUCWEPRV688TQB4INIM4URDEQSNWFCYX1AE1ICOY7FSGMS7R3BMCX1BY5Q76M9K7ZHW43KHPSVKDGI6JIVAGHBKITPECIK5N9IP1YAZVLQJR2ELQGVV80S6O0RIBETV0ZPW2VW1MAB7I89GGEP3641ZX1P0L2IH40FCOGUYAQX5GXB4KZL04VQJAC8CBOB64WUHH854U196LTRWASHV76EYAWI3D9XR7F0EPLLEFE9H2A56ACVQ112V8AJGAOYI0GXJ5GKOUL57D6O2P9GPAGY5HM04ZUZANE95WN4KKPSDCOA4HW31OBGFH3LH2UNO5J1OEP1QDSA2JMK9U81XVX7MRSFW4VZDPGS9DQFYZ1CTMEQB4UM4Y1XN41ZS3S30H12HZEN95FN8B6UPE8NKXQTYF6YUB5LJBE1IAQ4CDXYISGC9PUVDSLMOHM2KZKW07ZPGBPA7LGL3AWJPVL35SM557P9HIV4PAB4H78QTS7NKZQAWTP6BUT9XCB4BQ7IBSWWADKZXAPTEB402G1WCF06</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021310</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BP4XERG049VC6QLBRFW50138111ODHTSX5W4NT7Q04MP7BZKPVHTAY57YCOKOLSR2N60NRX7O8ZJ83ZGNBQPEVTTFDNXWR94L9BEWCIWY8ZFWNWDG9SFB0OH9ZCSHNGMFEJ6L5W63U9OKIA6Z0N97GA7OD7PCEI8GUKYBHAY37GAUFJG51268P95QZSDRV8YCF080PNNH3RY6UCII81O11Z7WI52L7AW0FOB1MJ16AMFEOMH1OXNZOM2NSM07S2OB7LUGMH1ITQ4M990TQ46G4A7W8VH9XR1WIWPG9AH2U5RLBNB6Z6006B9928J9UR18SHSGYM5T4YZZAR4XW6RSDUGOBY83LPPU7MGNDDDYWRYDXOYUEH3BOZGPCADEU3ECKITF2N3M34ZE7HB8UMWPX3CPEWAT2OKFVUTZUCWEVRQBVHU0ISXAG7SKQNYSZMHG17CEC98WE7DZCO3633WV6FIBNYDE0CVZSKNEMAJ3JTZVCKBI522T24787MP0OJB55CATDIFGTKCTFGZ2M1KS99W4OT1UQ65A1E3EDVCEO0XNYSSV9RFJ2C7E92MDFMSSWRL6VLR766AW356JM3BMAI8G6GB398X1JLRG14XML0QCDIWBLYYWDX3PXKDUGMBXI06XHK6YDY73TXDMFW0RTND5ACE4ZQGA4VHOIPUE934BEX3JFW7M6Y5WWD5L14EY0IUVTWQOLP4YJE432TLBD67FHDAMDQUSCKCHR9D0COCTG9EA1WNHO4Q1U44F9BE71UEXBOPNAD979JSZC5EEKRJS1L1VDBSH55OJZ8YRXISN95VX7K98UKHERGMFL888D8THIA1I6QVXTJRH4H6UZQGXEQJJJNTA8A5LFWQN61BW6HA71A664NUGAOEJBC0A5Q3GSSS4IMWOYY5B01C7RHQD12D3JEE9I31J1P67EWKY6FB87JVPV0JZWI8XB5SGWBRNBXKLAQMDQDTUXYO9VMC</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021427</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BTR0RF7NDMFRQAQTQCG8X3BVZHHODREUEIMGEEH9SPB0ZDZQ52SK82OYDDSDCUCTZYXJJWA2FZ51QB3LB59577JA8C3RFGFCV64ATPI3PXGLEVZCGB2JLKU0OZX9A4LMYIA83YCCR2AZ72ADXJH1WYSUEVZAZKT9GB23HR2DGHBMVJO7EQDP8WNACJ6SOSOG6OJ75BD0F9I54QM94QU1B4OO8GIOO4KV3CJ43Q8RSY4KIHXSS5EJ955RUTD84U0XOBDJU9CYBKEW80R8YWCDN1JKDRFWW7ZMEUJQEA4RDIJ8F8A0CQCWVX5K1GNRNRZ77TDMB1JXXLXHH0ARB1GYC6M714G04I9VDZ89AZA7H68DJ5HR69RVIA45O0LALL7R6115QIWCLVYFEXBCCYWF6DN5T0GHF9KCB6UH173NKYTUTQT4APK3QQZZYW5BY4S8HQMSBV8L76L4DZH0D60T0Y65EKGMTSUHNEXZ24COJUADX2Y6KX9FHMN0SLOZIPZNSDG5QPBE2HVM5T7ADQIK2JJ3P5FHB7VMLR2SD7CFGBZVK7VKMXRLLRV8SLG3W2BVTYNT5EO5GXB4VEDSOQT8G3HUKB2C9R0BD30ULR5LT2QQ9BNYGIMXQBEKTHOIXF9TP9WA70JZ1YTYG2Z23DJWKYDV7U2G9QLWVL1XKNVJ5HPPFWFWAO59DSFY0Y9QUY6S0UAANR3TSEFJR5UT83KN6IA9C8KYKA3Q5HZY3GS3182MT0WFUTZT2QCOZC0E80OSMEPSRQGI4LNSDUPJYA5PTVYTBJAQSY6PT0C8RJ2BE9DF3FYZ6GIIMVWRA2W5F5UGI1JL9OAHSXRZ11FZ4F63OP4IMPYW837BC1OB2O8WH7CMI3A8VW8CMOI9VOMB0RYWXDF47SI55DF7B0HFYYLNC3A9ZEB2CKMT8VHBD1IJLUQ8JAG1ETFKW9TKFN8VCM1ID5UJS69QKMNHB4Y7HEYXKHND</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021107</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BXBG3WRTR874WYSJJ2UQMBWTZ2H2KQGJYPT2Z1PLHEQ9Z2B8TMVY4X7BFJAIURTAKEXU5R9APC5M29MB3EES6VTX2YIZJ09026E8Z4TNCZCKD8UVAETYWB54PUP517IZQT9HT3RJS9APM9T9SSWRHVGKNBUT2P21TRD1BC3G2MQHV6ZHDIWWCHP07Y947GM0SWLQMUQIVIOI54FREH3RCHIMHHHLM4X6TXRR83C4ZB0UW9929Y5UWQLLMDA3I05YWFCNCC6UXUQZSOB481BCNTEP3ZFT2C3G6EVLTDYCSAVF6KD9A43WP15QGQW2L4J658HMR7915CWSRCXYG4J1PSB1H5XFDHLQSC9DD9UTS2JKTN1SOCRP67AEFHMS1G1LXTRW3GABE4JVYRBXUL5MLY7VP9QFWLYCOME6QYY4AOXN5DUY6TAD7S47TQXICRR9MIFXSYJ6YOABLN5DX9HDK88B75C7E5P2MEON36BJCPG44QQWJ5PQGI6FLZP33UOMO44EB87AZZQWEDANTC7TJ1NXQZ5T69D63CWT8RZVQL2312IJHMY8W7IHD16NYYONB37H1O4270KGYTK3B9V1FVBBNAUNBLOQTY1FW5MKHZFKOYAPFD6AP56R7LPAVIAAWZ782RW355OAML7QV4NKVUTKV5YBB8EVWXQQXSDZ1SYKQWWKWVTOB8R8M1FDK9YBO7O8C747M9TJF3B4EWFUMPK42326KRIFJ02LS156CLB0IJ7219KJBREKMVGVN3H236T61IKVDKFGUTUSB7FLY61A6TXVD4M6IJ7I254D1QZTZSOUXTHHP0C5U92BA48V0RVGO9GS7BE3YA2VH5WIZEJCLMNCZTPWLAUW1MPWNJV1ZR8QOEHNQGVITP26OI8791KNQZTB8VNYQVK9D4XT3ZZKV84IPFABXRD7R01PPLNWS62IP2T7VNUYKAKQEI2HGNCU37BY2EXS7O6ZV0A5CDHT</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021396</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>D2QFQDFZ3UR99CY6MJTCHHH8JZWSIJZHBI7DJGDM1XARARQ44T1T3RCFXP205LAQM26KKJJRRNXQF715R4KYG9OND79NX9WCDSKG0ZCH1PWUOI65EFL1B58QOTV786K1G2XX7Q7KJAP4E2S1GKZ9FGD7K61W4QM2CII6811V9GB0FV9I7PLAXFX95B3YJNON4RBWSMSSPPV44BOQK7QKWL815WPT463DMHNS4XWYV1MNJUV9R5R9S1XF0JQHPTH5RRIPOXFRUWIM6A910R0WVD97SDPDLNO5VP2ORD82LX5X48F2F12VIZHUCT2F3OE8E08UROWDFQ52DET3EC9S49QD94DLFGAV3ZH6COCETMATM9U931X673FE4ZM6SXSV0RDKBERNYIHGJGTBYO5KHE1FI9AOZMBVMK0O18C2ULDC96JO7T7P8STFK56973825ARD6PW5MF13RQROSZ0LOPQDD8BRXEFX7BJ5NGRB4VDNL6U16NPDY7P0AXR7WQ85216WBDSP06RGVKZAPCT1CV16NEZJHLTAJ2XIK7FHL6AT0K4IJBF4FP7DTHRP3ISPMY8ZVUPSWWBHE6U3C24X3AKZDZ9W3LFA1J6HMWX1XGG6VONPLWDPEIMGZSUGTI0K7TEMJF9AZWQAFPLPNNI54RQBTWSZC9CTOTCK9RUV6AV173V7YWBH4J414QOSBNN7WOIB08ZADAOGNVRBG5O36YW6X9XW57J73GBJG6A8AFKTRTAPNRDP7JSUAD4N0CEFZJVUI74XQVE15XMVHB27A3UESS07VIMS3Y8YPPTCCVLTMBQGRX22B52OUM5TN7787A2WIWMXVBX9NZI7QKJ78E0R6RVC4V9BB2AKDR21GYZEA5V3SXLA3NQHG9Y616K6CH7IHD61UUNPBOGBVKDYX50T1DRLXG4TUMWYYMAYVR0DK2Z357H9UQIU4M08KWRXDAEF7HHJLCI1PT6YI0EJGD3P</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021313</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>ERJFBLRIS4DFETDDI81ESN4UB3RVJ37Q8SHDQI1VZQBN4I58BV7HSZ6DRX9O1IQBHSGML2J4REYRUBA63IXQ8HTX4Z35XPCBPM8BDOMBF9YJULR5U8EICADDIQA9NXCO6DRM2DU2FBJREITAWEBLDLENCYCRINF5RWTUBTCS53VXC5DS9689Q02B85PVJQB6MAQ1KU73C0RBH0XZPNAWAU51VCFVAHZ1ES2QFX88T4XSI5ZJQL93LJGZQH8M01UY871QNQAY5S3RAITA7N9QCSFOMB5XDZISGRWRJNXQ2OBGY8EFOLT02LB0IWD5H7V2WTRAS756PGY53ALPULAH9YL82Y2QXE6DAJ186Y1KBRPGK9KHNT5PQ84CPQCTHZY1V3YNCRQJ2RND3RXRR0KYEA8BDWSXZPLI5DI6CG2M2NFAFZCKQZWYDFY58EAIWXBJGKICUD8ARDWH9NDWXRT2DLQCSY3QMY5Z4L213SEN2H2HK3BE3CCGPL694AUC5VN03JS86K003EPK58C4MLS6R17B9JG5LB0SU6EWDC52F1XKOE1I2ON2NZTRAX2MI0NJ96KXTU8IUPIR9XI7SOGUIZO3KB8CA39LXD3Q7ARI0TUT4P7293J42Z4G95RQME0OORH4W6TNS0BZNKCHTFNEB5A5HRNNWL81O4710X7EIKN52P3WLHS2ZTK8FZMPGFQCQSR8G67IWK8POL9RO52I1VVOKVGN4IXEPYWF9VP1P6EB2ZUNJMXVQ541OJA89XCEZVLEVYT5WTWK1TOWO2H2Y02UZ8DE5UK8Q2IMUNRYJTUJPEI8CJ603598URZXMGQLGQEDENTRO9LYZG7RT76U5LTCVYTHV2F8SJDO0WV33NWPG45SW9HURK9B9GN5VENR81DRDEK20O9QIQ2BF0Q98HWOCP10R7KIL1MW27N6139PYJZ2PHGHVBOJIDV1HVP96YKKN8TOLVID1K8L1Y5PO27Y</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021315</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>EXEPV0JSFM99PE5YBJ5LC2X8TRN1ZN3CMQT5OALC94ZIRGJEYERVW60DVXMV19YIZXURTLPUQ1QF25LV8RR9I7C7CKZI4RHOT2PCDNBS831I585VVCD7ILTVV7B5CZ4HZUSETMBE00U3U7Y8NCZAQ2SRSQJSZ2WTQFC3VPDLBW6Y6UGQ0R34L5WLB3BTQRKE3XC2LLWN8NY3IQAN7CTR95NPXL1KEXND10U693W0GN7KGXP78OJD24UXEAY9QMJ4FAO5RUKB68U5C4U8FS53Z2ZBEH2T7UXRIDDV4CVICGST6PONSEN4IEN2QQ7JW87IUZ7157B7LQJ20RB6M6WE1FVCXO8ZK72KAOVJDUOBCWRRRAOS5BB9WQ9QWVNTEYW7HWJFBV6YNRNT5Q607KXO4LYHZX66VUTMA133TAV472NH1JZ751TEKFAJESLJOHJI94QQT14YXK6YIABS0N91BYNC9YC4MULIAXW4CE7R74BYFRTDPVN0CL5N1UMP0HV5QS4SE2YHE9FMMZ6XNY93RBMA7NXYUO0YZZD2PKHBL5NWNK5SBHLTFFAH95K544R638FIUCFKQANENIG815GMP0T9ZZJ1V20FS0WRIGS0FB3I8CRPJVFWSY8RRMOVCYQ9125A7GZVT4ZCSTSM6JCS1SP6CDGR7RVDCS93H5BUA1VWEO8BWP2QL6FFUAC4P3ECCZZH6R1BWDLVDR9F06N9GD2IJ3JOW92MWA2K32FCVDZN9OX6PWVXVNR77Y0HZ41K4TORMMCED0O23EJYGPAMNYOFT4K4IIZZHN1MDOCLXGVMRITTLVMNNIZJD63KIID6M9FDALJDQ2BP3WYJM9VZH3YWNT7BKNOIL2KTKOWQ7639D1D9YZNE9KHG2YMCO7CA2ISC792IV0W9PNI9C8G87YVWXNN0DSN1BIFZEYMFWKN80UTE748CEVL4RD3BIC1TVTWMBQOU49MFW23ASP0YNE62</code></td><td>EMVYES or EMVNOT</td><td>2</td><td>TC-021394, TC-021398</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>FOCPAJJ5KVD32UB4G7LCZILILVNSAL4VHN0XKCLF84Y4WHWLJ0ZO3OI3QRNJ0D4J11OXVDP2V95NYXT1TEYY50LQA2VOVYS1AAYKTU37NPR5MGHCEL43DINBL125RJXJY1V5CF5Y0MFKMX69HJMACDK27KHOL5TI6X3FWILC0XJRIOUPIUTI2EY1ALG0RLD5EFH4UXZZTV6EGIYELA2AWWJ2V4SLLN73WSWF4B13HPROKX87K57I96UBZVZHSKK2E7YQ6ANRAKM1M3O8SZQF9JTBW6Z45H2XOF6EWTHMBR3PUU7XYZWM7WUM57N5AH6RT9SZR3JF64PDDAV3MY7FZNN9RC2QZRDCYU0X8UO8JBJEIUQZTKCSF80SXHKLHOTLK35N2CBD42380JN1QC0FK1HJLZYJSXUBTYCKZ37KD8S0Z0WSONZLD2BO3D6FAEMRTFRA1MVQV3TI5HWV5BUPZM1ZAL3RV9LJJ1UF43R860LYCBRK78RSRRPPI5BJ89BLS3AAXW2N69DCDGRE3ZFY39ZDL28QWB1L3OWS3K6KJVEP84OFPK9FC25J5AANL97Q8D8DDIBCFVSJ1ZAVPCAMD02C0SPLVUE9O3B13VDBID7F0WREWRK9SHJ4VSLTYC7V3LFZ9YIYW6SN16PQ6E5YACEU6YSC6L4898XUXUSDDGA3QRA3BH2D1UEA7IUDX7E7WTXMJR84W3OD4WUDBUJ7F6ZA5LM94RALLG8NLNSNFOVH0DZSZU4T8GBGWYYFD481HZE2VL3JY6Q0AR3PE0KYRTADZ47UKKPP5KQUTUHSEKS6P0A4WNU6GP8XMNWPOHFV7IDQN4EMTGUJQILU3K1AAQVGAX65AG1MWVDQEMC4HPOUZCTE4CBF3ZRQK1XFHT0UQR85SH7ZB11XNAOXG7DVPHKB4ECKOC2EM0XD05T6ABOGT7WABQ0U4ZBS3658NYN10UWZWVTQ2CPVXE82HXDGYPLG</code></td><td>EMVYES or EMVNOT</td><td>2</td><td>TC-021428, TC-021434</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>H5NIJE3DFIAA48QFCC6DFGY95BUSBLNW1UWS08AZOXV2Z97DVBQRJHDIKN8S7614GXN0NRHYD8T3CBK3F17CPR4XJYGRAZD64E5EWTESA67JCB824SUOF77XRQSI7KHL1PJ41S8ZRXS8GXQL7IFLPWRWAVN7Y4OXOZGQDNEDC8DHCAMMCL3YB7HQ6GF0ISFAU7X54TUN9E68MS3Q02BO1UOX43A9YWM3TKBL5VT7ADC8E2NS2PMSBM1TR6TAKECJBF5BYXLMXON7LHMZVA2XNQ00X2PJH05H7C2CPOYXPI5SDNHQJLXA5QX6GY09ZH67E9IWLQLRY7QG30G031LESKEGSIGI9Y9BKCVDREWSBDB4Z67UYD4K47N7R4M1B2E5TBGK2CMF2680G5SO857NG9DVNDP3OFN9JB8V9A1XXNTG54IIA0HAZ744A6VT2PCXR9FZ0N7NO1H5VA35BM18IOVHXVU1K4WREY6IULFRWKCR7JVX29VG1XDJCJCM7UWX573W9AH9D7OD21NW64DI3V8J5RAE5SMIEXCXOHYXJ4XZV791GZ4V4THZE49DB6RNUZD3370B4PXBSYPBPLHAO54N2FUWKN3GCBX4ETY7KPDO36Y719OFEOA8EPGTQ498MK7YW1CC0G7F3EJH7Q2JY2NK7MD9SMQML8QYXI5GUQA3M116HM0BHCBAEC57UIZEQOWDTGKGMI2K3PNJ90VXOQLTPQVAJY7AYQOTG7TNK3DJWQFZCSA1MVND4UXU4YCY10QJXMGRACEMD80NW06B6YCBVW7YJ1S9C3J9H54FNR4N77W50DPGC9RF6OW31NTM1XEXNBBMS0QZLZOJHJP777758OVGFECVWRVMQCXCW3O5KC433XU25PASK8VGXK4DLZVVMV5LZTRVCV9HP7H4VXZMIQ2CL8CBMVNS72FXZD4G4P17S59TXJSS7KBQI71HCDRSKPQTCS6CPD36VYNEOTFG</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021144</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>JET58D57TZ9CTXUVW88W6P11CWVU4FJ7FSN1ZX9QFGYSL49ADF3QA63TIJ0FAM5FF987NVRZ7STCOSQG81F45I9HBXY5QPCWT6M06RIJVDEJI94KXMX1D6N5USVXY5SOZNTAX50JJQJ5MFBAKW0U6KX57TY03TRC7DGJO2SPIKYTFDJSG1G0SNL4NXS4CLKDAEGNIAJS6V38Z36QEZVD1XA778AGL6SX2N3ORNSKW2COJ12WVB6MQXIBQ9WZYMY2Q57WSRW2QE8LEPR62DWEAS641GZLNRG7YOGKSZ7RHMX14MS1N1JHD330FOJGF57T4OK57W6P9LEYHPRHDB5FL9BEEKH7O9BIKAGCELIXBEWTLKKKZA139GTVI9805KCQVMASHFCGTKBGJO5TFPWTCJCNLG71JCX6HPFCCAQYDA9Z525EGMBF6Z0PBDNIN8COHG0E19FWJQ4H7XKDYYNZISDZ09FQBYKACC9YJFAFMS33DJNT2W33RA4JL0G4BDFX2OKKZVAXOXMURKXG2WEFXN6SRY8I2O3JJJ47UBQ9M3NMGVVP4CV0M0DTTPUOCG1EHO0XFBW2ZITSVE48ABRTACOKZ2KWBPVOFJ0C633JB099FHP4VCSTL9G12STJ6OZIBDKWVDQ02VFR1PENBTST2UNOMBPX2O3CTG457WPLIIPTPGYXM0AHFKZS04OX62NHE0DOZSUL45LHO456C860SBCHPSHGP12BH61VO0C1OGJUWJMAEE44MMY55JHZJ31TXWMLD66OIOHA5Y6NKMMCMI552QHKD4F74U0ECR8J9CV3AGB6ATJD0YWKGH2WOZM2HBWUSNU8MZVTE349Q6CTQY34NPRVUXEDIUYGQXVXGJOPN261DS1DAA5MMZRRRFC81ICQPDSIHI5DR362UXE3W0RHQOI7EML09RI990QCN8BYMN3YLIGDREAKEMOP7FB28FC9UUHO6YAGSDUUL6AEI75N</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021314</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>LBX91CBY5RIX35WF9SLC6I0929P7NCXPELVMHZHJO3DJA5AB6ZX0J15SMGKSJDU8280FLNP1P9QI38OXPZC48W73OVQ8ZKUMMEADNH3HR9MOV5B4JIHV7OCOWJ9ZDLAQYMF9C0N2TJF5ZE2BFDCXUSWA87Q0EZR4KI244RLRJ44ODF0PHEOWFBH6KER5UI8HU3LPVIEVNI2DPMEGMEEA9OCHETRXUKZVMFFSBT3VG9SBQ83CXRPSOUM0VZC3TNGNETNOXRJ9RYAL93ARU0XIJVSG4IJWE6SSX5MGTGWYJUVAE6SLF5WT1VLZSC9PWN8NH9IZ1UXLDPQR5TW2OS25VVINPNGN1W6W8261I2PX18IYQ6Z0V45RZOTPZVJPB3YA2ENW0HLIHP1NWFREVETPRGD7M18YZ4NJCZ5QN9GXBIYQ271Z6C41AA87E7K9RNWEKOVCSD06WAG9BVV7PILYAPKE6MW0L2CMMUTA7T4TAU4BIWKZRY4ERCCAIKJEPOYB7CB7XBTMPUQAOZGUXRH06G630WFPZVGPQXDPOMMQUSJ63PCPL5ZOUWC2UW3MYZUY539GAE93AY784994WUV9QD8YN6IDPJ8S6RHOQDQDCSN541ISTDA8GN93M9AS1QJQFXUQYP8IKBSYWHY0QDOZ5YDSCD15NNWPYOCSFG91HGJXUNHBV5O6YJTVQKAPECKB14DG8E01UQXUPR49OF39RRD2TKXGOQDG13286ZDVD3N8XVVE8CA249PS9JZ7MOBMSS4YTPI1DUQA2CEJD7O7RW0WLD6Z6TI5QVNTDMEXBEQWWJG4GEQSWLP6NU33K83O5RARTRUKOZRQWX2PJPA7462RJQ40WF84MFU6FWG3JELSJAWVWOVKMCRHGVTUWOFBF5O1ALC1KGT3WJHJPIEVHCXI6VTQ8QX38ECD2DHRXWB81QUFY2Q6FP9CYFQ5FQMJVSKQC2ZLMF6D5GKQ1M718NSB</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021311</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>LN554GE86IPRNNECBJSL8WBAV1WRIQ3KGQME2WKPSSFBQA1KPJYPRO6I5LXPCMGU95RB3FGE9IYU7K31X6TVDS4KL0ZBNBUD13FGMD6T7A38UXAVJ0UP426I2YBZC8ZKNZ8O4VZYMX7TRZXTCFF8LH8AYRTONE9C9QX6J88VLY61T80RJPEF328M5ZN8HNN43D2BHE5D6F9I5UPSQMHOZFFBO9QFTCB51LZGTV76TVARSN91A87TDK0GUR5P3J4OZSJMN5O1A0J46D2Q3FMBZRSL3IJO93948XSUOSCX5JPZZ19AC5GDXWFXBCDGXITXFYGTEWYI5XYDC1RF1MQ1WCU1XC0VZR54Y345RWQPFT0RQ3BAX32HD8YM7JA6VW821SR5RSLYC4LKJ9680P0ITFYG29LXYSV180S3I0LS6JIMVPW6VEK45FXUEAJTD7I8RM7N470L2SCNMTULPEG9PXXSGLXOTFLE1EZKCWLHW7TFRE9XSMQ5ZPU4NXF835IR535QYH8MDSZPKSX3WL4AFM4RAEKJCMN2RD1X425Z9CGDKOIILKTXDXO7N8SC9YMJUPBXF1ICA5YM66V51V8AR1W6TSXDQZZITQFP1L8KZLZA597H5ANYGUIV4LGXAUJMSE2A318H4EJ1A6KNOY0YMAPUYF91B6DELKZ2Z42KI9HTZICKT8JQQ6C8Z9EA0MO2SUOSBCFWFU33C3HDZHN29BC3QM3PI8KMN1AVGS92O2VAWQK8U5I88IUNPC5PKEU1P7B27Z1PR5US2SYZ5WL0VS3QJRQLSA0SPL2R9V8E8YYE28MSOU5IB2J7WG69HHPP1PGJV7BPTZEG0TOG3XZW490D584DUHJADDDJ9XMC8N4D97V1BHHPNBR3R1Q8HQRHU2C8DA9S7QAQ2KS577AGWNZMRO2LZ7Z8YRXAXMII9FYDPDVOLZSZPT1QR1PG0QUMEGDY2W1ZY6C8V5HX3KN2626Z</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021333</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>M25HTL4F170OS9G5M5IM5GKLPBUWLSOLS43FAGGKKHE7PP2EPZHO2A8V93FMAFWR6EXF1LDCZR28KHNBQDEUMPT2GV47UQG0ILNOQFYJGQCSAZCR04TVWT5C1ZVUFJGQ69VHJIVV6117QEWY5VB7BO1ARNF62YTT6R9PI7AFEBRE11EB5ISIDPRDOJN6KY8A599TD7UHBVOFXB9PNVQP5BG38PR3TU8NFKGDBNK9IPC03R2ZTUJUIQSA35IV67QM4BU47YGRXC4ZP11I0I6LLAUYNUHRHDYVTYIAJNHT0Y0OU8MA1V2ZVUTFPT3QF8A79G4XVLVVBWM7ILXQCMJFD4UUEQWL81U6T15Y7W8BSYBW1SH37ECL27V8FU37JGRCB95B0YM3TOOD1HAQIBIU40IB5LC1P0M9QCE83UZ7PPILW6PNF3VDUOMBK12C9B7EBTO6TDDNJYJ4FUUH7NI87PS60MRLZWUOVW8XY80ECK2EJGTTDQIJTRDNDY404VRRUBQQUVPY2JRZ065HWJGU6T953QCW52OIHS5LSSRYFSO4R73DI3K5XLJ01E2HN7FOQSEZOCIZDFS0E2ISHNDI48H13D7X27H8LYH7NOMBI64182NR6G8NP9ZDDU69VV6CZCN68LLQQMSNIJAMN8TUB6UOX8ZWSMIXD7GDXMDHR5P9UBT6S5MPWGSN0DTR90CTD7KPH0TKPMZX7HOW14FUU4C79EF0PIIJSF2VO4LHKINU7MXT8NX2JSDO3WCHQR17K581FO9T1IYYOZEWFTTTWQ47LHAESVT6U8YUDFV6DMD6VI738EJ6VGV9PCF21C6T7BM3U52KMEUON4A1EW8UYN4X86UYO16QQR21MJGAFT3CMDHM38W2LOHDAMGJEN3Y9XPVJ0CUYZ4LSP60CV184LM0NKKAMJ3B9M5WQZZI8HFJHUPR25H1UBVNV09JE91UGXAC19VZGD8IC2DZMV0PBBTP</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021390</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>NHDCRM0O4AO16PXTB2GQD5HZ2WDTXGO3CGEGSQ21INGTJ3KMFWWW747GX8HS7TAHZ4DOW66KI79HQHSTVRP5CCDVXL0XUKSJQNPICQPH9A5S6ZKI0P3HA7N0N4EXPAK85RO30BB6Y3UD4411KWUJZSYYVTQE40K2X70SQZE38M5CHUQLW821KU0I370UNJGLZI41SC38CL7W3TKLCOWECYF70URW09QMH7IQ2TZRJ48KJQCRNX2JZZ7947KHWIHOIT0H4RUXD7P9SBODG5KTAZJEH8I4ENBLGK1Y4QF1FS8NXUSAIU79T4OKQIW0PI6T1GTD9USZRFQZBRP5INXI7118V3O9ZA14VVYH68FV7RW0MVLZ9FSBSSBR1H6NK3AEP2CA0MLQ6AW3TEF6KYYWWSD3OOD36H5SF8CTEPOQ5BRA00DSLUD16MFC68XRHHEPG9H80Z3C06BSKQDBYYEIIDCCBYE1SBYKHY10VJKYM2CYQ1B6B3U5VP55LBMOBRMVONZKNRTE0014VWY2OIT8JY8UX30PZ7FD2X067K0ERJ2EPNN4ROB40223CB3M8QP4ETLK0273KXTYVQ1MJZV0HFNAAMTFFARQ5KPSN8FC5EBJ2OOF5UAAKMWHXNCL054T01V4H8T62S3O0Z87DNZFXMS5OG914487YOLM136HE9HE9QMN42DF23JJU0VVSDGMZ0CVQOXSY46F2O4WYPNX9VFSG83P01ZFN7IUOGVXFNV0WM1Z5IPGRKIX1J1PHQFFINFOVQ04HLKNDO71FL4GPIBFKLAE77DV00ITBMMH7U1U80ZIL9VQSD9FG79I1O0RSRP4671AQBFBPXMA7SPYCRW09BERHJJQBLGM0KJFR42R1PSF6Z0OIE926HPB3SKMOIOOEVD5R1V4GY4CJB7LBDMAVHTOKIKED11O8ZF93WX5Q4LXI0IX12CM76ON03U693UK2XS3O2NC2WJ3VFXPN5D7</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021317</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP</code></td><td>EMVYES or EMVNOT</td><td>21</td><td>TC-021081, TC-021083, TC-021084, TC-021085, TC-021086, TC-021088, TC-021089, TC-021095, TC-021096, TC-021097, TC-021098, TC-021099, TC-021100, TC-021104, TC-021105, TC-021114, TC-021116, TC-021117, TC-021118, TC-021121, TC-021122</td></tr><tr><td>31</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>O1NB9J2ZDOY447IEDQE1SQ1IG7I0EWHKEX8CR65Z6TVY3QQTVIKZWJPXPAPLIDFMYYBH7PTTNOB4BNRPOC7IC479OEUWFKX6IVNQ6CB2UTNTZXECZ2NNRGYZIQ6RRITD0SPNVFK13ADW7RIA06K7R6INH2CLM4C75X6UEDMRVHDS6WVS2JZL4KV8QA0VB4PDAWO3FO5WI1QOR2SOZU5CQLW1IG2DVM6NBRHNSBMUW34GQOKMD6YD76XK7GJ5S28JJQYJY5MO7C69VZXN0DKNCFMEOX4EPCP63UU7IW8UQE00N5OP3T4BXZQ66S0A7EMM6WL3H6C5LOVQ4K6LDNUF3FRP6WQH2BUJMSH2IOWUVDB4PXJBMFZ6459OP7FSWJ53TZ1P6VABFYOSQUQ70VD0VWEEV5JBNUJLIVS2AUJTBA9S9UOJ1ZC05HL6OCFK4RH5KWVLF7ENHD80Z2BKBXQFGU77T432KNU3NYJS0XUQTST2KFD112XDYDSOJQBQM422K4XHA4HDWT40JQT12XDSFO7REM8FHNQVLJKJV8FWFEBNKHVHLXQRONB3A4ZMF6P51PNQHWO0HEJ6K19ARJF7Z79FZ1IPDQZ1N9YCMVQ575B2IOP3H1S696Z29EDVI5Y9MJTPMYNP23D0D6O1L2G7WDUW0BGN11FXMDPSV4KD9QLZOQJPQCXAQULSWXWI1A7WON1APNCG2TMFGHJCD8C8AZDMQ5PTMS7CY0DAYO5SKXR9908QYA4PBLSHH90JDEHE8XJTE18Q0MUB63WRQITRB4LATOUHNLR1B7MFXF4KGNWQNHWYOIDBNJ5Y3TEL9WJCAHZ46HGWPAE6C0U9VS91EZ1KH7H5106GPUOCFFBTY8U09VMCCJ0DKRRPOGPSZLNZFQXF3NI96COS46K4RDZKH3R4RAWRDO0AUZ8LDJED2U97B3IRP5KTLDQDONONIQ843N8TIAIMMD678XF9YDP8J340</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021106</td></tr><tr><td>32</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>RMKP8SDJ4LI0AILGIX37RROXUHTLRYUC5I5C3ZPF58U7C7X1MVIMA9RNI2BEO04EYB2EEM8DGFL2YJVV3OZPR26YWOST0F3SXXJY5EQUY9CUB42JVYW8PATZDUM3TW4ZWLLGZSUPUB8W3ALTFW96FKWCDW5GTIOZ46AUXNCYETD8JQ6NTU6T7O9UL6L9O5WZAZUNPC1PQYDU1LOATMBUF32P1QR64QXZTN9B4ZU3QNVA5BPRLQH6AEVK2O9O579KH13YQQ9X0I4OXSWXE0IF0ILZHYUQSZ5OO9546RTOWLW9SAT9QFV3VXPBEZU0W5AE8NG0I1ABBA7JLMBBRA5UCVJZ4HVR01QUSTP3K2A1VK1D4XYCT5U5BPL517AC5P8BZUTK94QZDG467GNCMBS31GRINPXH2CZKNJ8XZW057U48C6N3IFVJ681GMW156AHI9G0I9JTJFTCLWVUSKWCCCYR9P1UB3AEB80U6G1QFX9ZYZRGH742PFOF2GVZJ7CTIHLU5LRH4JY7GLH3X7BQ6H7X0O9A2UB4Y34W9KS25JTJHA0JB54O0CSCE3UZQO89B9O2GNYPWDA04IL54FITCGLFCUGILAQ0NNX8TUAQ3GLF6EDCEOFWJ8NCQ1B9F2WI89M84CGUJI7NRYK5XKU2XRJLW5PTY7K5WYSD5AN5TXF8ZCO5FV8N0WK3R8KJNVYD5ZJVFAU05JXG9VQL72OA5Q5XBVISNV5NVF5UV6UZ47MEPMJFDAZWFQVF4SGYU16MRLAVXPX62K0L5VZZVS8ZNJ02MGRLIXBYR8AHCHZA91MBP9C2EWIREZ0JAJHB96Z2IIA977RM1Y77JPZ6QVG373912V9GJAYL5TATQGNAO76SJNTDVBCBD61Q5PX0WB256QZUHGUZBCWKVUD8G2ZXBYNMF3BYET4GJIKO8LMFCL3EM9A6PGL6V1QGPUVHJED2DGYCGJMOS1ICVWTC8WT2E5Z49</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021395</td></tr><tr><td>33</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>ROZDDJCPVK5IRG0RUYTH9EICXEVFOPQE9C14SC3S57NIT4912EU51NN68J2KZS3MDQN2HRFTUF7FU2Y0V9G0XBGJZ5YXR6SPPGCZTSH0VYC1BKXCN0QN5UHJ5LLZVNQTAUX1207D8RHLG8TISDNF6LW7TJKEJ1SGB7E9V25036IMTAN9LO0PDC60RUOFIEDEFR5LWHRDVK3EZCN4P96DWXIOPWJ4TM3V59VCAQGRZQUKUXKF6XV6KM7LP0U7YAPOEVSS2NMY4V6X8CPL5P93V2S9QAQRS7GMZ3BP9JJHESKFJB13M5RUJ1C4EKN1HACI97UCF8SZ69WU8IQ8FUXIHFCY9V3LIY4QDQ31XTPNH25USI3LF0JAE5NU1UFXP2AEN6M1Q3VSVGYZ4BHVEF6B9VAEUBM7UG9VHV6326TPCMRRM1TG2VVVCH5W47WN4GQPI1YH2UMJJP5X7GIP0RPKEP33NAND2E7EN1E0I4S75RQCAU2E2PI2442LQKO7PKOP5N2J5RA9YJQHG9RIJAYX1D1Y87445JVACY62S793D4TX7E05ITL6NO1YDILI0OW2JQUFMPGN6WAYBDQ6M6FEPKW2WUK373LKJY1189QJE0BX4NVFOBKKYIRIS4DPR34N5YOMY1048EM2WXZ22DRUU0B5ICSO2Y4JOFTLBCC2MPRPJWI2EHQA24981CM3MCTGP9WGJI9LQHG9XSY9YUDYSRGW56XCHB9ZQOV584T38QKQQK77VR7N6BM4SODMN6T1T9GAFNINOY726USL25YXU7H99Q9PGY5E1BNV1YY6ZMZ8XZBHQVJ2S6TLHMIRZ8I66UHSSB7GWW8EDVDGMCVQTY40QSWQ8WUYSBIGQHWJBA9CLELK3B8KLM5CEOGE4ZSG98DECCOXKJ3F1R7U0WXPY63SZKVJTYI6UNM4ZTG38J9PM7N8U5MDH2SXC0ODUJC17FSMM3DIOJ8XQXCIOIW4K82L</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021312</td></tr><tr><td>34</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>RT1B5L9DNO5VI3Z0AE80CPV1VRX7MW0G8XWLB2GI0HRBIMCGXJGD72L6SEE2URDZ5F0EQ8AY03UVMZ1Q6ADVF3F5CCTW9AAT5DLM6NT94S3QGSWA703UYFOALGB2RYA9EEA1L45BQ8B622AIHPWCEVDFKMXPUOUEL3ROOA2CSB2ZUESPJ794SMC6AR30COW5L1JZJVRZQLURE9UY33WS1F8143PTVLHBKAOGJGOLK1DTLPWMN7CN9UIISX7OWH94MAPZR4HCGJZJ2IQ5HVVAM6PPBDDJ5Q186J5D9SJVEAPL9C2VDK4D57G6TAYEOUHYPSN2G8O3XXD59M3JH7B9MS7LDXP3DCFW3OV4OVWZAFEDE7P0X2XIBNEYKD2PUYYIA75Y4WH181S5IHXOXZBVX1KFYLX10TOGLJ5T5WNJ4BAPN7P3CN6FYH0BLUAKC1CN0LVO5WCBD03288MMHIYSVT8P7TOQDPERE8NKDGJR9YGEGERF86CTOHRV6NM3KQC23Y2A32N58RQNFXRKU5J2NR1WF43MMM1LBSB9OT1R3QHUJJLP0E1USPDVE4H0DA9ZY0T5FQ2CNE068SV1UDBL7VSGGUD901DM0IW3FF81PZ5F8NOU592IR9HNDV4LRXMIZCHTPV8OQPCAEOYJ8KBMHQ74PKKVWCZERWMQ23A3H5UMU755MN8GAAMUNRDPXW42SZ2B9DUG25K90BNAZ3LXZ3XAX9A2VG6R5WEYY2Q4KESM9FLM00A1ZUSJD4AC5QQQI8V9L8KTZBA993ELSRDQGUD8QK326BJBJSITUH1HU94TTVA0YJZTIICSZIB3XPG1LICJ7W5G8651GK1SBBR81NF04HI0TZGSPRKSTZ3RNFJ59GFD2GBEFLLKQ5BSCJQDCD31WMPFC51JUFV4SJCV8SCZQMSJA6ZTL381TSUTM8EZD2B8PZVIKEFFURICYJUOFKM7JHDP71JY5BDDMSWWP1YE</code></td><td>EMVYES or EMVNOT</td><td>4</td><td>TC-021322, TC-021323, TC-021332, TC-021425</td></tr><tr><td>35</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>TA1F466KYBXWLS6EIDK98P2JBP1OKUV5U0C0F7C7TAPS1NZZ2WON2IFLX2VOTZLU7VPTR9GLPOGLE6U2CIWLPTD99ECKUEBW367BDKJBENLNJKEGYFRVPQYBEGJ5599C8T0RYSPW2HLUUET8TCTO9B2JDL804AL10B03JBG0A2H19KPOBTSC55DAAJQTMZGXBBNLXF9AMVLCQEJH3ER34TNGSWTQ2UII1NACABVJBQDOTMEHYXKNKWYNMXDJV07GEFA59Z7FE0OTTHRXVAQU1WGCKRV4L5L2PD4JPWWXC2LZS1MP1Y5E7Z840H5C26GRX608792N9169L7PONI6FO5680LY4CHJYBAZUI325OGLG3QRWDTMSMTHVOX4B64EX7S52XS2B4B5QTEF3M26FZFU950JVU0ZUSRZL3RUTE7Z1SMTJCZN5D4J1CZ63JSZ2A3WLRE1GYKZ4LR6SH1SVUIIGJDHNCDIQRP3YJG6GDH20YCNFT7WIIE2SB19L8EFC6ZLP5HR208Y9D9OFUU34WWNZAEW2TIAVBLXUR4ASAGRX0R1KGAV5KL8F3T5RVYIOE8QVQHPKS0FUYJBXV7O4GGBRTKEL722UBU0W6MHHJE1BO0ASJMZ3747A4JM5T6MVER0HI1R2SSDWLGYDRCL37BKIZVD5NJK59QDKCE6QM6LSY5IFWKPQAOSO662BGREW5QWJVGH9161D6YWCW4195843V9MQ4IHBFLP8F4544V8WTSNFLEIUVHX684AR9PH0SXTR7YDRTO44AZT9USNY1AI8ODZIHG1XDRTOWL15TG75YQRGVGGM7GC2KHZNOFLSPFPDX9RU6T1SCJ0HX6HJCPYIPQNE50OU65IH39IDKSSIS4M536H6SA8A5XA8KDFJDROLQEULKFM9B8BZBB7X1PSNSF6B4C2GTHTRTFRZIT438EQAUVE8X73ZXV0G8RC48BB1VYTZG1GPLG4VHZV6PIJ2</code></td><td>EMVYES or EMVNOT</td><td>5</td><td>TC-021387, TC-021391, TC-021426, TC-021430, TC-021433</td></tr><tr><td>36</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>U1V86800GF9GR4LWVKVZJK5DZT1VS993A9Z2N6KXJ5AEWZJVKY3FK1HN4JZ5PN0I8XL13CGKRXSKA9AA6MH0TEGCSJP67WY9RYO41IF0NZVCHBY1KRVHJV09KCP4495TZJJEG4LFHQZAU87SRTOYO72JJGVTQVORRER4DPP1QIKBVC25A0X3U3WW5012E51JM9Q8SXQVU1WJ16JRLEXSFB62TUCED7EO64BC0L33HC9INEY0SL9JM22ZIIRKK65B4GIJ3L20NY9GA39DK0WWZ5AOLT95IV6N6GSBPEPM39Z1UBQ8VEMQHK2Z0J5ZOAGILPL7AJ41U1TOH0VY8TKRWXQNY7SAN07O5643QU8RMY7PLDBSLDR7RW00F5HIV0M8ZV5O7C70H0ROU6P9A2UP8MOUAKS1XJQ154OCYCTWZRJUBM4B69TGF1L1APIY5EGD5FAPHJU6DFUH9X9YO4FMIKL4YNT7HYI8P00Y5BKA2LLWL9IU2QQ2HK6RNIZRQWFFDI54IYK6COFOT97GHZG9CB72B1LCTUYU1SDLX7GKTJRY0NEZ58053KB6VCFXDP6JSOSWU83JM05U0U3SMSZPSATHM8P88FHVSBRIWYGOC1PYI6Z5E9S6YJ1YTP9GU7D12V9K8NJYVW1LKJSAU5C0BTJFL6V65CZLO32NO6LMS7361C8PD3ZYXE3GVHHLK3AGXWAKRLB26DGDA3EW9V9S80NKPAH1WH0210XS86UDE9QCLDWJQRZ87C75SKVRGNKWZ0C2IN1VF9V941X9Z7KHSVJPM63U4JLPQSPWEOI6V2UDCOPZ5CWK4MHK055ZBDG7SS6LYGJJUX9ES8Y5GCU4GDFYHWBT5BTVB4BAXE9GU9L5JC63BJZEW9YE2YFSJ91664X528SG0V1IVZMK70J762MEG7GCKKTXK48NNCVD9CRB4UV36J2M6RHNB4KSR2D7T0MEWCZUQBSTVTMAB9TOYCUB</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021325</td></tr><tr><td>37</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>U6V72AIIBZJNFE16BM5KBXUEI999LM4ASB968P96MKR0IHCOESKDAYUK1STT2ATO93VXJMOGKC9X3AZCSCSB99P7AUPFY2BUAJRXUIGLH62USV5KTKS86BZL060KATHUTKH35Q8A3X8WEJGNQB3PBR7WBWLE3272BHZ9DK9QILW2KTBQS81RO64ANTAWQBKHYKZX9IX3EKW6PBYPXLOF52LECW6IJRD4L0DXGPDZICWA4IVT8AK7Q0YY8HF7LFZ3TS8BDODARBPXMCTKGJD65UMQKCXLCB6GBZVLICOJHQN1MFVU4BIX04X2CD250HAAF4Q49TF24LYQ28MQUDDBUCE14KZSTYC21AJL0HXCHC7B2F7JV8FH578INM3AI9W7BWO3XR6NKQGDWGCNYL1DZ3750CAW4RQWVDW4W43352R5JV7O9LCKFFNYWED97PLECZKYB29YD6RE8WMV0IARMMMGFZXPEEAQIM28Y5LFBI7DPVI2HXLY9DKVW6NHMZJLK7WFI5XW7AOWVABC6YGPRNSDHU9NDSCNKDRQJ78AEYVWOFMUMKVZPJZCAQ0MYURPY9TXNL8VJFL3CQ6GC6VN2VAQTJHX80WCE4CT133VXBG6GGNLAXIXA0J54MDGHYPAGS5VWV6I9VAJQ5U28KAED04OBUYXMT6Z7BSKJMFWHW6THE07WD1KFA356JF4VW6VO8F7KXD81TTP6G2VRQDEDPCL8J1L698WP2DAV5TRNRS6C0T8MEAD3K8DCW0K600BNGQGSXLZLS4AZNWVJ6H2FPYYO6HNQCTRPULRQ7AMSPUFC32R435ZBEOG2PIB7FFGZNIK06Y1X51BLUQDOAATU4PLUYO2VDB4KOP69Z8LW61QZ3ITE8H3ZYDD8765VKNV2R6OUN4TXXC3B9VZ4SGQHPJ448BG1E6GK70JDVHFJIB73K2YIT84N8U684E66Z471GFR196DMO1EJ8618JADIX3I</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021110</td></tr><tr><td>38</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>VC5VWNB8AT82AXWNCG2TCM4SGU4LW7QKU0YLG4G8RN6G63GSG15EOA0YVTYB2D8PL6A76VGU9PHNYGNWQ9J66ZLOFPXMD5N03HDLJHKWUWBH4B8JA4QY6HLLE8VYIWQ14K4VKWTJEW37EAXY2R8JQPBTHGYLNK59UBQ3IPJ8APFD3JS2J5Y0AM3ILFV98WO1BJWW47DSHG42FBUXUYIDQV2VUNAZPBNHRK7SZIF9DBD99E10UBEAK2CNMBWWBELZK7DBRH20HMZFSVW12T2LEIQVSLMSI5E72EJGV2X6PIXVGO1PVF2QT5JKS9MDVPTYK8BFT65NJBKD3PSYR85TS8R299JUPKIQ29L14Y310WKDOMR9P90N6EAOPJP9H4ENCHWX20N4KEFBZTGMG0ONZQ6VPV9YS4LXT44L99IPF8LQXT8BJA15EFE57B3EHVRP5UFOC4K9VY9MLUDZN8PKV5YTONU8YRLR5Z0QWK57Y5LTSXGM7MI6J7TSNKZX1IAJAYV9XDSO3DCPS48FURV08H0GLNN7MLCMJZCZR704OM90AU3W4Q9I753ZF6SJN7G1CA4JQBQ59FAAQQT4NSMLMN4DY5I96ZDWC5NCB4NUQYDNH6N3CP6NC277ITOE2B8AXV9FITFG7TEXF14XWND3W578BBDA6KG7BVOKD1UDMSR2TVYQT36FNQE4X4YJ6LL3CE50YI5SOW0FHTLTONVMQDS4PFH4F4BK0F4KQ3TRT06QK9663FO7LQ6157FG9Q0KD9DPGZC2SJF02DL9MQFCWRHGHWW3R1HDX94FY5G4CPQZG53FO394IBA9YCRLCA3VGNQPL7DZ1L44DSK74W9Q0M22OEPL1ZJPZMM633IA0NJENC2CTZ00MRU2EQR3QLI9OP36T6DHG6DG4BKI4U9ARVRMCO5FARDQHN27EQJFA2DUHWIGLXNBXA6OH1CNJKJ4QW0S0XUZBSGPK7WR56OHF7NT</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021108</td></tr><tr><td>39</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>VJ94DIUZMA9AQJ0IOX0KDG6M0RXM3CHDRGA3ROIFP9UQU5LCX7HA3SEFS1CDKHX0XGBISTXST85LGO8WBGZ3IGAUIEIRB0Z94ASIJF349P5IR7NCP8IRAH820FQUE24RM29ZBF5HJ2JFGPEJIS766C5EJGH8425QWL09RLTGDX2K3IYAW1T3GHA8JXG35W87C1UDB4EVICJVTX5RW8OPYP4KFX4ZD7KO5NVHSSCM3WUI6VC83POII2W64420MWINF05OV4M35LK1QGGLLIY0XGKSIXBDAV51ZK40XKYH4HEOTLJJJ9ZAWCSSWFQ9PDQK29K1HJBWHMWPXYI9UDRZ8CVW1EHU8J0LXBBIXFU6LAO9QNT44ALUK43653R788GI0T0XBZ0H6JZHAG9AHQ18ZD9GP0P36BFVU4176NUCH787MIS0GHV677E5YH8IJJHQB38X7AGCHAVA6DZ1IL3OWA5GTB7TA423FYR5CJVQ2568OJ7WR5V3383PHGA4YEGPFNWMYTJ293ZOPDIETTN3SCCGPKI0VDHV2IWHA3TU4S67KQ6BSTFHMV47A8JALHUHAGH2DLZ1BRY6IH77H9EZD1POPI5MWGTNTFD7LQN187WVK90Y9EWMLH0MVCFNIAJUKTVC8MQ9DO129CXUQSQB50UDO22BORVACCKPVI6MP56804X8XUMJFUG2O84ZZPJ08VVKGQB0SGCP77C05I4QZXBDPVFV8AEVSA6NCA7RBUJNQXEPP8J6GFXVSCLR7OJCD25VZEZIAUBV0J3BFZDKO8DNAULKLA5R3OH8NIC8ICTS6H2POYFPM5XZUCLIRTYPEOWJ0JC2CZAC5SBWJSKQVPB49651YXKU250RPSESX9NKUMS17WW2ASJDS9D5DSKHO6K682WPLK8X9Q13O0NWV0XYRLURJ53RAAZYCNXFH9IW7U6W7N96RIMLR4XW1TZXGQ9PZ3EW7KZPVYYUKJNJW3EW</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021145</td></tr><tr><td>40</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>VNGV8XT7DT63FCUI52UGIH9D3EFJ3BRGBIF74LQMED010R0DQJ8MDAK3R7CZD0OFNNJWZ0IYF9OA8RZRIAYQC087CMGC9BJHISVGKHX60GEUHFK8KIKLXM5JQFV8O683P3D29QUH6LOEC9DRBD1DS5J8J75GBOI7ZWA80A1N3O8EG0C8F4CD856IU0Q9MI30D7N50TBKQI777JCO4RIOJQVWJRJLHZM4R5I43TT1YYJPT7YEKMCW45K41OZZBWPXWWOEMOV5DSWHGYCZX44X6L1KKC0OARPAZ0SQBM0A7PA54VVQ1QHRHHGPZO2GX1GH0F5GGHGJN6JE4SPGAMOG7MNPTCJH8HVALWZ8AYEAW1CLZ1C8EKY1RFZJE50KPKYEEYECM2G7C0WEITANIIEEYW9YLQ7MRSQPNZSZPVGQWQ32L94IAJ2BXMJQIAXM38I7X1Z7AIABZWPDOR1GABACHEC4S4P4N8AO4MNN7HL2DQI0BATG9ZGOLHCBWVKNG0QIV1D61V1YSFEHGZDJ26GQGXRZ3YBO9Z9QHWGBC1EALJ76D24ZIMDP1BY3UO6U0XUKNYKTZNY9SRQG7WJONYBJTHPK984EBXAZF6HDC928LTHXIC6O0RT5XHBN8AA4MCEXBG6XF4A3A68PZYZDRCSITA0G1ZTP9MESKDWZH2AWBUW3I3T7BCV8WJ8008JE27D89L8KDBZBBP5LCE9Y9VWAVBB9KCLE7JF9BACVOD29HIA90297K6QBFEZDSPHTYS1VWWLAJ1JOT81JOELA16D4626S93MPSURWQB4QSD17K7JOYKDRSLS5JHB04YLF7IHIXEWMVOTVUMG5OVJD40MI9TIZ5JR9GLQPTE8JMOXD8NBUIO1A8TO464X20K61SIHORIC4W5PFB6QNVOLXTS3UGR8PUIZ9NNHJNIERHDJD2DEMKR6RWWN5899ILX1DZ01RA3A727TH2P0Q8WFKIZL35DME</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021147</td></tr><tr><td>41</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>W7URDILMXBAAUQDVDNKITZWCIUXWXEK3APE0BUEUQFT7YUURIJP713GOAA4XHE23VALL82FG6M9QGHCQ2SNYIUNBWHRSMX9NQ9OCNOXMNN7VFID74E3PC1D4TLKATNWF4BBN2WOHKBIBLEJQ2QP6SOKKT5XVEIXGY1D70HGU09IZJAR5AD134G16JROAHP8ADL06Z563LA0DCX4VBESCPHMBZZT3JDSCUOLX6UPM3FBOJHBE1BTU11ZAQNBYFXS1SQIRW2P3MQE1ROUE03F4VG14C1GYWFNFF7KNCR2LWONTZ27IPQD49P09JK5TU1N1R0NP35WAVKTKR20X1M9ORUGKOGMPVN03F26YB488LWD44SEO8LYN38OLJOVAVG8L61F956YQCOJIBW7VBESOM0TVKQFHZJDAPGLI0IAZUN16BWKAJ8UAUBX98KXH4WD5JG1874GFCRXQI25STKR9B8WU1RD6T8LQ5RYHVHG2L6QWW290N957IH6D5LMOEWUNZVOGGKFVQSTB62K8LBSTJXB90MO0QTRTTTP5J8N9T7R5ORB664L9L4JD6HH97DOOQ79GISDA7KA8H0ZZ5GTHUJJU0SIZYV6PDDWMJ4KCQQVNB9XERCRLOW2Y9TENLSZA8ZJ5NNB9YCU9WW52OI7EZYHIEG328LOTNME2Z03PI7D4VKHHB288PWGGQO6FGUQSCBV66OGXTGY194UT98XMF9TZ68B28NRBYL1U0OYY31D7RQMB3L43O8LCFSI604QHUUF6EUSCWBR7BRE15BCY1WDXRXBU9WUT2IVRHIMU4ZS4RB39QNCVVHMBI3L6T1VXEXBDXSAXYNA4MUXIREA9MGQK96JPKXSXCHCHWZTNZAPNGDZGYZ77K9F30CURHSC3HX2CHQ1I3RSPK60DP2D1L3W1ZJOAFA5NHGLY5ACS2TOTFH6T5OQINW6FK7DE5ZPGE2G3P1Q250ZCCQ6C2Z3F3PO6</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021330</td></tr><tr><td>42</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>WFLHQYPFH7KZ3CA15TXZIJKZBC7GC5D0VHLWMI2AAPNBLWI1OAP85FM6TXUK0UQQ0YOLQJQSJFSRTQM9TKUBB2Q67Z3KPV5JFDBTSW8D91JR0DLMF2TRFJ02W263SLCDPLANCPMX7V5C5YLMK17U7LG3CYW41BE9D4R1PL3R0DUEMI0EV1IDIRC65ENDFB5NIL92YR2S486B8NZS9YAKF4F5ZW7TR6R7T59IIFGQHG659L4PVCI3J2VLIZWIAX0UPX9ZW2BQHABXMV7CD1V0XIMMQ05T6ORQ9L9BCTHJLCH8WHQ234JSDL9K46OJO4MT31MI6MSBJ3FU29CY4Q03XE0RBAHNLOJZVQA69AT0M2JVNJ9RNEWM21EPB32V3V86JTMCKZS4YPFGMU72RGDRHXLM8GCCCX6L7NQGO8353XRZJWAGEB7C803TASROCAUR896VIAE5NNYKATEU7ZTKEHJ6S88LUGXXUAQ6R0CF28YJCB9WTHSKQFDFU155H8SIXKOHXUQR58YNV9JQDE4CZ6F3TDDCU50V90WG7OKTHVXF2IWQZJEE9JAQ74VDITPTFS8Y4UXFN8G5QX4F0224YUFXA0TZ4HDIJ9ELSPIJ1C7PZR40SG3BIX32AZ2CXZG80GFB2MHIEEIZ8KUQ039FAPMG5V3JPE5N4C27LTX5LYTYYH0NY0V3KYOECAPHTUK0ENHG6P2PZ6LW0PRJTBREQVT5YHB143H571654MP0UIEEIEZE0DE2GERRDU7GMOGOZ81QAX84ZF0LCITGVZJGSAVPD1ONKEY5PRE0ER07OASLFWWTJVU93DC08N1H26RQ6MIY9VZPJF6A7X7OSE7BQ3WXBC1ULLXO0DPGWHKBR43JALNYIYUKEME1LYCWO6HVVDX3CMJQFS530D1ZDGEN8XDXCPEAZ8CPTM0N0HXBEVMQ2HK2SU9C5BKS9Q5DX6JJ98UB27A0WKMD6AYJMXJITDBS</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021316</td></tr><tr><td>43</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>WT1Y4CMNJC3UL9QHDK9D03A54IVDGNTA37C9CIJVZR4ZUPWDM5HHJN49ZVT40BSLGTSH9CY45IZ9EHFFMXZWEI246LHKK7SDJKU0EFJLQNHL3QYQG60Z67DJPL0EH3JTQOPPS53WPH8XQ6M1SR26PQJSDYO84ZKJOBA1LOHTA8WGBUWYR7TO0TKVJ7V6RKGMHNVB6DLFBH88YXU0N7RUDYXYKBX74EZ6RPQ7W1PKSKDUAJTDQ6YFZLLUKOUG6TCZ639Y4O945FSEC1D98S73UD5BKP3UGUUFFZX2DO2CFFW45K7TTBXJINGHWFSI3RMGXRHGREU7DZ9T9M1PF1FA7SEPBR2Q5ICZ7ONCI1YR9BJ3NNCWX8HP4K57DKLUU8FXUZLZY2BQ0L326O8XMXPJCV8KU89ELNZH02REUWDESVAPFKBDZVVN568D3UXN05QRV85KUKAXQ2391BQSB2TA2CFKU6KLEZBBFEP6QXRNCI488CM3UDZOLFR7LP6SUH8QPNKG6FHNOG8VDQ5C2CXFFV27WFEYWYIY0ZM9AQL48XFLZ4751AVAEF2FWIXVYBFANZTA0XPMROLO161IAVLD6SVJ8OMHD2P35G5XQIEO0JR6G1CDXF1IU2V3WLYWBBTAQJDUN4YYNKUJZ1D1RG3UAF87TGZ41U1O79JEBEV472K0V9HG39EV6SKUNVE7RXURVZEVFPCG6BYV939NEAUW4Q90BQDXT4WQT1MI6UTAPWPMP89GHK4MTRVOJEOZHAPZA3PB43VGNTITGS7R4ELONJ7KY4E3KYWNXU7URH1W1YJV6SBXADORZTDN60EBYHRL4Q3HA1QA3GGM6017Z1OSFY6Z80D96K1ZKLM1ZDNORSZOJ5835MGCRRPXNCF9WZCWK06X34DSP70XNMJ9SK00M085844CE2HY8HB8P7KU5A9EKTGKPF7T36F8OPP5I60R3GKALJEUF8EOUE8SIMMN4CBO</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021143</td></tr><tr><td>44</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>X33AMSDTARHOB5VTHV3DVSBTTN0SNXF4DUU38GXR3GL0OT0S5FIIZBKTWLAZ5JOC2YL6PB7ZJGVPOXXBVKMP222XCU6BXPD3PCVLHVWGWWYJHYWW0LKSJHJFAQMOOXEVKTCBAYPA79EOZN06I0WSC5ID8RIJDKZR6D2D1VS2AYIEPRYG8B6R94UCT3IJK3JD8U4AWEHMOG1R3SG15H1C2GRAN5MLFQJBEVM1VP0JXJXKQEHLQO1I83QQUVJL8O3XML8BXC899DNHFVCUAF9DD8G3SKQOIDFVTCKPEC1OJSA12GUYA1MVGB8Y476JVRU5WAYKICKDAVD6F7KDJLFQSOCYNJBSTCHBOVUBYQJ757KA0MGMC82TMVHVXNIED6YQNECAWHOKDZ790RYI164SICWEYS1H6EGXU1X4RAHZB9PG7HVANMX2RPA36DCP3T48382HZR1UY6JAPGHZUW1KE8CENZJJCJETYPN3VABZAGZGUGTPCSK80LYQEFKVXO4CI3JUO5USNLGNWXN1YLXZWO0LF78UN1OIH66IFF7XJAUC4DOGS0BHK1E78E9OBS3630SCIZJWLQK7DKQWMO8QWWD4CR6HOFYYAY0F1QA65NUSHV6BN7P9SB2N3JFH087TAMUEZKXOMO8Q03MC55UKHL4URJDBWPDX06PU4VCFCY7OXJGCBVABJOF85MOE0EPFJAU3VVPSPJ2VUJWOL9DYBUFAJ9CM6ND0MQ7DIYDZ4NI6PHBODTG5JJ6GQ3K955CIN199CFKOJODGECDT8E2HHI05BU1OXA392JRH8VXDIMFIZNM8BHZYK7MI1P6W7TL2KT1QZEACDYL4QHZSCP5R9MP96OCMS1C4G0H0EXKRFD4BIZ98O36JQSVLNKBAJI5AIXNVYEAX3957BYM62J31UMK9R9D5MMYKJPANVBUDZQDXDD9UFB2EMWFET3T8PUN3QM3OCUASFYK8RR13J7MD8HDB</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021109</td></tr><tr><td>45</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>XHRHG5P4E1MNTAYYVD0043DMLVWH6IBW8CP503J9H4H5K3TK194NR6QR9MMN69EF4T7U16WA53OVO7M9UYK0T1DQTZY1ZI5G0AZKZE56ONMAZ3OGCQSW469J5KKJH5B6GW0VFOZPV0Y49PJNAAGHQ4FVO3A4KKWDTFP2LMB5X9NF6ZA1MSPD5ZGAUS4YUWSTKERR4CSSH0I2QL5VLXHBBMSWYPEJY575185PI294Y8FK34SY4J9FDKR5HFY48HF4P0SLZR84OR6EMUMAFM7SWST7MCVI4J289XZB9QYDRNNYNTZL0CYKNC40ONWFI4FI68CVJLG96BR3X9BW36KYJ4Q30UMZ3OR1VXA9JLMIMJ7VWSYTPGJ8FGYK0IW8WZFZ8CF6WK9OPXNSGMXR1WRM7JAQLTDRVDLNL2I0325R4DK1Z40KGSNUCTWE0DEZK40SKV4OYODA0OFS14AH3XLT99S5RDC8CUI9YVOWQHV82L87C905907UOQ04CN6ADZ2AL388P40L695SWKTVXUIQJSR6RDEKOLBZJ8ZYWL4IV5VXVI8QG1WYPCC7FGGCG4FTI0TIMT7E3590Q61D2PD6FYRB59SB8WMR79UR7GBBOHHQT2C0THSOZ0DFP39U9SY8TMHK2GRYD638GL942B3936IT7A0DGSOQ8595I1GKR7NSR0TXQY9W5DU3B6AL1KQ3OSWTQPBUEAU8LSK3SOAWB278A340MIQDAPLOIO973MUU4LJ5VYC1MFCUBGWP2LNSNOYJ88WMBWOH547G68KJXQBHPJKMST739RD2JJFIUP8W99ES4QWZSO1AA271ROWE56Z7MUP4C8IQ0PCZQTM9K361P41JY9LBAB165DFCWUW82FK780DVMVA00PRJ5B3AUH5UTJK7H4NTR0869ZF6JVGCH658BERC6IPFQ9QH2PQT9L0B3BQTGXQIKBXTH5ZLYDE9ALJKXB649RPZU4OZM127</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021389</td></tr><tr><td>46</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>Z31VB5RQVOVACCYUD8IB5Z2O5WBOY6AVARNKZCEBKC0UYSWWRIPQWGSX09UMH9WC32X5OV3OKSS8TSP4OSO2IT584CBW9JA6XKJ2Y02HAJSAAVT74BVF4JQS70CTXXN4GEYC4JDHPWS32Y99NLG1E4XL7IXVFDJ0CALDDI5J82O5VMRIQIXS3HZVMX784Q0GDSK8Z1RS2CLQYHC3JCMW2XBXN7QJ54HTCQZSA0QQ30AWVFBBCHUMWNJR0WFAJMDJEW8SDAZMYNBDN1786BWNST1M559V9M4UFU05JL6RFJ57GAJTZ8B5B11HLTMUAMKNDA4YHD63ZII5H53KJJXXL7AX9CG2STTZ99BJ8GCG1MFXDPGNJH6XM73YPYXRP95I5OALBHI3ECJG2C2FHRJ2DBFXSNMGMGAXC33B96LWCNYFEVK8NRPOEA9WS7LAXYZATNAJOWSEZ10VYZN079ZSW6F5MXEDQDI8HIR9AONCFKZGSW44QAGV7F39FXVXDWJBAA11URNEZGZD2BRDDJYF40HRIZB2S6STOASORNAG5FYWWXIQ8WPEVVMHGNT7E644RT8M0QN6QZKRAECEE40KDJ6Y7FUM9WLSW7GUCVL88LD859SY1ZY3KBA2QU0RQVTVZ4T2QN0071KVZ4AL6M28CHDWD6XAQK3HHOD0LUJTTRZGGSG1KWDA5G3HCRGB6JZX3F7NXLXOWD1AYBH82JMM1VKEPYZS52A9DES0ZX07V4HTTWYRUJU5RJ3OUA6ZMRQ7YMXKIT4I0A4UCY58W06TOJBI6R9D94PSW4SBGF84QKJOM05ACVGT5OR8A77YF6XNTOWGUCCB6Q1SQQOO0XZC3BUGDGKO8KDBSVERUFE0HFRH4PA5JUP0H2G49IPAQ7VM7WAMZA9BS4QKUV7YHDQWB2H8ZGOMOQ0MM6AI8OCC0F06L49QD5ZZK5DGAEEE2NDK899RE695BIRX8Z425OTA9KW2</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-021326</td></tr></tbody></table>

</details>

---

## Defect 17: EMV Card Sequence Number must match tag 5F34, or be three spaces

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

17

</td>
<td align="left" valign="top">

**87 test cases · 89 test data files** (74 positive / 13 negative)<br>**DEV status of these test cases:** `pending_sme` 87 · `needs_client_input` 87 · `requires_review` 79<br>**Example:** **TC-021081**<br>**Test case IDs:** TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021118, TC-021121..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153, TC-021308..TC-021318, TC-021320, TC-021322..TC-021333, TC-021387..TC-021391, TC-021393..TC-021398, TC-021425..TC-021429, TC-021431, TC-021433..TC-021434<br>

<details><summary>All 87 test cases (ID - name)</summary>

• **TC-021081** (BR78_TS1_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-021083 (BR78_TS1_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021084 (BR78_TS1_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021085 (BR78_TS1_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021086 (BR78_TS1_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-021088 (BR78_TS1_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021089 (BR78_TS1_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021095 (BR78_TS1_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-021096 (BR78_TS1_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021097 (BR78_TS1_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021098 (BR78_TS1_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021099 (BR78_TS1_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-021100 (BR78_TS1_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021104 (BR78_TS1_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-021105 (BR78_TS1_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-021106 (BR78_TS1_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021107 (BR78_TS1_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021108 (BR78_TS1_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021109 (BR78_TS1_TC20) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021110 (BR78_TS1_TC21) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021114 (BR78_TS1_TC22) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021116 (BR78_TS1_TC23) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021117 (BR78_TS1_TC24) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-021118 (BR78_TS1_TC25) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-021121 (BR78_TS1_TC28) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-021122 (BR78_TS1_TC29) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-021123 (BR78_TS2_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-021125 (BR78_TS2_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-021126 (BR78_TS2_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021127 (BR78_TS2_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-021128 (BR78_TS2_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-021130 (BR78_TS2_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021131 (BR78_TS2_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-021136 (BR78_TS2_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-021137 (BR78_TS2_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-021138 (BR78_TS2_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-021139 (BR78_TS2_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm)<br>• TC-021143 (BR78_TS2_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-021144 (BR78_TS2_TC14) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-021145 (BR78_TS2_TC15) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-021146 (BR78_TS2_TC16) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-021147 (BR78_TS2_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021151 (BR78_TS2_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021153 (BR78_TS2_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-021308 (BR78_TS8_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-021309 (BR78_TS8_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021310 (BR78_TS8_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021311 (BR78_TS8_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021312 (BR78_TS8_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021313 (BR78_TS8_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-021314 (BR78_TS8_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021315 (BR78_TS8_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-021316 (BR78_TS8_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021317 (BR78_TS8_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021318 (BR78_TS8_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021320 (BR78_TS8_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021322 (BR78_TS9_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-021323 (BR78_TS9_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-021324 (BR78_TS9_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-021325 (BR78_TS9_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-021326 (BR78_TS9_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021327 (BR78_TS9_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-021328 (BR78_TS9_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021329 (BR78_TS9_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-021330 (BR78_TS9_TC10) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-021331 (BR78_TS9_TC11) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-021332 (BR78_TS9_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-021333 (BR78_TS9_TC13) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-021387 (BR78_TS15_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-021388 (BR78_TS15_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021389 (BR78_TS15_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021390 (BR78_TS15_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021391 (BR78_TS15_TC8) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021393 (BR78_TS15_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-021394 (BR78_TS16_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-021395 (BR78_TS16_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-021396 (BR78_TS16_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-021397 (BR78_TS16_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-021398 (BR78_TS16_TC5) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-021425 (BR78_TS9_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Product Code contains a character outside its character type (N) → declined<br>• TC-021426 (BR78_TS15_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined<br>• TC-021427 (BR78_TS93_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-021428 (BR78_TS92_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-021429 (BR78_TS106_TC1) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined<br>• TC-021431 (BR78_TS2_TC1) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-021433 (BR78_TS15_TC2) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined<br>• TC-021434 (BR78_TS92_TC2) - BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-010` · Medium

</td>
<td align="left" valign="top">

**If EMV Chip Data contains tag 5F34, EMV Card Sequence Number equals its value as three digits; if tag 5F34 is absent, EMV Card Sequence Number is three spaces.**<br><br>**Why this is a defect:** 2026-5 says the field carries the card sequence number supplied by the EMV chip card, is required when the card includes it in the EMV data, and is sent as three spaces when tag 5F34 is not provided.<br><br>**Effect:** A card sequence number that disagrees with the chip data describes a different card, so the request is internally inconsistent.<br><br>**Fix:** Copy the tag 5F34 value into EMV Card Sequence Number as three digits, or send three spaces when the chip data has no tag 5F34.<br><br>**Review:** ❌ confirmed - EMV Card Sequence Number is populated although tag 5F34 is absent from the chip data; Element 188 (p.477) requires spaces when 5F34 is not provided.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "Identifies the card sequence number supplied by the EMV chip card." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "For transactions containing ICC Data, the Card Sequence Number is required when the card product includes the Card Sequence Number in the EMV data." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "Note: If EMV Tag 5F34 is not provided by the card, send three spaces" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
<td align="left" valign="top">

**Worked example - TC-021081** (BR78_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "210811",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",  // ❌ ACTUAL "025" → ✅ EXPECTED:      [D-EMV-010]
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVCardSequenceNumber**<br>• **Actual** = `025` ❌<br>• **Expected** =     ✅<br>• **Corrected value** = `   `<br>• **Note**: tag 5F34 not in EMV Chip Data<br><br>**Check by hand:** [TD-TC-021081.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021081.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVCardSequenceNumber` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 89 occurrences of D-EMV-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVCardSequenceNumber</code></td><td><code>025</code></td><td>   </td><td>89</td><td>TC-021081, TC-021083, TC-021084, TC-021085, TC-021086, TC-021088, TC-021089, TC-021095, TC-021096, TC-021097, TC-021098, TC-021099, TC-021100, TC-021104, TC-021105, TC-021106, TC-021107, TC-021108, TC-021108 (step 2), TC-021109, TC-021110, TC-021114, TC-021116, TC-021117, TC-021118, TC-021121, TC-021122, TC-021123, TC-021125, TC-021126, TC-021127, TC-021128, TC-021130, TC-021131, TC-021136, TC-021137, TC-021138, TC-021139, TC-021143, TC-021144, TC-021145, TC-021145 (step 2), TC-021146, TC-021147, TC-021151, TC-021153, TC-021308, TC-021309, TC-021310, TC-021311, TC-021312, TC-021313, TC-021314, TC-021315, TC-021316, TC-021317, TC-021318, TC-021320, TC-021322, TC-021323, TC-021324, TC-021325, TC-021326, TC-021327, TC-021328, TC-021329, TC-021330, TC-021331, TC-021332, TC-021333, TC-021387, TC-021388, TC-021389, TC-021390, TC-021391, TC-021393, TC-021394, TC-021395, TC-021396, TC-021397, TC-021398, TC-021425, TC-021426, TC-021427, TC-021428, TC-021429, TC-021431, TC-021433, TC-021434</td></tr></tbody></table>

</details>

---

## Defect 18: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

18

</td>
<td align="left" valign="top">

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-021114**<br>**Test case IDs:** TC-021114, TC-021151, TC-021182, TC-021212, TC-021244, TC-021274, TC-021305<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-021114** (BR78_TS1_TC22) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021151 (BR78_TS2_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021182 (BR78_TS3_TC17) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-021212 (BR78_TS4_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021244 (BR78_TS5_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021274 (BR78_TS6_TC18) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-021305 (BR78_TS7_TC19) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-021114** (BR78_TS1_TC22) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021114.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021114.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "211141",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-021114.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021114.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-021114, TC-021151</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>5</td><td>TC-021182, TC-021212, TC-021244, TC-021274, TC-021305</td></tr></tbody></table>

</details>

---

## Defect 19: Partial Approval Indicator in Table 009 contradicts Element 121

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

19

</td>
<td align="left" valign="top">

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-021084**<br>**Test case IDs:** TC-021084, TC-021126, TC-021157, TC-021188, TC-021218, TC-021250, TC-021280<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-021084** (BR78_TS1_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021126 (BR78_TS2_TC4) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021157 (BR78_TS3_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-021188 (BR78_TS4_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021218 (BR78_TS5_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021250 (BR78_TS6_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-021280 (BR78_TS7_TC3) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-021084** (BR78_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021084.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021084.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "210841",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "049",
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
          "VariableInformationIndicator": "009",
          "VariableInformationLength": "001",
          "VariableInformation": "0"  // ❌ ACTUAL "0" → ✅ EXPECTED: 1  [D-VI-057]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-021084.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021084.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>2</td><td>TC-021084, TC-021126</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>5</td><td>TC-021157, TC-021188, TC-021218, TC-021250, TC-021280</td></tr></tbody></table>

</details>

---

## Defect 20: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

20

</td>
<td align="left" valign="top">

**6 test cases · 6 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 6 · `requires_review` 6<br>**Example:** **TC-021088**<br>**Test case IDs:** TC-021088, TC-021130, TC-021161, TC-021192, TC-021222, TC-021284<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-021088** (BR78_TS1_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021130 (BR78_TS2_TC7) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021161 (BR78_TS3_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-021192 (BR78_TS4_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021222 (BR78_TS5_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-021284 (BR78_TS7_TC6) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-021088** (BR78_TS1_TC7) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-021088.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021088.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "185085829506306840824442",
      "CardDiscretionaryBlockData": "137738181506176187110896822210751758319417750329011",
      "EncryptedPINBlockData": "8C146608131B8A9A57906A3C383B703C059E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "210881",
      "ApprovalNumber": "NHX653",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4032952557",
      "JobNumber": "5684383254",
      "DriverIdentificationNumber": "2622660333",
      "FleetEmployeeNumber": "1144941570",
      "License": "5463300289",
      "JobID": "167738144546",
      "Department": "529602769619",
      "CustomerData": "305620805347",
      "UserID": "953816283792",
      "VehicleID": "24114034",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
          "VariableInformation": "65649114"  // ❌ ACTUAL "65649114" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "O0D5Y0HPL2UAB5RWTQ0JS5Q5L0TP2TNW2QY3M6BYA4DCX7DVS26FQHMQ2JZV0Y0D333EIDNN9FD2YA2EA1N1ROFWNJ8316OZGQU1H5FKKA0OYE02QDHO4C7OGQ4PJ36RJG9KH0SBS3AARKMGNE2WCYOUHTNAZOZIFN9ZCNTWD9LO93UI7DCZW5TB1WVCAAICRZT1IKDTHEDNM4BBM8M6V0MO2DEZ6O544K8T73Y457HH2570Z8NSHZXZ077BX6JE5BLNQ8K35JCNXS0IICI6HK14E56V60Y29TW6M23QJYUFY6WP6G1U6U14J1D45IQ28C851SKBVF8U9HTYGT3V7EIKDG6I0NNR7FCIEO1EOKM9CNEO1GFXC0J063GT1OICN8SLRIBP1XNEBIYMZO700Y1SZWU4FDDZSN7WKPRTQNQD0LJCBBNL461NEUK1ACPDS3DHV49JILRQCMKOFELRWW54KCJIIY5AR9SVAN452QL97O085O4M4NUF435CDQ7YSDDX6L56SKXVDK30EGZD4IFBGWL06C5D9SQ7JEW6W2DS6KQKKFEZFOL51XA03HPNJQN60LQQH5S16XKNWP279Y57SBQXOJI4NTQNOR2RUGFDL3UENMB4JQCMF06ZGUBZJT7Z4DL2NFWH0P9LM5YLS35HYV7E9IR9J4DDA5JSUA8B7ZFFGOJ0I7788QDD0L8VNBDVCCUY7VC1WHKEED2A3DW6VWL9OLYVDR9DY1BBYUNDU74JY8YQR5K52Z9XFZ1Z82X8BLW49CWXR299SIOJHAU5QG56MARSYN5G0ZYTXJYEPKNA95994EI2XCFA7TNT65YQ11YRUP6RH2BXB2ZRRD8GUZZEYO6F82W7YG56IMOY1HO80IWMBOH3WAT5GZ5GNZLJ9566FCYCW5ACZ8UOHQ3BRF0VK9C6ZF4ZEFP1ULWFRUG2XFP6OAYV1FNX350BKO45WFE039VURBLTDRYIZXYP"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `65649114` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '65649114' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-021088.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021088.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>25811996</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021130</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>65649114</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021088</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>04490885</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021161</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>50982549</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021284</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>64942661</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021192</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>68343449</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-021222</td></tr></tbody></table>

</details>

---

## Defect 21: Token PAN Suffix is sent in the request although the authorizer returns it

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

21

</td>
<td align="left" valign="top">

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-021296**<br>**Test case IDs:** TC-021296<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021296** (BR78_TS7_TC12) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-021296** (BR78_TS7_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-021296.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021296.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "059"
      },
      "AccountNumber": "266276788542912990105911",
      "CardDiscretionaryBlockData": "829312737757162128645442084945015639104952464570790",
      "EncryptedPINBlockData": "D765F3D3BC7345335F0A78F00E34C677FE7F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "212961",
      "ApprovalNumber": "LH9FG4",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8484170296",
      "JobNumber": "4551494219",
      "DriverIdentificationNumber": "0755046959",
      "FleetEmployeeNumber": "2682758195",
      "License": "9609612353",
      "JobID": "054371935149",
      "Department": "485307317693",
      "CustomerData": "624125517414",
      "UserID": "010766928368",
      "VehicleID": "18435807",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "TokenPANSuffix": "9878",  // ❌ ACTUAL "9878" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `9878` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-021296.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021296.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>9878</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-021296</td></tr></tbody></table>

</details>

---

## Defect 22: Step message label does not match the transaction actually sent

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

22

</td>
<td align="left" valign="top">

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-021393**<br>**Test case IDs:** TC-021393<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-021393** (BR78_TS15_TC9) - BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-021393** (BR78_TS15_TC9) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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
    "100",
    "102"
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

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-021393.step1.return.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021393.step1.return.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "059"
      },
      "AccountNumber": "369239998772897168067471",
      "CardDiscretionaryBlockData": "945069141892171398284415956287980922144619724182047",
      "EncryptedPINBlockData": "00148E6BE0D5C3F6F4C66F7EA418015F8715",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "213931",
      "ApprovalNumber": "DXCRRC",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7829403306",
      "JobNumber": "3558399678",
      "DriverIdentificationNumber": "7597215776",
      "FleetEmployeeNumber": "0088702427",
      "License": "9090781804",
      "JobID": "197535630648",
      "Department": "068049346037",
      "CustomerData": "704896853478",
      "UserID": "073238738796",
      "VehicleID": "00868338",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "9RCFKFTP1Y6FOKY5BYKJOCPA5AJRM15PDQ3MUE7BRWE3LV7D2ZIF0F78T5ELYTCI44M07BYMJ09734VN6CK6VVBB2B4W0FLKIPSBKUMM6489ZL2HJ3YOL5W933OL5D1PSHO8S43MVKEUCGRRR5UP1LRGFF66LUUH195VOOU0QGNK6QNDCM1IV7H5XYUGS03L03XS7XUEHDLYWCK13ASXFPABA64L2ZK41ZGZT4Z719I6IEXZN9J43FLQCDF5LV6C7KZC9FMVZ2PA4FMITJNG75QI4URE0GZ3LQAJVJFHY3KENA5N96UK2300B0HOVFHJ4Y3LZNQIO7IIOEKJWZHUWJ81H9RZM88OIX42YBT12FOK1PL5UUWMND46BMW39KK44LWJDQ2CJ22SE798E8T5GJKEQ3E9GVE5702CBBE6UKSNRZ5UMYQB1ASEIR7A42MOVK2FDE8JRNQGGYLHXFB0YP7XPGZD5Z4DBYLX0PD02GGI1XNEWNM1537KDZ8FEJ4ZUS9EHUAVK57W6SQ044VJQQS44LE5GCXLD5XBI63KS53T6AUJG77DNXHA1ZNXNTUUWIDU7TNO9Y0QNWYCTAFE5LKH8HDF92S9MSUUXBFURXD211ZWRB7NLQ58FIL0FSVI20E65V4XHIXII2YINXG7AYBCTQEX2ISHOE1KAAT57PBOPBTFM9FSZ3ILNFOCB4LQVSZ7M9EF179D90VCL4HRAQ7CMY8NR41IIHOS1UROUEH1RIU80ORRDR6ZVEGWD2TX1339KH7RA5CDPRTZDX56FMM9ZA4WQJNIG7P0D7N81T1HVTSH8K5Q4VJFXEB6W6EULHGY4MC3TRFOVIO1MEFOBRAA992UIEKDQT9BFAA3UKH6ZMIPQYTJCD2KO8EMVPC9GOUWC5V0OC6PBRJ5AY5DL0X3PZGUANTZQ44XTKUN6GZEE7Q4CTZ3QVB8SZUY2WUK36176CXPSLVDWE8W9I04TFD4"
    }
  }
}
```

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-021393.step2.void-return.json](<../../../Full-run-11_Dec/wright_express_fleet/test_data/TD-TC-021393.step2.void-return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "U",
        "CardType": "059"
      },
      "AccountNumber": "369239998772897168067471",
      "CardDiscretionaryBlockData": "945069141892171398284415956287980922144619724182047",
      "EncryptedPINBlockData": "19BA28C258A7769D6EDC9354393B6805433A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "213931",
      "ApprovalNumber": "0ZINC7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7979965922",
      "JobNumber": "0149762252",
      "DriverIdentificationNumber": "6111775478",
      "FleetEmployeeNumber": "1104137924",
      "License": "7546347403",
      "JobID": "752951715101",
      "Department": "614232842601",
      "CustomerData": "648004173796",
      "UserID": "855998720759",
      "VehicleID": "29376102",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/wright_express_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-021393 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 3 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)<br>• 14 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011752Z` · 2026-12-13 01:17 UTC
