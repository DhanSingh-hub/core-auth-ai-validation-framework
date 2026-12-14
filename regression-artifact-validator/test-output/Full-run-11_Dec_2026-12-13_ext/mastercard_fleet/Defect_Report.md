# Full-run-11_Dec - mastercard_fleet (BR4 BUYPASS ATL105 MasterCard Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/mastercard_fleet](<../../../Full-run-11_Dec/mastercard_fleet>) - BR `mastercard_fleet` (BR4 BUYPASS ATL105 MasterCard Fleet, build `full-atl105-ec9069a63e`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

416 TCs (371 positive / 45 negative; 178 multi-step) · 645 test data files · 219 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 397 · `blocked_verification` 14 · `blocked_no_test_data` 5; **status_reasons:** `pending_sme` 416 · `needs_client_input` 315 · `requires_review` 403 · `blocked_verification` 14 · `blocked_no_test_data` 5 (of 416 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 410 of these test cases (status_reasons: `pending_sme` 410 · `needs_client_input` 310 · `requires_review` 398 · `blocked_verification` 14).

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

Rules on 100%: 645/645 test data files and 416/416 test cases evaluated by 142 rules; AI review: 42/42 failure patterns reviewed; 5 test case(s) have no test data file (readiness, not reported)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**24 defects** (20 test data · 4 test design · 0 BR / scenario) in 410 test cases and 644 test data files; High 13 · Medium 10 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>398</td><td>590</td></tr>
<tr><td>2</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>244</td><td>251</td></tr>
<tr><td>3</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>136</td><td>140</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>42</td><td>42</td></tr>
<tr><td>5</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>21</td><td>21</td></tr>
<tr><td>6</td><td><code>D-VI-001</code> Segment 111 Segment Length does not match the segment's actual content</td><td>Test data defect</td><td>High</td><td>14</td><td>14</td></tr>
<tr><td>7</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>14</td><td>14</td></tr>
<tr><td>8</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>2</td><td>2</td></tr>
<tr><td>9</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>10</td><td><code>D-MSG-009</code> Loyalty Card Data Segment is sent without its Segment Type 108</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>11</td><td><code>D-PRS-007</code> Loyalty Program ID missing from the Loyalty Card Data Segment</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>12</td><td><code>D-LIF-013</code> Follow-up references an original transaction of the wrong type</td><td>Test design defect</td><td>High</td><td>14</td><td>0</td></tr>
<tr><td>13</td><td><code>D-DSN-005</code> Negative test does not actually break the constraint it targets</td><td>Test design defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>14</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>398</td><td>569</td></tr>
<tr><td>15</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>176</td><td>198</td></tr>
<tr><td>16</td><td><code>D-EMV-011</code> EMV Additional Information must use indicator 001 with EMVYES or EMVNOT</td><td>Test data defect</td><td>Medium</td><td>137</td><td>141</td></tr>
<tr><td>17</td><td><code>D-EMV-010</code> EMV Card Sequence Number must match tag 5F34, or be three spaces</td><td>Test data defect</td><td>Medium</td><td>134</td><td>138</td></tr>
<tr><td>18</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>19</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>20</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>5</td><td>5</td></tr>
<tr><td>21</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>22</td><td><code>D-PRS-013</code> Fleet card request is sent without the Fleet Data Segment</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>23</td><td><code>D-PRG-016</code> Loyalty card information sent on a transaction type that cannot carry it</td><td>Test design defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>24</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**398 test cases · 590 test data files** (366 positive / 32 negative)<br>**DEV status of these test cases:** `pending_sme` 398 · `needs_client_input` 299 · `requires_review` 398 · `blocked_verification` 14<br>**Example:** **TC-002121**<br>**Test case IDs:** TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002215, TC-002217..TC-002220, TC-002222..TC-002225, TC-002232..TC-002239, TC-002242..TC-002255, TC-002258..TC-002260, TC-002264, TC-002280, TC-002289..TC-002294, TC-002296..TC-002299, TC-002301..TC-002304, TC-002310..TC-002316, TC-002319..TC-002330, TC-002333..TC-002335, TC-002339, TC-002341..TC-002344, TC-002346..TC-002349, TC-002356..TC-002362, TC-002365..TC-002376, TC-002379..TC-002381, TC-002385, TC-002387..TC-002390, TC-002392..TC-002395, TC-002401..TC-002407, TC-002410..TC-002421, TC-002424..TC-002426, TC-002430, TC-002432..TC-002435, TC-002437..TC-002440, TC-002446..TC-002452, TC-002455..TC-002467, TC-002470..TC-002472, TC-002476..TC-002487, TC-002489..TC-002513, TC-002515..TC-002536, TC-002538..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002616..TC-002617, TC-002622, TC-002624, TC-002633..TC-002634, TC-002639, TC-002641..TC-002642, TC-002647, TC-002649..TC-002679, TC-002685<br>

<details><summary>All 398 test cases (ID - name)</summary>

• **TC-002121** (BR4_TS1_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002123 (BR4_TS1_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002124 (BR4_TS1_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002125 (BR4_TS1_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002126 (BR4_TS1_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-002128 (BR4_TS1_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002129 (BR4_TS1_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002130 (BR4_TS1_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002131 (BR4_TS1_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002138 (BR4_TS1_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002139 (BR4_TS1_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-002140 (BR4_TS1_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002141 (BR4_TS1_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002142 (BR4_TS1_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002143 (BR4_TS1_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002144 (BR4_TS1_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-002145 (BR4_TS1_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002149 (BR4_TS1_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-002150 (BR4_TS1_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002151 (BR4_TS1_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002152 (BR4_TS1_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002153 (BR4_TS1_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002154 (BR4_TS1_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002155 (BR4_TS1_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002156 (BR4_TS1_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002157 (BR4_TS1_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002158 (BR4_TS1_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002159 (BR4_TS1_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002160 (BR4_TS1_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002163 (BR4_TS1_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002164 (BR4_TS1_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002165 (BR4_TS1_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002169 (BR4_TS2_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002171 (BR4_TS2_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002172 (BR4_TS2_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002173 (BR4_TS2_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002174 (BR4_TS2_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-002176 (BR4_TS2_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002177 (BR4_TS2_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002178 (BR4_TS2_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002179 (BR4_TS2_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002185 (BR4_TS2_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002186 (BR4_TS2_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-002187 (BR4_TS2_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002188 (BR4_TS2_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002189 (BR4_TS2_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002190 (BR4_TS2_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002191 (BR4_TS2_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002195 (BR4_TS2_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-002196 (BR4_TS2_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002197 (BR4_TS2_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002198 (BR4_TS2_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002199 (BR4_TS2_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002200 (BR4_TS2_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002201 (BR4_TS2_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002202 (BR4_TS2_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002203 (BR4_TS2_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002204 (BR4_TS2_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002205 (BR4_TS2_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002206 (BR4_TS2_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002209 (BR4_TS2_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002210 (BR4_TS2_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002211 (BR4_TS2_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002215 (BR4_TS3_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-002217 (BR4_TS3_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-002218 (BR4_TS3_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002219 (BR4_TS3_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002220 (BR4_TS3_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-002222 (BR4_TS3_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002223 (BR4_TS3_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-002224 (BR4_TS3_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002225 (BR4_TS3_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Future Transaction Amount → approved<br>• TC-002232 (BR4_TS3_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-002233 (BR4_TS3_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002234 (BR4_TS3_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved<br>• TC-002235 (BR4_TS3_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-002236 (BR4_TS3_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-002237 (BR4_TS3_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002238 (BR4_TS3_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002239 (BR4_TS3_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002242 (BR4_TS3_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-002243 (BR4_TS3_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-002244 (BR4_TS3_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-002245 (BR4_TS3_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-002246 (BR4_TS3_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-002247 (BR4_TS3_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002248 (BR4_TS3_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002249 (BR4_TS3_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002250 (BR4_TS3_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002251 (BR4_TS3_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002252 (BR4_TS3_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002253 (BR4_TS3_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002254 (BR4_TS3_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002255 (BR4_TS3_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002258 (BR4_TS3_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002259 (BR4_TS3_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002260 (BR4_TS3_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002264 (BR4_TS3_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data, issuer returns 01 (New account information available) → issuer_decides<br>• TC-002280 (BR4_TS3_TC36) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides<br>• TC-002289 (BR4_TS3_TC37) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-002290 (BR4_TS3_TC38) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-002291 (BR4_TS3_TC39) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-002292 (BR4_TS3_TC40) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-002293 (BR4_TS3_TC41) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-002294 (BR4_TS4_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002296 (BR4_TS4_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002297 (BR4_TS4_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002298 (BR4_TS4_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002299 (BR4_TS4_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002301 (BR4_TS4_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002302 (BR4_TS4_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002303 (BR4_TS4_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002304 (BR4_TS4_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002310 (BR4_TS4_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002311 (BR4_TS4_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002312 (BR4_TS4_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002313 (BR4_TS4_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002314 (BR4_TS4_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002315 (BR4_TS4_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002316 (BR4_TS4_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002319 (BR4_TS4_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002320 (BR4_TS4_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002321 (BR4_TS4_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002322 (BR4_TS4_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002323 (BR4_TS4_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002324 (BR4_TS4_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002325 (BR4_TS4_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002326 (BR4_TS4_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002327 (BR4_TS4_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002328 (BR4_TS4_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002329 (BR4_TS4_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002330 (BR4_TS4_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002333 (BR4_TS4_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002334 (BR4_TS4_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002335 (BR4_TS4_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002339 (BR4_TS5_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm)<br>• TC-002341 (BR4_TS5_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved<br>• TC-002342 (BR4_TS5_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002343 (BR4_TS5_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002344 (BR4_TS5_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved<br>• TC-002346 (BR4_TS5_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002347 (BR4_TS5_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved<br>• TC-002348 (BR4_TS5_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002349 (BR4_TS5_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Future Transaction Amount → approved<br>• TC-002356 (BR4_TS5_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002357 (BR4_TS5_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cof = initial → approved<br>• TC-002358 (BR4_TS5_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved<br>• TC-002359 (BR4_TS5_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved<br>• TC-002360 (BR4_TS5_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002361 (BR4_TS5_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002362 (BR4_TS5_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002365 (BR4_TS5_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved<br>• TC-002366 (BR4_TS5_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved<br>• TC-002367 (BR4_TS5_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved<br>• TC-002368 (BR4_TS5_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002369 (BR4_TS5_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002370 (BR4_TS5_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002371 (BR4_TS5_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002372 (BR4_TS5_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002373 (BR4_TS5_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002374 (BR4_TS5_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002375 (BR4_TS5_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002376 (BR4_TS5_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002379 (BR4_TS5_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002380 (BR4_TS5_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002381 (BR4_TS5_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002385 (BR4_TS6_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002387 (BR4_TS6_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002388 (BR4_TS6_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002389 (BR4_TS6_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002390 (BR4_TS6_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002392 (BR4_TS6_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002393 (BR4_TS6_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002394 (BR4_TS6_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002395 (BR4_TS6_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002401 (BR4_TS6_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002402 (BR4_TS6_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002403 (BR4_TS6_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002404 (BR4_TS6_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002405 (BR4_TS6_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002406 (BR4_TS6_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002407 (BR4_TS6_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002410 (BR4_TS6_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002411 (BR4_TS6_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002412 (BR4_TS6_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002413 (BR4_TS6_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002414 (BR4_TS6_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002415 (BR4_TS6_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002416 (BR4_TS6_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002417 (BR4_TS6_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002418 (BR4_TS6_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002419 (BR4_TS6_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002420 (BR4_TS6_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002421 (BR4_TS6_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002424 (BR4_TS6_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002425 (BR4_TS6_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002426 (BR4_TS6_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002430 (BR4_TS7_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002432 (BR4_TS7_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002433 (BR4_TS7_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002434 (BR4_TS7_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002435 (BR4_TS7_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002437 (BR4_TS7_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002438 (BR4_TS7_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002439 (BR4_TS7_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002440 (BR4_TS7_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002446 (BR4_TS7_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002447 (BR4_TS7_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002448 (BR4_TS7_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002449 (BR4_TS7_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002450 (BR4_TS7_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002451 (BR4_TS7_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002452 (BR4_TS7_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002455 (BR4_TS7_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-002456 (BR4_TS7_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002457 (BR4_TS7_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002458 (BR4_TS7_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002459 (BR4_TS7_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002460 (BR4_TS7_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002461 (BR4_TS7_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002462 (BR4_TS7_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002463 (BR4_TS7_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002464 (BR4_TS7_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002465 (BR4_TS7_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002466 (BR4_TS7_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002467 (BR4_TS7_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002470 (BR4_TS7_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002471 (BR4_TS7_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002472 (BR4_TS7_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002476 (BR4_TS8_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002477 (BR4_TS8_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002478 (BR4_TS8_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002479 (BR4_TS8_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002480 (BR4_TS8_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002481 (BR4_TS8_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002482 (BR4_TS8_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002483 (BR4_TS8_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002484 (BR4_TS8_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002485 (BR4_TS8_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002486 (BR4_TS8_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002487 (BR4_TS8_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002489 (BR4_TS8_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002490 (BR4_TS8_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002491 (BR4_TS9_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002492 (BR4_TS9_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002493 (BR4_TS9_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002494 (BR4_TS9_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002495 (BR4_TS9_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002496 (BR4_TS9_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002497 (BR4_TS9_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002498 (BR4_TS9_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002499 (BR4_TS9_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002500 (BR4_TS9_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002501 (BR4_TS9_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002502 (BR4_TS9_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002503 (BR4_TS9_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002504 (BR4_TS9_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002505 (BR4_TS10_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-002506 (BR4_TS10_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002507 (BR4_TS10_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-002508 (BR4_TS10_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002509 (BR4_TS10_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002510 (BR4_TS10_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002511 (BR4_TS10_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002512 (BR4_TS10_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002513 (BR4_TS10_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002515 (BR4_TS10_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002516 (BR4_TS10_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002517 (BR4_TS11_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002518 (BR4_TS11_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002519 (BR4_TS11_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002520 (BR4_TS11_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002521 (BR4_TS11_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002522 (BR4_TS11_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002523 (BR4_TS11_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002524 (BR4_TS11_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002525 (BR4_TS11_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002526 (BR4_TS11_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002527 (BR4_TS11_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002528 (BR4_TS12_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm)<br>• TC-002529 (BR4_TS12_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002530 (BR4_TS12_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved<br>• TC-002531 (BR4_TS12_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002532 (BR4_TS12_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002533 (BR4_TS12_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002534 (BR4_TS12_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002535 (BR4_TS12_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002536 (BR4_TS12_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002538 (BR4_TS12_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002539 (BR4_TS12_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002540 (BR4_TS13_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002541 (BR4_TS13_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002542 (BR4_TS13_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002543 (BR4_TS13_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002544 (BR4_TS13_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002545 (BR4_TS13_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002546 (BR4_TS13_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002547 (BR4_TS13_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002548 (BR4_TS13_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002549 (BR4_TS13_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002550 (BR4_TS13_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002551 (BR4_TS14_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002552 (BR4_TS14_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002553 (BR4_TS14_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002554 (BR4_TS14_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002555 (BR4_TS14_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002556 (BR4_TS14_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002557 (BR4_TS14_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002558 (BR4_TS14_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002559 (BR4_TS14_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002560 (BR4_TS14_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002561 (BR4_TS14_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002562 (BR4_TS15_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-002563 (BR4_TS15_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002564 (BR4_TS15_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002565 (BR4_TS15_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002566 (BR4_TS15_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002567 (BR4_TS15_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002568 (BR4_TS16_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-002569 (BR4_TS16_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002570 (BR4_TS16_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002571 (BR4_TS16_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002572 (BR4_TS16_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002573 (BR4_TS16_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002574 (BR4_TS17_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-002575 (BR4_TS17_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002576 (BR4_TS17_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002577 (BR4_TS17_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002578 (BR4_TS17_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002579 (BR4_TS18_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002580 (BR4_TS18_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002581 (BR4_TS18_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002582 (BR4_TS18_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002583 (BR4_TS18_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002584 (BR4_TS19_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm)<br>• TC-002585 (BR4_TS19_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002586 (BR4_TS19_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002587 (BR4_TS19_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002588 (BR4_TS19_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002589 (BR4_TS19_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-002590 (BR4_TS20_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002591 (BR4_TS20_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002592 (BR4_TS20_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002593 (BR4_TS20_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002594 (BR4_TS20_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002595 (BR4_TS21_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002596 (BR4_TS21_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002597 (BR4_TS21_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002598 (BR4_TS21_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002599 (BR4_TS21_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002600 (BR4_TS163_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002601 (BR4_TS163_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002606 (BR4_TS163_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002608 (BR4_TS164_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002609 (BR4_TS164_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002614 (BR4_TS164_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002616 (BR4_TS165_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-002617 (BR4_TS165_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002622 (BR4_TS165_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002624 (BR4_TS165_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides<br>• TC-002633 (BR4_TS166_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002634 (BR4_TS166_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002639 (BR4_TS166_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm)<br>• TC-002641 (BR4_TS167_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002642 (BR4_TS167_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002647 (BR4_TS167_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm)<br>• TC-002649 (BR4_TS168_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002650 (BR4_TS168_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002651 (BR4_TS168_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002652 (BR4_TS168_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002653 (BR4_TS168_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002654 (BR4_TS168_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002655 (BR4_TS168_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002656 (BR4_TS169_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002657 (BR4_TS169_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002658 (BR4_TS169_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002659 (BR4_TS169_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002660 (BR4_TS169_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002661 (BR4_TS169_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002662 (BR4_TS169_TC8) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002663 (BR4_TS170_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-002664 (BR4_TS170_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002665 (BR4_TS170_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-002666 (BR4_TS170_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002667 (BR4_TS170_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002668 (BR4_TS171_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002669 (BR4_TS171_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002670 (BR4_TS171_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002671 (BR4_TS171_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002672 (BR4_TS171_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002673 (BR4_TS172_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002674 (BR4_TS172_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002675 (BR4_TS172_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002676 (BR4_TS172_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002677 (BR4_TS172_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002678 (BR4_TS173_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002679 (BR4_TS174_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002685 (BR4_TS1_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-002121** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",  // ❌ ACTUAL "126" → ✅ EXPECTED: 144  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021211",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `126` ❌<br>• **Expected** = 144 ✅<br>• **Corrected value** = `144`<br>• **Note**: fields+separators=144; field data only=127<br><br>**Check by hand:** [TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 590 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>126</code></td><td>144</td><td>106</td><td>TC-002121, TC-002123, TC-002124, TC-002125, TC-002126, TC-002128, TC-002129, TC-002130, TC-002131, TC-002138, TC-002139, TC-002140, TC-002141, TC-002142, TC-002143, TC-002144, TC-002145, TC-002149, TC-002150, TC-002151, TC-002152, TC-002153, TC-002154, TC-002155, TC-002155 (step 3), TC-002156, TC-002157, TC-002158, TC-002159, TC-002160, TC-002163, TC-002164, TC-002165, TC-002169, TC-002171, TC-002172, TC-002173, TC-002174, TC-002176, TC-002177, TC-002178, TC-002179, TC-002185, TC-002186, TC-002187, TC-002188, TC-002189, TC-002190, TC-002191, TC-002195, TC-002196, TC-002197, TC-002198, TC-002199, TC-002200, TC-002201, TC-002201 (step 3), TC-002202, TC-002203, TC-002204, TC-002205, TC-002206, TC-002209, TC-002210, TC-002211, TC-002476, TC-002477, TC-002478, TC-002479, TC-002480, TC-002481, TC-002482, TC-002483, TC-002484, TC-002485, TC-002486, TC-002487, TC-002489, TC-002490, TC-002491, TC-002492, TC-002493, TC-002494, TC-002495, TC-002496, TC-002497, TC-002498, TC-002499, TC-002500, TC-002501, TC-002502, TC-002503, TC-002504, TC-002562, TC-002563, TC-002564, TC-002565, TC-002566, TC-002567, TC-002568, TC-002569, TC-002570, TC-002571, TC-002572, TC-002573, TC-002685</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>127</code></td><td>145</td><td>22</td><td>TC-002600, TC-002601, TC-002606, TC-002608, TC-002609, TC-002614, TC-002649, TC-002650, TC-002651, TC-002652, TC-002653, TC-002654, TC-002655, TC-002656, TC-002657, TC-002658, TC-002659, TC-002660, TC-002661, TC-002662, TC-002678, TC-002679</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>2</td><td>TC-002154 (step 2), TC-002200 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>109</code></td><td>127</td><td>4</td><td>TC-002368 (step 2), TC-002369 (step 2), TC-002413 (step 2), TC-002414 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>110</code></td><td>128</td><td>138</td><td>TC-002339, TC-002341, TC-002342, TC-002343, TC-002344, TC-002346, TC-002347, TC-002348, TC-002349, TC-002356, TC-002357, TC-002358, TC-002359, TC-002360, TC-002361, TC-002362, TC-002365, TC-002366, TC-002366 (step 2), TC-002367, TC-002367 (step 2), TC-002368, TC-002369, TC-002370, TC-002371, TC-002371 (step 2), TC-002371 (step 3), TC-002372, TC-002372 (step 2), TC-002373, TC-002373 (step 2), TC-002373 (step 3), TC-002373 (step 4), TC-002374, TC-002374 (step 2), TC-002375, TC-002375 (step 2), TC-002376, TC-002379, TC-002380, TC-002381, TC-002385, TC-002387, TC-002388, TC-002389, TC-002390, TC-002392, TC-002393, TC-002394, TC-002395, TC-002401, TC-002402, TC-002403, TC-002404, TC-002405, TC-002406, TC-002407, TC-002410, TC-002411, TC-002411 (step 2), TC-002412, TC-002412 (step 2), TC-002413, TC-002414, TC-002415, TC-002416, TC-002416 (step 2), TC-002416 (step 3), TC-002417, TC-002417 (step 2), TC-002418, TC-002418 (step 2), TC-002418 (step 3), TC-002418 (step 4), TC-002419, TC-002419 (step 2), TC-002420, TC-002420 (step 2), TC-002421, TC-002424, TC-002425, TC-002426, TC-002528, TC-002529, TC-002530, TC-002530 (step 2), TC-002531, TC-002531 (step 2), TC-002531 (step 3), TC-002532, TC-002532 (step 2), TC-002532 (step 3), TC-002533, TC-002533 (step 2), TC-002534, TC-002534 (step 2), TC-002535, TC-002535 (step 2), TC-002536, TC-002538, TC-002538 (step 2), TC-002539, TC-002540, TC-002541, TC-002542, TC-002542 (step 2), TC-002543, TC-002543 (step 2), TC-002543 (step 3), TC-002544, TC-002544 (step 2), TC-002544 (step 3), TC-002545, TC-002545 (step 2), TC-002546, TC-002546 (step 2), TC-002547, TC-002547 (step 2), TC-002548, TC-002549, TC-002549 (step 2), TC-002550, TC-002584, TC-002585, TC-002585 (step 2), TC-002586, TC-002586 (step 2), TC-002587, TC-002588, TC-002589, TC-002589 (step 2), TC-002590, TC-002591, TC-002591 (step 2), TC-002592, TC-002592 (step 2), TC-002593, TC-002594</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>2</td><td>TC-002370 (step 2), TC-002415 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>125</code></td><td>143</td><td>10</td><td>TC-002152 (step 2), TC-002153 (step 2), TC-002198 (step 2), TC-002199 (step 2), TC-002247 (step 2), TC-002248 (step 2), TC-002322 (step 2), TC-002323 (step 2), TC-002459 (step 2), TC-002460 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>126</code></td><td>144</td><td>257</td><td>TC-002150 (step 2), TC-002151 (step 2), TC-002155 (step 2), TC-002156 (step 2), TC-002157 (step 2), TC-002157 (step 3), TC-002157 (step 4), TC-002158 (step 2), TC-002159 (step 2), TC-002196 (step 2), TC-002197 (step 2), TC-002201 (step 2), TC-002202 (step 2), TC-002203 (step 2), TC-002203 (step 3), TC-002203 (step 4), TC-002204 (step 2), TC-002205 (step 2), TC-002215, TC-002217, TC-002218, TC-002219, TC-002220, TC-002222, TC-002223, TC-002224, TC-002225, TC-002232, TC-002233, TC-002234, TC-002235, TC-002236, TC-002237, TC-002238, TC-002239, TC-002242, TC-002243, TC-002245, TC-002245 (step 2), TC-002246, TC-002246 (step 2), TC-002247, TC-002248, TC-002249, TC-002250, TC-002250 (step 2), TC-002250 (step 3), TC-002251, TC-002251 (step 2), TC-002252, TC-002252 (step 2), TC-002252 (step 3), TC-002252 (step 4), TC-002253, TC-002253 (step 2), TC-002254, TC-002254 (step 2), TC-002255, TC-002258, TC-002259, TC-002260, TC-002264, TC-002280, TC-002289, TC-002290, TC-002291, TC-002292, TC-002293, TC-002294, TC-002296, TC-002297, TC-002298, TC-002299, TC-002301, TC-002302, TC-002303, TC-002304, TC-002310, TC-002311, TC-002312, TC-002313, TC-002314, TC-002315, TC-002316, TC-002320, TC-002320 (step 2), TC-002321, TC-002321 (step 2), TC-002322, TC-002323, TC-002324, TC-002325, TC-002325 (step 2), TC-002325 (step 3), TC-002326, TC-002326 (step 2), TC-002327, TC-002327 (step 2), TC-002327 (step 3), TC-002327 (step 4), TC-002328, TC-002328 (step 2), TC-002329, TC-002329 (step 2), TC-002330, TC-002333, TC-002334, TC-002335, TC-002430, TC-002432, TC-002433, TC-002434, TC-002435, TC-002437, TC-002438, TC-002439, TC-002440, TC-002446, TC-002447, TC-002448, TC-002449, TC-002450, TC-002451, TC-002452, TC-002455, TC-002456, TC-002457, TC-002457 (step 2), TC-002458, TC-002458 (step 2), TC-002459, TC-002460, TC-002461, TC-002462, TC-002462 (step 2), TC-002462 (step 3), TC-002463, TC-002463 (step 2), TC-002464, TC-002464 (step 2), TC-002464 (step 3), TC-002464 (step 4), TC-002465, TC-002465 (step 2), TC-002466, TC-002466 (step 2), TC-002467, TC-002470, TC-002471, TC-002472, TC-002478 (step 2), TC-002479 (step 2), TC-002479 (step 3), TC-002480 (step 2), TC-002480 (step 3), TC-002481 (step 2), TC-002482 (step 2), TC-002483 (step 2), TC-002484 (step 2), TC-002485 (step 2), TC-002489 (step 2), TC-002493 (step 2), TC-002494 (step 2), TC-002494 (step 3), TC-002495 (step 2), TC-002495 (step 3), TC-002496 (step 2), TC-002497 (step 2), TC-002498 (step 2), TC-002499 (step 2), TC-002500 (step 2), TC-002503 (step 2), TC-002505, TC-002506, TC-002507, TC-002507 (step 2), TC-002508, TC-002508 (step 2), TC-002508 (step 3), TC-002509, TC-002509 (step 2), TC-002509 (step 3), TC-002510, TC-002510 (step 2), TC-002511, TC-002511 (step 2), TC-002512, TC-002512 (step 2), TC-002513, TC-002515, TC-002515 (step 2), TC-002516, TC-002517, TC-002518, TC-002519, TC-002519 (step 2), TC-002520, TC-002520 (step 2), TC-002520 (step 3), TC-002521, TC-002521 (step 2), TC-002521 (step 3), TC-002522, TC-002522 (step 2), TC-002523, TC-002523 (step 2), TC-002524, TC-002524 (step 2), TC-002525, TC-002526, TC-002526 (step 2), TC-002527, TC-002551, TC-002552, TC-002553, TC-002553 (step 2), TC-002554, TC-002554 (step 2), TC-002554 (step 3), TC-002555, TC-002555 (step 2), TC-002555 (step 3), TC-002556, TC-002556 (step 2), TC-002557, TC-002557 (step 2), TC-002558, TC-002558 (step 2), TC-002559, TC-002560, TC-002560 (step 2), TC-002561, TC-002563 (step 2), TC-002564 (step 2), TC-002569 (step 2), TC-002570 (step 2), TC-002574, TC-002575, TC-002575 (step 2), TC-002576, TC-002576 (step 2), TC-002577, TC-002578, TC-002579, TC-002580, TC-002580 (step 2), TC-002581, TC-002581 (step 2), TC-002582, TC-002583, TC-002595, TC-002596, TC-002596 (step 2), TC-002597, TC-002597 (step 2), TC-002598, TC-002599</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>127</code></td><td>145</td><td>44</td><td>TC-002616, TC-002617, TC-002622, TC-002624, TC-002633, TC-002634, TC-002639, TC-002641, TC-002642, TC-002647, TC-002651 (step 2), TC-002652 (step 2), TC-002653 (step 2), TC-002654 (step 2), TC-002655 (step 2), TC-002658 (step 2), TC-002659 (step 2), TC-002660 (step 2), TC-002661 (step 2), TC-002662 (step 2), TC-002663, TC-002664, TC-002665, TC-002665 (step 2), TC-002666, TC-002666 (step 2), TC-002667, TC-002667 (step 2), TC-002668, TC-002669, TC-002670, TC-002670 (step 2), TC-002671, TC-002671 (step 2), TC-002672, TC-002672 (step 2), TC-002673, TC-002674, TC-002675, TC-002675 (step 2), TC-002676, TC-002676 (step 2), TC-002677, TC-002677 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>154</code></td><td>172</td><td>2</td><td>TC-002244, TC-002319</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-002249 (step 2), TC-002324 (step 2), TC-002461 (step 2)</td></tr></tbody></table>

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

**244 test cases · 251 test data files** (234 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 244 · `needs_client_input` 182 · `requires_review` 244 · `blocked_verification` 14<br>**Example:** **TC-002121**<br>**Test case IDs:** TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002215, TC-002217..TC-002220, TC-002222..TC-002225, TC-002232..TC-002239, TC-002242..TC-002255, TC-002258..TC-002260, TC-002264, TC-002280, TC-002289, TC-002294, TC-002296..TC-002299, TC-002301..TC-002304, TC-002310..TC-002316, TC-002319..TC-002330, TC-002333..TC-002335, TC-002339, TC-002341..TC-002344, TC-002346..TC-002349, TC-002356..TC-002362, TC-002365..TC-002376, TC-002379..TC-002381, TC-002385, TC-002387..TC-002390, TC-002392..TC-002395, TC-002401..TC-002407, TC-002410..TC-002421, TC-002424..TC-002426, TC-002430, TC-002432..TC-002435, TC-002437..TC-002440, TC-002446..TC-002452, TC-002455..TC-002467, TC-002470..TC-002472, TC-002600..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002616..TC-002617, TC-002622, TC-002624, TC-002633..TC-002634, TC-002639, TC-002641..TC-002642, TC-002647, TC-002678..TC-002679, TC-002685<br>

<details><summary>All 244 test cases (ID - name)</summary>

• **TC-002121** (BR4_TS1_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002123 (BR4_TS1_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002124 (BR4_TS1_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002125 (BR4_TS1_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002126 (BR4_TS1_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-002128 (BR4_TS1_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002129 (BR4_TS1_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002130 (BR4_TS1_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002131 (BR4_TS1_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002138 (BR4_TS1_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002139 (BR4_TS1_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-002140 (BR4_TS1_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002141 (BR4_TS1_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002142 (BR4_TS1_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002143 (BR4_TS1_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002144 (BR4_TS1_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-002145 (BR4_TS1_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002149 (BR4_TS1_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-002150 (BR4_TS1_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002151 (BR4_TS1_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002152 (BR4_TS1_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002153 (BR4_TS1_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002154 (BR4_TS1_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002155 (BR4_TS1_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002156 (BR4_TS1_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002157 (BR4_TS1_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002158 (BR4_TS1_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002159 (BR4_TS1_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002160 (BR4_TS1_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002163 (BR4_TS1_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002164 (BR4_TS1_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002165 (BR4_TS1_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002169 (BR4_TS2_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002171 (BR4_TS2_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002172 (BR4_TS2_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002173 (BR4_TS2_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002174 (BR4_TS2_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-002176 (BR4_TS2_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002177 (BR4_TS2_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002178 (BR4_TS2_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002179 (BR4_TS2_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002185 (BR4_TS2_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002186 (BR4_TS2_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-002187 (BR4_TS2_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002188 (BR4_TS2_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002189 (BR4_TS2_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002190 (BR4_TS2_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002191 (BR4_TS2_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002195 (BR4_TS2_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-002196 (BR4_TS2_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002197 (BR4_TS2_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002198 (BR4_TS2_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002199 (BR4_TS2_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002200 (BR4_TS2_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002201 (BR4_TS2_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002202 (BR4_TS2_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002203 (BR4_TS2_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002204 (BR4_TS2_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002205 (BR4_TS2_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002206 (BR4_TS2_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002209 (BR4_TS2_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002210 (BR4_TS2_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002211 (BR4_TS2_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002215 (BR4_TS3_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-002217 (BR4_TS3_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-002218 (BR4_TS3_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002219 (BR4_TS3_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002220 (BR4_TS3_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-002222 (BR4_TS3_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002223 (BR4_TS3_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-002224 (BR4_TS3_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002225 (BR4_TS3_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Future Transaction Amount → approved<br>• TC-002232 (BR4_TS3_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-002233 (BR4_TS3_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002234 (BR4_TS3_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved<br>• TC-002235 (BR4_TS3_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-002236 (BR4_TS3_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-002237 (BR4_TS3_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002238 (BR4_TS3_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002239 (BR4_TS3_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002242 (BR4_TS3_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-002243 (BR4_TS3_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-002244 (BR4_TS3_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-002245 (BR4_TS3_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-002246 (BR4_TS3_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-002247 (BR4_TS3_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002248 (BR4_TS3_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002249 (BR4_TS3_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002250 (BR4_TS3_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002251 (BR4_TS3_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002252 (BR4_TS3_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002253 (BR4_TS3_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002254 (BR4_TS3_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002255 (BR4_TS3_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002258 (BR4_TS3_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002259 (BR4_TS3_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002260 (BR4_TS3_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002264 (BR4_TS3_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data, issuer returns 01 (New account information available) → issuer_decides<br>• TC-002280 (BR4_TS3_TC36) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides<br>• TC-002289 (BR4_TS3_TC37) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-002294 (BR4_TS4_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002296 (BR4_TS4_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002297 (BR4_TS4_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002298 (BR4_TS4_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002299 (BR4_TS4_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002301 (BR4_TS4_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002302 (BR4_TS4_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002303 (BR4_TS4_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002304 (BR4_TS4_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002310 (BR4_TS4_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002311 (BR4_TS4_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002312 (BR4_TS4_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002313 (BR4_TS4_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002314 (BR4_TS4_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002315 (BR4_TS4_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002316 (BR4_TS4_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002319 (BR4_TS4_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002320 (BR4_TS4_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002321 (BR4_TS4_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002322 (BR4_TS4_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002323 (BR4_TS4_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002324 (BR4_TS4_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002325 (BR4_TS4_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002326 (BR4_TS4_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002327 (BR4_TS4_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002328 (BR4_TS4_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002329 (BR4_TS4_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002330 (BR4_TS4_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002333 (BR4_TS4_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002334 (BR4_TS4_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002335 (BR4_TS4_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002339 (BR4_TS5_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm)<br>• TC-002341 (BR4_TS5_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved<br>• TC-002342 (BR4_TS5_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002343 (BR4_TS5_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002344 (BR4_TS5_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved<br>• TC-002346 (BR4_TS5_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002347 (BR4_TS5_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved<br>• TC-002348 (BR4_TS5_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002349 (BR4_TS5_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Future Transaction Amount → approved<br>• TC-002356 (BR4_TS5_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002357 (BR4_TS5_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cof = initial → approved<br>• TC-002358 (BR4_TS5_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved<br>• TC-002359 (BR4_TS5_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved<br>• TC-002360 (BR4_TS5_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002361 (BR4_TS5_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002362 (BR4_TS5_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002365 (BR4_TS5_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved<br>• TC-002366 (BR4_TS5_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved<br>• TC-002367 (BR4_TS5_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved<br>• TC-002368 (BR4_TS5_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002369 (BR4_TS5_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002370 (BR4_TS5_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002371 (BR4_TS5_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002372 (BR4_TS5_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002373 (BR4_TS5_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002374 (BR4_TS5_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002375 (BR4_TS5_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002376 (BR4_TS5_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002379 (BR4_TS5_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002380 (BR4_TS5_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002381 (BR4_TS5_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002385 (BR4_TS6_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002387 (BR4_TS6_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002388 (BR4_TS6_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002389 (BR4_TS6_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002390 (BR4_TS6_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002392 (BR4_TS6_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002393 (BR4_TS6_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002394 (BR4_TS6_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002395 (BR4_TS6_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002401 (BR4_TS6_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002402 (BR4_TS6_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002403 (BR4_TS6_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002404 (BR4_TS6_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002405 (BR4_TS6_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002406 (BR4_TS6_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002407 (BR4_TS6_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002410 (BR4_TS6_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002411 (BR4_TS6_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002412 (BR4_TS6_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002413 (BR4_TS6_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002414 (BR4_TS6_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002415 (BR4_TS6_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002416 (BR4_TS6_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002417 (BR4_TS6_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002418 (BR4_TS6_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002419 (BR4_TS6_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002420 (BR4_TS6_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002421 (BR4_TS6_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002424 (BR4_TS6_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002425 (BR4_TS6_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002426 (BR4_TS6_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002430 (BR4_TS7_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002432 (BR4_TS7_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002433 (BR4_TS7_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002434 (BR4_TS7_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002435 (BR4_TS7_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002437 (BR4_TS7_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002438 (BR4_TS7_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002439 (BR4_TS7_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002440 (BR4_TS7_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002446 (BR4_TS7_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002447 (BR4_TS7_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002448 (BR4_TS7_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002449 (BR4_TS7_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002450 (BR4_TS7_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002451 (BR4_TS7_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002452 (BR4_TS7_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002455 (BR4_TS7_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-002456 (BR4_TS7_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002457 (BR4_TS7_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002458 (BR4_TS7_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002459 (BR4_TS7_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002460 (BR4_TS7_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002461 (BR4_TS7_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002462 (BR4_TS7_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002463 (BR4_TS7_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002464 (BR4_TS7_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002465 (BR4_TS7_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002466 (BR4_TS7_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002467 (BR4_TS7_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002470 (BR4_TS7_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002471 (BR4_TS7_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002472 (BR4_TS7_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002600 (BR4_TS163_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002601 (BR4_TS163_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002606 (BR4_TS163_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002608 (BR4_TS164_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002609 (BR4_TS164_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002614 (BR4_TS164_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002616 (BR4_TS165_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-002617 (BR4_TS165_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002622 (BR4_TS165_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002624 (BR4_TS165_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides<br>• TC-002633 (BR4_TS166_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002634 (BR4_TS166_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002639 (BR4_TS166_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm)<br>• TC-002641 (BR4_TS167_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002642 (BR4_TS167_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002647 (BR4_TS167_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm)<br>• TC-002678 (BR4_TS173_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002679 (BR4_TS174_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002685 (BR4_TS1_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-002121** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021211",
      "ApprovalNumber": "1D9OTE",  // ❌ ACTUAL "1D9OTE" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `1D9OTE` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 251 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1D9OTE</code></td><td>(not populated on an original Purchase request)</td><td>22</td><td>TC-002121, TC-002123, TC-002124, TC-002125, TC-002126, TC-002128, TC-002129, TC-002130, TC-002131, TC-002138, TC-002139, TC-002140, TC-002141, TC-002142, TC-002143, TC-002144, TC-002145, TC-002149, TC-002163, TC-002164, TC-002165, TC-002685</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2NJVTP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002154</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3PPKHB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002199</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4JWJTN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002679</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5DDZMR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002151</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5LBXYS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002150</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8VOC9C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002204</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9YFC9C</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-002600, TC-002601, TC-002606</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BAB25B</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-002169, TC-002171, TC-002172, TC-002173, TC-002174, TC-002176, TC-002177, TC-002178, TC-002179, TC-002185, TC-002186, TC-002187, TC-002188, TC-002189, TC-002190, TC-002191, TC-002195, TC-002209, TC-002210, TC-002211</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BQWULH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002160</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>C2GNMY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002155 (step 3)</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DBSUEC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002678</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DIFCMJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002159</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EMQ87V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002156</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EQ2FJQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002201 (step 3)</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F4LR97</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002201</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IYXKN9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002206</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KJ63H6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002205</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LYSMP2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002153</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P79VUU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002157</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PE5QN2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002158</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PZAXXF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002197</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RD23EM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002202</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SC9SRS</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-002608, TC-002609, TC-002614</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UWJJMV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002155</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WOUZY9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002152</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X88DWL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002198</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XVBJ58</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002203</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YVCXKG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002196</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Z9GXC4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002200</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>03WMI0</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-002385, TC-002387, TC-002388, TC-002389, TC-002390, TC-002392, TC-002393, TC-002394, TC-002395, TC-002401, TC-002402, TC-002403, TC-002404, TC-002405, TC-002406, TC-002407, TC-002410, TC-002424, TC-002425, TC-002426</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>05KE81</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002325 (step 3)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>17B0DP</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-002294, TC-002296, TC-002297, TC-002298, TC-002299, TC-002301, TC-002302, TC-002303, TC-002304, TC-002310, TC-002311, TC-002312, TC-002313, TC-002314, TC-002315, TC-002316, TC-002319, TC-002333, TC-002334, TC-002335</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2Y9FKW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002457</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4BUW2M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002412</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4LXTRA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002467</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4TD668</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002372</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>55G653</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002416 (step 3)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>55N6SA</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-002641, TC-002642, TC-002647</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5KWBC8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002368</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5P9ZE6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002371</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5UCYDO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002329</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5X07SR</code></td><td>(not populated on an original Purchase request)</td><td>21</td><td>TC-002430, TC-002432, TC-002433, TC-002434, TC-002435, TC-002437, TC-002438, TC-002439, TC-002440, TC-002446, TC-002447, TC-002448, TC-002449, TC-002450, TC-002451, TC-002452, TC-002455, TC-002456, TC-002470, TC-002471, TC-002472</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6ICSKM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002371 (step 3)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6NLSPJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002370</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7B2I2F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002248</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7BI9XM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002462</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7I8PIU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002325</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7Y5H50</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002466</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8ADROH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002413</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8D1RB8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002320</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8H7E2Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002414</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8ZBHG6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002459</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>97FY3B</code></td><td>(not populated on an original Purchase request)</td><td>4</td><td>TC-002616, TC-002617, TC-002622, TC-002624</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>97NPKX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002367</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9D2MC1</code></td><td>(not populated on an original Purchase request)</td><td>26</td><td>TC-002215, TC-002217, TC-002218, TC-002219, TC-002220, TC-002222, TC-002223, TC-002224, TC-002225, TC-002232, TC-002233, TC-002234, TC-002235, TC-002236, TC-002237, TC-002238, TC-002239, TC-002242, TC-002243, TC-002244, TC-002258, TC-002259, TC-002260, TC-002264, TC-002280, TC-002289</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CH3ZGN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002326</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CKFLJ8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002324</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CPWD7P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002421</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CZHBL4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002323</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D8YAM7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002328</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DVAZM1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002250 (step 3)</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EEVTSU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002253</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EIB43C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002416</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ENL1X1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002255</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FGI0R8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002330</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FR8Y6E</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002463</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GZTD6N</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-002633, TC-002634, TC-002639</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>H240SN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002373</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HEK39N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002458</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I6Q80A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002252</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ISAUCT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002411</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ISJEUZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002246</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JMZNDD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002415</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JZ7UU7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002465</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KHGR9L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002251</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L1YXGF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002249</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MID59M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002245</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MZTGX5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002374</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N26TLG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002322</td></tr><tr><td>81</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N8SNE1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002321</td></tr><tr><td>82</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NPNLG5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002460</td></tr><tr><td>83</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PE73L0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002420</td></tr><tr><td>84</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QE7KFS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002417</td></tr><tr><td>85</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R7NRNZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002366</td></tr><tr><td>86</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R91XIM</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-002339, TC-002341, TC-002342, TC-002343, TC-002344, TC-002346, TC-002347, TC-002348, TC-002349, TC-002356, TC-002357, TC-002358, TC-002359, TC-002360, TC-002361, TC-002362, TC-002365, TC-002379, TC-002380, TC-002381</td></tr><tr><td>87</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RNG4HB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002250</td></tr><tr><td>88</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S3HODQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002247</td></tr><tr><td>89</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TB7E6N</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002462 (step 3)</td></tr><tr><td>90</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U6K7J7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002369</td></tr><tr><td>91</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UNQYTX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002464</td></tr><tr><td>92</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UW118J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002327</td></tr><tr><td>93</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V4BCS6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002419</td></tr><tr><td>94</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WQQRZ0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002376</td></tr><tr><td>95</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XKRX63</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002461</td></tr><tr><td>96</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XV0S1G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002418</td></tr><tr><td>97</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y5J5WR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002254</td></tr><tr><td>98</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YDI29I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-002375</td></tr></tbody></table>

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

**136 test cases · 140 test data files** (116 positive / 20 negative)<br>**DEV status of these test cases:** `pending_sme` 136 · `needs_client_input` 136 · `requires_review` 125 · `blocked_verification` 4<br>**Example:** **TC-002121**<br>**Test case IDs:** TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002476..TC-002487, TC-002489..TC-002504, TC-002562..TC-002573, TC-002600..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002649..TC-002662, TC-002678..TC-002684, TC-002686..TC-002687, TC-002689, TC-002691..TC-002693<br>

<details><summary>All 136 test cases (ID - name)</summary>

• **TC-002121** (BR4_TS1_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002123 (BR4_TS1_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002124 (BR4_TS1_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002125 (BR4_TS1_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002126 (BR4_TS1_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-002128 (BR4_TS1_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002129 (BR4_TS1_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002130 (BR4_TS1_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002131 (BR4_TS1_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002138 (BR4_TS1_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002139 (BR4_TS1_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-002140 (BR4_TS1_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002141 (BR4_TS1_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002142 (BR4_TS1_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002143 (BR4_TS1_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002144 (BR4_TS1_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-002145 (BR4_TS1_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002149 (BR4_TS1_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-002150 (BR4_TS1_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002151 (BR4_TS1_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002152 (BR4_TS1_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002153 (BR4_TS1_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002154 (BR4_TS1_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002155 (BR4_TS1_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002156 (BR4_TS1_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002157 (BR4_TS1_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002158 (BR4_TS1_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002159 (BR4_TS1_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002160 (BR4_TS1_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002163 (BR4_TS1_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002164 (BR4_TS1_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002165 (BR4_TS1_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002169 (BR4_TS2_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002171 (BR4_TS2_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002172 (BR4_TS2_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002173 (BR4_TS2_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002174 (BR4_TS2_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-002176 (BR4_TS2_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002177 (BR4_TS2_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002178 (BR4_TS2_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002179 (BR4_TS2_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002185 (BR4_TS2_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002186 (BR4_TS2_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-002187 (BR4_TS2_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002188 (BR4_TS2_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002189 (BR4_TS2_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002190 (BR4_TS2_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002191 (BR4_TS2_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002195 (BR4_TS2_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-002196 (BR4_TS2_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002197 (BR4_TS2_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002198 (BR4_TS2_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002199 (BR4_TS2_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002200 (BR4_TS2_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002201 (BR4_TS2_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002202 (BR4_TS2_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002203 (BR4_TS2_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002204 (BR4_TS2_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002205 (BR4_TS2_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002206 (BR4_TS2_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002209 (BR4_TS2_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002210 (BR4_TS2_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002211 (BR4_TS2_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002476 (BR4_TS8_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002477 (BR4_TS8_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002478 (BR4_TS8_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002479 (BR4_TS8_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002480 (BR4_TS8_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002481 (BR4_TS8_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002482 (BR4_TS8_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002483 (BR4_TS8_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002484 (BR4_TS8_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002485 (BR4_TS8_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002486 (BR4_TS8_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002487 (BR4_TS8_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002489 (BR4_TS8_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002490 (BR4_TS8_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002491 (BR4_TS9_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002492 (BR4_TS9_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002493 (BR4_TS9_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002494 (BR4_TS9_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002495 (BR4_TS9_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002496 (BR4_TS9_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002497 (BR4_TS9_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002498 (BR4_TS9_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002499 (BR4_TS9_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002500 (BR4_TS9_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002501 (BR4_TS9_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002502 (BR4_TS9_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002503 (BR4_TS9_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002504 (BR4_TS9_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002562 (BR4_TS15_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-002563 (BR4_TS15_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002564 (BR4_TS15_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002565 (BR4_TS15_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002566 (BR4_TS15_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002567 (BR4_TS15_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002568 (BR4_TS16_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-002569 (BR4_TS16_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002570 (BR4_TS16_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002571 (BR4_TS16_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002572 (BR4_TS16_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002573 (BR4_TS16_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002600 (BR4_TS163_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002601 (BR4_TS163_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002606 (BR4_TS163_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002608 (BR4_TS164_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002609 (BR4_TS164_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002614 (BR4_TS164_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002649 (BR4_TS168_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002650 (BR4_TS168_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002651 (BR4_TS168_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002652 (BR4_TS168_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002653 (BR4_TS168_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002654 (BR4_TS168_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002655 (BR4_TS168_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002656 (BR4_TS169_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002657 (BR4_TS169_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002658 (BR4_TS169_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002659 (BR4_TS169_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002660 (BR4_TS169_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002661 (BR4_TS169_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002662 (BR4_TS169_TC8) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002678 (BR4_TS173_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002679 (BR4_TS174_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002680 (BR4_TS163_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Required field Sequence Number omitted → declined<br>• TC-002681 (BR4_TS169_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Sequence Number one byte over its documented maximum length (6) → declined<br>• TC-002682 (BR4_TS149_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Authorization Only Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-002683 (BR4_TS156_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-002684 (BR4_TS143_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Required field Product Code sent empty → declined<br>• TC-002686 (BR4_TS15_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-002687 (BR4_TS16_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Card Sequence Number one byte over its documented maximum length (3) → declined<br>• TC-002689 (BR4_TS1_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined<br>• TC-002691 (BR4_TS1_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined<br>• TC-002692 (BR4_TS2_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Variable Information Indicator value not in its documented valid values → declined<br>• TC-002693 (BR4_TS150_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-002121** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021211",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `266` ❌<br>• **Expected** = 133 ✅<br>• **Corrected value** = `133`<br>• **Note**: EMV Chip Data has 266 hex characters = 133 bytes<br><br>**Check by hand:** [TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 140 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>266</code></td><td>133</td><td>140</td><td>TC-002121, TC-002123, TC-002124, TC-002125, TC-002126, TC-002128, TC-002129, TC-002130, TC-002131, TC-002138, TC-002139, TC-002140, TC-002141, TC-002142, TC-002143, TC-002144, TC-002145, TC-002149, TC-002150, TC-002151, TC-002152, TC-002153, TC-002154, TC-002154 (step 2), TC-002155, TC-002155 (step 3), TC-002156, TC-002157, TC-002158, TC-002159, TC-002160, TC-002163, TC-002164, TC-002165, TC-002169, TC-002171, TC-002172, TC-002173, TC-002174, TC-002176, TC-002177, TC-002178, TC-002179, TC-002185, TC-002186, TC-002187, TC-002188, TC-002189, TC-002190, TC-002191, TC-002195, TC-002196, TC-002197, TC-002198, TC-002199, TC-002200, TC-002200 (step 2), TC-002201, TC-002201 (step 3), TC-002202, TC-002203, TC-002204, TC-002205, TC-002206, TC-002209, TC-002210, TC-002211, TC-002476, TC-002477, TC-002478, TC-002479, TC-002480, TC-002481, TC-002482, TC-002483, TC-002484, TC-002485, TC-002486, TC-002487, TC-002489, TC-002490, TC-002491, TC-002492, TC-002493, TC-002494, TC-002495, TC-002496, TC-002497, TC-002498, TC-002499, TC-002500, TC-002501, TC-002502, TC-002503, TC-002504, TC-002562, TC-002563, TC-002564, TC-002565, TC-002566, TC-002567, TC-002568, TC-002569, TC-002570, TC-002571, TC-002572, TC-002573, TC-002600, TC-002601, TC-002606, TC-002608, TC-002609, TC-002614, TC-002649, TC-002650, TC-002651, TC-002652, TC-002653, TC-002654, TC-002655, TC-002656, TC-002657, TC-002658, TC-002659, TC-002660, TC-002661, TC-002662, TC-002678, TC-002679, TC-002680, TC-002681, TC-002682, TC-002683, TC-002684, TC-002686, TC-002687, TC-002689, TC-002691, TC-002692, TC-002693</td></tr></tbody></table>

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

**42 test cases · 42 test data files** (42 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 42 · `needs_client_input` 26 · `requires_review` 42<br>**Example:** **TC-002158**<br>**Test case IDs:** TC-002158..TC-002160, TC-002204..TC-002206, TC-002253..TC-002255, TC-002328..TC-002330, TC-002374..TC-002376, TC-002419..TC-002421, TC-002465..TC-002467, TC-002485..TC-002486, TC-002500..TC-002501, TC-002512..TC-002513, TC-002524..TC-002525, TC-002535..TC-002536, TC-002547..TC-002548, TC-002558..TC-002559, TC-002565, TC-002571, TC-002577, TC-002582, TC-002587, TC-002593, TC-002598<br>

<details><summary>All 42 test cases (ID - name)</summary>

• **TC-002158** (BR4_TS1_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002159 (BR4_TS1_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002160 (BR4_TS1_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002204 (BR4_TS2_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002205 (BR4_TS2_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002206 (BR4_TS2_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002253 (BR4_TS3_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002254 (BR4_TS3_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002255 (BR4_TS3_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002328 (BR4_TS4_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002329 (BR4_TS4_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002330 (BR4_TS4_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002374 (BR4_TS5_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002375 (BR4_TS5_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002376 (BR4_TS5_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002419 (BR4_TS6_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002420 (BR4_TS6_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002421 (BR4_TS6_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002465 (BR4_TS7_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002466 (BR4_TS7_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002467 (BR4_TS7_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002485 (BR4_TS8_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002486 (BR4_TS8_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002500 (BR4_TS9_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002501 (BR4_TS9_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002512 (BR4_TS10_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002513 (BR4_TS10_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002524 (BR4_TS11_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002525 (BR4_TS11_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002535 (BR4_TS12_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002536 (BR4_TS12_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002547 (BR4_TS13_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002548 (BR4_TS13_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002558 (BR4_TS14_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002559 (BR4_TS14_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002565 (BR4_TS15_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002571 (BR4_TS16_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002577 (BR4_TS17_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002582 (BR4_TS18_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002587 (BR4_TS19_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002593 (BR4_TS20_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002598 (BR4_TS21_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-002158** (BR4_TS1_TC30) · Positive · running_total<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002158.step1.purchase.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002158.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5562897758947616",
      "CardDiscretionaryBlockData": "29022012311849148912",
      "EncryptedPINBlockData": "993AC3B7751AB18A7C0CCA0C1F2427951096",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021581",
      "ApprovalNumber": "PE5QN2",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "9P9CER1WL4S6EAY7RE1FG0T5L5J40K2S9PD4DG4NCEUSWPDE7AEOVOA0YPFB49AHP76AV5FCVFNJJ301O7GWSP082QYGC9OMNQF80RKEQ3XQSMYGEM9LYHB1AZJFO6PZ84SUMVRG24684SCDMGVP6R66WT5D45DJS5ZZCGZ5LQU17XF5R9UGX54PPDU8CMIDBTVPNW3IWDBJHZBNLOC90HU9GIXHAEQTKH120ZT35DAWFM6F6EJ8K9MPBBLAMMUS3S02J92EIC4SA7ISOA04RLCYTF1ZOEC8CE6KL4LJFV7Q6GR3GJ3H6W2QQL6O134XSQ7VO82ZT7LGDLEKLS2G4KKSQJE6IX890DV4ILH3J65KXZT6T7ABFWRDARJQHC6JVTRME6OGJ9HSPSZEP5VL3TA28J5FJW0O50UWN86QCIRU6QOE0GD5WCFZSO17V2C2N35F7FAFFIUDDST7IONCDOF6FW5P6UQKBMDZDWI4XDH9XZCKKL37JS8NBIPSXZGTB1AG1DC6D4HNBM4CHHUO5UNCLAMGWSUO0IBNZBPM3OGI56FXOIVYZJ8SB92NJ6YJKPBR88CLHAELCK7JVI9WQ6SJ5P28U2ILAUP7J2ENBU0SPTDKXTV1QUURIP6NIN7E4BLGK3VB23TH44SDEMVH6KH88Y53Q4BSVJF25D7KB9BV6B6CABPK8XVN5XG2SXMMYKWJ919NCYDHNKDCX2RNLTBDW8PTTO8U6PE6RUTD6XX64C847EZN78H3JBV5K9D8BQ654B6W8RK8RNLRVGJ1J50M0JJ31VI07TE48SK9ES2NLDMU1SFUA2WBQ2VOWET3KB5M77Z946WYM1JFBR9WGAFB19QH4WOHCUFZLRB2M3M7K3Y4SNNP0V3Q6CJBQ35XVZZ6YJRFM83RFGODW6IGD7DB9UAVXENCMMPLBQJNCKU7AKTYLF5CL0W18DF9PPHT315GG75DM0AGIUKHSYCRD8RG"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-002158.step2.reversal.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002158.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5562897758947616",
      "CardDiscretionaryBlockData": "29022012311849148912",
      "EncryptedPINBlockData": "CA537073392D70486B110EFBD4630B63E548",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021581",
      "ApprovalNumber": "CR30UP",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-002158.step3.totals.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002158.step3.totals.json>))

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
      "HardwareVersion": "5L7NYLI1",
      "SoftwareVersion": "R3H3F2R5",
      "FirmwareVersion": "CIDYHLH9",
      "SequenceNumber": "021582",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-002158.step3.totals.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002158.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 42 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>42</td><td>TC-002158 (step 3), TC-002159 (step 3), TC-002160 (step 2), TC-002204 (step 3), TC-002205 (step 3), TC-002206 (step 2), TC-002253 (step 3), TC-002254 (step 3), TC-002255 (step 2), TC-002328 (step 3), TC-002329 (step 3), TC-002330 (step 2), TC-002374 (step 3), TC-002375 (step 3), TC-002376 (step 2), TC-002419 (step 3), TC-002420 (step 3), TC-002421 (step 2), TC-002465 (step 3), TC-002466 (step 3), TC-002467 (step 2), TC-002485 (step 3), TC-002486 (step 2), TC-002500 (step 3), TC-002501 (step 2), TC-002512 (step 3), TC-002513 (step 2), TC-002524 (step 3), TC-002525 (step 2), TC-002535 (step 3), TC-002536 (step 2), TC-002547 (step 3), TC-002548 (step 2), TC-002558 (step 3), TC-002559 (step 2), TC-002565 (step 2), TC-002571 (step 2), TC-002577 (step 2), TC-002582 (step 2), TC-002587 (step 2), TC-002593 (step 2), TC-002598 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 5: Product amounts do not add up to the Standard Message amounts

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

**21 test cases · 21 test data files** (21 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 21 · `needs_client_input` 21 · `requires_review` 21<br>**Example:** **TC-002152**<br>**Test case IDs:** TC-002152..TC-002154, TC-002198..TC-002200, TC-002247..TC-002249, TC-002322..TC-002324, TC-002368..TC-002370, TC-002413..TC-002415, TC-002459..TC-002461<br>

<details><summary>All 21 test cases (ID - name)</summary>

• **TC-002152** (BR4_TS1_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002153 (BR4_TS1_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002154 (BR4_TS1_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002198 (BR4_TS2_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002199 (BR4_TS2_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002200 (BR4_TS2_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002247 (BR4_TS3_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002248 (BR4_TS3_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002249 (BR4_TS3_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002322 (BR4_TS4_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002323 (BR4_TS4_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002324 (BR4_TS4_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002368 (BR4_TS5_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002369 (BR4_TS5_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002370 (BR4_TS5_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002413 (BR4_TS6_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002414 (BR4_TS6_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002415 (BR4_TS6_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002459 (BR4_TS7_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002460 (BR4_TS7_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002461 (BR4_TS7_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-002152** (BR4_TS1_TC24) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002152.step1.purchase.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002152.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5533402964972031",
      "CardDiscretionaryBlockData": "28122018642340413612",
      "EncryptedPINBlockData": "65A1DC054FA55ADEF1CFEA8F94978C439ABC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021521",
      "ApprovalNumber": "WOUZY9",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "ULG2A9QQN0GI03OD6D3L36TKZLQHSRT8OOSG1DAY0YAOU1EREHMQEOF72F8ZYH4SEAOHP3L3CG6YS3QBZXDKE9R8NBX2O4MUV3KKOAZF6O5P9BT5M1DC3W3QNYNTPGMXZ34B4TRQQ56SCF8UABVXTY3CHDMT8IVUA7WK8EJ40N6W3SULNPMLFGD3XZA07P2C2A78A6E6P3XJO3S9AROFICE09D9PLJ23IJ1OLXW7VWRKWWMIZDPQOEVZMCL7EVZR9Y5RFCD732YHP7CEAABGIKS5KFL3MDXHVSLLL3763U0UU0TPEYM1DNBX3KRU2EPJM20TW9Q8ASS2XJJMZHS3WJHEQC2UBFICAP3O8DPKO66X0W50FY8X8OVC4R4TQ4JRZEOSB3RSZ5WW8F48E0EKG96A86B2PXWPXL9NW8JF9GW6RS640XSKWIL8MEC2E583ANZXP7TPMNVNRCVRN9VFD09UQM8OKLVTBVEWUF09SYL789MAW2P8YEEQV3KZ521LGSE46X05N6JCRR8G37R2O51LFL7IOJRVUSFYN1C7L33NV5T52MS4CFHR2N1YJHPIM4SLWSOJY7NHBOTS5SFWE82NUJU9LHGKA2OMPMOKL49F7ET9ILCO8H8CP6SXVMJTOH0MTJS7GVZ40E4J81XPHMWNY7AZ05BQNJH7MOVNJXWEGPIRJO11UJH5PSF8ZBZ4RV85JR2F20P8OPDN72QSSB9PV9RL8AMBHYVJ1UFR1EQBSNE35AG6JXHTVZBHC3MH5JUUCITBW48A50U5J0DH1B1KK6H2IAO82TQE41I3863N47QYY2SDYIHBD2VZNLYG5O4329MRQWVFI5VXW0MF1C3QYGGXPJC74ZESDBLYTSLYZZUEYOKY7OXA3H16GQK5T1JX3ZQ6L0VTLOJTSCJ0GCZKK3AZOKIB274ZQ8UP19PKMIWFDVXTC5AU6NI85ICV9IQHYB32AD12PY7CTXM8TQ9P"
    }
  }
}
```

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-002152.step2.void.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002152.step2.void.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "125",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5533402964972031",
      "CardDiscretionaryBlockData": "28122018642340413612",
      "EncryptedPINBlockData": "A19001E4499DAE3414FCF13E3BFFED0DF4C6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021521",
      "ApprovalNumber": "OJI59M",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-002152.step2.void.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002152.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 21 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>2</td><td>TC-002154 (step 2), TC-002200 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>19</td><td>TC-002152 (step 2), TC-002153 (step 2), TC-002198 (step 2), TC-002199 (step 2), TC-002247 (step 2), TC-002248 (step 2), TC-002249 (step 2), TC-002322 (step 2), TC-002323 (step 2), TC-002324 (step 2), TC-002368 (step 2), TC-002369 (step 2), TC-002370 (step 2), TC-002413 (step 2), TC-002414 (step 2), TC-002415 (step 2), TC-002459 (step 2), TC-002460 (step 2), TC-002461 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 6: Segment 111 Segment Length does not match the segment's actual content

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

**14 test cases · 14 test data files** (14 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 14 · `needs_client_input` 14 · `requires_review` 14 · `blocked_verification` 14<br>**Example:** **TC-002142**<br>**Test case IDs:** TC-002142..TC-002143, TC-002189..TC-002190, TC-002237..TC-002238, TC-002314..TC-002315, TC-002360..TC-002361, TC-002405..TC-002406, TC-002450..TC-002451<br>

<details><summary>All 14 test cases (ID - name)</summary>

• **TC-002142** (BR4_TS1_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002143 (BR4_TS1_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002189 (BR4_TS2_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002190 (BR4_TS2_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002237 (BR4_TS3_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002238 (BR4_TS3_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002314 (BR4_TS4_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002315 (BR4_TS4_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002360 (BR4_TS5_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002361 (BR4_TS5_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002405 (BR4_TS6_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002406 (BR4_TS6_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002450 (BR4_TS7_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002451 (BR4_TS7_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-001` · High

</td>
<td align="left" valign="top">

**Segment Length of Segment 111 must equal 3 (Segment Type) + 1 (Field Separator) + 3 (Segment Length) + 1 (Field Separator) + the indicator, length and data characters of every repetition + 1 (Field Separator after the last repetition), written as three zero-padded digits.**<br><br>**Why this is a defect:** 2026-5 computes Segment Length from the lengths of all data elements plus their Field Separators, places separators only after Segment Type, after Segment Length and after the final repetition, and allows four digits only for the listed segments, which excludes Segment 111.<br><br>**Effect:** The host finds the end of the segment through Segment Length; a wrong value shifts or truncates the variable information, so the request is rejected or its tables are misread.<br><br>**Fix:** Recompute Segment Length from the current repetitions with the formula and write it as three zero-padded digits; recompute it whenever a table, length or data value in Segment 111 changes.<br><br>**Review:** ❌ confirmed - Segment 111 Segment Length does not count all indicator, length and data characters plus separators (p.246, p.406).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "Segment Length can only have a length of 4 digits when transmitting the following Data Segments.  It cannot have a length of 4 digits when sending any other segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
<td align="left" valign="top">

**Worked example - TC-002142** (BR4_TS1_TC17) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002142.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002142.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021421",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "SegmentLength": "048",  // ❌ ACTUAL "048" → ✅ EXPECTED: 051  [D-VI-001]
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
          "VariableInformationLength": "<AWAITING:VariableInformationLength[4]>",
          "VariableInformation": "746"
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → SegmentLength**<br>• **Actual** = `048` ❌<br>• **Expected** = 051 ✅<br>• **Corrected value** = `051`<br>• **Note**: expected 8 (Segment Type + FS + Segment Length + FS) + 42 (repetitions: indicator + length + data) + 1 (final FS) = 51; placeholder values counted at their fixed 3-character width<br><br>**Check by hand:** [TD-TC-002142.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002142.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/SegmentLength` → [PDF p.246](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 14 occurrences of D-VI-001 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/SegmentLength</code></td><td><code>048</code></td><td>051</td><td>4</td><td>TC-002142, TC-002143, TC-002189, TC-002190</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/SegmentLength</code></td><td><code>032</code></td><td>035</td><td>10</td><td>TC-002237, TC-002238, TC-002314, TC-002315, TC-002360, TC-002361, TC-002405, TC-002406, TC-002450, TC-002451</td></tr></tbody></table>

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

**14 test cases · 14 test data files** (14 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 14 · `needs_client_input` 14 · `requires_review` 14 · `blocked_verification` 14<br>**Example:** **TC-002142**<br>**Test case IDs:** TC-002142..TC-002143, TC-002189..TC-002190, TC-002237..TC-002238, TC-002314..TC-002315, TC-002360..TC-002361, TC-002405..TC-002406, TC-002450..TC-002451<br>

<details><summary>All 14 test cases (ID - name)</summary>

• **TC-002142** (BR4_TS1_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002143 (BR4_TS1_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002189 (BR4_TS2_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002190 (BR4_TS2_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002237 (BR4_TS3_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002238 (BR4_TS3_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002314 (BR4_TS4_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002315 (BR4_TS4_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002360 (BR4_TS5_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002361 (BR4_TS5_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002405 (BR4_TS6_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002406 (BR4_TS6_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002450 (BR4_TS7_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002451 (BR4_TS7_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The DEV left an &lt;AWAITING:...&gt; placeholder (needs_client_input) where Element 112 requires the 3-digit length of the Variable Information in the same repetition (p.425); that data is present, so the length follows from it and needs no client input.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-002142** (BR4_TS1_TC17) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002142.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002142.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021421",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "SegmentLength": "048",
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
          "VariableInformationLength": "<AWAITING:VariableInformationLength[4]>",  // ❌ ACTUAL "<AWAITING:VariableInformationLength[4]>" → ✅ EXPECTED: 003  [D-VI-002]
          "VariableInformation": "746"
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `<AWAITING:VariableInformationLength[4]>` ❌<br>• **Expected** = 003 ✅<br>• **Corrected value** = `003`<br>• **Note**: Table 004: Variable Information has 3 character(s)<br><br>**Check by hand:** [TD-TC-002142.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002142.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 14 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength</code></td><td><code>&lt;AWAITING:VariableInformationLength[4]&gt;</code></td><td>003</td><td>4</td><td>TC-002142, TC-002143, TC-002189, TC-002190</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>&lt;AWAITING:VariableInformationLength[3]&gt;</code></td><td>003</td><td>10</td><td>TC-002237, TC-002238, TC-002314, TC-002315, TC-002360, TC-002361, TC-002405, TC-002406, TC-002450, TC-002451</td></tr></tbody></table>

</details>

---

## Defect 8: Track 2 data is longer than 37 characters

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

**2 test cases · 2 test data files** (2 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 2 · `needs_client_input` 2 · `requires_review` 2<br>**Example:** **TC-002249**<br>**Test case IDs:** TC-002249, TC-002324<br>

<details><summary>All 2 test cases (ID - name)</summary>

• **TC-002249** (BR4_TS3_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002324 (BR4_TS4_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-002249** (BR4_TS3_TC25) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 split_tender (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-002249.step1.purchase.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002249.step1.purchase.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560937680922501",
      "CardDiscretionaryBlockData": "29051016045933591112",
      "EncryptedPINBlockData": "19BE833731E89725EACA348843243E409039",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "022491",
      "ApprovalNumber": "L1YXGF",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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

<br>**Step 2 - split_tender - Financial Transaction Request** ([TD-TC-002249.step2.split-tender.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002249.step2.split-tender.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "158",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "590365645232402029567707",
      "CardDiscretionaryBlockData": "553362481852427474443874958297748683847898223558196",  // ❌ ACTUAL "553362481852427474443874958297748683847898223558196" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "77065C1E784D36D53737FFCDA76E3D398578",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "022492",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "ProductAmount": "750"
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

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `553362481852427474443874958297748683847898223558196` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-002249.step2.split-tender.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002249.step2.split-tender.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 2 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>104730076821392851354079241546455410358372838019234</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-002324 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>553362481852427474443874958297748683847898223558196</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-002249 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 9: NFC Payment Tokenization Data Segment is sent without its Segment Type 123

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-002455**<br>**Test case IDs:** TC-002455<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-002455** (BR4_TS7_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-002455** (BR4_TS7_TC17) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-002455.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002455.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5567313047278453",
      "CardDiscretionaryBlockData": "31082014966690206012",
      "EncryptedPINBlockData": "D21873045E03DBFF896C052E6DF3BC686931",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "024551",
      "ApprovalNumber": "5X07SR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "TokenPANSuffix": "5214",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-002455.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002455.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-002455</td></tr></tbody></table>

</details>

---

## Defect 10: Loyalty Card Data Segment is sent without its Segment Type 108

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-002693**<br>**Test case IDs:** TC-002693<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-002693** (BR4_TS150_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-009` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 108 is the required Segment Type with the fixed value 108.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 108 for the Loyalty Card Data Segment; an empty value does not identify the segment.<br><br>**Effect:** The loyalty data cannot be located, and a negative test that targets another loyalty field fails for this unintended reason instead.<br><br>**Fix:** Set Segment Type to 108; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - The Loyalty Card Data Segment is sent with an empty Segment Type; p.238 defines the fixed value 108 (the declared target of these negative tests is Payment Tender Type).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.238 (12-21)**, 12.7 Loyalty Card Data Segment: "This section describes Data Segment No. 108, Loyalty Card Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.238 (12-21)**, 12.7 Loyalty Card Data Segment: "Fixed value:  108" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)

</td>
<td align="left" valign="top">

**Worked example - TC-002693** (BR4_TS150_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined*<br>**Test case design:** AUTH_ONLY / EMV_CONTACTLESS; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-002693.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002693.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "06",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5533507878052991",
      "CardDiscretionaryBlockData": "31052011608336395112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "026931",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "LoyaltyTrack2Data": "06444781108734218259443951260514906613",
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
          "VariableInformation": "071"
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
      "EMVAdditionalInformation": "QW4YAZP2G58QXJ027CQOM0YC1A7CMTPT425OEBG77XWGPMFJ58F5UAKMADU8Q0YDDCT446492HC1K611I9LHNIBWF030MJ26H6INA3919HRM5EJCTIUUJJ1IK4MHLUS4RU2FT5UWAPO41YSP0HZLGFLZRAA131GFOMI0FZGB1CGBF1MZSBIDFPDP5AD3YMYPUXBAJ7I9JO6JG51UL1IBGANFV64AY5KKU29JRBLA766CCCPUBMQ9V92D7JELSK701ACUD17OP3XG83XU7YB0LWFO65NCDPIONUGB6D5DAJ5S6WMZJPA4YDXSZ9KKXF5BN0PFDEXJUBW5DZHMSVWEAAUSLN5GO0B4WWFLKWH4S76EMIDHOOZANPUYZO5E2S5GP8PNH8SPJUV76XWPJH0AHEO9U24XTT9MK3WBP3NMOFC6C2370FIMV03WWLDFHP2EM2OZF0IZVBT9VOZAU68DDZPL5CHWXK530X3S0IU3QZS6H5NXAAFSMG4PO5IIBYCTS96OH3EG5V3DICYT1UPBNU06JWJ4G87P6B3EOM88DUL3X53AB4PQTXR6LDFPXRT4U9OYO5BJI3EZ8MGPGPYQEZ9OGBZ89ZKU63HFEDPNYTVAPXWWR523CB7X2G3E8LM1FUCYKIB0ZWARNDU0D7SSUXCC1C8VXFDDEHT82KU58SWZONCWMKTTBP6I3ZT8LOEUJNLAODLZ3DC0FRPOZW6ZLKWB409GGKB27MCUYCBCLT8HQYCSURTF29Q51H1CXH9Y0KL6PWQW615C9KW6LFXQGYHSWS2M955N1UFDNPGWV4G6WR5RTXUMCLQBYA7EL78VMBE9FF71F0WNZYCFICTU870S9LYTRXC8LLQ91BVRL5QCSU8WOH38RKBDO80QWYD1AZPAWEX2ITBRJFZKKZ72EDRYJ6SMGZ3RJQRRS24T0IVU03NL30VC3HYMXTVBQ50FMHZFFOJ8YM20AOU8AEN73XIC"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 108 ✅<br>• **Corrected value** = `108`<br>• **Note**: Loyalty Card Data Segment (Data Segment No. 108)<br><br>**Check by hand:** [TD-TC-002693.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002693.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType` → [PDF p.238](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>108</td><td>1</td><td>TC-002693</td></tr></tbody></table>

</details>

---

## Defect 11: Loyalty Program ID missing from the Loyalty Card Data Segment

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-002693**<br>**Test case IDs:** TC-002693<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-002693** (BR4_TS150_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-007` · High

</td>
<td align="left" valign="top">

**Every Loyalty Card Data Segment carries the loyalty card's program ID (up to 6 digits).**<br><br>**Why this is a defect:** 2026-5 marks Loyalty Program ID as required on all loyalty card transactions.<br><br>**Effect:** The host cannot identify the loyalty program; a negative test targeting another field fails for this unintended reason.<br><br>**Fix:** Send the loyalty program ID; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - Loyalty Program ID is empty although Element 138 is required on all loyalty card transactions (p.446); the declared target of these negative tests is Payment Tender Type.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.446 (13-106)**, 13.2 Element 138 Loyalty Program ID: "Identifies the loyalty card’s program ID." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.446 (13-106)**, 13.2 Element 138 Loyalty Program ID: "Required on all loyalty card transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)

</td>
<td align="left" valign="top">

**Worked example - TC-002693** (BR4_TS150_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined*<br>**Test case design:** AUTH_ONLY / EMV_CONTACTLESS; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-002693.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002693.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "06",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5533507878052991",
      "CardDiscretionaryBlockData": "31052011608336395112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "026931",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "LoyaltyTrack2Data": "06444781108734218259443951260514906613",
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
          "VariableInformation": "071"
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
      "EMVAdditionalInformation": "QW4YAZP2G58QXJ027CQOM0YC1A7CMTPT425OEBG77XWGPMFJ58F5UAKMADU8Q0YDDCT446492HC1K611I9LHNIBWF030MJ26H6INA3919HRM5EJCTIUUJJ1IK4MHLUS4RU2FT5UWAPO41YSP0HZLGFLZRAA131GFOMI0FZGB1CGBF1MZSBIDFPDP5AD3YMYPUXBAJ7I9JO6JG51UL1IBGANFV64AY5KKU29JRBLA766CCCPUBMQ9V92D7JELSK701ACUD17OP3XG83XU7YB0LWFO65NCDPIONUGB6D5DAJ5S6WMZJPA4YDXSZ9KKXF5BN0PFDEXJUBW5DZHMSVWEAAUSLN5GO0B4WWFLKWH4S76EMIDHOOZANPUYZO5E2S5GP8PNH8SPJUV76XWPJH0AHEO9U24XTT9MK3WBP3NMOFC6C2370FIMV03WWLDFHP2EM2OZF0IZVBT9VOZAU68DDZPL5CHWXK530X3S0IU3QZS6H5NXAAFSMG4PO5IIBYCTS96OH3EG5V3DICYT1UPBNU06JWJ4G87P6B3EOM88DUL3X53AB4PQTXR6LDFPXRT4U9OYO5BJI3EZ8MGPGPYQEZ9OGBZ89ZKU63HFEDPNYTVAPXWWR523CB7X2G3E8LM1FUCYKIB0ZWARNDU0D7SSUXCC1C8VXFDDEHT82KU58SWZONCWMKTTBP6I3ZT8LOEUJNLAODLZ3DC0FRPOZW6ZLKWB409GGKB27MCUYCBCLT8HQYCSURTF29Q51H1CXH9Y0KL6PWQW615C9KW6LFXQGYHSWS2M955N1UFDNPGWV4G6WR5RTXUMCLQBYA7EL78VMBE9FF71F0WNZYCFICTU870S9LYTRXC8LLQ91BVRL5QCSU8WOH38RKBDO80QWYD1AZPAWEX2ITBRJFZKKZ72EDRYJ6SMGZ3RJQRRS24T0IVU03NL30VC3HYMXTVBQ50FMHZFFOJ8YM20AOU8AEN73XIC"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → LoyaltyProgramID**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the loyalty card's program ID (up to 6 digits; required) ✅<br>• **Note**: Loyalty Card Data Segment field 3<br><br>**Check by hand:** [TD-TC-002693.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002693.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/LoyaltyProgramID` → [PDF p.446](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Loyalty Card Data Segment/LoyaltyProgramID</code></td><td><code>(empty)</code></td><td>the loyalty card's program ID (up to 6 digits; required)</td><td>1</td><td>TC-002693</td></tr></tbody></table>

</details>

---

## Defect 12: Follow-up references an original transaction of the wrong type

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

**14 test cases · 0 test data files** (14 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 14 · `needs_client_input` 6 · `requires_review` 14<br>**Example:** **TC-002563**<br>**Test case IDs:** TC-002563..TC-002564, TC-002569..TC-002570, TC-002575..TC-002576, TC-002580..TC-002581, TC-002585..TC-002586, TC-002591..TC-002592, TC-002596..TC-002597<br>

<details><summary>All 14 test cases (ID - name)</summary>

• **TC-002563** (BR4_TS15_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002564 (BR4_TS15_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002569 (BR4_TS16_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002570 (BR4_TS16_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002575 (BR4_TS17_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002576 (BR4_TS17_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002580 (BR4_TS18_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002581 (BR4_TS18_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002585 (BR4_TS19_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002586 (BR4_TS19_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002591 (BR4_TS20_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002592 (BR4_TS20_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002596 (BR4_TS21_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002597 (BR4_TS21_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)

</td>
<td align="left" valign="top">

**Worked example - TC-002563** (BR4_TS15_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-002563.step1.return.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002563.step1.return.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "080"
      },
      "AccountNumber": "5560897883164675",
      "CardDiscretionaryBlockData": "32022012980345789112",
      "EncryptedPINBlockData": "B864183B15972FDA71CEF1E9D82CB5B2E775",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "025631",
      "ApprovalNumber": "DHIFFS",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "BZXRVC4TLLIHVS9X5PM2VNK2APDK0JK027JK8K0N0117U6UTF3IMWXH7B9AXZKYOD6PP1OP9UXMB1GQFVUQ8JNP5XU42KEGSEMPJUZ81Z36Y3YQX4OVO2S2KXT3686CJFB53KT4RPJWCXLIIKI0EH8TSQCBJOLBRAXX77956H1SLZVUYXLCUJHBTZRR8SDKK6AD1DMV9ORWAT4ID56JF0GMSP2AYQ3P9A5QZ424ME5SN5Z7CKYKMCG7J8E86JI7OPDJ74BEZDFXLMWTVEJKR7EIU8AHWA45GSKAA7KLJ1NSVVF6QLUUPH7Q51TOQ4NBG0FZ417DKSET7HSQ2BE5AFTFXGJTFYQIZJFLMST47QIOKW03W7DB8S149P9XFWFRRBMMQ54CSPKMQOE2Z4KLIBGT94DOUR4NEGDW5J1TFYZ6I45R53T0A93XFBUSGL10K9M084V3I1CR63EYVJJID3SJFWWGU0BUR4F6JXT3QJXSY7GJ7UGVB7G94CRT78RA67WXYFJDT1Z1MSYASEUMXEF6YQMXR45MJWQA1N6W5NEZSBKWKHF90X9Y6K0TQPNHNSN9DSS8KF6T8YFQ12GOJ04IGMLWSDVQ4EFKJ2A3HBBGDVRG3MKSIJ62F09OWXB3R8DUJNIFVBHEBBYG7RILN0F99843G9UWYDPM6XX3TBAN3LKCQOBYQ42YFHJJ0VKR1RO7131QI0UT9GBW6RYV9DFOWFRDAL2RQFQ4WCTU1SHWUUM411A9BI2YLE6W3OUQAURDGSMI66PR1F11ID469VJ37ZVFXC339QEJ1XIA7KVNVBZ5BSC6Y0V95G8JOF9CN92EFQEU7XCLVOF3YY4NFFGY47VR6UW02C5JO6RG5UITU0J58J66DXIEBYA91RSEBSKYH5RCB5561QRU3B6SWN5Z20PWLL5WMMNCX6MDQCRRDB924IKNKWN84QG78ZH768WD88LIYCSF3B1LWI56FVFM0"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-002563.step2.reversal.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002563.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5560897883164675",
      "CardDiscretionaryBlockData": "32022012980345789112",
      "EncryptedPINBlockData": "3A7EAD99A3B3057FD16DBC31B96C65D47348",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "025631",
      "ApprovalNumber": "HDZTOJ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/mastercard_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 14 occurrences of D-LIF-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/code</code></td><td><code>reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)</code></td><td>reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion</td><td>14</td><td>TC-002563 (step 2), TC-002564 (step 2), TC-002569 (step 2), TC-002570 (step 2), TC-002575 (step 2), TC-002576 (step 2), TC-002580 (step 2), TC-002581 (step 2), TC-002585 (step 2), TC-002586 (step 2), TC-002591 (step 2), TC-002592 (step 2), TC-002596 (step 2), TC-002597 (step 2)</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-002684**<br>**Test case IDs:** TC-002684<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-002684** (BR4_TS143_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Required field Product Code sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-005` · High

</td>
<td align="left" valign="top">

**The value a negative test sends for its declared target must really break the declared 2026-5 constraint (length, empty, character type, missing field or missing segment).**<br><br>**Why this is a defect:** 2026-5 Chapter 13 fixes each element's character type and maximum length; a negative test only tests that limit if the sent value is outside it.<br><br>**Effect:** The negative test sends a valid request and cannot prove the host rejects the targeted violation.<br><br>**Fix:** Change the target value in the test data so it breaks the declared 2026-5 limit, or correct the declared violation.<br><br>**Review:** ❌ confirmed - The negative test's declared target is not present in the test data, so the test does not contain its own negative condition.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.361 (13-21)**, 13.2 element information legend: "Maximum data length in bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=361>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-002684** (BR4_TS143_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Required field Product Code sent empty → declined*<br>**Test case design:** PURCHASE / EMV_CONTACTLESS; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-002684.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002684.json>)) 🎯 negative target: Tax by Product Data Segment/ProductCode

```jsonc
{
  "EMV Financial Transaction Request": {  // ❌ MISSING  → ✅ EXPECTED: present and ""
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5568989894637880",
      "CardDiscretionaryBlockData": "29012017846059760012",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "026841",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
          "VariableInformation": "071"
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
      "EMVAdditionalInformation": "BV5GX07BPOX25DZERBPE2J5TURVIGPB0OWYGOBZPOVEO7D7DFUNZGTDCE46JFXHVDPWNKKCECNGLSASVBMIQ2S8O0RATPP2JSW0U5J977VCJ3BCD1CXOOEXNMZFQ9Y3H7J5TNWHPBKR03DY0630F1GR34JU6GDAO3UPNWWGLND6PFPQKTCD9675DNBZYI837BNFJO4KDRYQU9NP7W3BUN5AUDGKT921CQOP2RNUFTJMX95GX1HC9WI0QI4VQD3GKBVB3YK72X0VRL1NND2JIBFW8G77CL43MKQHA4JOYIF61I0VDKYY623U8ZAHPPLC0V4QGUBRXS7CILJNF0KJMD6T1HX6APVREHQPIIQ8EH7AF2LP186AWWCKD9CU5PEDDT3DMJAKNJ6J04EIRJQ48EK0R04LR1ELJH9BK3LGDUBTGI8RLVLA3C70S6PHBORFVDD2X24UU3CBFT6V6BXUARG48IMVIDJPKYB7AQI0HGPHVVIJQSG2CAQ5G3UA4XOY63U6Q83666NW0CMD1H3OSWBISJEP73DPEVPH0F410XJP4YS40SH7WT64BXFYPHB506LEJPH14KHHXCDQ61BKKKO23L7NCADSS3BXFKNFJLWUSNSWBNHMRRC89K2CK8L8E81WWH4MON88VB32NFTBJLH6BSIFIF24ZGQO9AVEPYNPYEK2EWK26BB36OEUJ2X28TYI1JDIBRNKVI33X4262MGHFIE9BBMX8D253NABP69CKNW7520DFG9KT89UBLX8JSABLY7MX3TFCSTV6PO6RC0OWBUAGZWHWXQQE0XVG7IY2J3NVVKP9ONS1A4GDZ219T228OQ07V40OBD136IZAO36JMHQA3J0NPCD7N0NKB43Z7U5Z6ICPE5YER6Z047S7NOKH16UZOC0827OVYEPLBZJGUEXPXMP05NJUKEEPUULL7P64Z4V4QDYOUVL4JWY82NJ6MND3OMS2UBKZSC65B6SF"
    }
  }
}
```

**What is wrong:** Step 1 ** → **<br>• **Actual** = `(absent)` ❌<br>• **Expected** = present and "" ✅<br>• **Note**: Product Code: declared deliberate_violation_empty is not present in the test data<br><br>**Check by hand:** [TD-TC-002684.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002684.json>) → `/EMV Financial Transaction Request/Tax by Product Data Segment` → [PDF p.361](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=361>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-005 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Tax by Product Data Segment</code></td><td><code>(absent)</code></td><td>present and ""</td><td>1</td><td>TC-002684</td></tr></tbody></table>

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

**398 test cases · 569 test data files** (366 positive / 32 negative)<br>**DEV status of these test cases:** `pending_sme` 398 · `needs_client_input` 299 · `requires_review` 398 · `blocked_verification` 14<br>**Example:** **TC-002121**<br>**Test case IDs:** TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002215, TC-002217..TC-002220, TC-002222..TC-002225, TC-002232..TC-002239, TC-002242..TC-002255, TC-002258..TC-002260, TC-002264, TC-002280, TC-002289..TC-002294, TC-002296..TC-002299, TC-002301..TC-002304, TC-002310..TC-002316, TC-002319..TC-002330, TC-002333..TC-002335, TC-002339, TC-002341..TC-002344, TC-002346..TC-002349, TC-002356..TC-002362, TC-002365..TC-002376, TC-002379..TC-002381, TC-002385, TC-002387..TC-002390, TC-002392..TC-002395, TC-002401..TC-002407, TC-002410..TC-002421, TC-002424..TC-002426, TC-002430, TC-002432..TC-002435, TC-002437..TC-002440, TC-002446..TC-002452, TC-002455..TC-002467, TC-002470..TC-002472, TC-002476..TC-002487, TC-002489..TC-002513, TC-002515..TC-002536, TC-002538..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002616..TC-002617, TC-002622, TC-002624, TC-002633..TC-002634, TC-002639, TC-002641..TC-002642, TC-002647, TC-002649..TC-002679, TC-002685<br>

<details><summary>All 398 test cases (ID - name)</summary>

• **TC-002121** (BR4_TS1_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002123 (BR4_TS1_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002124 (BR4_TS1_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002125 (BR4_TS1_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002126 (BR4_TS1_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-002128 (BR4_TS1_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002129 (BR4_TS1_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002130 (BR4_TS1_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002131 (BR4_TS1_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002138 (BR4_TS1_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002139 (BR4_TS1_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-002140 (BR4_TS1_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002141 (BR4_TS1_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002142 (BR4_TS1_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002143 (BR4_TS1_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002144 (BR4_TS1_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-002145 (BR4_TS1_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002149 (BR4_TS1_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-002150 (BR4_TS1_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002151 (BR4_TS1_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002152 (BR4_TS1_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002153 (BR4_TS1_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002154 (BR4_TS1_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002155 (BR4_TS1_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002156 (BR4_TS1_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002157 (BR4_TS1_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002158 (BR4_TS1_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002159 (BR4_TS1_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002160 (BR4_TS1_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002163 (BR4_TS1_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002164 (BR4_TS1_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002165 (BR4_TS1_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002169 (BR4_TS2_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002171 (BR4_TS2_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002172 (BR4_TS2_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002173 (BR4_TS2_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002174 (BR4_TS2_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-002176 (BR4_TS2_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002177 (BR4_TS2_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002178 (BR4_TS2_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002179 (BR4_TS2_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002185 (BR4_TS2_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002186 (BR4_TS2_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-002187 (BR4_TS2_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002188 (BR4_TS2_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002189 (BR4_TS2_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002190 (BR4_TS2_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002191 (BR4_TS2_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002195 (BR4_TS2_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-002196 (BR4_TS2_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002197 (BR4_TS2_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002198 (BR4_TS2_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002199 (BR4_TS2_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002200 (BR4_TS2_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002201 (BR4_TS2_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002202 (BR4_TS2_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002203 (BR4_TS2_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002204 (BR4_TS2_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002205 (BR4_TS2_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002206 (BR4_TS2_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002209 (BR4_TS2_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002210 (BR4_TS2_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002211 (BR4_TS2_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002215 (BR4_TS3_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-002217 (BR4_TS3_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-002218 (BR4_TS3_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002219 (BR4_TS3_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002220 (BR4_TS3_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-002222 (BR4_TS3_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002223 (BR4_TS3_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-002224 (BR4_TS3_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002225 (BR4_TS3_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Future Transaction Amount → approved<br>• TC-002232 (BR4_TS3_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-002233 (BR4_TS3_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002234 (BR4_TS3_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved<br>• TC-002235 (BR4_TS3_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-002236 (BR4_TS3_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-002237 (BR4_TS3_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002238 (BR4_TS3_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002239 (BR4_TS3_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002242 (BR4_TS3_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-002243 (BR4_TS3_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-002244 (BR4_TS3_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-002245 (BR4_TS3_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-002246 (BR4_TS3_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-002247 (BR4_TS3_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002248 (BR4_TS3_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002249 (BR4_TS3_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002250 (BR4_TS3_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002251 (BR4_TS3_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002252 (BR4_TS3_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002253 (BR4_TS3_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002254 (BR4_TS3_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002255 (BR4_TS3_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002258 (BR4_TS3_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002259 (BR4_TS3_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002260 (BR4_TS3_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002264 (BR4_TS3_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data, issuer returns 01 (New account information available) → issuer_decides<br>• TC-002280 (BR4_TS3_TC36) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides<br>• TC-002289 (BR4_TS3_TC37) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-002290 (BR4_TS3_TC38) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-002291 (BR4_TS3_TC39) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-002292 (BR4_TS3_TC40) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-002293 (BR4_TS3_TC41) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-002294 (BR4_TS4_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002296 (BR4_TS4_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002297 (BR4_TS4_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002298 (BR4_TS4_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002299 (BR4_TS4_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002301 (BR4_TS4_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002302 (BR4_TS4_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002303 (BR4_TS4_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002304 (BR4_TS4_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002310 (BR4_TS4_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002311 (BR4_TS4_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002312 (BR4_TS4_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002313 (BR4_TS4_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002314 (BR4_TS4_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002315 (BR4_TS4_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002316 (BR4_TS4_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002319 (BR4_TS4_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002320 (BR4_TS4_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002321 (BR4_TS4_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002322 (BR4_TS4_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002323 (BR4_TS4_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002324 (BR4_TS4_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002325 (BR4_TS4_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002326 (BR4_TS4_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002327 (BR4_TS4_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002328 (BR4_TS4_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002329 (BR4_TS4_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002330 (BR4_TS4_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002333 (BR4_TS4_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002334 (BR4_TS4_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002335 (BR4_TS4_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002339 (BR4_TS5_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm)<br>• TC-002341 (BR4_TS5_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved<br>• TC-002342 (BR4_TS5_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002343 (BR4_TS5_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002344 (BR4_TS5_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved<br>• TC-002346 (BR4_TS5_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002347 (BR4_TS5_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved<br>• TC-002348 (BR4_TS5_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002349 (BR4_TS5_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Future Transaction Amount → approved<br>• TC-002356 (BR4_TS5_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002357 (BR4_TS5_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cof = initial → approved<br>• TC-002358 (BR4_TS5_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved<br>• TC-002359 (BR4_TS5_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved<br>• TC-002360 (BR4_TS5_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002361 (BR4_TS5_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002362 (BR4_TS5_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002365 (BR4_TS5_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved<br>• TC-002366 (BR4_TS5_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved<br>• TC-002367 (BR4_TS5_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved<br>• TC-002368 (BR4_TS5_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002369 (BR4_TS5_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002370 (BR4_TS5_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002371 (BR4_TS5_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002372 (BR4_TS5_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002373 (BR4_TS5_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002374 (BR4_TS5_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002375 (BR4_TS5_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002376 (BR4_TS5_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002379 (BR4_TS5_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002380 (BR4_TS5_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002381 (BR4_TS5_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002385 (BR4_TS6_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002387 (BR4_TS6_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002388 (BR4_TS6_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002389 (BR4_TS6_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002390 (BR4_TS6_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002392 (BR4_TS6_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002393 (BR4_TS6_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002394 (BR4_TS6_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002395 (BR4_TS6_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002401 (BR4_TS6_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002402 (BR4_TS6_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002403 (BR4_TS6_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002404 (BR4_TS6_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002405 (BR4_TS6_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002406 (BR4_TS6_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002407 (BR4_TS6_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002410 (BR4_TS6_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002411 (BR4_TS6_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002412 (BR4_TS6_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002413 (BR4_TS6_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002414 (BR4_TS6_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002415 (BR4_TS6_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002416 (BR4_TS6_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002417 (BR4_TS6_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002418 (BR4_TS6_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002419 (BR4_TS6_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002420 (BR4_TS6_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002421 (BR4_TS6_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002424 (BR4_TS6_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002425 (BR4_TS6_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002426 (BR4_TS6_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002430 (BR4_TS7_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002432 (BR4_TS7_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-002433 (BR4_TS7_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002434 (BR4_TS7_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-002435 (BR4_TS7_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-002437 (BR4_TS7_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002438 (BR4_TS7_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-002439 (BR4_TS7_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Transaction Link Identifier → approved (support to confirm)<br>• TC-002440 (BR4_TS7_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Future Transaction Amount → approved (support to confirm)<br>• TC-002446 (BR4_TS7_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-002447 (BR4_TS7_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved (support to confirm)<br>• TC-002448 (BR4_TS7_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-002449 (BR4_TS7_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-002450 (BR4_TS7_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm)<br>• TC-002451 (BR4_TS7_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm)<br>• TC-002452 (BR4_TS7_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002455 (BR4_TS7_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-002456 (BR4_TS7_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-002457 (BR4_TS7_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002458 (BR4_TS7_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-002459 (BR4_TS7_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002460 (BR4_TS7_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-002461 (BR4_TS7_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-002462 (BR4_TS7_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-002463 (BR4_TS7_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-002464 (BR4_TS7_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-002465 (BR4_TS7_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002466 (BR4_TS7_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002467 (BR4_TS7_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002470 (BR4_TS7_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002471 (BR4_TS7_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm)<br>• TC-002472 (BR4_TS7_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002476 (BR4_TS8_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002477 (BR4_TS8_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002478 (BR4_TS8_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002479 (BR4_TS8_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002480 (BR4_TS8_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002481 (BR4_TS8_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002482 (BR4_TS8_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002483 (BR4_TS8_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002484 (BR4_TS8_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002485 (BR4_TS8_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002486 (BR4_TS8_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002487 (BR4_TS8_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002489 (BR4_TS8_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002490 (BR4_TS8_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002491 (BR4_TS9_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002492 (BR4_TS9_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002493 (BR4_TS9_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002494 (BR4_TS9_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002495 (BR4_TS9_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002496 (BR4_TS9_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002497 (BR4_TS9_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002498 (BR4_TS9_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002499 (BR4_TS9_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002500 (BR4_TS9_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002501 (BR4_TS9_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002502 (BR4_TS9_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002503 (BR4_TS9_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002504 (BR4_TS9_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002505 (BR4_TS10_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-002506 (BR4_TS10_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002507 (BR4_TS10_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-002508 (BR4_TS10_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002509 (BR4_TS10_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002510 (BR4_TS10_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002511 (BR4_TS10_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002512 (BR4_TS10_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002513 (BR4_TS10_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002515 (BR4_TS10_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002516 (BR4_TS10_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002517 (BR4_TS11_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002518 (BR4_TS11_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002519 (BR4_TS11_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002520 (BR4_TS11_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002521 (BR4_TS11_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002522 (BR4_TS11_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002523 (BR4_TS11_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002524 (BR4_TS11_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002525 (BR4_TS11_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002526 (BR4_TS11_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002527 (BR4_TS11_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002528 (BR4_TS12_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm)<br>• TC-002529 (BR4_TS12_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002530 (BR4_TS12_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved<br>• TC-002531 (BR4_TS12_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002532 (BR4_TS12_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002533 (BR4_TS12_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002534 (BR4_TS12_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002535 (BR4_TS12_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002536 (BR4_TS12_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002538 (BR4_TS12_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002539 (BR4_TS12_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002540 (BR4_TS13_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002541 (BR4_TS13_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002542 (BR4_TS13_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002543 (BR4_TS13_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002544 (BR4_TS13_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002545 (BR4_TS13_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002546 (BR4_TS13_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002547 (BR4_TS13_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002548 (BR4_TS13_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002549 (BR4_TS13_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002550 (BR4_TS13_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002551 (BR4_TS14_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002552 (BR4_TS14_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002553 (BR4_TS14_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002554 (BR4_TS14_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002555 (BR4_TS14_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002556 (BR4_TS14_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002557 (BR4_TS14_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002558 (BR4_TS14_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002559 (BR4_TS14_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002560 (BR4_TS14_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002561 (BR4_TS14_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002562 (BR4_TS15_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-002563 (BR4_TS15_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002564 (BR4_TS15_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002565 (BR4_TS15_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002566 (BR4_TS15_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002567 (BR4_TS15_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002568 (BR4_TS16_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-002569 (BR4_TS16_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002570 (BR4_TS16_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002571 (BR4_TS16_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002572 (BR4_TS16_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002573 (BR4_TS16_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002574 (BR4_TS17_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-002575 (BR4_TS17_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002576 (BR4_TS17_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002577 (BR4_TS17_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002578 (BR4_TS17_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002579 (BR4_TS18_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002580 (BR4_TS18_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002581 (BR4_TS18_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002582 (BR4_TS18_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002583 (BR4_TS18_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002584 (BR4_TS19_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm)<br>• TC-002585 (BR4_TS19_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002586 (BR4_TS19_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002587 (BR4_TS19_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002588 (BR4_TS19_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002589 (BR4_TS19_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-002590 (BR4_TS20_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002591 (BR4_TS20_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002592 (BR4_TS20_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002593 (BR4_TS20_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002594 (BR4_TS20_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002595 (BR4_TS21_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002596 (BR4_TS21_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002597 (BR4_TS21_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002598 (BR4_TS21_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002599 (BR4_TS21_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002600 (BR4_TS163_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002601 (BR4_TS163_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002606 (BR4_TS163_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002608 (BR4_TS164_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002609 (BR4_TS164_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002614 (BR4_TS164_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002616 (BR4_TS165_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-002617 (BR4_TS165_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002622 (BR4_TS165_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002624 (BR4_TS165_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides<br>• TC-002633 (BR4_TS166_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002634 (BR4_TS166_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002639 (BR4_TS166_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm)<br>• TC-002641 (BR4_TS167_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-002642 (BR4_TS167_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with optional Fleet Data Segment → approved (support to confirm)<br>• TC-002647 (BR4_TS167_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm)<br>• TC-002649 (BR4_TS168_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002650 (BR4_TS168_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002651 (BR4_TS168_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002652 (BR4_TS168_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002653 (BR4_TS168_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002654 (BR4_TS168_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002655 (BR4_TS168_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002656 (BR4_TS169_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002657 (BR4_TS169_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002658 (BR4_TS169_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002659 (BR4_TS169_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002660 (BR4_TS169_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002661 (BR4_TS169_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002662 (BR4_TS169_TC8) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002663 (BR4_TS170_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-002664 (BR4_TS170_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002665 (BR4_TS170_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-002666 (BR4_TS170_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002667 (BR4_TS170_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002668 (BR4_TS171_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002669 (BR4_TS171_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002670 (BR4_TS171_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002671 (BR4_TS171_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002672 (BR4_TS171_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002673 (BR4_TS172_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002674 (BR4_TS172_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002675 (BR4_TS172_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002676 (BR4_TS172_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002677 (BR4_TS172_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002678 (BR4_TS173_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002679 (BR4_TS174_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002685 (BR4_TS1_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-002121** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021211",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>) → `/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 569 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>128</td><td>TC-002121, TC-002123, TC-002124, TC-002125, TC-002126, TC-002128, TC-002129, TC-002130, TC-002131, TC-002138, TC-002139, TC-002140, TC-002141, TC-002142, TC-002143, TC-002144, TC-002145, TC-002149, TC-002150, TC-002151, TC-002152, TC-002153, TC-002154, TC-002155, TC-002155 (step 3), TC-002156, TC-002157, TC-002158, TC-002159, TC-002160, TC-002163, TC-002164, TC-002165, TC-002169, TC-002171, TC-002172, TC-002173, TC-002174, TC-002176, TC-002177, TC-002178, TC-002179, TC-002185, TC-002186, TC-002187, TC-002188, TC-002189, TC-002190, TC-002191, TC-002195, TC-002196, TC-002197, TC-002198, TC-002199, TC-002200, TC-002201, TC-002201 (step 3), TC-002202, TC-002203, TC-002204, TC-002205, TC-002206, TC-002209, TC-002210, TC-002211, TC-002476, TC-002477, TC-002478, TC-002479, TC-002480, TC-002481, TC-002482, TC-002483, TC-002484, TC-002485, TC-002486, TC-002487, TC-002489, TC-002490, TC-002491, TC-002492, TC-002493, TC-002494, TC-002495, TC-002496, TC-002497, TC-002498, TC-002499, TC-002500, TC-002501, TC-002502, TC-002503, TC-002504, TC-002562, TC-002563, TC-002564, TC-002565, TC-002566, TC-002567, TC-002568, TC-002569, TC-002570, TC-002571, TC-002572, TC-002573, TC-002600, TC-002601, TC-002606, TC-002608, TC-002609, TC-002614, TC-002649, TC-002650, TC-002651, TC-002652, TC-002653, TC-002654, TC-002655, TC-002656, TC-002657, TC-002658, TC-002659, TC-002660, TC-002661, TC-002662, TC-002678, TC-002679, TC-002685</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>409</td><td>TC-002150 (step 2), TC-002151 (step 2), TC-002155 (step 2), TC-002156 (step 2), TC-002157 (step 2), TC-002157 (step 3), TC-002157 (step 4), TC-002158 (step 2), TC-002159 (step 2), TC-002196 (step 2), TC-002197 (step 2), TC-002201 (step 2), TC-002202 (step 2), TC-002203 (step 2), TC-002203 (step 3), TC-002203 (step 4), TC-002204 (step 2), TC-002205 (step 2), TC-002215, TC-002217, TC-002218, TC-002219, TC-002220, TC-002222, TC-002223, TC-002224, TC-002225, TC-002232, TC-002233, TC-002234, TC-002235, TC-002236, TC-002237, TC-002238, TC-002239, TC-002242, TC-002243, TC-002244, TC-002245, TC-002245 (step 2), TC-002246, TC-002246 (step 2), TC-002247, TC-002248, TC-002249, TC-002250, TC-002250 (step 2), TC-002250 (step 3), TC-002251, TC-002251 (step 2), TC-002252, TC-002252 (step 2), TC-002252 (step 3), TC-002252 (step 4), TC-002253, TC-002253 (step 2), TC-002254, TC-002254 (step 2), TC-002255, TC-002258, TC-002259, TC-002260, TC-002264, TC-002280, TC-002289, TC-002290, TC-002291, TC-002292, TC-002293, TC-002294, TC-002296, TC-002297, TC-002298, TC-002299, TC-002301, TC-002302, TC-002303, TC-002304, TC-002310, TC-002311, TC-002312, TC-002313, TC-002314, TC-002315, TC-002316, TC-002319, TC-002320, TC-002320 (step 2), TC-002321, TC-002321 (step 2), TC-002322, TC-002323, TC-002324, TC-002325, TC-002325 (step 2), TC-002325 (step 3), TC-002326, TC-002326 (step 2), TC-002327, TC-002327 (step 2), TC-002327 (step 3), TC-002327 (step 4), TC-002328, TC-002328 (step 2), TC-002329, TC-002329 (step 2), TC-002330, TC-002333, TC-002334, TC-002335, TC-002339, TC-002341, TC-002342, TC-002343, TC-002344, TC-002346, TC-002347, TC-002348, TC-002349, TC-002356, TC-002357, TC-002358, TC-002359, TC-002360, TC-002361, TC-002362, TC-002365, TC-002366, TC-002366 (step 2), TC-002367, TC-002367 (step 2), TC-002368, TC-002369, TC-002370, TC-002371, TC-002371 (step 2), TC-002371 (step 3), TC-002372, TC-002372 (step 2), TC-002373, TC-002373 (step 2), TC-002373 (step 3), TC-002373 (step 4), TC-002374, TC-002374 (step 2), TC-002375, TC-002375 (step 2), TC-002376, TC-002379, TC-002380, TC-002381, TC-002385, TC-002387, TC-002388, TC-002389, TC-002390, TC-002392, TC-002393, TC-002394, TC-002395, TC-002401, TC-002402, TC-002403, TC-002404, TC-002405, TC-002406, TC-002407, TC-002410, TC-002411, TC-002411 (step 2), TC-002412, TC-002412 (step 2), TC-002413, TC-002414, TC-002415, TC-002416, TC-002416 (step 2), TC-002416 (step 3), TC-002417, TC-002417 (step 2), TC-002418, TC-002418 (step 2), TC-002418 (step 3), TC-002418 (step 4), TC-002419, TC-002419 (step 2), TC-002420, TC-002420 (step 2), TC-002421, TC-002424, TC-002425, TC-002426, TC-002430, TC-002432, TC-002433, TC-002434, TC-002435, TC-002437, TC-002438, TC-002439, TC-002440, TC-002446, TC-002447, TC-002448, TC-002449, TC-002450, TC-002451, TC-002452, TC-002455, TC-002456, TC-002457, TC-002457 (step 2), TC-002458, TC-002458 (step 2), TC-002459, TC-002460, TC-002461, TC-002462, TC-002462 (step 2), TC-002462 (step 3), TC-002463, TC-002463 (step 2), TC-002464, TC-002464 (step 2), TC-002464 (step 3), TC-002464 (step 4), TC-002465, TC-002465 (step 2), TC-002466, TC-002466 (step 2), TC-002467, TC-002470, TC-002471, TC-002472, TC-002478 (step 2), TC-002479 (step 2), TC-002479 (step 3), TC-002480 (step 2), TC-002480 (step 3), TC-002485 (step 2), TC-002489 (step 2), TC-002493 (step 2), TC-002494 (step 2), TC-002494 (step 3), TC-002495 (step 2), TC-002495 (step 3), TC-002500 (step 2), TC-002503 (step 2), TC-002505, TC-002506, TC-002507, TC-002507 (step 2), TC-002508, TC-002508 (step 2), TC-002508 (step 3), TC-002509, TC-002509 (step 2), TC-002509 (step 3), TC-002510, TC-002511, TC-002512, TC-002512 (step 2), TC-002513, TC-002515, TC-002515 (step 2), TC-002516, TC-002517, TC-002518, TC-002519, TC-002519 (step 2), TC-002520, TC-002520 (step 2), TC-002520 (step 3), TC-002521, TC-002521 (step 2), TC-002521 (step 3), TC-002522, TC-002523, TC-002524, TC-002524 (step 2), TC-002525, TC-002526, TC-002526 (step 2), TC-002527, TC-002528, TC-002529, TC-002530, TC-002530 (step 2), TC-002531, TC-002531 (step 2), TC-002531 (step 3), TC-002532, TC-002532 (step 2), TC-002532 (step 3), TC-002533, TC-002534, TC-002535, TC-002535 (step 2), TC-002536, TC-002538, TC-002538 (step 2), TC-002539, TC-002540, TC-002541, TC-002542, TC-002542 (step 2), TC-002543, TC-002543 (step 2), TC-002543 (step 3), TC-002544, TC-002544 (step 2), TC-002544 (step 3), TC-002545, TC-002546, TC-002547, TC-002547 (step 2), TC-002548, TC-002549, TC-002549 (step 2), TC-002550, TC-002551, TC-002552, TC-002553, TC-002553 (step 2), TC-002554, TC-002554 (step 2), TC-002554 (step 3), TC-002555, TC-002555 (step 2), TC-002555 (step 3), TC-002556, TC-002557, TC-002558, TC-002558 (step 2), TC-002559, TC-002560, TC-002560 (step 2), TC-002561, TC-002563 (step 2), TC-002564 (step 2), TC-002569 (step 2), TC-002570 (step 2), TC-002574, TC-002575, TC-002575 (step 2), TC-002576, TC-002576 (step 2), TC-002577, TC-002578, TC-002579, TC-002580, TC-002580 (step 2), TC-002581, TC-002581 (step 2), TC-002582, TC-002583, TC-002584, TC-002585, TC-002585 (step 2), TC-002586, TC-002586 (step 2), TC-002587, TC-002588, TC-002589, TC-002589 (step 2), TC-002590, TC-002591, TC-002591 (step 2), TC-002592, TC-002592 (step 2), TC-002593, TC-002594, TC-002595, TC-002596, TC-002596 (step 2), TC-002597, TC-002597 (step 2), TC-002598, TC-002599, TC-002616, TC-002617, TC-002622, TC-002624, TC-002633, TC-002634, TC-002639, TC-002641, TC-002642, TC-002647, TC-002651 (step 2), TC-002658 (step 2), TC-002663, TC-002664, TC-002665, TC-002665 (step 2), TC-002666, TC-002667, TC-002668, TC-002669, TC-002670, TC-002670 (step 2), TC-002671, TC-002672, TC-002673, TC-002674, TC-002675, TC-002675 (step 2), TC-002676, TC-002677</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>16</td><td>TC-002481 (step 2), TC-002483 (step 2), TC-002496 (step 2), TC-002498 (step 2), TC-002510 (step 2), TC-002522 (step 2), TC-002533 (step 2), TC-002545 (step 2), TC-002556 (step 2), TC-002652 (step 2), TC-002654 (step 2), TC-002659 (step 2), TC-002661 (step 2), TC-002666 (step 2), TC-002671 (step 2), TC-002676 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>16</td><td>TC-002482 (step 2), TC-002484 (step 2), TC-002497 (step 2), TC-002499 (step 2), TC-002511 (step 2), TC-002523 (step 2), TC-002534 (step 2), TC-002546 (step 2), TC-002557 (step 2), TC-002653 (step 2), TC-002655 (step 2), TC-002660 (step 2), TC-002662 (step 2), TC-002667 (step 2), TC-002672 (step 2), TC-002677 (step 2)</td></tr></tbody></table>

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

**176 test cases · 198 test data files** (154 positive / 22 negative)<br>**DEV status of these test cases:** `pending_sme` 176 · `needs_client_input` 130 · `requires_review` 176<br>**Example:** **TC-002476**<br>**Test case IDs:** TC-002150, TC-002152, TC-002158, TC-002196, TC-002198, TC-002204, TC-002245, TC-002247, TC-002253, TC-002289..TC-002293, TC-002320, TC-002322, TC-002328, TC-002366, TC-002368, TC-002374, TC-002411, TC-002413, TC-002419, TC-002457, TC-002459, TC-002465, TC-002476..TC-002487, TC-002489..TC-002513, TC-002515..TC-002536, TC-002538..TC-002599, TC-002649..TC-002677<br>

<details><summary>All 176 test cases (ID - name)</summary>

• TC-002150 (BR4_TS1_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002152 (BR4_TS1_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002158 (BR4_TS1_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002196 (BR4_TS2_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002198 (BR4_TS2_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002204 (BR4_TS2_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002245 (BR4_TS3_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-002247 (BR4_TS3_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002253 (BR4_TS3_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002289 (BR4_TS3_TC37) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-002290 (BR4_TS3_TC38) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-002291 (BR4_TS3_TC39) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-002292 (BR4_TS3_TC40) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-002293 (BR4_TS3_TC41) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-002320 (BR4_TS4_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002322 (BR4_TS4_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002328 (BR4_TS4_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002366 (BR4_TS5_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved<br>• TC-002368 (BR4_TS5_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002374 (BR4_TS5_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002411 (BR4_TS6_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002413 (BR4_TS6_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002419 (BR4_TS6_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002457 (BR4_TS7_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-002459 (BR4_TS7_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-002465 (BR4_TS7_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-002476** (BR4_TS8_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002477 (BR4_TS8_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002478 (BR4_TS8_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002479 (BR4_TS8_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002480 (BR4_TS8_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002481 (BR4_TS8_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002482 (BR4_TS8_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002483 (BR4_TS8_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002484 (BR4_TS8_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002485 (BR4_TS8_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002486 (BR4_TS8_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002487 (BR4_TS8_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002489 (BR4_TS8_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002490 (BR4_TS8_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002491 (BR4_TS9_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002492 (BR4_TS9_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002493 (BR4_TS9_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002494 (BR4_TS9_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002495 (BR4_TS9_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002496 (BR4_TS9_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002497 (BR4_TS9_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002498 (BR4_TS9_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002499 (BR4_TS9_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002500 (BR4_TS9_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002501 (BR4_TS9_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002502 (BR4_TS9_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002503 (BR4_TS9_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002504 (BR4_TS9_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002505 (BR4_TS10_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-002506 (BR4_TS10_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002507 (BR4_TS10_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-002508 (BR4_TS10_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002509 (BR4_TS10_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002510 (BR4_TS10_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002511 (BR4_TS10_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002512 (BR4_TS10_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002513 (BR4_TS10_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002515 (BR4_TS10_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002516 (BR4_TS10_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002517 (BR4_TS11_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002518 (BR4_TS11_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002519 (BR4_TS11_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002520 (BR4_TS11_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002521 (BR4_TS11_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002522 (BR4_TS11_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002523 (BR4_TS11_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002524 (BR4_TS11_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002525 (BR4_TS11_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002526 (BR4_TS11_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002527 (BR4_TS11_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002528 (BR4_TS12_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm)<br>• TC-002529 (BR4_TS12_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002530 (BR4_TS12_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved<br>• TC-002531 (BR4_TS12_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002532 (BR4_TS12_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002533 (BR4_TS12_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002534 (BR4_TS12_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002535 (BR4_TS12_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002536 (BR4_TS12_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002538 (BR4_TS12_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002539 (BR4_TS12_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002540 (BR4_TS13_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002541 (BR4_TS13_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002542 (BR4_TS13_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002543 (BR4_TS13_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002544 (BR4_TS13_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002545 (BR4_TS13_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002546 (BR4_TS13_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002547 (BR4_TS13_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002548 (BR4_TS13_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002549 (BR4_TS13_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002550 (BR4_TS13_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002551 (BR4_TS14_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002552 (BR4_TS14_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002553 (BR4_TS14_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002554 (BR4_TS14_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002555 (BR4_TS14_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-002556 (BR4_TS14_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002557 (BR4_TS14_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002558 (BR4_TS14_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002559 (BR4_TS14_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002560 (BR4_TS14_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-002561 (BR4_TS14_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002562 (BR4_TS15_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-002563 (BR4_TS15_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002564 (BR4_TS15_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002565 (BR4_TS15_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002566 (BR4_TS15_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002567 (BR4_TS15_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002568 (BR4_TS16_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-002569 (BR4_TS16_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002570 (BR4_TS16_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002571 (BR4_TS16_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002572 (BR4_TS16_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002573 (BR4_TS16_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002574 (BR4_TS17_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-002575 (BR4_TS17_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002576 (BR4_TS17_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002577 (BR4_TS17_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002578 (BR4_TS17_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002579 (BR4_TS18_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002580 (BR4_TS18_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002581 (BR4_TS18_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002582 (BR4_TS18_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002583 (BR4_TS18_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002584 (BR4_TS19_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm)<br>• TC-002585 (BR4_TS19_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002586 (BR4_TS19_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002587 (BR4_TS19_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002588 (BR4_TS19_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002589 (BR4_TS19_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-002590 (BR4_TS20_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002591 (BR4_TS20_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002592 (BR4_TS20_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002593 (BR4_TS20_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002594 (BR4_TS20_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002595 (BR4_TS21_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-002596 (BR4_TS21_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-002597 (BR4_TS21_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-002598 (BR4_TS21_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-002599 (BR4_TS21_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-002649 (BR4_TS168_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002650 (BR4_TS168_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002651 (BR4_TS168_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002652 (BR4_TS168_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002653 (BR4_TS168_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002654 (BR4_TS168_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002655 (BR4_TS168_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002656 (BR4_TS169_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002657 (BR4_TS169_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002658 (BR4_TS169_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002659 (BR4_TS169_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002660 (BR4_TS169_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002661 (BR4_TS169_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002662 (BR4_TS169_TC8) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002663 (BR4_TS170_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-002664 (BR4_TS170_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002665 (BR4_TS170_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-002666 (BR4_TS170_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-002667 (BR4_TS170_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-002668 (BR4_TS171_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002669 (BR4_TS171_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002670 (BR4_TS171_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002671 (BR4_TS171_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002672 (BR4_TS171_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-002673 (BR4_TS172_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-002674 (BR4_TS172_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm)<br>• TC-002675 (BR4_TS172_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-002676 (BR4_TS172_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-002677 (BR4_TS172_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-002476** (BR4_TS8_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-002476.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002476.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5533351456232851",
      "CardDiscretionaryBlockData": "30032017245935442412",
      "EncryptedPINBlockData": "29E5DAE1117631E4CDE0EEEA7605F249A546",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "024761",
      "ApprovalNumber": "66MQ3P",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "IZ3N77L00J0YJ19FFBS9A85X6PICW30U0LGGI8FR5WBQ8C8WAFQI9YEV70NTR6Q832V8CYJD1IDCVJIIMF1DHJ9E7GK9WTGQR1F4HLPJLI9XI8N3EUZLYMBQ15BA1C9BX2FPOUDZ1QBGTESI2SUBPYWCAITCXYY7ML8TGOV5T6NHMM3H1B0A2OTW4FOA6NSTGSO1UZ2BEI6W8BASTCLSG3HB39ALQWQA8WLFJZ1SP076IZI1G3X088VEKDW10B1Z71TQIDM0ZSJS9QUE0J2YGV7CC9BGLQBX28EQT5WASR7HJB04L1MZVZQK37CU1CGRTZCNNIGNN83QXTNZ2WV3NHW9RSNZ9EERKLP38DQAGI5PTEG1O8PHBCB80FG3K6VRWGEHLAIR2LYGC66KLSOJN9FVJMYR5NUJN1G4ZVMIX2D3JB4HL4OIAOQL13ZYW1EOW0FDPI5GKE9ICNTYVXWBDW4KVAVPD9I7USQ1KLA052XYW8CU8P1ONVV17WEDLAQVW5ASKARC7XJFBGHV9E6NI90FZDKCXCGTPT3ZFDFACG99HRPQJIQE5SGYUWEDDDA1EES22Z05T51RQ0R1RWA5CBVI0FTP93QQIDX1N1O8ZRB7WJ9C8L1E1TW8JSV4049DTBDMS94KDANL7JX4YRBR3M8VKKQEN48ZQLDTXHFU72XQNL79OWIPCAUK21USZF9RSC5QM7LJ1BOSS1Q8I6DTO439NJWSCGABWMXJWHKBURQHTF23N9W1BW5A8E25JZE5BR3PRDWZRERL2LUF3O8Y6ZLLNI8C19LPBZHAWP5VA2K7LPB2LWTCXYVTP4OY4OKAM71R8S0ZLXHFPJ42HSFGGZ6X45U12JB5GROD5HZ5O1VWEVU5NV6NJNMWIENCUOHTU891E2U0AT0VAE8IDBUYOR1K1UGTC5M0HXD30WQVMJWB5VEX5GMTMDZBQPTKY6680KE4UP8IQ6EOH6BQFV4WVO4B"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-002476.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002476.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 198 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>54</td><td>TC-002476, TC-002477, TC-002478, TC-002479, TC-002480, TC-002481, TC-002482, TC-002483, TC-002484, TC-002485, TC-002486, TC-002487, TC-002489, TC-002490, TC-002491, TC-002492, TC-002493, TC-002494, TC-002495, TC-002496, TC-002497, TC-002498, TC-002499, TC-002500, TC-002501, TC-002502, TC-002503, TC-002504, TC-002562, TC-002563, TC-002564, TC-002565, TC-002566, TC-002567, TC-002568, TC-002569, TC-002570, TC-002571, TC-002572, TC-002573, TC-002649, TC-002650, TC-002651, TC-002652, TC-002653, TC-002654, TC-002655, TC-002656, TC-002657, TC-002658, TC-002659, TC-002660, TC-002661, TC-002662</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>144</td><td>TC-002150 (step 2), TC-002152 (step 2), TC-002158 (step 2), TC-002196 (step 2), TC-002198 (step 2), TC-002204 (step 2), TC-002245 (step 2), TC-002247 (step 2), TC-002253 (step 2), TC-002289, TC-002290, TC-002291, TC-002292, TC-002293, TC-002320 (step 2), TC-002322 (step 2), TC-002328 (step 2), TC-002366 (step 2), TC-002368 (step 2), TC-002374 (step 2), TC-002411 (step 2), TC-002413 (step 2), TC-002419 (step 2), TC-002457 (step 2), TC-002459 (step 2), TC-002465 (step 2), TC-002479 (step 3), TC-002494 (step 3), TC-002505, TC-002506, TC-002507, TC-002508, TC-002508 (step 3), TC-002509, TC-002510, TC-002511, TC-002512, TC-002513, TC-002515, TC-002516, TC-002517, TC-002518, TC-002519, TC-002520, TC-002520 (step 3), TC-002521, TC-002522, TC-002523, TC-002524, TC-002525, TC-002526, TC-002527, TC-002528, TC-002529, TC-002530, TC-002531, TC-002531 (step 3), TC-002532, TC-002533, TC-002534, TC-002535, TC-002536, TC-002538, TC-002539, TC-002540, TC-002541, TC-002542, TC-002543, TC-002543 (step 3), TC-002544, TC-002545, TC-002546, TC-002547, TC-002548, TC-002549, TC-002550, TC-002551, TC-002552, TC-002553, TC-002554, TC-002554 (step 3), TC-002555, TC-002556, TC-002557, TC-002558, TC-002559, TC-002560, TC-002561, TC-002563 (step 2), TC-002564 (step 2), TC-002569 (step 2), TC-002570 (step 2), TC-002574, TC-002575, TC-002575 (step 2), TC-002576, TC-002576 (step 2), TC-002577, TC-002578, TC-002579, TC-002580, TC-002580 (step 2), TC-002581, TC-002581 (step 2), TC-002582, TC-002583, TC-002584, TC-002585, TC-002585 (step 2), TC-002586, TC-002586 (step 2), TC-002587, TC-002588, TC-002589, TC-002589 (step 2), TC-002590, TC-002591, TC-002591 (step 2), TC-002592, TC-002592 (step 2), TC-002593, TC-002594, TC-002595, TC-002596, TC-002596 (step 2), TC-002597, TC-002597 (step 2), TC-002598, TC-002599, TC-002663, TC-002664, TC-002665, TC-002666, TC-002667, TC-002668, TC-002669, TC-002670, TC-002671, TC-002672, TC-002673, TC-002674, TC-002675, TC-002676, TC-002677</td></tr></tbody></table>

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

**137 test cases · 141 test data files** (116 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 137 · `needs_client_input` 136 · `requires_review` 125 · `blocked_verification` 4<br>**Example:** **TC-002121**<br>**Test case IDs:** TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002476..TC-002487, TC-002489..TC-002504, TC-002562..TC-002573, TC-002600..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002649..TC-002662, TC-002678..TC-002684, TC-002686..TC-002687, TC-002689..TC-002693<br>

<details><summary>All 137 test cases (ID - name)</summary>

• **TC-002121** (BR4_TS1_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002123 (BR4_TS1_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002124 (BR4_TS1_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002125 (BR4_TS1_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002126 (BR4_TS1_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-002128 (BR4_TS1_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002129 (BR4_TS1_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002130 (BR4_TS1_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002131 (BR4_TS1_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002138 (BR4_TS1_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002139 (BR4_TS1_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-002140 (BR4_TS1_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002141 (BR4_TS1_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002142 (BR4_TS1_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002143 (BR4_TS1_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002144 (BR4_TS1_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-002145 (BR4_TS1_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002149 (BR4_TS1_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-002150 (BR4_TS1_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002151 (BR4_TS1_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002152 (BR4_TS1_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002153 (BR4_TS1_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002154 (BR4_TS1_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002155 (BR4_TS1_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002156 (BR4_TS1_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002157 (BR4_TS1_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002158 (BR4_TS1_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002159 (BR4_TS1_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002160 (BR4_TS1_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002163 (BR4_TS1_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002164 (BR4_TS1_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002165 (BR4_TS1_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002169 (BR4_TS2_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002171 (BR4_TS2_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002172 (BR4_TS2_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002173 (BR4_TS2_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002174 (BR4_TS2_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-002176 (BR4_TS2_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002177 (BR4_TS2_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002178 (BR4_TS2_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002179 (BR4_TS2_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002185 (BR4_TS2_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002186 (BR4_TS2_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-002187 (BR4_TS2_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002188 (BR4_TS2_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002189 (BR4_TS2_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002190 (BR4_TS2_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002191 (BR4_TS2_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002195 (BR4_TS2_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-002196 (BR4_TS2_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002197 (BR4_TS2_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002198 (BR4_TS2_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002199 (BR4_TS2_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002200 (BR4_TS2_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002201 (BR4_TS2_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002202 (BR4_TS2_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002203 (BR4_TS2_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002204 (BR4_TS2_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002205 (BR4_TS2_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002206 (BR4_TS2_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002209 (BR4_TS2_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002210 (BR4_TS2_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002211 (BR4_TS2_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002476 (BR4_TS8_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002477 (BR4_TS8_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002478 (BR4_TS8_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002479 (BR4_TS8_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002480 (BR4_TS8_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002481 (BR4_TS8_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002482 (BR4_TS8_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002483 (BR4_TS8_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002484 (BR4_TS8_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002485 (BR4_TS8_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002486 (BR4_TS8_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002487 (BR4_TS8_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002489 (BR4_TS8_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002490 (BR4_TS8_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002491 (BR4_TS9_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002492 (BR4_TS9_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002493 (BR4_TS9_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002494 (BR4_TS9_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002495 (BR4_TS9_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002496 (BR4_TS9_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002497 (BR4_TS9_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002498 (BR4_TS9_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002499 (BR4_TS9_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002500 (BR4_TS9_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002501 (BR4_TS9_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002502 (BR4_TS9_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002503 (BR4_TS9_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002504 (BR4_TS9_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002562 (BR4_TS15_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-002563 (BR4_TS15_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002564 (BR4_TS15_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002565 (BR4_TS15_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002566 (BR4_TS15_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002567 (BR4_TS15_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002568 (BR4_TS16_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-002569 (BR4_TS16_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002570 (BR4_TS16_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002571 (BR4_TS16_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002572 (BR4_TS16_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002573 (BR4_TS16_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002600 (BR4_TS163_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002601 (BR4_TS163_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002606 (BR4_TS163_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002608 (BR4_TS164_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002609 (BR4_TS164_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002614 (BR4_TS164_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002649 (BR4_TS168_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002650 (BR4_TS168_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002651 (BR4_TS168_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002652 (BR4_TS168_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002653 (BR4_TS168_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002654 (BR4_TS168_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002655 (BR4_TS168_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002656 (BR4_TS169_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002657 (BR4_TS169_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002658 (BR4_TS169_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002659 (BR4_TS169_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002660 (BR4_TS169_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002661 (BR4_TS169_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002662 (BR4_TS169_TC8) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002678 (BR4_TS173_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002679 (BR4_TS174_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002680 (BR4_TS163_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Required field Sequence Number omitted → declined<br>• TC-002681 (BR4_TS169_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Sequence Number one byte over its documented maximum length (6) → declined<br>• TC-002682 (BR4_TS149_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Authorization Only Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-002683 (BR4_TS156_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-002684 (BR4_TS143_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Required field Product Code sent empty → declined<br>• TC-002686 (BR4_TS15_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-002687 (BR4_TS16_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Card Sequence Number one byte over its documented maximum length (3) → declined<br>• TC-002689 (BR4_TS1_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined<br>• TC-002690 (BR4_TS8_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined<br>• TC-002691 (BR4_TS1_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined<br>• TC-002692 (BR4_TS2_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Variable Information Indicator value not in its documented valid values → declined<br>• TC-002693 (BR4_TS150_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-011` · Medium

</td>
<td align="left" valign="top">

**Segment 130 carries the EMV Additional Information Section; each repetition has Indicator 001 (EMV table data) and then Information EMVYES or EMVNOT.**<br><br>**Why this is a defect:** 2026-5 marks the indicator, length and information fields as required, lists 001 (EMV table data) as the indicator value, and lists EMVYES and EMVNOT as the EMV table data values sent in a request.<br><br>**Effect:** A missing section, an unknown indicator or an unknown table value cannot be interpreted by the host, so the device's EMV table-data capability is not exercised.<br><br>**Fix:** Send Indicator 001 with EMVYES (device can receive EMV table data) or EMVNOT (it cannot).<br><br>**Review:** ❌ confirmed - With EMV Additional Information Indicator 001 (EMV table data, p.479) the request value must be EMVYES or EMVNOT (Appendix T, p.701, maximum length 6); the DEV sent a 984-character synthesized string (format_synthesis, marked EMV_PROFILE_MISSING), which is not a request value in any program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.271 (12-54)**, 12.20 EMV Request Data Segment: "7 191 EMV Additional Information Indicator 3 R Identifies the type of EMV additional information being transmitted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.479 (13-139)**, 13.2 Element 191 EMV Additional Information Indicator: "Valid Codes/Values: Code Description 001 EMV table data" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=479>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.701 (T-1)**, Appendix T EMV Additional Information Data Layouts: "EMVYES This code indicates that the device is able to receive EMV Table Data. It is only sent in an EMV Transaction request. EMVNOT This code indicates that the device is unable to receive EMV Table Data. It is only sent in an EMV Transaction request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=701>)

</td>
<td align="left" valign="top">

**Worked example - TC-002121** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021211",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"  // ❌ ACTUAL "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ" → ✅ EXPECTED: EMVYES or EMVNOT  [D-EMV-011]
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVAdditionalInformation**<br>• **Actual** = `S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ` ❌<br>• **Expected** = EMVYES or EMVNOT ✅<br><br>**Check by hand:** [TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation` → [PDF p.271](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 141 occurrences of D-EMV-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>0ARNCHLJ47EENIYABDU3ABZHWTFPLBC4X5DOFIFL3SHFH9Y0FAK9BTU1ROTANG8QLT20DITYTW1PCE21F15KSLRQBARE5Y8CAY2I5NC75X2GQSXAJ92EYT83WVAW95NR005D9R3DBR29JKSUODCRXUCJUE7M5OE6QLFAZYZ88UWJMNDVDCAG42R8EKK478JOGN3HV9J1ROCHWIS3KSAZWIHSOZZFSXD4C1SGYKZH5DW0WKXGP9D75618H318WKE39H1MRXUN9RDAS87RI7QSUJIS74HE8FJ1EEIVSRTPFCX5V79GM3JHQRFPRW5W8NWI0NS0YY1R8FCKCXMXEYB175WGJKW93F3N9VFV0LEJDT77MAM5MF1BDQG1O93XVEEWL09DLZ7YYPIC2SOCWOD11E6DOSPVRAN6GVA49FEU1RMWUTPLKJDVK89JK43TFIBGB55MJIK9C7AHYQN5AK1GMEES24PZMJYJIFFZJN4XS8RW7N8XHPF2BAKIMRVKUX79VHYJCHD9BJYFNCIR01IJESXGCBV6C7111VWM7J22GJ3XRVSSCPA633REVAJZSUFNK1CGKNW79WJDKEA48Q094GOZ87M6TIFE50Y7ZGQ2UKXTJJ39UIHOI48PFLJRJID2JOUYVA5GGRPUJVXR0QBKCG92QZ24QM9K1Q8AQ4287WWNSH37QNZJAPB72ZY0B41N9WBL3YYBNYNY1YHBSFTUBAA82WEC38ELWO9GYMMXTJVKCCEH93X5W6TEF1R8W3HHCMD6XNAH0R6JX355D3SM9EPN26VEMGL66LJSUKYASFJZ6NEZBIVRRMJLKV4YAJQ194QO9T38NAJWORCEII9WBLT5YBLLLMMP1AHI6D90RCD6RZ8V3ND99P0AX45HR1DOP0LK5Z7PNKVK9PA4DMRIY2HEUM7O3YKPPR3XS62CA830CS6KLIH1RB6TRPL7DOEDHM3CL47KNN6X6LQYNPRQGMOG</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002493</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>0XE2W4923V4HD71L2SQC2JFO927ZDCPM8CDWU3EYEPNU3332498PU5P5JLNMPQN1EWGKP48BHXWTD2CK3CMF8V548FY6A9X1F0K63HAHGQBXW8DFFVM1LB6TNQTKIY1JCX10CJAORE8D4JK391VFD3QRYLRKAONYBJVAK5CNDKYX3ILN4681EY99AQR28FZNJ3A7QLY1DNYTIIRKQZGA7NBRF45DI3VAIY0EK7PTMB6H4UQFEQ0KG1SO3O4B4R5N2HTT7DUQJYMHS671Z7VNNMJPNQGVVL11U99Q7HERQJD8XAGM1UK9CGB5Q7MB0ACNYFM5JUX6AMMSUNI4TMPF7J8PABU41LETECDY0ME57X04QVB7F1SWBTXU4PTD8PFMIDXYLGSE40R6IQSOIAZNKIFDYEPXPEJ9AF9DRY34LWTU36VPEE83RXJA8UMSZAHGNCIO56YVUVW8395I60MURUPZYTZTI0557ABXJC9NP7ILDOAW07J4HBT4XMLXRI54UDQGABX481K8MFBCT5S3HJ7L9G7KCVZYWPV6OPZRO0TGXRA7Y9UOTXGIMQTNCOQSEA73Q4FFVFWBKN1A4V37M26B24VOBLFPMGSMP7PGZSOOB4P11ABG888KWVN5OOKNMMDHNOGRMU78RRO16BWKBA17V2JB160STU9CS1NQ4K1HSBYVDD3WHL9ICK14AQA1PS28PYFCAW81IGOOWTHWCVS246IQVSGBUA7G22DV2K8HM34TVSE2XYYZHDKJ7CDYXSJ0EG5EOWBCK2M1BWHOLOWHJRX3Z667M8QQK432FLUQAFOVWYBKLMCVRXDINL9980MCKZ7R494EWV7646QDIDK3NWHX1FR93QO68J47BJK8EMAX3ALMEEUTAV9DG4O2NKWTIF17BTDHMJWRC4I3EN70JBNADOF2W2G8LP9DO9LR0BV03EHXO7HQUF5K94KQI915XWFYTVDBNQMEVLEDSAMW</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002155 (step 3)</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>18RQRMG5DV1FBAHD5UAA1UU05BTA7W8G11T9ULXK2ZP9T60BKI60WRA1UWBODRW8AMRV86T275ILVKWCYBA97H0717VSVP8LERJ6HU2YFE7UWHLGJJS4TPARKULGM1TO9UEM7F7U89TBXCL51Z14DETE8WDQYO3JZHRZNFZZE6X9NIA34BHU8FHJVLF8C2Y6JZO1V5S1VXPLY6354M7YRC41PDEUCEK5Y751E7AIQGJA2SIV9AIHH6PI14C7GJNM8R78Q3I178FZX852PY4JI2EPYF5527UXVKGN8JQS31VG9DW5D2CZNPTY8LYQB9EVC62MS2RZSQI82Q4JJY3K2LQQ542QO45WBQUM21VQUHC0NJ11OSOMLMAOKB2ZLYN7FRQVG6VQ4F6V9BMQ2JZBDOYIZ3KGCS82WFAYMTH6SN9AG5OD7HF472YQ5L2QSQCB0DG6EPDPEDLGJB33B56HPDUHAXPA7SK8NPR4XKED9SC4F6UMM5BM8D9RA08MWXEHF26ASCT99COBFE2RRKJAH0PIBWG0TM89B78BL79RY5GHSB1RSOFOQXTRHVMWOSQ8Q8BCDSMOFO8A80D6CT3PVFW9TER1YDAP5FVGXWK3224LZ7AEZZE45NQUMMXFED5XUYRIDUR3G4QH6JYHFTGBQ2A1AWWQA4A6AWMYNCWLLIS24UC211HONS57QCE2MEB01F1SJJSSWNF5XPOE5ZCRMIIY8I5Q2BGSUFI8J1JF5NKEPFTHBIBH2JUBAFJBKGQB0I4Y354E0KGORISAVCCW6Q9IET24BHNU0QVH7P77ZK4OA3UTTM5IOEBVE29DUU77Q1TUXYXLOBJFEGB1OCYL4FR4QZIYO6ICY3EG5XKKERB42J9IP7O9WGPAB9TVRDED901RMYKXH7PF4GWKR21TYTVZQAL7RH74RCUP0F9JK5IT0M3OQFE85J8BLJ62DR3HBLGR8L20GSFDOURB5QRIGLJX</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002495</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>1QG2C46YE1096PV52XRARVWNCDYRHAF0I8KR1AW1E30BGJKQ3FCQGZM4YLFSK7FAXBSLKXTFVEGASMK6I7AIVBLPNVB5J448FA3SP3JTR5G7A9RYN6R5QI4EM9OCMV8E4S0FWMCTZYS8A7DZK7S45QPOBT4RVSGX1TLXZ8CL261EJPZ5U78BHTI6390HT3WWIV4OIO401O86U7ICKVA13OOEDK7BF1GF9YM1TCXO36GYIAAM3DMALW8W1CYT0D4113XAH5GIMBZQF49IQFYLE3WJL8SY1SBKA7RZX1BJJM6IBZAGHA97ND0LOA18U20W8YU2R4SSMJHMMK50JN6101L1YGPZ8HV78Z6HXU37ND9CM4QD3I3BDNGQYLSJ6DBB9Y8ADKBQU41BENKVXYPGFNMGC4OBIZDRZTC0OC2DTY3G6V68OJEYEWKVXWF16596ECQPVREJBQ2EN4CEB8M1QL1NDVAPW63DNAMNBWDNBEB4FUYRSICR8W5ULNJIRN0QBBLBAX1OBKZFARRQL5SH4EA7VR6YCRIGE4577D09QDAF311R1JGWBFBPK20RW1246ZTJ3E70KOCRBDFSC0SD6UIL5TM3FU0011MTDBQHO2FA2R7M1P44GPQAF27ZNYHJHWK0OOV4F9JDHQVLAMQWNSD0D2CWOJ3DDR4ES5ILY4SRD2HP5TCID6B15U5TOEJZIDRT5RK8KDU88E3HQRDQFD21WCEK7V8A3HZRJ7KJPDTGQMZ430JYYLIM1J9Z88ZEHRGKMDIX3ZYXC18R2UL1MGU2FPJ1FTC5159JGA1NGHJUFCPDX5OMSZTNQZKRN61933QZJ4CDJGCHDH6AYKJ9OOC3PPV0DDFTXE4JUYP3TL6BDED34CF0RL7R9XTPTGGMAOOTF465U4YM4WEUGMVTICTEPZPSMZIDRFYWB45MBSFBTMABUBLG2SVMBMKNRA6SYO84HLR6YYSI5IGA6CCVYKI0</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002679</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>1UPNYVL4M5RSU4AMT9G50FB6DCZJTYOWUMX01GOXDXMIKGVMINTU9W35WEAI6ECTIRB8A8WUWVC9MGA9OVNPCU9395AMU7RQIZT22KQAP2F61M3UOX9KQV5IWZFBA3SZ9VWPYOLNTSPWQ09L72AK0QFBYE2CY9Y4F88GS0KORAB7NQD9PMT3FP405CIAIWNM36IPEI7KEI03XW9CQF8KZ09C00H06LV0FD0MU9WSPK9WG8EJIA81Q9YEL15KJH2UIAY1HSINKFU9FOWD3IG0G78RYPTM3Q9FUW753MK9D9TTNMTKIHLDCU6PIVGVHINU4IHNLS883S4EKBA97ZF4FGDI4JCH1G7SK21CVN8F7N9DCEZRZCPBINEJOKC5S7DI0BV9FLJV26EQUJSELHO7Q9UKM3VDF0UR0TPCPFN1A6VPYJUIRU7M0L78DPAGW7EONDQUGBCCWKUCSTIXMMTNFX0SCRAELQJ2AIRKAQ74H1LV0S25OQH8LV5BIJHCVU1II7O4JHYHNUCP6HK93QPB8FI0LVFFVOPJ1HB61HZ4T2Q4I2JBBF8VNVGAKBO6OY9T847PZMRE7JWL19WCHK7QGEEHPWPKZPUP7H83T5GDIID76RV4BQ2AL4MKLA3HW06BCDT6WVMGEA3B4EXK96WNTFCALEZXIG6A4Y1Y47JN6SLLXK4SIBNT17QD3LV1K52E083H5RKL81K2A3WUDE4891Q4SX791B8SZ8O76UN1HTHCQLMCU3XL2AF62SURY38OF7WD2WYEAPDNTUVUK1UF4GQ1YG2TJI4M1VFDWXTE7A0GOL7FSNZ70VNNMKDF4MJBTSOPKSHSF22QBZ8A1JQ9QWXX08I1BI7ZZOQGEZ7HURJB1XWAHTOEB7FWEA0C36BDWMY2PS17YQ0VNTZA3V7GP2RU73F1D37JOID27BZDW9GCND4P8LC0AIJLFV60G6ZUCO4WWWUKTN53DFHRSB1XL0GR</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002658</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>220H9PX1XCPOQXEBO45OSEGOSIG36ULOMRJTFJ2N79EPZLS1ZL3PV0U99GXWVOXCYPK2JJHIQ0H0W9EE7PZXEUYAI6JCS3LQMSK7GYF3K5RUBSZ69DLLF6FY8022UGA9S9SOLNTU5IOK6MR4XIE25UMDMAA0ZM3ZZHFSRITYJ44H8Q83E2PPNGRHCT25UMNRBQ6U4OC7JYM0NJLG50W8CUT48RIDUZF7SQGYQ1YRVZNOYENB9DDL4UY06JGXIC3IQWO2FP7096J72H34L42BUY0ZVB5VHYOGVZ9BD4PLZEPILR65BGB36408OMYBGB9LXY1014BQ7ZVE4MAI3RLKLJC776ZDYHEWV8E9QIVTA9AG1NJR5HYXO8PSBMP3CTIC2BCDUXGQFN49TFBSQ463ENEIMY645QLYPEOOHZFYLE15RY4ZU6CVY219I7F44738SJR47L6E76ETPMRIWMZNH6GHAP8W40SZLBSTQ3M2YR9A4HWC9SEFJR27N0Y2WALG7N1I8B7LS0X1X6NLEVTAGEQGM15CKB9RF0LTZ1ZTKP1G41X1TW7PFWY4S1IABGYJ5H8PBDG3GBVK1OLXGNC7DG4TDC2BE4UQFNM7G6VAZNXWPEPEROFZRB16FTETVQDUFZ9P4OZPJMJ0CSZQ0DUC2A0KU0ATDKQEH4KV5TW4CGUDR2NS37FAQT81ECX0H9EQA1VTFKXGCF2RMQEUZFDL9SCYCR13WTMAM2IW6QQHRFOFQXKN0WHE1GOXODO5BNIS35YLUWNQSH2QFP3UA3W43V56SDHDKLOXA3RONTC2525I08287RPDZBE45SAU3CG1P0HE6D3BCQKKSU6TXJAPQ7MTMCJ9P2CMCAK4TCCG1F5E25PBFWJWDR7MZ4BF3JAIHARWNHSN0DGXAPA4CW243T57I0ZIFV9VFWPXBB9F56E3Y253GR203NQ0B0YOJ42M0MFPO4ST49FVFCG01ZX0M7GU</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002202</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>31D52IYOBYBWU6T8HZSXDVT46T2A1L1WEY0DUMFLKQCEKO7KW4VAC3AFVGW5SEV9H8NSQIK7INQCW0CSJLCTR5F74R23FP5WIY03LCO8ANR8Z4HD79DC9NW0X4YEFMFVLQPE4G47YNMVCZQ7LL8UJQFGQSFR9NJPARWM60147B8JPX16EUW6KO4LZGD3I1HNM4XF4KA28YWJOLTQFBCM3QWBRZBP3GXC42QKMRE77NBR0ZWC45VD35AL8KDSW1KTW7467NDDR9RWNIONFRFBBNTZ8TE080VIK58L5L44M38YNEGUHDTR8JX3SXOYISQLV0EQIH0H5G8SP939BUC1A28RUUHKN1P485MJXJPHKAIDZ6Z5UEOM7QUHZ04FHVVUIXFIIGPIMZL9ZVN9NAR9BTETDM09QL7JUG8FGW69THD7YRLK0TU4YRENBFBIY3NH8O69ZGJ4J206WQFJEORVZ6SMACK8TYT2209X96WQPAEUNVHI0937P4UN73AP51T0KW61HHPEE6VQE713D2HFTP7AJL29S8DCMNGKN13XUHHFHY5O4O40ECLFXRPSY7DV359A0JSZH2X5TFTPF96YE44U4X4LFVGO27J286MVUH9VJJ1OBNCFV9E4AF1FMZTKCGMIE088DRDYWMBGO276R4IV9CDA8P9V0EURE9NOQTYV11VQZ8GM9U6A8AH91LSTM9TBOA3125I6XLMFOGMGYDGD9NLATPU1IGQYQW0OSXBFCUM3I5CYQRBP80D47DP8GKQ3G6WMEULE8HY34NYBZHX07B1MWM68JHYATQ4Y6Y6OAW9K7A97YYEU839G2P47V4R3XAQWZIQ2LWCXI1R75DXXJWSDABRU2JSQPSMABO794IYRXQSHP7LXP7KREML26BRAODZJPQEGFN8667T5QXDV2FLGY8AJ0YZ0S3SYUH3R2DZYZEU9SVGR8JUE60K1MO0NKQAOCJIJFQX4KW8WGSP7</code></td><td>EMVYES or EMVNOT</td><td>4</td><td>TC-002562, TC-002566, TC-002567, TC-002686</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>360HCLXKUVSRBCPFK9FY1K7CXSFYBA096PBCMUM1T06WGFQL4WHVQ2P7ASSCAI768Q8QBF3W1CKASG3Y8OZD25S75KCXB05SZO6AAUBDIXGZ4CCUZ447LXBEPM4OHLKVFDCZRKRWEA50DVB29I4VLBW6XNSHQCZEVX7DJUYSPKFW4Q9RBO2QWQTYJGDBO3KQ0BC66TY5M6CML2E1URQM7Y899T6RDUUZNO1BJ285XN18CVYD3R5A3M0RW54INRZVTCGUZH1FMZYIVLAAMCYUOL59OPIWNRKCAFES6ACOJGFFXW0Z4K4H3F4BHG5TUWRMNTNPK5KQULHQQ9VHV4TQBPGE77K58IK5MXZMWS3II2UGI0KPA4O9N0NKXX1FL3XU1ZOBVNJJ4I0N5OHNA7KC3PDRLYK8WSKYKPH56NFNH8IQKU6KKB6FP3ZR1LREJ89JPERDEW76YID78I8X407O6R4P9Z5RZQLVVDMU2L3MQ0RBEBSPTJGDJOV5S9GIKTW5UD7SHX1ND31Q68ULHDHVQL3IU0J0Z9KVFDURNA1FFTQKDIW09UOJLPARYPCY1JJHYWS45C6RXXNAN4HOGC7NFVPQESMLC0OV3HXGB7RPDKZB4P3DPCRWAKXX86FFEDHB2TD7N3WY6DDI4SCLTVWMZKOBKIUBV5WAZGPSCJCVGHQELY5N1YQAVITQ7DJ7ACR3KKPM3R24G00KGLAVQXINFOCVJYLCA8A5IHZ432C142WL2T7C4DVCJMUED8LQ2W0EANQAHZZ7NBAQLA507NJLKQ6B9FC81GDCPESFNOID7B0NS5T7P24TFNNGBPPII9GYQ53GCCES3OF6ZJHYOVAJ0CAJJYAIRN1UXA27MXZZ3DOOSAQ0N5E3G4O95BJ75CLCL682DL88R7BZA4HRVM39UEP8C9FFWSY8M4JH0SNBGNQLR8LTQS8AY0S0I9LF2WHDBR2YKSP9R8TOEH4TLJ3R7MA5</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002494</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>3GCWJCVRQ01D1R76OUMXAYS2EU6TOYSZNXWOLO7W8WXXBO1SWU0OPIU4V6QX0R4VW2REP4HEKLD8LUGICU4IDVKRPRGWO1QK35T9VT9G6IZKXT0VRULZ0JANQRQJJH41O2KPXTNC7Y7318BZ1V3DTAIVLDT1BGQ416BJYE2KKHU04AHCTQDBL2J5F60DHWW3FOS2W37B6LHDROU46B1YDR7D048J81GYQA3OO28E6TLRWQV9WEJLO19LHORG8UV6HX3HMMPGLI1KU3XNSCDD2EOIQFOOCOCQ9SKHUYCPE097ZWNJ3OCWWF0G54H375KD4BSMZ60MDM5RPLJV5DR822H9BW8G6LG4EH7SKP2ANDIBH6GT8WWDQHAZH8ISMRTGFG7QIKIS07U6LKZMHL1N3J6OXOQB8PQU4B91240M7A6VRNS3ZHNBX64BR8LBS9IZVA6HQA838K2SZXAHKP4ZIJXDSHVBREK9PDY0LY4V11FEZ1RY2G6B4NKCH2ALBJRD3OUQAPAJ2844K8IQ3LOC2TK83INUXHY2UPSRRY9HA4A66KG5KIXS95FYRF76GZ3U25N52WB3T0GA2NWPYIMQ5ZL5XB5T913TJRSGY43GFBB9EXVEMPPPVX8I100Z7ZT73Z2ZCNF7SZHS0JTHP3K2365F8T80IXAA868WMHRXKKVZT03T334NOBVVF1KVE1EFMAZ5XPD6KJ7DI8ZCS8WHZ74CVEI06ENT3AZD494GGAXOS840LDH5H2P6R7GAAF01EUVVM6K4VM5XN6BSH2LGGB7XUUEGPOIK8DUDKA79FOHSGJQ3AEA435K14LP0J9E4FJAJ03M00Q7HH81HLFZHQAFG5DTTSC0O2TIKS5X20BTYTA8BENSA2Q860TPR6OQQEJDGIOBTSBW78BACBRQQWFD0PUVBS2MATU3814C7YRLMVDVKIATT04FYYJV832HJVUS0PK45HNCFHBCCO99MMNO0</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002204</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>3KB3AUPJW6B0PD0HI8S0ARJD1REO4876D1XS1NU7VJORNZVHED355VZQTZ93MJO03D91JLKPBILURT558HLR3A0IVNLINZEESE2GC70LH5SOQK7IXMXWDQGOH6ED67ZBK5IGOALY6CVSRLIWADWCFAGMPAZGME582N3LN7KHJLVM378NZHPO83NVK7UM4N7ICJPLP36YTFAZV1J78YBDGSPRXZHGGYRWP85T2QY2JRYT1TY26QR33ORTWRV72894I0XQV0KOCDON5OINK6KAUXY117CUQSO7TWCCJWC6YN8RGK8LCMHL2XVC1SDMQ8AMXHLZGHAOUSEOZCXW82LSONNCUMC0C0MG93EQU6ZFHAX0C69B3ULHVBTX367Y1GAUL28G21UDCE2PS4NEQSR59PQAKM1HK0T2F7DAGP0KJ9CBLAIDZ607Z05NGL2GYURGBPS799NEDXUAM9IMLL34RACUKJXHLBH0955CTOLUV372KHGHRXCFSZNI7Z4TAW9LUPVT2RMIANRDGWZLPMPTTKBLB576F7P11BRKU4FS5GST1OG3H7JNERESJR6UAHWYLKC2T2QGARACLDOG6VFEN38N8UT9B2UIGKGOR45YYCR9KM8PGCQXIG1GWNP25DN56TZVFKL1QKU8K08DYPSXY68R4BEQCVMBBC744PZL4GVQ1B8PDX5A5R4WF89HRWOZPZKRKPZPTNEQR0TB8NQ48A7501YVUQJ6SMB0W6DR6RRKLEFHXQEY20KEDZSVOCY9HNFSXTQ8XQYC3YZE1R1ERET2D9VGKHMCPS1K2GW7834XGYZPXAJD734BXCY600IBAGCA6EBDJ4BP0J46YD3TWFIUBTWVXE2KJRX0KHBBWQBNB8UPE7DR92B5M7S5HOZX0N8VFZ48W81DCE2JCDT2C8Y605LAGK856QEHP64X7QQGLS44NBBK5SDI0LKSW7U7R82BHP85OPLRMC30LBWOXITA</code></td><td>EMVYES or EMVNOT</td><td>3</td><td>TC-002656, TC-002657, TC-002681</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>46TKBF5I9PTZ8U9UYY91XAPIF4SMM1ET0R1G8UIEL5BSIUA735ZA6Q71A3BBB82T1H3WKXVWUC8WIGSLFEWLMSGJLDS26IWY1MIJMGWYFQIBA523PLVZC4RY22MNWQQG8ETX92ZQ2RWCAJBT9QN78B5O49Z7S9XJ1MVS6PXBDN882Y8SKPLXB2877DSZE97LH7GHY3RZGJPP2OYX95U4O91CN56HECJ45QI4CLQ6PUGKUA6J5A5Y2BENDHNMGW0TDSXTR9BVGDNXAY9G8YXZ50T5EHJU60K9LUNKAJF01DJBUPDLFM2S6UQAQIZXSA4E8N6VXSNOU69VZ23QOYQGK9JJT24HZPNUO2VC79SCQLDZXS527JH7GRIIRIFF64BSG62SON33S5UM8BRCTRKOINVD6EJMVCHW3LNW1U5DQFD609S95YTYPPXNBVHRDVS2KS23EYSDCUZXTVGV0CXL2LZSVO7F0D2FFVE9P5IVBEPO13JKZKN755WHE4BZNL02C834HJ3PP0R1PVVZPNS06BU3TP3APJSSBJGKN3O2VAHF9Q02TREGN7W5YW9INL99VBLSTCKB2WX6X6Z6V7Y9R3LR3AU6FKT0KAF3QB0BSKQB7P8QSC2X9KUW67BORECRSK5YKOX6S5FPC1N7FM5852NLNS3P8QW8PUPAZ5IHJHYZ9P8GA2R6PMMBUZY481BLYJCAGDHM23EXR7C37JWF2FZNB3CK2941D2U6HUAFUL0GHXV5CFCOUSCAUYA09FXTML3AZP3RBB2RI8S46SVTM69LHPGHG1P5TA38H0UUC1OAJLTC3PXSV5W3M46K8MYO9F0VX0J8KVJ5TE14QVOHCX085OR8F0JQ6J320B2LVAUWJ7CJILQUF4FHL8C7FMN3HVEPF4ATXFUQGKIU8PXKDFRMTAY8HCDGOWQ24JPCE8PR30C6A2PFPKQAJ21DYAX0RMESPJNAFZH4J1BD51ZXXFO6</code></td><td>EMVYES or EMVNOT</td><td>2</td><td>TC-002649, TC-002650</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>47ATFAOR9NQ283OC8957FBDIN5F0RWMJS4767YSAHD7EC64W1OSDGVG9QYHO1A5ZD3RAUN5ZP1WLIWZIQF65LBLYMGN5CJLK1PJAYZS5HCEE09U73DD1L6HDUP18FJ5CEKIV894OLWRN3GJNJV4AQBJLHDAH32I5H32O5UTLNKIJYXGXVA9D9N7ADVYIDSEOZTLQKKIZKE22KNV1VMCP4OCXXS76AKC5OQJYX8KY93R33OZVKBT5WBAXUNH5YW0I1F5DTPBPDCCNXN9F87NXZONT5LW8KLJFTWN0NMCGTSN5MVF4QKYFR6VQ8F2JHMPVIFCHZK2L0L1V9HBOMUFUCIWIVA0SEJ0994DDCP60RFPVMMGUXX9BCWE7Q98W1UYAPQPN40QXA5S5OYKVXJG0LAZVNKSQ2ETCWEWKDMA0WBDMTJ45305XSQOBSFLNYVGWAMJBLP79V5LFA0IGHC8Z45ZZOFLLNDIQEHGPB9I0RK8RD35YNPDGH5SEDKKPSSBRSIYLVBV3W6F94R9CHWHC1OSV3NJJGAP8TFXADDM7N3D97DAJPABYZO02UP7HDDIQD4CPP4AP4C35FE12TJPR5LAPMCRKR4SI77CUV1HB57AECG78DVD79GQW11OOW8DKT7ZSUTAQS9F5XYOP36KHW7EA7L47DXT3MDB2J8K5XEAH4AQJKDXA943D32W82RODGA0JI8CQBAEJPNXGTLKNDL81O9MR98XZ9BQ2HCDNG4ASADTMJH300DS89NJQ7QWGVHONXSSKK4868DOP5YN6VF19I3QB3XVMZLHLYHADWEZFS8XIJMGQTODZYH211RL0OEMCZ3BQV3IO5A1IU5Y1P1IOY2G8BEGMNTKLXAO293W6D0TJB4XW6BIM3RIMTZM6WGB59YP71W52I4P7ASW6F4VGAA9DCWLFA0VEUBY6A58XPY1SRLOFSY3WK38FVDHGXGWQXK3MNDWTXLS85D1NNJJL</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002160</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>5CF2CERM9WICMD868WTXGF7IPL7LCRVUYO5C05C72MFMFWW4ZF9TC6XJPYBR0GW163X5AP4FDD6F3FVBBPUFGJCXVG6WDCVAPMXD5YK0XWBYGZ6BY8MA8VUMJY9BRSKH5EECJJAMLTMFHT9Z4VCTFK88S1R6YXM4RTCZF8FZ6ODXGZ0PHQB9CN182WI28BR0OXWGIPJ3NU4L5F0T7LSVH4ZDXK2D4KBFC021GXC6XW3EY0Q5IJAUCWUY8LR6PTLYC87J2C6OHLZL0525EFUL1RR0LUBNK79AL783F2K4SJ2SEYTXIM8SGZV7EYFNEJRWXC3FEUNTS5NXWRCYK6P8EI1C4OJ0FFEO1OPRUZ6BUE57SYU2Z7QHO1PUQ29KDTJZYANOWZ4K6G88L73W1D988DHS7CEHZJVNCIBUW7H1Q9FZMXK4JGFGMQUZVOOI6LA7DH48OB2XDHHNBN82BGNI7RB4O8HD1CIZMLMH6FRD2NESSM3W2PXCH24N9F4J6MMC1JSZ6TME343QIA4IYRZMXEEI4K3LMB54GMWZAQCO4FP4TU86BUOZMJI80P6V6LIM0IINFSG5BDFWVJTA9VVWXUEQNNG1HVUWJSXORTEEPTPY4YOVQFA4AJC4OT88BO5CGPEQBIO6Z6FWF7TJ87W8U6F95X85VCLTUHXXUG3982N7GV2BAC8YCJ83JRQCBO0SBSZOD8QXEEU7D7LHAEWPPI6H93M7XN6976NUSWH2QN7TRWHMHX9HJXKC24GEYLI08NP82IH3E8M2RT41KULYEKYBF5M2X4KF9AMSABG7YDGCIS4AKP33LG134KQWITWR4SMPQRHET8OXENFN22O78P02ILKVWMLMT61A19OBRL3V0K36HJG279NV8KOHO7JIP6JBZG102Z42KGDW8DZ6TS9DF5MPJ1NV733JNV1EK0HL90ECYWW4YVRJRRVMMI0ZQ7I9UV7QVT31PTCZ69XPAKK2</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002201 (step 3)</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>5F0ISHPTOPX38XM1LV7JSO9LI9VTNVR8UUWCTJBNUAXSULTVBRW6SZL7XW70XPIXS7YTCIBUNFAS2SD4GYT9TNIJW6IL8NVVW364AR4QOU5K2VSPKYC4SWC4CTS6HEA3GMMEKQJZ4986Z6N33FHX4O96TJ8BH1WVG88NJ4FVE1XQ0F8AYH84C0CMPN9G2CNVK44ZNODM0GK0K7YNJXB2N5F502B3WHD4B34HDPE42NNDSWPHZCJ9P3IJ2TQRITXEDJXSUD6N7F3FMRAR3AJLNRVSWMPQGBX2HMR1BOBJ9YAINX6C2YVBFEZ22XKRG41O3X2OECM7KRBUX4DW40OC51R8UZYI89LOF6R2D508QYDF7QYRZPJCDCVWV9DWCU2PUI8MZ0JCHCPVDJB6RHS337I7XJ82D0MVKJUO6VNEK56H2FCMCHTY4O7J7MEFKJCOYGE2J5ZT5COM19ME00S1JQBSEYDKUW5YL8X9P8XDTRGEV37PL78NB52BKDAN7LIXDK5B5X7VCPMLT7Z8N9EUSAIIQNRA827S773M78UVXZFSNH9WFA34S01W7XGULDWVK15K2QOE56NQGNRPPKWRUURXMDZ7MJ5VWLIH6DIS6KZQMYWJF6RWUBCLSWVRUAEQ2KAYS3UE6XTI1IP3QVY23GKUOXOFXM22PGDOTYZV37IOYXIW9GNLDHHJKX4B17SQCG0NZOM72FAC3ALEY6JRC033Q6BDC27HXVAMZ17FHL4UXF8ZTFHSMTRVX1GEG3B2UMD3SKIQ0MXZ12LV3EHKWSHKR5I4PVDJWT69YWQ4DH7BEOSVCPRSH2JQZDR0KVO55HTYLF2G3EHCP7MACHYP9BBZ1VA41MH91AGUE1YU1Y2GN976Y82Q3C0G394SY0RTCMFWVJVJ06G1UHQAR5AWEWLZ15S8YJLC2DUVKTO6MKJNIQBSBGDL63YHR0455LIBMTODBN25F5JKUTSS2ZAPY1F5</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002662</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>5T1C8J4YRLI1DXOHAHN8CLB7BUUDPA0VYVEJAB2Q3YQVTQUJYUR1K03T69OQ3L2FGE2LJEY4CFIB1WF96PRB9T25SC4P4D3XWHDO1KF5Y8HXIILP1BKNXMPGJDHBL9RWGK5CW259AYUCKD904SID2NXBIWQ2HKPBLNNYXA20CA0WK4ULRA6YY5747D0BJVD5QJ2GZQTK4OKDYEPPQEBDDC18PUDDE9YSTEOMAR2WXZSYHXD4L6EHD0JQTB7ZNOGBWS0AYUAU8X93YNOMVIA0MBTEQFTVV48MGNGENPX44JSOXR1H1LA082TCTUDXSK0UQ41LNANS7V4WVYACMZADVYKGBZY61H0UD4UGP3VSF72DSW1H9JGOMJ6IDYJK1CVQ8EDWVGG2523ORQGLG778MG63TF3DKM57GTR83UWDLSMBPXOS9MCG7WK44CHR23NWRSQZNEM6DY9WPSMAUUQ1O38SKOJSKOP47GBEMFUCS5Q6Q0MEY9RMWBUN5I3ZMHOD2G2KMOP9WTHRYUDPTRWQEOFMM1N3Q1IJQ2CWDJ9MCVACXZ4M9FKQR5XUGBCIZEXIOEBLQU9ZRACDRGLM6HBGR4OB695B9N4LOR6TVMHG7WM80Z67JRHV0HNACY05DM9MKXQ4SGA0SAEWV60YRYYA9C6H50I2NYMTHY9BAA6LK3ZXESUD9F25V510Y92721C0B3Y2DFLOHOJ4RUW02XUFAXHVY1H9GZYKLVXW2TKWHBP49W0A151DBFP32OW4K49GF7T23AFXPNAOGRY5TUJOV4H1O4VMIM8GU8DWJ0DWBYF92KXK64XUH18ZIYWZXS4L1BA3TGUYUQ7B6LIMGVFK75OGMFA91UVWS8OMT7RB6WQGHAGIZLYA8IJLB6TIT8MT3SQ1CD476J8LNE52PJR2QR18542827P5GP7GO33FGK5PQ2KA24J6LKGK2AABHUTGKU5CI49ZHM7Z7PKVCXBXMT32</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002678</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>6BDWFYASTAAFBFBIYD0CLMVY591XE562QG25SAUYAONDLWCD0G3RP09MX8BYLWXDKG0K4E3HX3PJJCCNPO8C4AGA0FB0KHIHJQZBBNHGUWOFEFXY9EN9VFBS0LF0V6WHXLDFE2Z3CFAT136ZSRRT2GOJ63ERH07NG2DZM1EWDCMF90NVMN3TXW768DA5WDFQ5CDC16G3CDVHB0X5SYJ1HSFUETEZ0J3V3HRM5GPER7ZM3HOYKICHYV5I1C32RXQE2832F5HEBJUFDZCO6P85SA438F229RR4SDHUBYOT4B2NBGAKO3XALMLGQBQHM066D9EXUO2SRMKOLCZE7ZXE3JN4VDDII7YOSUI0D5ZHQM591JA25T41ZE76Y8UYFE1L20Y60PVO9Y0X6ZRB9KA10EYUMPUSAO95U9CGWBLKLD838M1JHXSB2KYQX80HHJUGC4J7NK8C3OCEWTQ80Q7K844Y2IRXQNB6O14137QAN1KLX4W9N7S3S542Y2KQYRUGSO4DQLJL784VIYODMIORY7A4KE6YXWHOY91HA2F3WQ9XLV9N1LDDKBSAW6WTFU49Z0VJT7C9OKCJFHA5ND150RGHUV0NTBXDILTDAJF9UAQA4MTSYOE7L2XJ1K0TDSGNVDI63VZ17NGWXJ0322EHM67VBY55JSNVXT96QF9FXZK2EOZKR1N24YDQ5M6I718NDI9GEA3K5R7WNZG2JS45OMBICOFLU0DNP6TWRMF8VTJPR0HXWNQE82PRSYQF64VWDKSB1I1LJC53UJP6FRVAMIJMCQJQGJWVJOOSWJ6UFOYI2UUQXD10J9R5UTNLYV1P46BL1WOWMA0XXTITEWUMYV4BXM836C4EAHVQZ0E3Z08B60RKR4PMN62ICX3CVVJZR2H5VBUZ72XCG1EAFHUZSX2QAVUUB4B3KB3XDD369AOSGTST7ER15PDR28M97SJ4TF50IDWNKNL4Y9GV2K9W5ZR3</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002150</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>6BR2IMY0HFPUW6CI9Y62247TU8JAZUIBN3BCRN4LOLKOOFME8MJIY6DIW6V3C81713PKL1VJH7TY8OR8AC00N1M1HPAPA0SABA8MPBK2CD13IK3C9AOO6WGBC8QU8MDRXMDS96VK6M3OS6CD4J5NZU8XCDC9P5AX4HU7HSQE2EV37BYQFHRQV44ASWJ7K536UIWQEODY0EWWOIZ92E8DO6LNAMY8A9JTE48LPCZXVOJSUCFFLEDT5N5WGGFRZS34K5PZJ0CU8MYFOA5B67OSC6HYOSZ0BEONDGX1RGD329AZSVTQ9731E1EPHSBZ83YMW4Q7CU22G8EITBLVA54I3MH6RT73ZWB8MBGO1IGQYLGZF6IMLZT4PQBNMPVN7LANA44GA812WGA4PQ5STYM4TNEWIBAE3KBFHCTZSSI40453WGHCNJSVBE0RP4TQENVVC35QOG8YDXJVYM72Y83Z0UE4YAZIWPRDB12GEM9RSYSGUKUZCVBLZM6R4VVXITKJ7AINO4B9C49I0H24NIO5U2UM9JQJLEWQV35R3LS203NTBN04LETUCEIBINZ16LNLBK5JL16DXZB5F8BH6XZS49QRWDIMNRSQ9Y7TC7C9SOYHUBQD3F35BNP7IOXH089GUAA8XA9J2OHNNWLMC08FEHMUQF7S1J05NIYCMLUQII43ONCG3WD4TJY4ESGTBQRDQBI6VNQOJAV3A5KJDVICEP52VY941RCN7K73UVR8YNV78KRRZDAWFHJGC5PFUHL30IGO37KW1M5HQX7P96Z88TWNDVC82L1SLBRX0D2FAVGLRJX0PRTQXWB0Z72F9A082646NA1RT3OSINTAHAMKIZ92AQMFXCWJ8DXV2C5RPX17N0TXXCEAMA148D78TB3SUHHRJJ1C1IPJSWC2L4GO4CZAV69QLB3WTBJCXUB7A5DBR43ZF0W1N49FF9O1GMCHFW1L06SCBU6I6B1QUPUR2WTR</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002655</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>6EKZLCMLZVWKXR1EWAIMB774XK3GR22A9H700YFO2OW351W4LS8K52CR8STE1K7OTJH6WR75H50U7HBCX878LRCGF35IT91DHX2N2WC8WD4Z4TPMVKA27B35X5OBE1UV88NTVXYJBAXVFJ3XWFH9B6H5US5DD3V92QRJ1U17L2TK57DPWO9YVR6QQHW9KMK1F18SFFU1A92AB7U7DA57YP0SVA4KVZKKM014XVR5Q3OAV2WYE83GCJE4ENUNSZABZKAHT582IV99ZWDUPZSS98WY1SSRFJDPI9DZKKDY6I1OAVZKJDVGGCY0UNEQBGT0BRTR34MAKBZGAIBOWVG7NGF6514CP1NFGFE5GBQSC5RBS6RDKSNKZFZTPUVSB3IG5KUYMC4MDWEV7HIGNF7KY9OD1X5K6UPJI2K8FWW8Q9D3AYD826ZQXHD1PEOWF5MT5M266J1Q1XIYH1XKY1YPLA8G4IKLAOOAUPACB9DZ5JJVPGT3BC33XI0CVC9PH382ZN0WR51N7Z0YTXMJD8VHB1W9JBEZCYJ0Q452SR6IYAAHNXZCUUX11BL24D8IXUAKU3TUDIDIJ1WFXU9NCWW187Y1067JHPTKCAKG6B21IBL6UAU6W2UVG2B6LHC5AJH9KYIVHQI4I4LQLHU02MMTA17POJCXMYBK1LRID44ESYSUVUZSWJKFGEJB7YD19US5ZJUPF9D4YM6DDD9UL62NTSDWO6Q3YC4Q2U3928AAGZYDBATY36VLMYYL54P1IMDSYANE8TNBHM610GXC1G89U2Q0VZ87RGC8DGOS5LKWW6DMDT6CEB6HRADO6V12A15NDJ9CCG5WXUBSH6D5OZQUVZ3OCIB7PQ9V19V6WSZMDLLJQKOBFRDXS847WY0IW5EG78T31YQF40XUKHYL77KAAXWDCT26AA5DK44GFI6M40IIG6PO80WLGU8NFWO8KBHVNVLE0NCKGFR91KJLP72124XV</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002481</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>6IIB6N9F0JHUOGTYOXUW0V8H12I3PI756YN3LA6OSX2JC9ZTIT77XFBL9104INJWMBF13LSH6D0V1N2JKWCDOE4KZZ0XABD32QUD8ZPI50MMLJ9D003WSJVFU93471T5QUOLWS1OJGOZ0RNBXVPIA0BABDUXCHV15TYCE1IER7JT0F5FK2YJSPTQAH9A6Y2NO0KLK0MP726GNFLRS0KXEDZ0S2O2Z33CZ034XYDSXNG11Z8VKO62J175G63NMJBC6ZWLFLVT5KUWCWC3US7JGIINZOS4KQOGOGFEAGPYNR4DW9FOQLN59SI2WHBZWBVJPM714C1ODBQZ1K9AW4ODQB5KE3N5MT7Y7704U16FEMK7018MCHN0XTPI2IENXEQO9TNHRR2XJKT7GWWRJFBICT2P9ZEFFVAPLEU7HU58W8EIATUYSHPJL2TAAXIBLP0C4OHQJ89ANMHW4JHNDRIPUQW6KNXPYPA24DSKMHKGWN4RC1IL4AFEOA6UZCKC7KN98JNDC560HJFJDN4WHEMFP4UJN7C8SGZZ5I74JYCDOXQ4ZB4RD0FAZOPV4IHT0ZQX4UQCJ02QRYLUZ9M1W2SUN1RBJH2DVZ2WF3OFIUDUTPVMT6CPOLH7YC5SPIE4FLPOZXLNHV0J7MMKJXDEU6WD7DZ5MKJZKHO02ABECCN8KK0MK6DKW6ECIOTR2LB79KUFE2QC90LCICADWFQ2UGONW2CCJNBJJLUINGUYQGRHVV0HVGLZLTPOZCCMQ5UAT8WXOKTHT3MA9BZLNKBNT25APLO3A8HPX2F89INO9IPOX8TPBE9NI2CSFY9HU4A1Q9IC5UOY2S91RYJ9T2VJ0K0QDCNELZUWNB5OK8VF3LW50D7O5D1OBXDO4GMIJLFU76YB06WB2SDB05I2LA6O6MVPB0C3Q7X1PT1RL7P5WD1I8IVW7B8AQHS7P26UX4RGAD9J7Y3WMHKAHG77YZPUVN2PRTXB</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002206</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>78PBRU4K82NAVHHCFEMRH4RGFMNMWTDE58EQB88C6B5LDIAOV3E3G86SNE8ROIUZBXIJY1FGNT0FNIPCKY5AS5HQ7CWXQ2SWIFOP5NCYGYDZLBAZT9L2W62OZM5I3LQF47LEX76HNE5BPKCYM1E0YCOGW9V0GOSRYYYTHGXCWGVBRYTQ3W09FQLC7RODXCPXUYCDTP0EITKOQT1HDTCMSQVCJB4K905X25DHKRN1412JAKTXNODT3TLAD1IMT17L8HD3I97D47HF4EIN2UNT2P8IMQ5Y63ANK7JOCQ2ANSH2NOTBVJ82C2Y3XE1WQBKZP5SGI7U72LE2AWU2UQINYCKZARBH2V273T7NNAMNY2QTR6QR72UUNOXK665Z9N2SSI5IAKYMBHKYRG51SEFIGXP89ASU99OK64B6PTDA53G9MEYCDFRQ4KYVMMVEJ5ZYQ4KA16YR14AI2WO8V9AD52FML7HK654VJADKOSUAQYBIX4GGDQXS2C2QWDWHF4SM829D2268CBQD32AEV2TJIRXPHC80M0D07SVDQ6ZTOAXQ9PAYBXMCA0IVEWIU48PZWTF4AWD6XPTYZKIIAKBNMQEY3Y9YNV3CWIV2TLBC0QNQZF43CKRFJ3QFUYFAWSOGGW2EIJKAHPSY2RMXJAUX7P8FMMH8XL0ZG50LQ10LBVV4S3Z95EYU7PS2MTGCX8F02WDC73ZCE4KO4B1L2K7XYOUM2AV89VIYQN17YR1HL8C84ZDNF79FI75AIJLFJH3S1ABZNOBW1CXGSS0LGWUOZCC2L6MAUQ3UM4XC292LGZFBLDLQDDYLZM5BXV3BW583HQYGONU2NILC0664DCM24TFQLYOZWU264LY6ISE1FJV91N5217QBMZL9S5RM1ZH9Z6DD3U32C7MI65YORSEHVC6LG7XCFUKRLR1D4KWA2LJQE9JCOBX4QPK6SM2F48875JBKEW1ZNKBMVCS1BFGSY7EL</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002479</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>7A0Q9ZHYXN5A8KJ9PCPGN953CZBX0ZPRUZ3YC4EOF5XNNOLNJ6EDEBOV45F30B2UP6K63LMKTUZPTTX29AMWDY8S3T59OD74BTA82UTCXRUN3XCRDPVDI7TKC36NFJE6SMY59A5XGCNMMTC10ES8NPBUJTNL4JREHDB12UQER9ZCXHKBF4P19AIUJKPJQKJFSIQL61IV7412I68CAQ4VN0YI4FLL71WC5KD351IDQ1AXXDZ7FIGQ57RRAHK53WNE9GQKAP1HFEWY4W9FCLCIQVBNHCB833Y8EDFBC43KVEWJ00OCVZAEYOJBWEO0T9L0B0328CLZFB5X3S1ATJEH1G9Q0WLMW6L9K3S7E7NKXHN74E05ZTYDHLQC8T3U8DJT8TXAVX6VFNW5HDEPRUESJP1VP6Q91GXVLJKP3NQKCE1BMJSB3Z1XWKP6HINY1KI8G0IH9R81PRAF16QCANU380U95DJ72TCQPECEGPJB5PDCUM8XBWBI81OFUYRZ8YQQ41XN1HR6WBVAY61S5YAUEVCFY9NFENPJIMB4QIGTI8C209BZL2ZX0ETBVJ4KDQOOTGUASDZXRHIW7P8YISE67OB6CZCINLSVCAV5LH9TEWIOANIRTO35ZR7QJE1WB2MV5PUITFAHU1Q750QWUFJO2M21OUUDFWMQQ3C5ATHA745JFYDNM8CJ707SCB8C6ZDKA7WWHRPREYTRN7FSIB8PLLMEZ0HXXDSE5B55S491E7RE53RI7AWC8UM87BUBZDVHBAOMDI4LJI7ZBBMWD7QT1O5HKCCYM5GTG1EHHHM3C4M7RWBXENBYSUKHUMANI4DV0XM7GASG4D8BKPAE72E4PA08CS7BOTWLKOOP2P659402KTLKMAENA6U03HSEW1RR81XB94VIX5YOMX22AXO9HPIPUN1JRAN68623367PYTVDFR4XM3VEVWLDNL5I1LX0FJKLDB2RDFOGD78F2TMTAIMP</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002654</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>7WL44G9RR1WRNEFK85SWJXN6BKOZ5XSJKIJB5K7B7FFCV3M7JCB51MJG6GN9GOL6ZL1SGZIPTM9JAW9LFAWCTUZS5725FH5XAZ7IFHWDCY7BYTQBJF2E6KXCHOTAJ1WSR6680H8U1INMWMN12NGBR6ADE5A46AE093WZHE5YD46OZLLDSRAJYWMQPDUBZ5NFD2A9YBEMXFTII9WV80YHY1V8URROXJNDM8NPELK1EBKSS4IOZNTGJTRFQHBGTZIJWB8AGX9O3EF2MVJ25LDE3UT0L60I42YO8A7GWDV60AH7NA8MXK3Y2BOYQZ0G64Q04KVJ27U7NWXSMO6XXXZR8048WJ5YJMF0WZHQMVS8IUX7AZ2WAIOVYBFSXIUM241VQKRRGAJNCQWP2H076M947BVZ9KSIOM6ZEPS7UJ6Q8XNOWIFPBHPG147PBDUDEU14D830L5C50ARS8EMPFAC13YHE1JN4GSIJ6PG2X06FEA12LQHXQRGDOCEMMCV8HVU4AHSVHWUJDUSIRCRQU8V729DO0MROW62RGYFTKA2K8B3LCDLVIMWIR0QOIXBM5XUXK38YLBESCFWMB49N0U910VAEZSSCGNB6CZKUXRK3OBEIAGDEXQTOMEFB1DJN5751XR42PZF2NKGLEFD8O5TFDQ6HYWUZAVDH5KJQXGI2SKQCPFDBET5S0H43YQE9MNYUA0EFBXABVJRBBBPCB0KU3WX9GIR6OP6S3Z71NN6YTC7JABDT1MPYR9AC7KVHEZGO2BPY7B47PHZ5GWU9X2YKCBTUQ0J5T1WDK1RC37U2BTDUH6EQ5N3HJC9TMDCX9WYZV2VU1H658A3SI1GXBYY9LBJQ37WSQVXAQ52JTRK92B07H19BEYEPM1OU9RY32KEXRYKKEXTOP8URPJ4TRWGBB0JPG70YLMI21KLBMKKCV3GAVQTCRZPV9FFCCQ4XVQ3RB6BCAFJ0VEOVJ6DBYCE3EQHV</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002201</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>9P9CER1WL4S6EAY7RE1FG0T5L5J40K2S9PD4DG4NCEUSWPDE7AEOVOA0YPFB49AHP76AV5FCVFNJJ301O7GWSP082QYGC9OMNQF80RKEQ3XQSMYGEM9LYHB1AZJFO6PZ84SUMVRG24684SCDMGVP6R66WT5D45DJS5ZZCGZ5LQU17XF5R9UGX54PPDU8CMIDBTVPNW3IWDBJHZBNLOC90HU9GIXHAEQTKH120ZT35DAWFM6F6EJ8K9MPBBLAMMUS3S02J92EIC4SA7ISOA04RLCYTF1ZOEC8CE6KL4LJFV7Q6GR3GJ3H6W2QQL6O134XSQ7VO82ZT7LGDLEKLS2G4KKSQJE6IX890DV4ILH3J65KXZT6T7ABFWRDARJQHC6JVTRME6OGJ9HSPSZEP5VL3TA28J5FJW0O50UWN86QCIRU6QOE0GD5WCFZSO17V2C2N35F7FAFFIUDDST7IONCDOF6FW5P6UQKBMDZDWI4XDH9XZCKKL37JS8NBIPSXZGTB1AG1DC6D4HNBM4CHHUO5UNCLAMGWSUO0IBNZBPM3OGI56FXOIVYZJ8SB92NJ6YJKPBR88CLHAELCK7JVI9WQ6SJ5P28U2ILAUP7J2ENBU0SPTDKXTV1QUURIP6NIN7E4BLGK3VB23TH44SDEMVH6KH88Y53Q4BSVJF25D7KB9BV6B6CABPK8XVN5XG2SXMMYKWJ919NCYDHNKDCX2RNLTBDW8PTTO8U6PE6RUTD6XX64C847EZN78H3JBV5K9D8BQ654B6W8RK8RNLRVGJ1J50M0JJ31VI07TE48SK9ES2NLDMU1SFUA2WBQ2VOWET3KB5M77Z946WYM1JFBR9WGAFB19QH4WOHCUFZLRB2M3M7K3Y4SNNP0V3Q6CJBQ35XVZZ6YJRFM83RFGODW6IGD7DB9UAVXENCMMPLBQJNCKU7AKTYLF5CL0W18DF9PPHT315GG75DM0AGIUKHSYCRD8RG</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002158</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>9PLAUW6H1F385SAMWPMU205WL9I49LGTMF878VUSYZOFCJCE66CD0XG7QSKUMS3YZGMHE8P5X150RLG2MO7LNCTC3EVM1CSUT26MHKDN1LQPFAH21ZTCZIF0PYLODHQD94ZX2VTXQTZUUIT3Z01HY6LBHA6RFSEFCL5ICCZLRHP89L3EZIHNCFSXOP2PEBB3GSPRXBUP06UAXC0JSGQT1FGVGPF6GWYXNBUU2AK53NHEZ4549OR3U4491J93GTYU5FIT5GPVO1C1PPXS3GYFUWCDYRJBJFE0WVUQK5K83S5TKZ06QIMX2SP9U0Z2CWH2SV8Z9BF37T377NZCO62YJO81QZH5WAQ1KLAX2TC5Z88DAPXVODI7UC2UD7CWUIM7EXAUBVVL232BJIRKQ1Z8F2JWL60YFFHDUOFP4C9N9CQ8S5ZD6MCJRS4M46EI3TPAKQ2FIRYQWIIGHL84HTZLTEDEYXCDXCQJ6N2CC46X88N21DJSAENMLWK2T2XZD0B7L8JJA1Q7QEICV44FY6I1SXUWHVBIL8LGHY4631A5NTE7P43C6D5GTD9ORC84VUA19PIKWQA43NO25PYB8F7O84DM8CBHUBAUC1W7R5DR025QI8A1TD3KYVK4UQZOGEV4D1K4C52JCKUJW6PIXESGFRRBQ4CE0C9RKFQXV9WME2CNO9GLAWV3E5UDZ3IVHUW911XFSFO1BURH6ELTRTDA9VOQ9527XFTG6SQYTRDCDDL7JL7Z63UI5ZSKDAA2LSYK3ZUHPO7BWKA7GQA1UMBFNOPHHD9A2WYR05AKX7L8J86K2VBP9ZTB8AI4ZE8CX99ZP63H5JU8BN1O9DB1399G2MED5EXD5FVM01H1BCNO6GOXEOEV5YM7OEBX9GE16XWD5J6LYWZDJVFBVSQK3HYEMVZ71YRLJ1LWZGODNBF72MF5UVX35HBIXI0ZCM56P7S2EH8E7VCC93YEY7UPJG7C1EE2</code></td><td>EMVYES or EMVNOT</td><td>4</td><td>TC-002491, TC-002492, TC-002502, TC-002504</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>9YW0IAS7PSBQAAI4ZWR464HIIZXHHUC3CE41WSYTZ0P9V8JG47BBJXUL4Y78448ZPUDY7HPG4D8DUD21IDE61AJTGRV2DK065BCLO9ABRNI3DKLLKUOW66OXZVVZV7MECWL8GMZR0CANN8HW4ZYBPWUTK8NG5F3SICVIES85SRLA8P26YG40B3XL77G8YCQED0A0PY0JI18VIVRIM2XTQFHBWWYSF6BVX080HTNMI98QDL9MLZGDZHNBPOQO4V911ZIRC3WDE59BFUW7ICIFA0710AXCW5EZUNWZEX2YO8UWRYUNIA6S50T7EBO4Y6DH3M8S1EVWDPOXS62DI4R4WOWKG4Q566MIN1P5GQ3TUDSMHDSBIG7KE4D55RI8RY1VH7M0PYEOVDX08CWVOMZWRM1G5IJYR8PXAT95PUWXOFJ2LIYKU33D7JJB0YQRD76OMY2ERZU2QZ7QRN71GEAXQS4UHAP3696ZR0CIJCD5871Q8BUJSOF77L08ZCVEN5CZYULPCL9TZXMM8X9X3WBE5E1FYOO0C1OO1X24OPK394V4TJ3DA7KW74Q09TAIKRSAY4BJG0SQ4R33V2K68UBM35LZZXQWIRFEU0IB2ZT6AEFBDV0UMNYRO1Y86O6ZN0FDGQ5L7X6OAS355CXLLFQKRL26G1ZD47JT355NSE0ZC4B8ZIBVGTO1NVKEJYJTJ9P79DJE4ETEASG73X7IMZHSJE9K7IX6GOVJR4X75ROI4YRC0F35VDTOARFAVJINPHGX4MP5DJTXDYYJUMELO2HD7MPVRI3V9XY6H786RKBCY0ATFEN87KTPI89BS9ZT6WXZO4RTFESOJ72WQXEY4182LEAJANC74RLQ7RYQFYJTEJGEKA5K4IX3M8I1OK6QZJN2X8N33L174KFHJQJAXECIGAWQPD4KABPWMAWBN0V1YX0M2ATFODZ8PGMU8G43IY42HPASIOM0NBQQKLDQBA2AC7PF</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002480</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>A7VC9O3EPUWCMKQ8AQCXT3GPIMYGG1XVOV7YF1UPN5N5X7HL1X5ZL6G5ZDFH2L2KZ7HK9JBMJ9IO5NZG901XQY7EGZ59J30JM2QP2I6RWFVIX7M7X9LAH8PXTUU9104EGT4O4FOBR6GQXCHWOOTFOR1CHLBMDXAKTRMDRXQMW7SQ4EBBUN0AQMOTE9LGMZZ0OQOXYEF7DIL932SAUDXDK2LH02NXY762Y8YLSOK8GNDNBE5DZ6XJC8NHGJDPYU2T7WUDSBFDSXU0SPUK2T1ADAGVBV3CC7KVV569OLPFH09R5KS2JJQXQXLZQ5AE5H49ZHEDH925K5SVDQDJIHAKHKMP5XVLG0D3XOPASO6RUN1TOZWZVD3WT0B60ML5I3IPYHJ5OS9OUC698K62L88J4NSH1MLXZHPC1C3H15W31Y7N9T0A9EIHM5VZ63F58UZKQM5TDT0MUIARUI3XE5N0EPSSPKJ8SCE8QR1GTWBN7AZ0636WFTM8ZWB9782TS0E82X6G7S31Z90SR6UPFS8Z3XZFGDSOFX3OK6LA6PD1U144BIXPO9UCBD5EARUZFJI4XSG7SZQRQ8Q2SJ8AYRKWORG453NC988OL1TX72MGMLF919L4O18CH5K236265AFKRL1NA06UTWXOJGL64LEQ422ADWAWK6V8TP70GTXNLT9VH9TMQ68EKC7CBDSVJ1AE27U4J88TI53Q2ZMW1TCH1Q2LY85X8RN9T4PV77SA24IG7TGFIK2C550YG1IX67FGLG5VFI60DIVW6JTS3WPLEDB6X7TKP38E0E0RYR534V7B9JAIDX40877LZG0AS4K2C2YV22V7PGW9C9KPITIOE00ABSWOAW51SRZKPDJCZC6ILM9YXRMM79JH4Z6QK3ZOUZXKWW72K4VDL8X5FU1JNC363VEYJ58XTUD7QYTP4G3OY6XL1U61ARY4AER74MSX2ERJRQJN66T8YA2M2FHZKR9A</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002660</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>AWITG31AFFAR3SEDBDLDHROM2HPBT7PGPKAYBTU6RB7KH6FBM9UF8MVNVJEXC5FRKCRC2MUT6EU05W01PGBS7QJHKDF376WN1ED7GOMYJDSH4RSGBAG22EC9F2KBCNE0ANAMPAUHA8TRHMIX0MKRN9S14Z6WSQPWIWC07QY0NJWZGL21S4K9R966XG2VPVDZB0P3BUDDNHTSMPQVLS80FAXFUDP0CR27FGDVUCKTBC9OWOM8SM3RFSR6PO771GYM9L4GWUF05P1QRFXJ5AK2M42OC5NT8X0L685HL9H02XXNR17HCTVBZMW147FZDKMNYI8JBPCSHMA76LM8V8ELVL4D17SIKIZJKTWIOVEB7OKYYSBKH6G05IOHT05IIE4SE93QUA3JF0ULS22OCXNW3RT0LF80M5A7K4OTOPVC914BGARY7P8WPNQLLU0CASN2JRI0XKRFG7GS7LMM0YDYIMFJB86N4JIWCXNXAT4JLYKE9GSSS45DAL5YAH0GX1FC9LBK16MCNWHD3DPIA456P26T7304XU02HTZKCW8TLDUF9WI79DHHKOAG2L5L5O7Q0O7F25REG5NAAWTZ0C5CXF800GOXT944K28KC8X0K0N0KIWGKCM5R3XMJS7345K2567KSNB46DMDZ64OB7O43IX3PBWARYANS997PCQA7SG5IOGSRYQGMJ6FU5PTBJFXK33268O8ST04LAC1JUY4AMZR3TK9K1RXPA0GT3QNY70BJI0I16JW2GJ9GYN6HB629X4A3JE5SRMIDG4RX2RYZSBZZSQOTYCYJVKYOGA02JR00UCVYO73KFFFVPJBCE7WP05P9F2B3408TT4I0WE10Z8ULCAH7WSF1XCWXN7M2FXG1OX45CEHBQNODTWOGW1VIYL0LZ8LSJKGB35TA4YY17JGU3OW5VCB4AJ6UPZJ40559GAVJPS9W6NC08I6CFS6K8B44YMKSVOXWGL9KXLF4JS7</code></td><td>EMVYES or EMVNOT</td><td>4</td><td>TC-002568, TC-002572, TC-002573, TC-002687</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>B2Y73ENQ9AXKPMMGMF4S2CF69BNQ1SJ64654PKI188IMO62NS4OFNDEBDMB4LLWTZXCMAO7NXGWK9ZQOERDUNEXGJYOCYPI3QPK27AE75879AZ0SUWCABIATIELHTT8G5A0HX9XVHCTA0Q0R062U33QMHQYYVP82EWQF4H2TRNDZJEIXG5H61B9FVC6ALL5D1HWODY40JI3BBKP071ELTWRDXBV7Z6S7Z77OXM77T31KP205QTGJ7GPWM9IMGUC4F6ODIIRN9DS4RS7IS0FNDZWN6QEBIQXBAXSCA46U7YGEY4KOVI4ZZ6568OCHV2DFVPRZYBI365LP5KD80QOWRQFZHNGGCZ0A57K6QXEUEW1G908KUQFCRJ1RBBHC9U3ZXTBXSDCY644T0Z3VJ6G48TYG1WU5KEIZXERUJQAWZL8ZKWR9LHEYG5303AI6PV14YRK6HWQRJ9KS0FP7OYJ41MKL6Y2B6O4ZSPTWIKWNKY47PXBPOXXBJ41EF6W9VXXDGGKTQZTQR35VNEB404ZKVUXXZQI6QO9BUQ7IJYQC7FT4JWDU0YQH9JIS6R4ERLGYZTTU1EYKMT0QWHLDN75ZQ1EAZBDLCAHP55O01EBZCMOYEZ1SYPV0C7GYSQ6QBC2AB8Z6C7ONRQVSADTNCEA7YMELG0M4S0F5O3AUEL5SG1X2Q0ZMWVDP425EGEBWS46PJ19ZJ8LEST8O2S1FQRBRAWU3XJA4A187OXPZMQRCJGVUUBXFBKDOJ0QZPTNLNQINFB7ACQGM386QNLWFVOH4FMLXRRCYQPA7AWUAJ0R66UV5H3X2QUM68PQD3FEQHSF963DXL58JILJCT716LMN4IQQHPPOYTEW2AUIUC4RGLVS27MNOM8FOFB0D77POOZ4NM05F0550TPV4CXWKSR63D4NWXWPFIUCPXRHCH4DZNSO1ZK9IX7URI2RGIYE6AKA33PBHIZY4EK01CLPR3YFMAZOB</code></td><td>EMVYES or EMVNOT</td><td>4</td><td>TC-002600, TC-002601, TC-002606, TC-002680</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>B66GJN2FDE9F3WNL0WEHGJCNJ9MMRD3TQV9M5ICFZ6VHWZ90A2CBJT7M5R7AWHW2YUEC0EIM7MBI8LBKS13K4GTML8VY4UXJRDW8748ISELW7LLK158B3W7RK1HMLOCZV24C2SADLHA9CTX946YZDIJYK6H0SM8RDUP3M3PE0DYCJAIEOXYP62278IZQ57TPFJLTLK6L2CWEKT8QAOQTU1B8735FMTCUU8UHBHQAOR69VMAXGQU2S0E9SZVNM9MC0B27QVTGESML35UKS6OOX3JFCCPS9U8I98K7JEJZ2J1HO1HRILURREGOX9RJJOHW23Y87JJ16OVAY5HHY4K44JXPE85LK73W7OUKDP5U66XICHRT6D7IR6UKGA7QVIO5OU3PHCVST5KDKRFDCZQFPUCD9T2KLC46S50HH4FUJO9XPJQGC1JO78Q6YZ3SZPMARYCZVNZH2WNNUH27XNY08RFGQ04PEUT0GWOQTGYXY1FNTKBQSM9AJTERHTQYEQJ3FD5CA2L5OYKYMLEOG43S2MY5ZULD3GV0FI4BKWALU9Y6UHBQJDIM863H9KIPARB1LU10M2AR1AQK0L0YKZQ5PTQ7PQLTH0I15DJVI81G51KUG94XBWXN2XP5G2RBAYJBEN0XL3HLHOABXR69X8YTTUDY5TJXNB5LZYNBWAGOAMDSXFE07FSTT8OWANAW6GKKYXLC0AV6Z2P0HWLQZXIQ7WQSSBQMDTBUSTFAF1NQBMVOWHHQAUB84R32PVIVXP3SZNVXXFDTBNBQMBH8XV81J0HMXVMCOQS0T1Y2OXJL4JUONVY5KVOP3440EFKI5D92HAY7CEPV55ZBUIFO5GIZQU54OU3C7HKODDU3A4F28MHT8RY1M4LKGRDQLFOZXJB97E01KVEM8KDKUA5DYF3YRIIOMBCPDHU3UV93ZSA2H5OY1Y66IY00TL1KLTMH9XG53HW4JZA6HTL8SMIY2MN4NJBM</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002499</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>B90Z5LXSBTZT0O328C1LHVXNORXFKMJSJ34GV9I9OYIDK4GBP5LXRODHNRHLYCB5SWCZZ5BO387SQVOTUFTCQ4ON0TGDF0FHNTSSCWEH1L70ZMVDYRBT6EOGSPKXPDV2KB9FLCZ2LKXTAPO2TUMDOQN6MI2ZKC7Y4LN0Z7E6GG48C6B4PHMPD2B58PT8Y97SFYVA0ZJGM56HWV2G2XWVLMVAVFYB8JQYV0QHWUBQ4Y0Y2SA90DZXJH4IHA6WC61TKRXLC0INX2T2DXHW9IVMFTIDQ6L49PLICE85VD92XAFSADT54UFCIT4D7KG9JEPS6H75FI5XDM2DA775RH9KLUBUPOKED9UXFGJIONCHIGXVG7PSZFG4XLHFHBG0TC074IGDD19GEQPS2ILWSGRLZGN5DFXIWPIQR97IQCCHJ12FODI4E6PNGBLAP3HDNIUAS4J1592G4K9OK6JM8X6XGB34LD703XAEAWS5LCXFVD9P2V0IP3IUC2L1Y0OVUAC9WUGDBD944F3NPPBPAIYY3P4LQUO80DKW5PBDND1I28Q48F21ZOYYL0UJZ5AR4JZVCTVTM47WS716MCKY2W24ZXU2KBO6A58SE64R7NT2L41DMZRSV5S0W9LOHOEY13M077GVN78DCFMHJQ1JT430MVXZIZ62HNLOY9XD20ALZ8YFPVLMUOOUEC7BTZL2RU33ENTKXHNLHLK8B8AMUG79QDOO77VMNQK4TB9IDTZGH0DDXDC27XMEM6LULEE37NKQJNIL1DN53H3QZ6LHS3Y2Y6YQ83RUR21KPIT33ZY8OPZ7VFYNGVA8KNTOV2LYETAFL1044CKD3ORL4DCYEC9QJH4DO5W1AHZOY2HHP64T6HLGQCLS8X76YV35QP5X6E78ZCP5WYZI0DYDHMWHMAACOH6RM1IZNQQMBQ5WFR63WX2QYI3SDIPFH38VBJNOL59PD5504LRUFPOSRUPBIGDRCFY9</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002489</td></tr><tr><td>31</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BMX0SEU34MDNYNVXVVBOMRLKKJ3JGPSBB25DY231JYMMYNADPCPH2N4QB00RD10OE83KY67ZREXD9NTAKCD8AL4FAOC4EFPLCLGZTRBPFZQYDEQYWQ6C2A7V7DTENBG3N75YTSDC41L28SWFE4DU4PW7PES6DJOUEMDIJ2I8RK8J0HEP1QOU38S6XECKM9HQ4FLVTF58UYVZ4ZLL8OY1I48L8140DDN90EBRUYZ8K1GBRGDGUY1SUTKVL09RSMN9XQCRTYJX1CF8INVYM9N6EO5C516P77WA6I0V58H7K8DQYZ5FEAQ11X4PSLGEY1GQCMQDVRCXBHIPIX2VM1QBO7830EVOG2MP3KJK2F5QA22VBZJC798K7UMLFZ91LWFPKEB8BI98AZEAMSNXR0CKDNT8GWV5NSR2F5HCDHH8P9GGM9WK9Z6XY0GBSQ6NWAAIK32H3BQHQ2QY92FQ668JYDXP13CG77PXEW2ORXHGUI4YZ9MY6HQXCTGEJL2XIBL40BIGOBN0XPDEP8HOL7G0Q8XR17THG8ONS1AOS8QDRSP75WLY5KYAPAK78W9L2Z7BB5NDC6IK0SNVZ3R3TCA7YZNGDMCC3WS8JTP1E9HHDMKWGYS4MLY8OZ080C607RN0JQW58MQCD7QRO7J40MDYXLGPBV8LO4GJ4XOA3KUL2ED2S3H67E33DLHJNCDQOUH6FJJ4BG8CAX2M2KBBRECWIZ03DE94X90UIN1GISUMV112ICVJNCRHKWSXQI3BAB9MPQHT487ABIPUB9VP0PCULKV468EP202W3LUH7XGLB3NS0J1L8TYLRT46Y4Q1ZFAFUUWYVWD1JYBFAA1XZN79N57RV1Z2KEB2333MLMCVT3BGDI032UEMVIR4Y6NUW95XMKKVDKJ587LZUU3NBPMZXGOT2P2K7AOU4V1SBACE1XY4D4DVR77KQURTPLEWKE5WUTL8Q1UF78B0CK0VU9B13C9A</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002497</td></tr><tr><td>32</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BV5GX07BPOX25DZERBPE2J5TURVIGPB0OWYGOBZPOVEO7D7DFUNZGTDCE46JFXHVDPWNKKCECNGLSASVBMIQ2S8O0RATPP2JSW0U5J977VCJ3BCD1CXOOEXNMZFQ9Y3H7J5TNWHPBKR03DY0630F1GR34JU6GDAO3UPNWWGLND6PFPQKTCD9675DNBZYI837BNFJO4KDRYQU9NP7W3BUN5AUDGKT921CQOP2RNUFTJMX95GX1HC9WI0QI4VQD3GKBVB3YK72X0VRL1NND2JIBFW8G77CL43MKQHA4JOYIF61I0VDKYY623U8ZAHPPLC0V4QGUBRXS7CILJNF0KJMD6T1HX6APVREHQPIIQ8EH7AF2LP186AWWCKD9CU5PEDDT3DMJAKNJ6J04EIRJQ48EK0R04LR1ELJH9BK3LGDUBTGI8RLVLA3C70S6PHBORFVDD2X24UU3CBFT6V6BXUARG48IMVIDJPKYB7AQI0HGPHVVIJQSG2CAQ5G3UA4XOY63U6Q83666NW0CMD1H3OSWBISJEP73DPEVPH0F410XJP4YS40SH7WT64BXFYPHB506LEJPH14KHHXCDQ61BKKKO23L7NCADSS3BXFKNFJLWUSNSWBNHMRRC89K2CK8L8E81WWH4MON88VB32NFTBJLH6BSIFIF24ZGQO9AVEPYNPYEK2EWK26BB36OEUJ2X28TYI1JDIBRNKVI33X4262MGHFIE9BBMX8D253NABP69CKNW7520DFG9KT89UBLX8JSABLY7MX3TFCSTV6PO6RC0OWBUAGZWHWXQQE0XVG7IY2J3NVVKP9ONS1A4GDZ219T228OQ07V40OBD136IZAO36JMHQA3J0NPCD7N0NKB43Z7U5Z6ICPE5YER6Z047S7NOKH16UZOC0827OVYEPLBZJGUEXPXMP05NJUKEEPUULL7P64Z4V4QDYOUVL4JWY82NJ6MND3OMS2UBKZSC65B6SF</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002684</td></tr><tr><td>33</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BZXRVC4TLLIHVS9X5PM2VNK2APDK0JK027JK8K0N0117U6UTF3IMWXH7B9AXZKYOD6PP1OP9UXMB1GQFVUQ8JNP5XU42KEGSEMPJUZ81Z36Y3YQX4OVO2S2KXT3686CJFB53KT4RPJWCXLIIKI0EH8TSQCBJOLBRAXX77956H1SLZVUYXLCUJHBTZRR8SDKK6AD1DMV9ORWAT4ID56JF0GMSP2AYQ3P9A5QZ424ME5SN5Z7CKYKMCG7J8E86JI7OPDJ74BEZDFXLMWTVEJKR7EIU8AHWA45GSKAA7KLJ1NSVVF6QLUUPH7Q51TOQ4NBG0FZ417DKSET7HSQ2BE5AFTFXGJTFYQIZJFLMST47QIOKW03W7DB8S149P9XFWFRRBMMQ54CSPKMQOE2Z4KLIBGT94DOUR4NEGDW5J1TFYZ6I45R53T0A93XFBUSGL10K9M084V3I1CR63EYVJJID3SJFWWGU0BUR4F6JXT3QJXSY7GJ7UGVB7G94CRT78RA67WXYFJDT1Z1MSYASEUMXEF6YQMXR45MJWQA1N6W5NEZSBKWKHF90X9Y6K0TQPNHNSN9DSS8KF6T8YFQ12GOJ04IGMLWSDVQ4EFKJ2A3HBBGDVRG3MKSIJ62F09OWXB3R8DUJNIFVBHEBBYG7RILN0F99843G9UWYDPM6XX3TBAN3LKCQOBYQ42YFHJJ0VKR1RO7131QI0UT9GBW6RYV9DFOWFRDAL2RQFQ4WCTU1SHWUUM411A9BI2YLE6W3OUQAURDGSMI66PR1F11ID469VJ37ZVFXC339QEJ1XIA7KVNVBZ5BSC6Y0V95G8JOF9CN92EFQEU7XCLVOF3YY4NFFGY47VR6UW02C5JO6RG5UITU0J58J66DXIEBYA91RSEBSKYH5RCB5561QRU3B6SWN5Z20PWLL5WMMNCX6MDQCRRDB924IKNKWN84QG78ZH768WD88LIYCSF3B1LWI56FVFM0</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002563</td></tr><tr><td>34</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>C5BXXQQPAQR6KBYS8R8HGKW24FU5QL81I7ZQTFVUFVP4ISXXLAM42J1VP2GO6KHV9QO2L5AKO7NNUMFJYK9TYPOH0Y10S8Y5LBDTA7HLCYR10Z54C0FNY0W3A7FQQREAK862EXMIK9UFWRYSQ3JZE7N4HV89ZPN268D25HU44670D2NKQVVLFX1TFSWQJBN5BIKEBCUIFR13172QD9VFVBGXDTQXKAK0KA5PDP0LS5ZTAAR9QHWQIOI148UJ6FJ7RQ0PYBLXNCXAG4GBCXXDUYGIU0VNCIFRDP3LGOG3QXH4S1O0LQW9Y08W16MOCXR7RATVLFAD286QOXMW39HHK0OGDNZ7H6WHP7MP99I9YXY1LMY20JS9S2SR3BTMEJXJM016CZC5O1OD8ABVJ0SL1GIKV5JT9SBQERI8M2JKQBM0NNNBGL4AS38CSSJAMJVN101HFRLD8FGLP1BUBWUH97PGQYBAVZ8ZOGBKTUQRM75GV29NKCJWIDPMDK0E0HZ6J684RW8JWN0ZHPV3UMMVX5GJOCNPCIR2ZHHKWJ7QVAV097NRPVPWWMT6FXNX3S7F9VU71D3H14KLJHAAPIYYOGBCC4E3E7DZO6MWALCXY2D49G9ITV1BM6BJTOVGIIF8FD4TCN9ZAI1604MFGTUP99KA7Y2T5CQ6WT7QHHPIB0H1Z4P6IUOKP2ETBV7F5240P5X8REPUDZ348CIDW9RB6RHVHOWY1YMY0MO4L3BACDWY8Y18J1QC7PD4GIA7YRKH8U52YSC583BYR12CZBKZJFN3Q4BCV3MO1K5JSJZS6WU3TMU4HA5EPH0YZSUXB5SD9ZYEJCP6XWEJ3CX1JP89WEOJF6PAB7MOIBAWA7T2HUOO0MY01LV8BWGTMDMWG7XW4KGU74VTR704LKMTAAC7I164L587P4Y0N07RMG0HBYN46FI2WGHC76MPNIPAQPTZWPHMHJNW34TXMYFZARZYKBLH</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002565</td></tr><tr><td>35</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>EAOU2IN5F1FJWNG2Q9828C971KZJ8ZEZBE2XRIALX1L0FMFJJXN33VFR91KL8TWNIMUMN4GDWTO8DXJ6QVC1WSRCSWPCRB8MAC8KLAKB36F79S6WH5TL70742T732D3BNCNYNDPBUSMOALLTVK5WXTFKNIO5C58ZLI2594QUXDR7E5WB31XZQZDTQVJDKQBP5OC91NISM6D2HBKIFWKCFXQ09AO1DYJEEXZ9NXL420WE4VWJ7FO0VPFDCV5DBRJ5TU3J3LOQQ9HAE9UUA6IDRIAVEFGGVYELZQOJMTJ2CKA98XG7B8G7S7DB5B8515WBJUSYKR06P4NSP95KBSSRCSG19BJLM8BCGZ0BVCBBAUJKC73VTLS0A3SQ4M3I7LTOE1IVL0OFGG2NXOB4JVHRL9MEUT83BZT247MKMQVUFRKIHAHX5B7HUFZMRIFA31KMNTE1RU92UTPYVNKY3QYGATV33Q505GVY2J6XTJ0LZ5NZ0P377OU0D54EHYL7O2QLX3I6FZYWD5O79TGMLYLHVFSZMJAO8N5ZP1YZPYS7FP25GVRHC6535BI1A00I0B0P2QBACAQ2VHZBY0RFDQFITYSPUWTNCYCQNZQOXJBXMNUASZC9CMPGJMOI480CCFG6WLS2UZD2HOA2JKTN703TOUKWQ2R55Q2SEUMRN5RP8J4NKQ6RO7Z1XPQXJMD40OUUUCH476OIDMQSMSGB8W1LVI2LUYR77QLQJC167YY3E8EUJOMK7EPT18PX4GU1Z110QBZQWQ00MBJX8IVQVBCDB2UO7L6CY69ICRQG3N45BK3YP9N407994YARAXVNKNXYVRAJCLTNXBOL89AEN952IW95LSHF9M9AC5XMZDGQPT3F03NDX5QGN4180UCS0ZLU8CRO73DKF9OA8M8AVBE1BQX551QHOH8QF23W9V338GYX58H2H13PQELA4PRTVZK1UJ54IY4F18K09NB00V6M5V7D</code></td><td>EMVYES or EMVNOT</td><td>3</td><td>TC-002608, TC-002609, TC-002614</td></tr><tr><td>36</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>EVG49388XLBFMXWJPMPIRVZDZP6NLOFNWN1GR4EHRFUI912NCVK6QEUCYPWY6WJJYZ80ZGT7A7BJT1JR26IITHDPS06B3Q297FSFE5Z64P6346DIEQA1BM06THR0PWLEN0AXTZ9BME7HU8N6PIKNWEBJUITH5BR0T4WFJW6LBVSXDXJR31X0LB059FEO4A42B3FMNAVC335JUAYJWS8BD6QRYBMEA3HNLB1INBB1SJOWYYS1SOXST9Q9I6E1ET68HYM69V0RLMSECPWDR4Q8DAN4R4R058XEK4KEAHWYEDCWD27R7T8E0BRFHV8N98XIFO6V8R0I4SEJU1TB1QGIECDLE4EHGK2MR9ZIV6PQ6Q73YQD5TSMJ3CH7HA612ETJ5ZQB58TRODC484580Z71W1J8WES2TCBUCJ39J8R6TYUB1QQLAA96ZU0L5VCQUKJV09NBD4D6V132YPJ142CCF5UOY6M4K1L8IT8I0EJ2636EVTNNQN7GG596GJTQ8RRLSVTQRUNBR553Z76HV7S2B4Y4C2RS3JTYAN0G4HNHZB302BSQOSVV1V5C0XWH3Z03CHWP2471IN45MSTMYLUNR6W65UBSM4VATVT7ZSD3JE88USMTZ63DM9SIO5FTT8S8C3Q9XT5H0LPVIADJFUXQ0J79G0FLG37UT7MEC1CPSJM0Z9DZIR4J9PKL2J1SDS57R8O5YC9NVAQHEV0N8LE46JWLU5NZU7E1KI8Q9NL2ZYHZGH8BZYURWPC1WMKYTTNJ5VOUF27Y1GEOKZG2KZXZ47OQWAA6JLD0EVDAQD26VCBCU51M3RD5W7A23RBWNKDEKQDZ502L1C1NM1OL63ZVAVJD01OD8WG7XUAU8QMI5NVKYBQ9KBXCX0CYMWMVMF6V45M3PARK8U45SHSPVZ3FBPJ25199DNORW27WBM20A4U6P0K1367QGO2T4812PALMR8D73THDJVYW3YCE0W72NCOZ</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002485</td></tr><tr><td>37</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>FB2JCE3KRETQTS9ODI9FQEGSZ646Q679YVF4G3JNPB17MNY8UXZY8WRVI9UXL29EMW0OWKSXA8W9WIGPEU7ZDUJXAAJHHHM55QQTT6PSGLOFO5940B00BIRVFN1MHHVRVUPLOKXZG57SBW8ZSX8E9HW3K6VA7TAU2XR7R358TEG40GU259X3F41S9WHP3SFE2CDQGWBV9U2MICE0L83B6MMZS7TTM765CGUJQSABSMQNS2AER3WODU189Q49JP06AOSYZE5GVG4W52X3A3MXACP6SDOLCLC20RHJ7KHNRAL71362Y4QCMI8TPZ68RTDGFM69DUUULKED89LVSHJA0ZUZ6S6AHUQRBQCNSM3NEXXMJ5IGPCIRE6PUWGMBV4M6A0S3CQ4UR95SPNQDWZK061OEQN4G1LGE3RLUO8BFTLGVOX3QYGGC1A622FB0H8ZQ41KTUMR97IIKUWFBKET8PQADOOGHA56URUBA5BW7BO5183V6D60NZO3NHNORC4AG3TITFJ3R7RWBT72EQFPM00FLNFVXCDYKID8HH2IFGG7ZARO2VNH7PPNC3DZ6F3AIGLQNL68VBMWU9JE0GBU2IX3ZX898OJFITSDGPR4WISE9BB6H5BC7NCTCZSWHNWXTZATE9TG1DCZJ2L72B11VBOAHA99G4J42WA5W0DGTAY3VCNPMWC1B52OKUTFMLIEEBV8EICFICK5Q717YRWRW3W8ZOZBTT7B0MX8J25HHLI1JF0137HDV3MY87NQU2YDUFYWCJZZ4KVHN5OEB0J6VSN2CTO936L0L5RAYQ9Z4MMMS34FJA42CA5GO43OP6ODWD0SS62QL5TPSRCE9GTQHNNWUL5DLXM5Q0ETBDSS0PM8DYCCJ2CAK4FXNM1JINMY03ELTK4C5B7W8WZ0IJYD5DUT7XOQSZ12XZ9TZRR349A1WSWYIZTM13OWV4AM6ZPCBYJ0FW48MG3M0HTVI8AGDPDQW</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002482</td></tr><tr><td>38</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>G9CYJ7CNXM2HNIP2D82RTS7LE60R465S54QN13A38PHOOXUB1F6P21Q7TLMYGQEDYR03OCF1UBG5XTFQML6X08YJLOI93BSDS48NOO3XC06EXPXBO1Y4HJBC46RGM1VXFKKR6AQ9BAE9QC69ZDWQVJOA6B0C6U8G64BBDP5Y1OQOAXXDGR2AA15HKJJ6JPJ8TQ24FD1I62BU85I5DW2R54RKOWIJ4BBLFCC13ESR66IOQHR9NKDB7V0C1MC1OMV1YI2NETOC6AQUIVK6TWGN7O1O69NG759A9QXG4IL6CHXX3VMS3HS5NOG9UYK9PCINXEOYL595DD60RJV5DSMZLU5SQZQ8E2LG7YT179OI8IJF0NZ4CW3DT8N522I3NE99Y87AV007Z5RBXGGDFX2XUQPONJUTDU0ID92NNJ7OOPN2X8ALXX9NRNWEGXYXG3UJPRD6DJ0NHDYAGTUC0CYV5E2EQN86BJBIEC05YAS1EA7521CRTQ7LH7766AQ0OXTDIODEBYSN4IQ5DGX5BJ76KSLXX3KLKO3O5YH3U4DEPXGBVLSMCVXBB18RGTZ9679UX6IULR48AW8PBNRGRCDHQAYUG5V5R7RTO2WP7IYVOM7BASRYNZ1C3WRA6G28YS1M3DAH55IS2AJXKKGKAWOUUICHKT80FTBTHV2SGY49634ODXKTTY3T2DPJ7EQ0P3FR5BSSTRZWM7ZGVSZTHN2D1I3AIJPLOTL4GYVN723PW1OL33ZRG7I5A0YG4B6E37ZHCOBXVJ935SGGI5K5F7B80D9YCDVEAUTN77CU43ZVXI7NOSVJVXMZ7TEF8K33NTCY4AMYTU3GQXODO5PQU9OD7RMBLY2ZCIOSI9ZF8NIAFISGDDPCEJBLQYZ8JMPSZW5RVBLZOMIN5CH7DN8IFE9IZRBUQQZB5VTGIR0OD9P7LY5XJOV4T8L0FLPGQPH1GW3STS84PET4DQR2H0V5SFQ6BBVP</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002153</td></tr><tr><td>39</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>GW8WZN5CCWQDX0EO6LIIFXUU111KRGW9N29BAJZ65N7FEZRHA5GY4IO55YZGXVSOUTGSUVB3L9D54TDKBOHYJS78X6JHF7QZNF5ABC1BVHA4S3AMR1TQZ18QJVC376NDJ70V38WMAVQQB6SGZWR0YCM0Q1LLBBKO1531NKWB477NJIQ35SF7FGWQRLSYZY5M8DQBT92X3UJQLVGGHROAWQXRJKJLLAI5E3J78586MGH38L6J6JM662WDHF2BXP3FYUT912RDFU085W5VAG4DIMWHGZDVA75Y2DG45K20JPZDQ23A9WL3NNCZK8ZXSWOP5V6REWZQ58N8EI9EQZOVX6ESB8EOHN6ZINVHMD72EF7X0O89BW2O8JB1B9KNVOXPFPVB95140SCE2DQF2RCG298LTD82LBNWNKLZ75KOWXT76GBF0XT8SU69THJICUILT4LQ01WYQIXOGVOO42X24MHQFCRR931U5IGPNOTUZ6RO02Z2IIX9IOJIZC1YSB86AV0IHTFMUB9LYEL0MBD0R5ZI8MQBWVZVDUOODBHXKDD58ZKTXPDPBWRCVJ0EV7DFTLN9PHACWQLPQMZ0HA76MWD4613EY54YGQ99DAUNLJ2X7SGEV1YYGKPP86LHHJIZ1LLZX0HC7JRXO3FZJXCIL2ICTSSEUYVC6776Q76AJ2HJB53RGNT72UTTIRLK2UTF5BVGY1A1JFS8KT6CTPRH8EMVRA2OOZ2LALQI8237ASVXJFFU8O6FYGS2QV983J5FKN0KQIN6K923S0K8HR7QZHZ6B3VNWCTD36VJ0NF8AQXPQ4503MPGPUXLIDHAA5GW5S2L9NNVYBZIK4FRSVXVA3ZJBQKOGQ5NED1NQ8A5HPK1HYGF0C80ARBJQERSB6H0CUAD29BS60F7F89TFSRWXSDPYAADAZM7H7NHKL0NWTWA8CQMR6JNNE6VJWM9SMK87063YM18N8CYO1K5EZOIVTIT</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002203</td></tr><tr><td>40</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>HVI0INOWR96PU1Q3E441ACHSIC7CHPFN3QKK0ENK3Q7WLCVTYRBB6YXVM9OHNXNJ7O0GDNZE7K8SFH7QDE6AXSL9E02XQNYCMCFEL9QRTEL5851XIPHV444WMYJB23YKP2STCA0MIQO5AL0OE15YCZABF6BEN9C8QCPY4SS5F83WXHHGWNF2CCBFCAI3HTASRWT4RK2YLVLU6R7SURXNUA9FFJ7OATQ3AM6GLOSCX9M3XDTABQMUI1Y6OBVXMFG2S0RHKWYDDXYPW4G8GO1J22DYCM72U2M5F3XOIZBAE9IBHAAGP0Y7DJTKH7ASH8NFE101M088XFMZIGXN36CFI50E3S2P0MZ0MD0DZCN8Z0WE4Y0NDB1YBYJ86QZK15RCBX7A0F7FR8X5NXMUR6MJ8711O8OUZEGV35RFSYOQL8PO97A7QTJZ3MEY1L2UBTB71XHOLDIT4LFPNY8S5FH5ZD6DX07M6011X1UFMINH1LJ9I3P7S159YA4UC1HMS1W6ETJZ6MCICHHDIDY6KL1SEOO65SX5585KU16HV6Q16ZAQTVUSONKNELO9ISL9720YLM9T0Z28N97AFD3LFN3JDESFHTJAJGLM9F29YQ26NWQP8NMA5MTHU5CTAB0SI6CIL0Z99IW42IU7Q14MCDOK21NVKTLDFE4KCD8AYTZZB8VFDDFRZVCET8LZ0MT6DKUWKDKRIYPTFRBITPNCX5N171YAMNMSONNNE5ZB9DU6M054FSRNKI0AAD8OVA89ILNREZ308ZCBZGORI51PZBP5HXSA2BORXA7EKSPYYSPVNEK9CAKFIMGSAKOJ2ZK4IAFL6TH9Z1WCND9AFGWV28O4TQZXY93WB6J3KVJ7I51Z9TIMW9W7O0SK5XI9CCIUWLUAVF0PQTXO8FDFKED5QKP5BA6YT7GTLEFZARYBUW5BB169QFKVZX7VFCBQHUTVFA1FMKZD756GAZG6DMOEQI6C1WSN</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002496</td></tr><tr><td>41</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>IB1CLGBH8O1COMPHFFT6UNTYZLRN8O426FB6WSRGU7MO5N61TNB7805RDC3NY793M4PTI7R8MZXD1GB0FMYZQ00K5ZTSVILMOLC7OVIH78UDAR0SFTUT1IR4WUYCYVDA7D06GAO8KP1RLRJ9GB08M93CX7KYOYCALSDFE0J4H57UQF2TM7TBOGJSA4NCQ11C6ZFAEE4A967L3BU9EMWK5EEJ5LMXERDZL0VVASS53UC0QSACMI2YE2CPCMB2I1P6AWZWLQDS7ACQAIAH8RC45WYW9T0UCDH32B5Z2HHR1DTSSTLK8RGNSZKHXBZ9T4Z1LMTK57A0D4JDV6M402OWQHG5K709LIEUMJINLLJNAIYE3OB7BMX5Z6NNY5VEZZ10QR2XNN567QAHM61L3EQJ4N2VQ9RBOKF6D6S22ERK91EBA0YAOWIBMLJAQGBB5OMGWFZP9KSGJHZUXLFXISJTFCAQ5A5MOPUB3WH07X3RJEPI1NK43VAFXA5YAV7DKVPZLUFRYWRTZQ5Y7X3VX1N572AF7QK7LCMLFQLHO52Z1DBSWX5M89EB040BZOL2JF2FEGPYF09GSQEKGA5CV1R5CQB5K7GR4BO1B9SLQE85EXFB4I0CO9SD5PL9S7SKF4XDVB5OK0QC1BDHQGAFC5BNUEGQ24S5JGXDRNEICDNY6DUB60PQG0F25AS26JO06RFZAHSVRQYO954CHBK59C43YJXRCLUSKBJEC3YZ2K3B9ZM4W6U834L320L22GUVW8MBT7UCF0G64JNP5VXCH4HB3IX041K9U2DT0HLRN9K1ZK4MK6FPTPLS4VBDF86L6JQBC6GU1837HB8ZVLRT83KBMB9BZ24D12HGYEAA1DMANTIZLWEFEQGLNPJHJCQW68UCMMZSJT6059SPEWR4BA9PTLOAUNAZZ1VUYN0JM25LADBBDQ1NBNBC9G2EHRI966KZD1OLBBI2NAORVLV0Y3FSXL0O</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002500</td></tr><tr><td>42</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>IW2TSOBIYLIJBP24U446GGZ407CKFG7TXRW1ZK3ML5DX2ARLYFHP42LZOWT7YTRAKFLRR2WR6CJ4BG3PVPRW4FQITF09HEH8FE3LUJ9OF0YSC3PGITHF4VHAC29UPMDAHKUL7PQBIPGTXOYP1N1EQMBK8OOFPA0KR90I8PCI9B20YQCDASAR4U8BKSZD1EZM716ZJYHNTAEF35BA4B1QPYU3JI7UZ9D4AA73C4TEZY88T58PBDU44XPENNJI8O470EMEQ1X2Q4B7P87RWMFMZBKYKQZ445VHSTNQMULNDLSP7X9FL3L5OMSNUVLZ7JU6EVUQUWA0O2XX51K47KOHG6MQTZBJPJ81MT3UAZF14JNI7NHISMW0SGGPPBTVSHVVXLQE71IGDNL7WL5CG70708QW6WISIT56LT3O5ATZE62VP10JLQOLQDL8S0UM5CAX42J6BTE28PXMGV8SR0SFKI0RA6BEESY47KELZ5GBKI0E9GNWS7EJX93AF55CM9TKQ22MBGAGMQ1F5TLEEICHCSZ68TUQTWJOEKMXMLGD255ZJ3JGQYS8MQ5A1JPI5IZLOH02L2NY4QMQ580W0MGVQZHBLJXYD6COUMAWW2HUBTFV60QF3SFKXX2TXI7OEQTC4XYMD3DBSQ3FQBJVRVAJ8L4UG56EN35MQWYKAK1764H8DCHHFQAK969YG5HC4WI5RHZA0X3KCGXBFBLM66QRALWXC7F8INUN71NT2TCRNFMB5WCSMNVUJVVOC0ALFZ0J94XJKXFL1NOWSYLB2JLMKD0BFQJHZHAPWYFI40ST3CF70E2DJ91E09L8D7KWS3GEYAI6YF3SYDCWSUR5HM19FE46SHL9FY97SQAK8BV7XRYHN36YK1M83UH9KB1YZA3ZIO1ABJ2967ZJTHEGVCEH5KG5NWVRJ75Z29SGV5C0OSAG1GKFHPF3DVOW27DJTZI0BXUW5NW2F26FDRQLSMFR1F62</code></td><td>EMVYES or EMVNOT</td><td>21</td><td>TC-002169, TC-002171, TC-002172, TC-002173, TC-002174, TC-002176, TC-002177, TC-002178, TC-002179, TC-002185, TC-002186, TC-002187, TC-002188, TC-002189, TC-002190, TC-002191, TC-002195, TC-002209, TC-002210, TC-002211, TC-002692</td></tr><tr><td>43</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>IZ3N77L00J0YJ19FFBS9A85X6PICW30U0LGGI8FR5WBQ8C8WAFQI9YEV70NTR6Q832V8CYJD1IDCVJIIMF1DHJ9E7GK9WTGQR1F4HLPJLI9XI8N3EUZLYMBQ15BA1C9BX2FPOUDZ1QBGTESI2SUBPYWCAITCXYY7ML8TGOV5T6NHMM3H1B0A2OTW4FOA6NSTGSO1UZ2BEI6W8BASTCLSG3HB39ALQWQA8WLFJZ1SP076IZI1G3X088VEKDW10B1Z71TQIDM0ZSJS9QUE0J2YGV7CC9BGLQBX28EQT5WASR7HJB04L1MZVZQK37CU1CGRTZCNNIGNN83QXTNZ2WV3NHW9RSNZ9EERKLP38DQAGI5PTEG1O8PHBCB80FG3K6VRWGEHLAIR2LYGC66KLSOJN9FVJMYR5NUJN1G4ZVMIX2D3JB4HL4OIAOQL13ZYW1EOW0FDPI5GKE9ICNTYVXWBDW4KVAVPD9I7USQ1KLA052XYW8CU8P1ONVV17WEDLAQVW5ASKARC7XJFBGHV9E6NI90FZDKCXCGTPT3ZFDFACG99HRPQJIQE5SGYUWEDDDA1EES22Z05T51RQ0R1RWA5CBVI0FTP93QQIDX1N1O8ZRB7WJ9C8L1E1TW8JSV4049DTBDMS94KDANL7JX4YRBR3M8VKKQEN48ZQLDTXHFU72XQNL79OWIPCAUK21USZF9RSC5QM7LJ1BOSS1Q8I6DTO439NJWSCGABWMXJWHKBURQHTF23N9W1BW5A8E25JZE5BR3PRDWZRERL2LUF3O8Y6ZLLNI8C19LPBZHAWP5VA2K7LPB2LWTCXYVTP4OY4OKAM71R8S0ZLXHFPJ42HSFGGZ6X45U12JB5GROD5HZ5O1VWEVU5NV6NJNMWIENCUOHTU891E2U0AT0VAE8IDBUYOR1K1UGTC5M0HXD30WQVMJWB5VEX5GMTMDZBQPTKY6680KE4UP8IQ6EOH6BQFV4WVO4B</code></td><td>EMVYES or EMVNOT</td><td>5</td><td>TC-002476, TC-002477, TC-002487, TC-002490, TC-002690</td></tr><tr><td>44</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>JLTNVHRCM7RTYVNRY9NX5DZMTHDA1G2HVAF5ACB97KJXAO8HIE470VAKMG3DXUDO2NP5IRUZA1JNBYCXAWXP0Z1J3Y1T3LGUC7RJBIBDDKS6M2RZ13PTKECX6949273Q5OW7TPLLQY9LEKWHCGI52UPCMJFZBRPVN9NLB4BQJL4GWK48QDMTJ3ZCVN25VFY8SIRI22LVBVKA75ZGUMXKVY51OMZ20MN0T1ZL15KLFKFXXVVA965N35IZ82VQRQILWMYXDG7CP6XWAB1D87112WX18M9YC3UXCBJ8TKQVEII99DEMI6M1C5HG2H60F21ZKL07SDUAPVAZ59X99YNT1HD3LKVLAYOMRNKRRBYWIDTRVMH7XP6NU1PNTR5CZP5E8O5OM9IDPEXP4JQ0I13WHQEJ6R80KF2ZB53UXOOK736H1KH7NDGN7XFTHAWRZPRP36E0AY3B0O3FPG3KFMQJU5LILH3US53SYRSWCXA5C9MVIE8VIS8N6VMTVSP5K05L60RC9NOL3K3NPUQ2TYDAUB1SZ8ROEOXPINAY0UW1AFSEU5R1ZW2JS5XFVEZWKW2CYX0DGPDSFPJ1Z2A49M58GZXSMBLCETI2U64AO8YXMKRKONC8K2AYOPU019UKNEZE6X0TA2VRRC8HSD3C8OJXCA10L1W3HE63WKIQO18YER55828PM3NTXSPOC4IGEEGKA2JDZZ8OPBJ31U8HE2ZBK99XLRDXAV477JGN9ONYKC7ZXCBT1T6XBT5WES73E31483QQ1762X0HEBFRQ9P6KP0G7QA3KS8LIALIC1VDGEMEIPZ2VMAKSBQWD163BVV9YD2H2SDKYQN0ZZ57HC7AWF8GQVWFWGTH455PS6E007BZEBEPJUNSHRWD8K2TA6UN44FW4ILGEDXXHWPDILEIY61B445RJVJLH3G8F489AZ22Z5TH5ZMLTW91DI5YJYMUDYV6DEW979UGZCTHBVXAB2BEO</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002503</td></tr><tr><td>45</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>KOPTJVMB42BNNRGDAXHS7XYV01L9ZHXWRT8FHWRYBIYXJ4WLN6UA11IA399T4G7HVDK80M8MCPM31NPRFKCA2NM6JKO5PTHNR5OXOX3S2J6CH288LD5EHUFR63184UMKGPWF06KCZS17ZX780IA7ASSFH87EUSYB729G1G7VU9IWYZY6QUJ1RAYQAKCOEM4UAT37MVE4TTZSK6F76CUNGAC4M1X9TDNBL2Y7C1GULOG72GXT903IN0NWRNC1VXOASWTYUQRG03FOPWY0RW19LLBJP3HV0VBZL3AZOA35GI4A0VMOWY4V8OQC5UGWDB0ZISUNY0DSGIGVBZ088CZCJJEQMAAZF0H166GUGXH54LBAW424VLKBLHNL2OHMNG4G180BO3JLURZ9PRORY5HKZ6TA3G09AVZAIQ6YL2D8ZM2GD2QUBFQ6LQ80TWXUMN26P90BWAKPDTQTCOIUF8T1XPKTTTZ7FFWDPACI05RD5NVDWFXLG6JRAVYSQH9GCBJOP59C8X52YYIZYOE1PYEA0U12HXIZJBYIXJB5RYI3IJ08SVQ7B6TIAOLA647603YEH93HKF9G781MBKT85GXLIZQR0BGGYISKFDW9YTF8VCR87WNRJI90DR77CDE4QONG4MDZE68OK4DZ2240YTQPYEWYSEEGE52W1QT1RVG508UVA60NOYW9UA3NOAX9TADA17LPQXFMBO6CS3PSZARYABZ5YW5DHV5OFRQHH49Z4PMJJGINXQ08C4VFMZV91R8VEJB0OO704319R8NFGZM2XF4FJ2G45U6GZJHA3KXESW32YTV2AT34QNJO30X837C5BZ1ESNSZL53UYF3HS2VPRWO8RXVZIOYF24C91GZ69O4VW780T1L8ZJW8166XX994DHCES5T25C3KVPSHPAV78PSRAURP81YDQ3ZJ66A2B7IPHK404X9MHOTOX7GS6PAX9ES8VA3KBAZFTFFOBVNLPT20</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002571</td></tr><tr><td>46</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>KSIWA7EDR488KZGQ5C89QZVVGLOOWZ28Y0CT6283YDBDJJL74QS7786ETAC4WE0FUUFYG3ABTKVUAD0FNX3JRH1K6BEQ5OYMTC5LV2GYZGC94Q552BLJCCQVQY1WZLWLXLJ421UEKYZCI06QK3MN7DZ8K7D3WXBFKF2FCQA49QHLSOU8Q955VW9XJE7B88SIVIH3V3PP39RCTC4MUEYWK5QH97W0UGDRWXO81CTO3258F10PTEOLDD5HMKDJHIYPF5O6TH7IHONMOO6GYRWH8P3ECNX3E51SX38AYBD884AUNN6MQKJCTKBIKBDX1I65F8I8UJ9EOF445WLUGT7PVYBH5WHBM2DVD0S2O1EE33IDL7ZUDEYNFO9UCW1R4CA87JOT25OBSHRLDVUAR4AI2AFSXE4HWQP2KAI616IRTABHEPHS2IIK7ERLBBEV2BI1WE2PAXESRENVPUE5CP027ZRHWC1P7X7AATE6281PAMR7B7N52UKBA3LYNSMEXJ5T35H07YNG7GXOH0ZNQ9UTTVGDMM51FLRFK0J5TLV2Q9HAHOWV3BC5NDWPUALEU84VJNZXBTU7QV32IRU9KP6WPQYE9ZKM6AQXZWA7IVSCZ1PQIZDY8Q4LEWNIYLJ3KV4U1WSACUPVSNOCSQOAVQNVQ27RXW5N0O23I3GE4W9L1RRVFV4C2JNBAS6KA3MS7PSQMC1QRCNMBFRN8FUJD6PZ3DDC4NNWWC6H8NRB26ZZNUGUM4OTLQPYEN9UXP2UBW2RE36DSBDBR173L2DVMYIAX8VV186VA2LW5923MYXFKE677BCIWVO8DOMSDOLMD5DBEXU30Q9UNVP8UGIKTGWFYELKMDFZSXP5HTXS046JRL713GO8OUPVC2DWXBQJN7ASM4SQQLO40YYQ4RGQ2XGX8BWR1FN5IKKNM1PSCOD5EJ02AL2Q7VQVLE4OZLLECF4HA2DS339X1PYPAI6VRM8ICH34</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002156</td></tr><tr><td>47</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>M87PLZ7I50UPYCD507AAWS1LZRB2REOXZQ68MXQ8TMWL81M81C8BV28V6FV758H1NBJKLVATLP7IYSZ63ZA3VDJ31IP9BOQAMFSZDCBJBWJVBIS4SDN7M2BSM2XSRI1OJNMEOBP11B7EZGF0WBSH3KWB14MH3LMW84HM9G9RKCBH2YBAS9UW7MMEHXT5M6SOAF72RGW2ZL8BAHDSXS0UBAPISD8PN6YNBK9UHFVP38U21DBIW9101C6ZC6MGHAC76ELA06TZMFHV904CNXUSJKQ758YLII66DCXLCP6ZA95W051UL6HISAXF5OENHDLNEOUHQUGC04CVTSK616QQ8TAZKYDMXQXUIRXILDP4JVEWUEP834V4519CL8VW5ULKKZLODNWACWWVFA3IQBUZ9N6F17LAVAPBMJBOJGHKVREV3BW9P5O6KOFHHC2KGBKVWA8CCKRD2NMAI57OVAFYD50VBXG0TY4KK0UVEN49L6M7CBTUXWAHGIDDHUIC1BQWAW6E8UARSX20EHQM4RL8PKXBX5LY4YHQ1ZJ3ZDZ5ZN96MUKHW04AJVQLRS6YF0CA5TKG8IHFHLHLMDJEJWOHLBU0IZIEPRJSL7KINLH7M4TY7UOZCSLDBIFB25Q4XNOMLRREYKZFPRURTT5OL3OSAXIR193SIH1AI7531AI5A9605A4RQ5GYMAFY1KRJJ2RNDNHH7S54AGJSLED8AWFU4CNFXJV5H6A3QB4XKOI5CRB3THQNQ4MX1C07XLNWHA9FHFHVFITL05C5Z220KDZ16BA9CQI6OZ612NKQSPR9Z84HLOP7YV56Q3LM1HZ5AI5KVKNHN83JI0FOCGFWWLSDZ5HI4AO096GSLY8P35G8CV5ZP807IT7FO3K56KZKLS0MY271Y5SDXJQONS17PY1IOVFUWLAV8FAR074ADQMCOQE83UQ3HTKIT5VRPDFONNUXRSR1DLX5JHDWQNP86W4L0FBY</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002661</td></tr><tr><td>48</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>MDTOZJSNU56G1MD26TA8Z1GI2GCXBW67TCG3ZNO3PNLVVEIUH6160JUUKAK532LYKAMYNY4W7AF0H9PKYFOWU7D46U1XBOTUHPGLTVV7SSUAI6YCB0IAAZNBK3P8ILI8K3OVVXBJHW0LYBMYRKCTDHMU4KI6PCO26V16LABO8NDQUEF74IHV2USW62EZCPQTDEWPCWKGXCAF7O497U979PQ0B4R28E8T8A5X1APMJ6ZHHX20JGSPZP58LUOUAK19L4CUP3JMMFMDQH5CNCUMWISZ0WRBP9RDZ06Q06YN7OXGJZXL2TMYHY78UJSFQQU2QV8L15Q9KI2V88HC55FRB1LWJ1MP20RV9VKUG3V399DP4CF0RSA8J9ML1LRAWDAH7YTWFF0AAII0MJJK9NKZPBS8A42GJ89SQVNHXDXETKZUB3R1H4IN0EF7XFCMW8XX70C08KAV7MDAB6HO62OL98GBS3R3JM8HMOYL342QZOZ6QWIG03M4NO3NKR1E1UK4V25RYUMWFBZ0NT6GZ14ALO4BS2OETMQI57DSLV7DR9BW0JYJTM9SAUDO7UC1YIC3N5DE1TEFZIMTGG6LISRU7B3Y66OAJAU6SK1ACGMHG1NVN7HIXWI7JTZ651OE9ZWWQSKBAGKXOD1C8C7ZJCSQPQTVWYOOW55ALHJLQ7E6ZR76WBP5HJ6IRKU7UQ8SRAMHN0R55UZEKFH59PT8E429HV73B2IZ16Z2GVSWVGN6RFFYPQNGUDZ2ED8P863Y54TAV1JYTVIY1V7ZDB9YD5R4331WAYOV55JEH2QTM80Z68NK9H9D92G42IEM1AZSUA8Q6M3N2TJ1YGQM9QS01F1HPDCSI4MTFXQDFI6WL74HMMSF7JFQN55EJKHW6MP07TB8HGABYTZ5FYB2NDN9ZGZW0NXRTHCT7S37CXDY5LX0X25P8SIR8HL044J46EF6KWXZ0E49LUG6DSE2R953ITUSK78F</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002196</td></tr><tr><td>49</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>MGXJ289OSCRV9JJ8OYA0G9LWARXEWDOJ6GY5MVGELSHM0E8EICU9X4P0OXY9WBMUB5YLRV21Z8ASL1HL3L1AZON130RE43UL209GZ9GRMP86KMTOVXCK5JZ3RXSBHXAIVICJAZA9JMXPHDGLZV5ATMCAFYVDJ527KHO6DNVFRSMF8H1MS8N5Y8QTP2XPHUJHDB1ILJMLI7D8LBUII7OEH18OZHU3YYLT7UVOE9G7E62BPVOQ4QT29AKEC9TZWXJDANA6I3NP1PQOKP9BP6ITR54AL65ZS7CTSSDLANAD1J2MABE805DD3UTY12K9HPFLQ8XX488429MWJFQ3IW1ERH8DJPCC4O576CX1OCVRR3BOQQY7H4GGS7317EAZSLTBVSDPK3CK4CJ6G2OWCKNAK5F4UY5WEZMG7416DIHBDWFI9L3IO6PP1FV8RBYQWFVGC7JZT74YEH8KLZKJU82NZZ6DUKFZSGPQ03XRZNJF1AD200H1O1YBSAPZWALBYW19LKUG4OR0IC8SVJD6H4NVZ3QXD13AHX7WLMB6JW4522CLOIJQBSYBO136X04BWGNDYA7G0L1DGKTATGF97CIF4DOK6RYKF2CQUJTOHKCJRXYIKY7NH67XWL2ZVPRV2GSVDNH4R4MTVNZ03I1B24FSBQ5AZPB7RJQRUWTYMXK6BAHX21JPUYBT40D99YBPNIMVM3H3JMXY60BXIFID0IDQXECIC01D23LPV8O6HI5ZXO5JPKVF0TF7DT7B87OQ9T0FDBWJ3FX7DGUI6B08RXWL6NEPEBI7G6MY324O482538J0XONW2QY3CUPFBRC64ORQ476KLP7LX7GYWHC56ANQPQZNSF3ZRH88SE9935XQ5TCO3F57FHZ8TSV0GMQX48OGKGWCBFIIZ4X4K3KMNN6QIJFWVZ06CSCJEWX47M6ORZRARHFALG4KUODTBX5ACIX9IXFA8ZV13P919VJYE4T0CLJV</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002197</td></tr><tr><td>50</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>MWQM544AZVP6498TA0RBD0DDLAWD2J797715PFB2HIIQN8I4DEE5N2T8G5UN0DGI1ZUMJEFZRF9BCHPU68R1WS23RMCQDYWTZRJ2AQB3BTB9AFMKCBEGE8SIIRV7TVONZP7H9256C0OF7IUUGJDJ6BPWU4AO2MX3OZHW8HEFEIFCULNB82VJAMETDM8JVSGXWVYXS6RUQC03CXROC6Y8DHRMC328DW5UBPD7HAGJRS127EED7B6R2ZOVX1VDXYH7ZRK5EK1U3LC6AJC99R212DT6TDHENLWO8E4GN3F57SVQBUC9DMPTHYFMZM03M8GSEVBN2QKH2OBCW1RHJJ3EK20ACQ30ZJBIEM1FCKNXTDEPBQK8AIU9BOPS3T6MC9DMUGYP5JBX3VERGPZ45PYFX89VJOR6TM0X0B5A2A635EIBWNANGFN879NB0WKSN8LTHH1TCOSTF2MUVJ5HQS16HBO463XARMHHQB6QYWIQIZU2SE1ICU6K6LK1QL6EL126J9O6NHWD8ZEOXB6EFCT45E0O351T818MGHECLYB8KH2RH08LW5H6MGY49LEVY7QHFFQ4ZKP4W1M3FQR1SA0FDLSXK2I8H0QLUE9PL1G3VLT3NF30UWDGDBVZ1YNJM8TPZKHEIYYC46SK1FA3VR3BVAJVQYDV2NF33ONTTDBROR3SNDXG5SO0XDTQW612VEA2KPYMHDI0HDIOUTMV6EBG5PU3DM1ERPUVHICCXQY9X878CDDJTQIBNUF2VVD97MT1XCN0VMR5A7BXCKA0R3V973L3A7JV2AWUQ5GZPMG1WSYEL66LC3AHSSXA3U891VNDV2AUSGQ33RC4AXFHGL4XNHNVV6IFPKIB8BVA1E49KOPXPJVZKK3EKLQDO7TDYIBDASA3WAUO3XD3CIV5MPJ4KEIQHEV2HW5US63XL07OYDAODS5E0YQD03XA57QPG2O36YZZU49OI8YCTTNE1W9C6TPV</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002484</td></tr><tr><td>51</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>N10FMJ70N1Z29TOYOPE0F4XDTOFMX3FLNJAJYXN99V4JHFUHSRCN4V4L3RULMT8RMY1CK72NWQV5HITK63Z7ZK5YOQC8S9CT4D7DJMQNFEPHXS6CXDISEWEI1ANKQJ6B7541UTLQ88N6CF2ZDKUE7Z34V9WQM98NERH86KFLFOMFO978J7MIL7YJ1JL3OMU4TWQWOIYYJZQZXTVSQDDN4745T4KXQ0JOJ8D7BB9TWQM7C76HGZDLQGJYE283QMC4GJV5OD1JC4TWO622ZBZGIHB8YQQY4I1KLNQNDH8653W1HVC4AAVJ47DFIBJM8YWWJBSV74FTYDK1L57VITT17FUWQ8SMB8BTZX1EYPJWG4D6XZCGQ0243KJUSC213KG19CYMLUXZME6SQSPOM1NQHQ8BQW9AX21D45HD8TE0F4E827NU5R3S332AEWO2WAMZ6AWCIWX7VMV2CVUEDNW5DW3S4HL5JAOK9O5E2AW5MXHI5FAZYOL7WVPVKD33P162OO9MTKGZDVPGOIVMGQUWFINZUSH0XCDPCZ92HR92UYTRL11J2BRJC39RTQG138ETZSGQ327ZX9QD2NU2IDFQVBUDR332C68UHXMKLJ12OK43GH3NHH20AG8QSA49PPDAP5QW33WWHTYB2DRQER5LPV0PBHF4TIYBR7J1JLLJBDX6J4I7KVKDCQ4LKWX681GEIIH89NTSCWXIXRB9VSXB1RFECHK0SNYA924FWRASUEOVE0N95KMTFB2D52OMKMSIOE23BGNF4DSGTVGDRGTHVW0YQQ6OUWFFSOKPJH1FDBD226H6Y790Q7L9VL5ZNEAMRFAE6Q4SEBLBB2SJQE63J0YZM5PQCP0ET21UIBRWT01YO5IZ85UZU1LPQNTDNCX8DEQCMIQG00MK6ZIDBY2QWAIJJC30IUBALCNE9IC9T3PQZT4LJIX7N8DL4LLB36ULODY7CF6KQ89BASMSB3HFBYVG</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002564</td></tr><tr><td>52</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>OOO9IEXPCSNZTJ1AJGLPDNPJ6RKS4FDEI5LWZL4HG3WR1IDB5KQ634Z1VG9H53KVV0KN8CZ9DP7JRBKRACPH92AIBSHRV9APOUBMXSW1H9KO4YO6IIT90K9WI3L82TN99YG8023QO6MVCLL21I15LEWC5E3RV75KJYCSQ8P8SJA2T6Y8Q99K6EYY6VAWTQOH8U95WMLFQ6NOGSASSPE6L91GJ8ZO0EFFJ61PJQSIVTX62MFQQB8EDLQXRPNMPAKFOM439J6FKEU771WE1UNTWVMXZS8IXZIMJGCBO9PIVB1P625T7T6MB5WX74WX4OJUQY6X2ALT7PVQP5WQEUKQLCKNREO9NASPM5PV8HTPENP56C45NLNYSRTG81E9S0V9E1MG3W0G5T9KZYRDOSQP5E6545HLA588RSTHUU1J2YUAS00BB6WAJAAF91CK9UITGBZDIX2ARMMAJ0GZYGZRTRV0I929M0HHUTSLPSYMGFT3HTM5A3N0SCNFIIKIMJK1XGZU5FPVQ4XSSCAV5VKK73U4MB39JB34I0CW717BWPSVA0MJLC6X64STC18FL1AL3TIQ2XJA34N09CA04S4BI5WH7SLY8F2YHXQ8PJRDNU1IF8MB7W8CCPQC9NVS9SAB3BU18XAFLLDKPSY9TXHIP5W18TXA84QSBYLUQXWW683JPK5XQ9JPW6IV8SWOOIVG9720986H36NY1TAA5D5YMXFYMX2MG5HS4Y35IIJP8JUGK2269VH9FUWGZ8M0NUU37AO6WYZGS7I2TSIVAK31B92316767O0GT8GBXSLF466YL3HJJSGT8MPULPDWSL2Y4HFPO44ALW8K7D0IR24EPJQ15LDTKLF0U65NRC8DVPLTCL67AKTQ1NAD7Z45C4ZTLJGXVH5BOZS26SFAX2EKAWIZRCMIWCF9PFTWN9P9OECYCGQO0VU3MZ6HBZNY56PSKD8D4LT2JDFTXZ9KEL3A6EM1</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002200</td></tr><tr><td>53</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>OSS6UVE5P8ZEWP6X803FWGAUAEEG1LAK5YCGQWAMM2KY4VBL6PMC7R6LPN98ZRDWXEWACYQ8CX3QDBTAS3REXPWFZO12O1X37X5TJF28JMM8J5Y5R1A34XQX3AB37CVFDEUE4LWDI74O530ZYIW4OT96DBJN4ECAFYA5MV6LENCH40UXH4XOYH1K7FE41WB2LD86IIE2EM3H1OZJPT7AYHKOGT23WOLIHW3OOCDR71VDONADTD63KYQ4NEFUDZJUHYPRHZOP6VCX38B1K8HA0T8JMT752BGACQ1EJUXSUBVQT5PBI31KKSMVTC0LUZ6OT8L6G5J5SE59UV1RY58OJ890QWGQLCLYKAQJN9AVD2MN2PNK5S2RU7NEUW5FXJ6AE6MFE858CN9GM5NPZXGUBU1MJY02SV9HKXVC2NQHAOFI3UMV99BCQKBO6V87KZUM8HSS3TY137KC3V7JS5MHVP4JZ8SH0AEGHZZY8QX2WW98TNDGSNISLKS3DCILCVMO97PMJ9SZFQ1TEJUQ2GE4439GKBQS4UVYEFU1EX8HCT9GSA6MLQ3BB2E45X6I84DZZ5A3DDTYE9TDX1AZSIQW8WMGGHR29Q3C2PT17F68LV7WVA6HK2RYTUJBISU4KW5DZNFQITTX2Q1IPNZ3QZ8G90BM9NYKRYYO8I1NWBG9MLGJ9DG85IKIO02WU9EV199SST7JVL12QPR6AUALY2HY046F9QNCZCAZXUTOL515W2WQDM87EURQMR9K0MB0KHW3X7B16I8LQYZ879CX2XDSUDZULGEBYE9OD33Q2ZWI93WBS0J4KFMXFIZH0LV88Q73GA5ZXK7ACNX31LIX7XKKL5CF6KNX3ABJJN5UK36JFTKZ5RSBZGHDGZWSMDBKB1XHTK6XVM8L4JCSVVJYF8EOPZ8ZCFOJD5EALRPJ0O7L6GRXZBON5SD7JHRWAICVLKJZCCTPCN8N99WCS5BZFIBEPPQT</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002652</td></tr><tr><td>54</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>P1IOBFRBQI97FL88KNQOM9KLQDG0HDIG0GEU6OFOD3LUULT1Z4JU4BQTALBZGT0ICKCG2HMJL43ZILL7QMBF7HW3Z7PXN1CFBS3MLN3IIH8F89CGD4O7C2C2534M9A1SEHMRLTRGA6OSSWLJPOLJ4I4J3MQCNW0J2NSPO8667DS5HMKUX3BE7OPWN90BMFGKZB9J7I4X2ZHAPERBBJVVIN77RJS4HJKK6YSUZ3IBFYYNDFWFHJ3BISDX6MDO74OX3G7PIKTACNKBH36CU9N4W2A08RZRQKBTIWS5PTXJ20K504EDNPTECKLVGW3UMR7TCTAZNB8U4I88KJGEMJLTQ31FKKWFE5EZW2UWSPOZQMIF5YHO2POBF5XQMKJQY7K5XS18UUZE8EW0QDTCHAFG43ER9SJA1B1DVQ06ZNWTUU85QRFTQF8Z2YY614JY07CZBPSBL16N4Y4C0COQ8RYGMUWL92GWL06C88AVJTM4DZHW7NZ5DZ7586VAWGOLC8B4OMBWOQPE7AAJZ9KZCY1CCTDAX0TUNRN0TOMHNH4U0RKJLW7161S2J2BYXLS0BWIBT7T9BI4CPHMK0X9PX3EPCL4QCZ8O05IHJQXHMJDC3ES1VQ6T51H2A1VEAPHT16BUV5AGV0ZDTWCVNB86JSEJM2FQ8GH4ZIH3TMP91D1SGV2M0GGR5ZJSSHD1RCGZPOZSKPR3GLMHG73DDTKGWEJTWKC7WKV00REJEUVLEAIGY5YY0KAO4UDD4S6B5CVXKDYXQELL3GBAE1D20Q6J9A14SY1IA8HWLV3VC72X4UB5FIWNF8NLC9Q8WF7KUJDH3MNKQA7RDA2U2M5RGWEMME69C6V8UNV98HUEVS4JVPGZ0HRCTHHZMD02DUV1NQG2SITP4H90R87V0IOQTNW5Y7G6GF1SSUKWFH3R87LOAKAGNW0FQOKQXXGWHN9W4CCRJF4M88AP1V1HT2PO0WLMOMJV4QST</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002155</td></tr><tr><td>55</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>P21AWDY918N0LLDJRPA08RG9EBJ9FYFVT18H61PZ4DA1QIJY97W19AV379P1BPEJG87QV9EDHX286QU60H6E3FTK9DMH8FIGK4R31XFDKKUEI3XLGYWD4W5TGGDE1Z6389DLMCEI983FE1G7NNJB1B4LQG5ZUVA03IC4ZB88478FJ0H7X0JJEQ8B6ZZZQ8FU43VJS841VZG6Q0D5PE3AGRWTEYS8UCG5VSEMM0B9POK6TT0ODKOC55Y7W489MAW8DXHVN52ACCEK3LS2AGT6W3L3EXL5YWLB9A6JR3RGYTLN2PUSKEEXCW9XFGH7TCDC4H4UB7B5IENKWFBCLMIQ77Q6MQZZ3VWMCJ1AW4NNE58QOLXH9212TQR5IM6FSFA608R1BCEFCFZJQCTMZZPBG1HJ2VR6GM84S0ADUT48MNAUAS02DTZ5H6VB1HTTKMYDIKYDX3F5E2C7XVIRL9BP8G7M3AH25YY67A9A8FJ4ON4F0UO8ASF8FNFO835R6K9O7MOBJT3VINGUEVQ2WCSR8ZUKTLKDFKTA3POXAKIN3HQC916JASQ7SN18MEE5DYSAV4ZJVSYF65029WRXMX3VPPUAHZTR3FXM3KES9378YME6CEMYBH97OCEQ9LNK94MXTTC34V9RD6AD5WB4DTMRFKOJZ0K3VUTB61HT27Z6GMFVDPM617RLY4BR1Y2AC5LAG51AJCTZW6ED7CV1PP99A34JJB020I79RV6DV6ULRWMUE378G0MYKSO6K1TOY08KZ39G4O80AXSL4BCNIR21F61GSMENKVFBPO4BF18C6M43AXSGWG3NSLGIQ3T6NB5ZQOU44U9K61QM7GRDYD7DLMHYPE8CHIR5I0PK4760PCIFI1ZVHZSM1MKB4YG2JFYTLWNO4KXMODD1ICOWVI6XQIPA7BMT4KWLEAF2G7MA82BA2YZZWER0YPJ3PBUFM5RDKESBECUFHKMS427FH2BWYVT4</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002199</td></tr><tr><td>56</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>P8QLKAH4N4FJ8U6W6DY9II8ML848NG1BM8UKXCRU7HJFW84SH7PZ8VWKO36ZABSIGKHW7WR3KTL1EPN1IMW2R17VZKC7I7WMZT278ITBQGAL37WQPDUOXEHBD9HHMHK98VZYI9RK61HO0MBIERER81H4RPH1GK780562XL2BKPOFMX26RLY3HOYCSYGFN9F3HSL0LO89WBSX8LWXDSKWFGKNQX8L743L4SIR9DMW5SIN69DIIK5NODXFU2UJOWVR83LADCB9HH3UZGKYDJX2VNQKHF2J187P8W6NF1PB5055901CBH3CEL3ZKFNHATUN3AAPHLDU1IG5AA2LQL8XIE66VO6A5MCUL382DMCJGXUO1T7GLWDLARCU520Z2A4GMZS94VMDJEFLYRVJ2VUC6J95NT8OPYAQF43ODDH1QDAWR5UDCLA2SG4UQA7U66U6VBYVNVVADIMH15BSFBLFO2LACXR0LEG4TMA44ESUL0HY9N694W2WS09RAY0YWKAFIWL1YVP7US2BIBMXS560DIS77GK3FHEBQE362PLWXTBDQQNOKAGWDINW1WCAG96Z793K43LHXZ4TDLMATHPDKXMXUL9FLK45DTYMPS2C4VZGI3CHJX09Z9J67JSJ2EZ0RUKBH39ZNIVJFPSHCOP2XXYKQZLPTXR8KOLRBMXWX3XRD6EQ0TENNDQXP10J5ZM2VDPRSH1XEQGP37F3AL0K6KDD9WVZ548O2454AS1BMH5G6Y4WOXJ5XOFO3BRUZDICMAPIJRJ1RH2XDWT8LY4J66S8C19EAUT0I89JS2MZTGHPQDW8HB5SECA9L55CK2HK9J8ORH36XD50B64VHY26C5FM903H8PN550UH1RYGN1C7J0K92R5WJNMFPAIXGQQER2NDAZLRIBMOB5V9J8D1V23JE7UZXZ3N7N9ATY06769AV4X5SYE4PDG7GKOTK2GEA9GL6I620P1BBGDOU7BQJ8OB</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002478</td></tr><tr><td>57</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>PSZ8AZYA7DIZG19QGXZLO9PEE3MUNF516F8IW8O85A2VDABYPURI4E2V30JGR511BJUXEKEH0TJFNRZPIPBWWQC3YRHMGM089UY9WR2EDI2WDS4YZ093EFC7A7667NWMU4TWBM97EAJQRJOM4AY68M6J61FT2N86MZ6C7LIPCDW1DQA9J0EWT57SY7Y9R6SHLXWMGGHNZ5K0PD9UPVLAM0A4P253CUOVEY8UUT29K7GJNI7SXQFMK6HPXYEU5YTUF8WOIQ7BPH2NJDX95OGEZWZV4GZWAHYVX9XFTWUEHTQCSU00PPGF7OMXMQEYNWLTPNBN2TN9Q31AM0B7WF6IFMTCLY9BCQ3TBDZFWOD2II83ALI9SJ86NA0TH3E8IHHRPWK63SYH32BFF546E49DLYHOKODTDE61JTSY1NMUDOUPXVAAT509BCPA32LUP2M3NYJRSPM8214FJYFRYDZY5HHPCLNEUQLXZYDF4P62ESQ3YM5MS1Y9U2IU54KGS2DVOHB8YPCZ0ZLBAKB7SNIE0M6RLJQXNN2I5O7FK4ZS4AOL8GHLT5K0JG0AGG49D77JVC0FLNVI5GKT7VV56PGA76HOBX1TZDMREI5GV5WLFYHA2A5G688T0R842K4JC7T05GOFY2E15A7147LQCQ1SZKS3GVVMI8806ITV5277EDBSBTJH5WQO2DA18E1DWPM4SHC7R1ZPZXIIQMTBVA41YDZDSTYKOB8G6F0YLD3SKFNRJ8454RM398J4F81EB011I88EQEC9M6U053WO24XRY3MUUJR17UEIMXUUP607AYVMU8JFBJ2ST2NPORHDG0WIFT4K5AOI6JFU5DJQDEU4U9OWUX9FDEMK4TL20KQ5IM5VBAFO6MHVBXU8AV3EX82IC1COFGOKKF9K9MP42BYOJ61M254WFDNTKXY9UT34EWGQB7K9YDC4FD3H062XA1QSTG2VUW1EZ8DER80CSMV29TZ2</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002501</td></tr><tr><td>58</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>Q247KP44XJID29BL2GG7LV5V2JKMFCDUUZET01LHVP0VXCITI2WZ957KL9BGB8X71I50B4N8KV2YAYVJ0WW95FFO24K5DPHFONI2R8F0NBMJG9X8SZ6XLPHQ6RMVHQI9FJS10V25SIYXCYVW7E61CLPRNXZ0PDMXX0C8AHLRYC3GLVVG1JJDFSGYYQ70TDZ7PR2DJZYDM8VA4YCGYZY3NH0UPKTUCO98N99FC8IBSIW23BSHE6VIFYFO0G3K0ARLAEBTRVV75HDA5JZVPPLBUVFSUHZXV5U8EU5STNPY218Z5QY658VX765UH9GS2E9K1N9ZNDG016A2AI0MX1JWGXM4MMB6QEMWBFWAHWDJJJLAYRFFY51GZ3TLPX3XYXAZEFNDP03X6URAXHOC6BJJ99OZ5V5LVP16293U3IBPSBZB857RQ93KRJBQ214USOEK11WJCOLXTJEZSGD5W2V2LZ5REQOKI2WQCUPVYJ8439W2YZ3HICH157QBI3HFRCYG9J4Z6G17DDAWDGTX59A72XE61P8P5T2VU648ZLYTZENQBTI1I0EE8Z82NP0EE2L2CBMT5JFJTSHX5DOUYB6JD8GYX43OIK0O2Q2V8QPRZZQLTR36VNPTOW22ZK25968Z5IYETQ63QOY67QT815I8TB8GO4VJ6IEIW6D7OIBTYLT5XDDJHAFMK3S6DHEKLA7BICKXMJ3K4C49M7KPJCNMB9OHAH3H7ILDMJKSJGQGMBDXU181KF3VPDH3DWJE3SWHCDTJ4KGF5YEGTY6QFTT8UAQOUYQB17ABFVAUWI03DKZK07CC1T4JHGZJTSES9P7EO3VR0EQ5S04IW6MCZPXFGUY8VC5IHLZVT53U67VNRLET4OUBCIM2QJEUCSZMFWXNZWTH3W9OCBNU5HVVMHX099PHEIHUFW3M73LBF3HR3DDBE0XC9H01OKT3BMTUTVMK1NJO3F106VPI8EQN8G580EVT</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002198</td></tr><tr><td>59</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>Q6X067MKPZJQ2HP724DFVLS1IH7VHQ5AZ9Q2NRQL14WCAO0K4VPHEJCH1P1JAGT39R8E8OXVKGRGJ7FSDX9SAIMI7ZDC37QZA9PDJCN8FGBM4LRXZ6ODTMVYFM0A1J9PWWY7UKKAPNL0TXEQ73KL9WEASJKJD4V34JF8ZEYEKY6MIYTSMDS46D9QMRRTK7LJMCMJ0B26EZ0ZH6DY9KQNOTR3NI3UZ0DIPTP4TSMQZ0Z8P2ZZBRCRDITZWY2HSBHN4EINXWDSQ1ZQS63V6R9ZQ3NJXFAFGQMPODKH3ZIR5IYCPK4IVH9471I6GX3PGYJ6YGSLF0IRZ9OS7F9GGSIFZEJOPLJDU0ZMT1FS35ODZNG8M4RGNKWTD400CF1T5O7PG37FW840SW6FS22E9CQJEBOJ4L67XLERY6GIPYV4L82HPQBGCY1BNLOUGN22K5O4LJQ2QSA4P0ZL7T4Y9LE53481OCU29DBVNH8FLHMYXXXQ9XO56SPSU6GTACN4FNC4SYY6Y5YLNOL01UUGN2PXF9J4LKO8F9LK8197AS9LXQR0NBA3HY1AJRK8Y7ZUDDZ2D9OM2KWJTEWG2FUFTS58UZIXY6B5N5Y9SMASADHZVYIXVOHZK5BWNE8BJTN0U58WLLDSW34KUU11WXOCE9CQ5MFL5BL0AY90HQEJIWDLJTRNQPDZWBC7LNC3GAOB5IRJPUCEX9E2O02VDHD62NKSN1M2PX6F40XP0NJUNPJB7KRFL9QU4257A2PEAZT2RGFWUH41M01NYE8NL4TNWFX6C0YXY6512UF1DV2QIJRYNDXIQQWEO72Q82WEWFRBLKBWFOA1Q6MZR7AWENBGMJV21J3BUFS6BOZH4KUJD0H6MG6HJWY9OWNHJ76HB9LQAVEMHN107V556359M88CG8MBPM2TPYAW6IVQVUSVD2FBMXN270CATVAIMD6MGC4US2HIK7BV78XILS0KD98UOFP7TCNA</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002682</td></tr><tr><td>60</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>QFBOA61FR1G1DCW2AMSCJVPF4MKNRXEV8DOGHU31N32YMV8LF12DZVAMCF4H8VOLDTSPW9FW17KXEHUDDBP5A6WAC0VM3CLH9WJFIN332IVBTOSMVBN0L61SBBKQ1KFHHAY9SDX18JLHDAUJACJ6Z14YYO5PC0KQQWP967SFKMZCHZ3QG621ZXFG97IWB96W4WJLVNJHRWAYRXOSVEIN0PN5EQHNRF4XHVR2W8VBQQ4PZIBVAXX9FHBV9T9L5VWB52VAATJ2NV3V5SEJRF0KSIMT5FS1D6PNX1KZJEMZT7LCH5MZDL90EA2CDWGHUC05W4ON24W0SBEFD75208DFVLSGA6L7F27SFDXD5HWMW0FR8CLUD8KT86B5RQEFPI3F8Z0Q6HAVNTZKY7GPASSIWGQKK1X2LHVJ857K72F50O212K4XXAAP8ZH10RGOZI3T8DRWX9PVG7CK86YEGRC4YG57MMR3P70ABI6XO5DKOIG9QQNQWNWG0VUMUX9CKNKEIH7UVYASPH5X4DX1XQ88FBUVKIABL2SP65BSRLPSW6X9LG2WFA0TO4SFM1ZJ1DJ3ZY3E91TZNDBTMWC0UYTFBJ1V844VOVT9HNRDD3QD1UVT1JZQGGLDBHHXYDAFWLR7O7GUNV2MRFGQW690RNMY4Y2LIDJI4TXAA2NZKQ5BDV9OUEDO8OGHX07660UY7QZCCE1BFM29H2HCE6EXSAB6YFS0T3DPVOZFSKCD7EIIJMJERZ6YF7OTXOBSHBYH41IO0CXF7VMV92Q4472EN772OS7UPEAARBWX27YUV9TC3GIFZIYVSCAMKM146A9Z0LOA5A1HPMFJHEAIBJT0FX90Z0663LYD96BPFNCMC38FDYMTSJ339BZU6B3N68X7C0KKX40LXQQEY9CZTKP7L2DHWKJ8EQ2FB4JS9MEC13V4UDNMDD7ENVTWAHQ2TASMZBDKGZTSFI0Q1W2C4DPIJLWXIK10</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002483</td></tr><tr><td>61</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>QW4YAZP2G58QXJ027CQOM0YC1A7CMTPT425OEBG77XWGPMFJ58F5UAKMADU8Q0YDDCT446492HC1K611I9LHNIBWF030MJ26H6INA3919HRM5EJCTIUUJJ1IK4MHLUS4RU2FT5UWAPO41YSP0HZLGFLZRAA131GFOMI0FZGB1CGBF1MZSBIDFPDP5AD3YMYPUXBAJ7I9JO6JG51UL1IBGANFV64AY5KKU29JRBLA766CCCPUBMQ9V92D7JELSK701ACUD17OP3XG83XU7YB0LWFO65NCDPIONUGB6D5DAJ5S6WMZJPA4YDXSZ9KKXF5BN0PFDEXJUBW5DZHMSVWEAAUSLN5GO0B4WWFLKWH4S76EMIDHOOZANPUYZO5E2S5GP8PNH8SPJUV76XWPJH0AHEO9U24XTT9MK3WBP3NMOFC6C2370FIMV03WWLDFHP2EM2OZF0IZVBT9VOZAU68DDZPL5CHWXK530X3S0IU3QZS6H5NXAAFSMG4PO5IIBYCTS96OH3EG5V3DICYT1UPBNU06JWJ4G87P6B3EOM88DUL3X53AB4PQTXR6LDFPXRT4U9OYO5BJI3EZ8MGPGPYQEZ9OGBZ89ZKU63HFEDPNYTVAPXWWR523CB7X2G3E8LM1FUCYKIB0ZWARNDU0D7SSUXCC1C8VXFDDEHT82KU58SWZONCWMKTTBP6I3ZT8LOEUJNLAODLZ3DC0FRPOZW6ZLKWB409GGKB27MCUYCBCLT8HQYCSURTF29Q51H1CXH9Y0KL6PWQW615C9KW6LFXQGYHSWS2M955N1UFDNPGWV4G6WR5RTXUMCLQBYA7EL78VMBE9FF71F0WNZYCFICTU870S9LYTRXC8LLQ91BVRL5QCSU8WOH38RKBDO80QWYD1AZPAWEX2ITBRJFZKKZ72EDRYJ6SMGZ3RJQRRS24T0IVU03NL30VC3HYMXTVBQ50FMHZFFOJ8YM20AOU8AEN73XIC</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002693</td></tr><tr><td>62</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>RVUSP2R8J60YSHTPUT2GF5IVT4WZ41DXM6L84DEWQIIQ9KW52YZMWQGJOB1II8TLW9MHDL5P5NLKIEZ2LJUJNQA8V3SY1SYLN7G8DITR6KPHNROQX4BOI6CKS9XSOKTN1YT57NA7C6XXS3YEPGV3MDZWG2KJ2IC5D5KUDUNRQKLU26RQ1FLSWD9SDMMTDSWVTF8NG792URNHUQNGD2HMSCZYOTCYFILE9GQOX0E5Q8K8NKUMHPOPE7TYZX2YRRCDYUMPV8G0SKLLMK595KDXR6N7D4U7S0M9M7Z63EH6BXBJM5RQ5SA7Q400ZXZRJ820LMDX8NTVQOWGCGMSAMSEBSQBW4KXXG732GD3L30OS4FZ3R40E94D1LIL9IDBHA0DQ7GHMDT13N48647T28NCLA1OWNCOJ9GEMWXS6URJXENYUPU1CHPO70D4GL00Z460EET7F8I9QLFL15FUJRS8G0327KW2ENO22FCRREWZ2UQC5J8W0DKP5CMYF2XTX6CW1AB38A0G2R69473EF1MSYWV4HT6XTWJRSMJZNL83JFKO6TFN193GRJI7TJRYPGH9XV4I07K3V1HHM57VE66C7R7EJ7CHYG86GBZCBMXSUR0QJE8BLFBJUR2WTRCX91UVQEZB1Y51ESBB4PVHYVAR5SSWIEONNMJAR3YH4X9RYM08IYQL8DLNZDRUBDJM8RFAR5IQ5RP4230P28JCNXIINV8LJB0XBCFM2JOY3HHAG0SBL43KRNI6EQY2WNJ6VP8NSIUDK2QL1KJIV9C7AC1R5P6ML16W0N17691ULTPLDOWTX90VNDNCBJ6YPEPFJGUJQGYNLB90MWDTY6KU39O4J4AJV8U4ZJY5E02NQ9U4IS9ROA7YRXJMR0MIGWCUWAV39WO7XAXW4V4C1EVW9G4BYY8ZYB7KHYFG0P7YNPJT0LBN1CY7399R2XXQ6XI7MTM2D828KCATVWN0V1AGZEH4POMA</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002205</td></tr><tr><td>63</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>RYLJ3PYVQXO1LA4BTNGZ57ZVE7EFA0SE30RQDCUDPJQD7WHXXI5VCWZDCDH2IRCMXIAGSILNVC5GZ1GZX081NEZ7RQQHPQCM3NR9ZDACFXKDD53Y1XCQBWN5BNX7CFKTN1976OXDIS2Y8Z2XPVYO5YVZWQZEE06SZL408UCL60WV8VZH3UDTK73JU2HOAFHW7SW0WE9AWF7LXRZL2IPWIU81F6KYDRD5KDG5WF4XP9BM2TRDUAC0R5DMVX06QEQKX1IC4L2GHOMJGFR6SJRM0DCUY53SBWLD0K8U1FRMIKLW28KJELJSAWZW11VBYO13UNA5BVON2XHHTCWUYJDW7WIH42UKY03ZVTKNVECPONZH1XA9KFFRGM2RL7U7BQ0I4GHMEP82GVRAWPH0WCID8BGWNOI8HFIPCFNFN7PIMQTGJCA8XVSXBVYRLRR9SGFBRNBQ89ZV3ZK6TFT9FDWDOE360UDK86AP1O4WMGBOHAV1OS019CKFRZNI19U5VIVBMS32T0ZBN3J7ZQ3700ZL907QJ66FKVT0EGKZG6V4O244L2L1VC7ROA6RO11FW39OF1SQHSZ07IUH60PK2WS2N7IECZA5LPDGEOFVN010PIKLKRWVKV5T0MCZFPK8W8E0V6RG6Q0OP9ZAS76JO4LSH7QF6JE245AFG9BMH8D6DIVNC2BX9U8128XCFDKMSPDZTMSGLNTKE1IIZKMCCYE8X1CL7HL5HFBJQAMB3G18HCC8JZQXXUC3DCU1K9HNDSGOAFWJHOB7QSGTN8DQJFN4PL5YU9Q5UU9KN833UG6JSO05WC0J3PD9PEYTM8XN0HL8KAWE60R9OXBHJR1RHYVA9C044FA4ADCKQJSDN5B9XQ5F1O29HHW2DK7LJ3FHNOZO1JEIHTCHV01U4N54ENMXT8ATQWAM1OTC68106WDS8P9AOHR6WRZ77KV2K1IUK7E29ORRBDQN3MWKAOFYP9GS9YD3</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002200 (step 2)</td></tr><tr><td>64</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ</code></td><td>EMVYES or EMVNOT</td><td>23</td><td>TC-002121, TC-002123, TC-002124, TC-002125, TC-002126, TC-002128, TC-002129, TC-002130, TC-002131, TC-002138, TC-002139, TC-002140, TC-002141, TC-002142, TC-002143, TC-002144, TC-002145, TC-002149, TC-002163, TC-002164, TC-002165, TC-002689, TC-002691</td></tr><tr><td>65</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>SZMWY4VX0DK09GX18A7LS6DEP2JAMLG7XJABRM1VL51AJNLFG45A9PZG0WKH4KNT7PCH75601JM48S08AVE9BDUDPICIDXK2ME02WKNU52BR7KWZA4QJ65Z8KE4X7E1LN2N80P2613QK5T4MV5E1RZY7G2J6SGPLLQO617UTAOSWULI6K7HIB6MNZNC9B4B254PZYQ8Z1X6PB11UNP8XCSCNEEG90MDD4B4SR6D8H9BOL0A3SGLBK4JKHJTTJGMOKWLXRL7L120XU2G6LUYROS4PJC8XD4C43J27V1CIHSPVPD9T06THE2P7RBVIEU3FAG0232RZM6YB6T677GL4QXPN3TH8IDDE7HQHKOAK60NV1M2PG6M5X43WB6WGQWB5CFGWWK2WCIW80RZTS2PK7NVTHXEI5D8W4UYF42AMI3ZROSVMJZ8NKLD7CGBR7AJBHW116ICDSGP0QZHGI239TSUFJHLTPUBOXNEVNUIF7AARXTZOPUQDUEGDBG3VVYF46N0LHQII3WIXBYGVZ39WB43OX30JRA72SBON0T1A6MQHPGI9333L56K8EH6Y2CEYLBDE7ZQB3UXUL599HZZZ10NSAQD4SGV3ICXZZ422R8HDEP31X981375825VXSPDF4B1YM8Y88EVF88V8X0ML1UTYTNXA3CS9AMSHGYFGWZ0GB3ZFMQRJYY4V1ONOUFPEVU9FZ4QD11T7WQRPML59F907LZ61L0RPD1PI252YJBVA409WX4AFZC6WZA8I08UE88YRM6EWKO3H9GY5XNZJD9W6YOB2U5JB01B3ZXT2VL3OR3KLQN5ZJIS5PJHIV5MPJ0KI4VMRZO8AAYXJ2A7HBTC6LY5C11G15ZIW20Q3T3YUGB6QS5BYNPUM1B4Y7T8UAOM5859RZ55GQ0RO027YVTEC3D8EZCK4QISG392QNGTQRVQ9K2JO2FNMYI4UE98CIZWRXJGKUGNTEDRW05FP7N7L</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002683</td></tr><tr><td>66</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>TJ479GY14YJV5V36TBAM8IE71ID7D0BT1YOSR3YRHQEFMKDAIOLZX6E9QXRDDKCRDIJKY1AO5WPHN5ZZAWXPTA2DHXH98C5HCAWXOODOA5029S217O72BAOXY6KKJ4EUUYBL0AVR4B040MA4GBIIZO79R7ZI84WHAQKDEC184EPSU5SYD38349WSY25CCCPBS6BBO75PD197J4RBYGMGMWMD2VBTL7GMH6NE8V8NVR41123BLC7439SQUC1D0ERPN0R3PVXGSVQSJEW02V37UX0HHYGJOU87FL289NJSNACTQ4S9TH992R8VPCBJQ5RNV35VCRACJITYBU3AXYO3IE6LIZ48VC0YI0G951JGE6SU9XTLVJG7DTDOSZGJGYZXBT3PG03OJTWL4D7CFNOAJ7GAZZDIL58M5H5RQU3RWZZK9V15ID33Q0M8N7CMG51TWDUCMZG4F29HQRYGZFVCJ8TYUX0TNR4G1HIQ7B0WAYKOEJCO5XANEXBFYKLCKWQJ020TJCSNC6BVNSFZVBTIP9CIJ764JUQDT413INXFS0XUISS1N6GWGO54LZHRDMXQMHMIAT5F4B9SBPCHOAORFABGF7ZA4CH8JO4NYM9JW6KQ7OTL0MO9P9TYCAW6OG20SW51VERANUVGMB6BOHCYC486ZLZZHHHDWRH7BJ50BKBLUHC6AVAB81NQJH1KOE0QYEHEQI2Q20V7GJJGWIE22BJB29X9V29667OLVLW0FH2J6X731VL6PAXV32QCQVSI047VCVT7NP87OSCJTOJ3E9REWU6WEL9PUOVO6TL57ZNBRCPB36OJA2JO6DZH43YBBU09DH8IDGW214AO656GATNE0XVTO0NXEJZEJGANSW0NKCWNL7WN69E6RV4GK0E3GW6X0MVNWF7BSIOCW2QMH1D9AGTWXME3X6FCVMCFRN0LUAK3BI744NOGD32O0X0QFQ5TSR8V6LLTBC4VAHSXQOGC</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002154</td></tr><tr><td>67</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>TS3MI5K2VNJZG5I51I4IJDFLKF9H15WOYV9WJHV0A5UAIOGFHYWO0URK4L3KJQM1EYT0RX3FRABZDJST2HCJZ3YYYZU7QGO1RRQS15F3NVWXCXEI3EPE88DTKTDRFU6BJC646EUXKEWI1725C6MJ7MXYJGCLDVW9WD1ZXRM2KJA2WJUYK993AKBQ25AVN0QF1GIU0W6RQDALVGDC5J1ATNRTCU8QRBNIA5FU3I6FDTSK7WHYBRYJ5UGRAJ7EHDQ5UOIOJK361S7EUQGSFFXE7D9KZ8JW6V2OV3EVV3CAUH2JYX7CXCIMGDJVS65L6Q71LXLV7R5S5HFQIPWBOVQUKW06NVHUZ5LERO588VTE8D23QAY5W5XOHTRXUN5MCQWSOXDHWU1QWR2YRH3OVBLO826OED6ONDKMTVSG2KTL5TG8KJ4E2HQL7EHXCYGXXWDBM4AANTOTXSW1XIFB8PVTB35BWK1D7ZSDDT2A0EH4LGMZT10WPIOKRUS5WGHB0YWNJREH12WYYWGJN3XJT3TNMLU2UXLIJN3N8JUTBSEPKDWZY2HEMPM1IM69MITHX855YNEH7XK3BONH3IHJWGOIA40EPAX7KPQXEVYD0KQTDRJ81OFBU9G8TKP4ELAX14YCS0RZBLSWR9Q3CQWFJKWLHVPLI23C7KC469N0NK6CW8ZF0Q7AJWA6L4MPK4AK6QYXQCCLHTVQEG59SJ8W5UO5WVTVLRY7PTHZDI4KQN02JTEXEHTBX6H68XFGKWVZU5TO47BU197JOY1NA3IAMQMUPCCXQEYVLNRK4XTMDY1KABUOL500AV489MTY57C50IU97D75PK85WEBUK1Y5V5UJSVUHKJNK7N6YL5Z5ZK3VBG2548MZEGID3G0GO9CSQ10AK44Q0JCK9NWS9SKJZIZYH4ZQ2WQWMM2P1VIM1KECQOOA2DHXT1ULJM7G5OFUFBKCW4VET98L90NFGKKY3OUV3W4D</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002651</td></tr><tr><td>68</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>U5OMUNRQEDQ93KE1JPZ4FAJZP0SCNV1ZTIO88PLKK0M3RAAZ82T46QYJBOY2T2I3G3S6IGLEZ92WZ8QOUASAXC06AUJPZPODB2AH4QG5A23501BV8P606I8CJTY5RSUJ8NUVYAUAWLIWLRLTJHB2GU6XBXD8GSD4SWDS9HK7T1H07HGJE7Y258C7DSKLWZ8XVH11X5VNDK8P8YVBIAZN2Q6Z74CNU7L7CU5XPNYYJEJTWOI9VZHTEPSGP209ED0J2VMFMXI4W7HG7YIHQT364BQCDICDJEG0ZUUQCZOZN52I00JKSEFAE4OOR3CTW3OV3CN553SLTZDPV8YXMEYUA76V795UR243W80VKPRVJ41L2G80KKCZR2N9CB51MVWXPCONCMSUJE64MECYLNMS3SLXXGBCE7ZRJ0L95MN13084D0NK08YMW3PGAE5DZCG1O1NOV4X9XORY044TRC70WHMKJK7XJ312YQ8HOLCW7V9H8DJ5KJCRYTQQFQH15I26JVF2EANE28GQKVJEGWW5UPZBP3RT2X7BRL4S3R0VSUE71XSXQM1I3X7Y33H6HPOZ4QH9BQW31CNAPFKUEJZTPUWDGBXAUQK380TMU7XVO9I2WZSED64V55VKV6XR3BF6KL0SUW06SSU0AE9B7R1HGF4MRWM0L54BVVH2STQBIZKEZN1YJMYDTN6ZAQJP1I68ISIILFFTZF252OEPRN4U2CA7IHPNZIODF7NYBADFHCA5JRWIVJ3FJSYDUVDICKPDVSX2EPXFGHR3Z1XE0HGE6MQABQ5SPJDPG1VZJTPDM9HGFRRLO9K8GK95UIX87214JP3SCIIJ8K56Z991F3B8CXDDFXGKMF73VJZURCXQJG0PR24URS8SKCFOAZR06U9K72HHYNRX7D2JH3D9IAEN3IG2LW8SBWBUBIJC8VAFOUALIYYAZKY63YKS7XFP2XDMOKWVNVA7OTOJFYYXF0DN548G</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002159</td></tr><tr><td>69</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>UAFOHGBJD9J5SG61R4O85RI36GRYSVM4HVCN4QAG4T06GC46L3OQRWXXJZR5DMIVDERRGZP4FDGT53ZYRYIZ9C4S134UQOAP3IKJF0F7C09OV2KG06VUT9BVYUSIOQYBS1NDVH2YRZL9A3SZWXD22UQDBE6RXSDF8114PX4SYCNUNH0N49LC6US4EF6LK9T27L5G78SVW29E0B11LB2CWWKXHCQNNC2VU5VNMO0NCRUAQBJK4L42DO0K37EUV9DRT3YV8RX5SJRN8LKWDCAEYG6TUPQXQUP2CH6JHKVDO9RNTULUYM8JM4G5ZXWEQ80ZP1WMHWK566YFKG0BTJVRB0JM8JBAXESLSF50BHXRP8DGIJWJDDPLGN8UQAK9KLK0YYKW5Q6LITWZQ0H5AQAS9PSFDIG9MS55XMAI9ESFGJ3NWMFYT7EBQYVC8IKVXBITC5JXR39CHVKLJ336NNTE53BZC3OAIY1F8ZU0EX15HYYQ3YB4X2Q8RFYZ9AHB71Q3UB31E4LJ8QY1SJ5NB5OYZSXNGAMG252NIFZWDXHACQQBCSDBVJ7EDKQEUSHG7IMDMZOI4CLIIHUEC4WMNVTGFGGRJDMH1Q662SYD1CVHDTAUT3H37VDH1PHI0YNYM3E06OT5WP54DDSMCJ23HCCLDBOAYUX573QQD8JZS3RIAF1MLQPOFD64QR392KSB7AAUR4NOTNHXFCL7Z1PV2CGD2KIMDY1S9WLZFQJ3YCFNUBBM4W6PWIR2B8VXLZHZP07RATBCF439F7MCFP2OBX33M0RT1HMJR319XJTQUS13TR0SGMEKYBJVS80IFC7MU9YLJA7TZY0EZTA8K2VVA21MTWBREE6786KSB1NAG7NUYU5ZX0B57X99LPJCMYDRHODJMEX91XPH97SB2J04ZALKAESHKZ6SYGWGM9HR3DFTHR9Y4WUY3U5TT08J8OEBR3QRVX4YRZ6CO7RIYM988407C2OW</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002486</td></tr><tr><td>70</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>ULG2A9QQN0GI03OD6D3L36TKZLQHSRT8OOSG1DAY0YAOU1EREHMQEOF72F8ZYH4SEAOHP3L3CG6YS3QBZXDKE9R8NBX2O4MUV3KKOAZF6O5P9BT5M1DC3W3QNYNTPGMXZ34B4TRQQ56SCF8UABVXTY3CHDMT8IVUA7WK8EJ40N6W3SULNPMLFGD3XZA07P2C2A78A6E6P3XJO3S9AROFICE09D9PLJ23IJ1OLXW7VWRKWWMIZDPQOEVZMCL7EVZR9Y5RFCD732YHP7CEAABGIKS5KFL3MDXHVSLLL3763U0UU0TPEYM1DNBX3KRU2EPJM20TW9Q8ASS2XJJMZHS3WJHEQC2UBFICAP3O8DPKO66X0W50FY8X8OVC4R4TQ4JRZEOSB3RSZ5WW8F48E0EKG96A86B2PXWPXL9NW8JF9GW6RS640XSKWIL8MEC2E583ANZXP7TPMNVNRCVRN9VFD09UQM8OKLVTBVEWUF09SYL789MAW2P8YEEQV3KZ521LGSE46X05N6JCRR8G37R2O51LFL7IOJRVUSFYN1C7L33NV5T52MS4CFHR2N1YJHPIM4SLWSOJY7NHBOTS5SFWE82NUJU9LHGKA2OMPMOKL49F7ET9ILCO8H8CP6SXVMJTOH0MTJS7GVZ40E4J81XPHMWNY7AZ05BQNJH7MOVNJXWEGPIRJO11UJH5PSF8ZBZ4RV85JR2F20P8OPDN72QSSB9PV9RL8AMBHYVJ1UFR1EQBSNE35AG6JXHTVZBHC3MH5JUUCITBW48A50U5J0DH1B1KK6H2IAO82TQE41I3863N47QYY2SDYIHBD2VZNLYG5O4329MRQWVFI5VXW0MF1C3QYGGXPJC74ZESDBLYTSLYZZUEYOKY7OXA3H16GQK5T1JX3ZQ6L0VTLOJTSCJ0GCZKK3AZOKIB274ZQ8UP19PKMIWFDVXTC5AU6NI85ICV9IQHYB32AD12PY7CTXM8TQ9P</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002152</td></tr><tr><td>71</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>UTXNPNYBAUU9W1X9APK0CFJFBNJ5EFW24WVKD597RL573LMTMCJZGNRBMLD3HS104W5TLK0TAK5CDK7Y97DUJYABZ54JFEF2WJ7N63EV7Z1LIJ0IWGV702L2UQVNF5D7RMDPJAFJQGG00KJMN3NRJVZ7MWYEB67ZL4N5XZ0L881KK1YTCR11YJ9OKBT484B55UGIP4SY8RTBFX4ZCUDSCCNGLI4KH8LI2WYH5ELQCWF553DZ6VQT3GYTGWV7AOT0WY2QZKHIHBB0N7PBX92Y8LI5Z60W1AC17T128U0H88IGRPOIBL4AVIYB403AIGVVZW0G659DLLZZVWFU9YBXYICLZNBBCPJSE6GPE1QOVKH45VS9MJ7WE1MEBRLNPYW6YQJ3OAPE4AJ4RBFZDWX2LZI7WWZAJ69VODAZAD4JTWDCIXOJIHE5KHODNB6B689C2S2496BOX2PUXVHBZE6BP1AROTC7FIGGC2KQCF1FVQUNJ9Q31QRV4LM8V426I7621C7SXKET88GDBFZCE586P7BDSFRBE3AKWR6HQ8DW6S0Q2VT2YK8QLLYC6XZI61DCEHADVJ0UU0MWWN6CA9C8L6RTG5CK5Z0D5ASANHX97ZX92EEWUV0MLZCKWMCZJ2ZD7UMGZEYDDMEBI7K9MC0BSELB3AS2C05E2TIZTNJHX1O503A3D9MJ9E3YE5R4U2EVE1BO7C898WHWEML9K7SRORNPLAJFC1AH3XQ4TKKQ5NHHJZ9AK34DPV64V0EI8FWYO07FZ13C34EK2SKVVRPNPC1M7DTFP0AW2E245YES2WGPLBTT1VX8VHOP361X43LQH7PJ3PY6D7SW8TJZFTN7Z0DOJ96LQZDXLDU58VTBNEK8V0PJC8Q8XAQXU6OW6425IPK9KBLMC7EF66D1XWNYY7KI73FT8552CR950IWHF6DCCLF8RJ0UTY6CSBD7N7694O61JOW0X1J0THA39OT5JWAG</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002154 (step 2)</td></tr><tr><td>72</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>W1UBRFYDHFNF3UCG79WFXQ97CIQYOC2B7ZCTW57LYYTGSK0E5ZLLE34STRB2TDVI81SRYL5BST8B1X4NALEOE9CIOYNQ7ZF8OMCOYQMCAMBXY6F9CF6GEVDV9FH7IBLAYW4AMF2HAXAEWILMWJ9LX0X9OA51XJJ3BCKZHGOKIGBHAEQ2R6SZ6LIWUZ8KYAX54ID8514RLNY3341N38DNNSQAHDDXXOS8FDXSTEVEGKCCY9ZCINYWDGQ6UKDBDRP5XGQSLK1DRB24GB1633K7MXWEQ7KICO2QML5J6IVK5V6R470YAZ33TXF4ZVSOF3VXMC45EOR4VS051HL46JMA50XGTFPGXWLRQE5SRYN75817K0NYFQV716U64LXFBG914G4057G5VHVL77W2AWSGU5UG1VLAEZ4IRMLPSL4JKEPRQ138I4FD8BZ7TTAHVFHHWPSR21VN0BVWBMPM7ZD7QZ3H07JTSOU3OPWZNP2HRB4N0MZ5UWHZSIGAAQJH9R1J252EJ9V7US0K7MSTZA289EOGEJ0FA13EUDAYAYHY6JO2ZH72BNDPF7WCYQKV7GMDZ2W6UJSGZ1QHYQEPU6R1UK86A814AN4GK63ISUCNWIOHZNL27TWB46PXTUL1K8WW24ZH27XAYI0Z67FSZ25C8RF052715CWKLV2TAXKJ9E6XQ9BBGMNIXTHRPH8C0V727T3PHUJ37HL5MYPAO689X6GUZKQQGU7838ZPKJZFLDUHRUDJKWR4DPM77BEZHDXFU32VX551ICV1O3SBRWBITRYF6UJUZXENNSLN66WDEPZOPSS3OMRF6BIHSMKDDQMRCAUXTXIPTBTLZPQK84KDNZJGS1Q8WJ4WFOXN8NBBD28LOUUBIO8ZDD5PRIS46ZYH46Z9TMZ6O1MBAU5RO4MAD3RFGYRH2AWRBYMJCA31PCYOFNTEX0Q0RZJJZAGKN08YX0REGCXZ1LE9VUVQVI6KSI0P</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002659</td></tr><tr><td>73</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>X6MEAISTTSW232GYKEV9B3KYPCD6NEBK6PVFGSVP51MD82MF1PIR413ZB5264VFLC0MV7K9KNZK3XSQHPHS937CKTWBP40DRJ0JO6C7F1WDSBR9UXYBNE5SQN3JO5PONJHYX75F0FWSWQM9H922JMBG5S3ERQUX0UPOF9889VFDXEYVCH9I8D5YAX5OLEI6C0ZVS9C4VA8N9F6BMFDGPFWXR0Z9UJQMVQTTPBIHN7D9FF8H4JEW1MSWOTZC47J5I6GCS5Q0EASIEABFH9TXNI853Y62H9D9FFP01BXEVPEN26VEFZO1P71I0E5P5CK6P4MR8G7ZCWDANN4ERH3RWMB25GKTFP1OECGNHCTACCZGMSNFAHHOBJ8C2PMFUCXJR8C4RV5GE2AC4SMLEAJP1C3Q6QPC0Y7IRS7SFXOYG13X6AMFG6YPXIQHESOJ13W14ITYO2LGYHSJ3PT7NS5PU0KPA7CRFV3KRNHBT6VSJHFZ5WTLBT4CKUHY4A5Y1HL1TGFALM0UZP6G6C0VZQGUE3VBR0CSDLUTNKUDCUIO3685I9HE0L2JAI0Y362WR0BQSSOMZ5MWS9PMIB214UBDLTI4VDEQFZKNAKELHKJBRN8ZKDRV3AZRJ3FG7NHJ83AJK8K21SAQY4PNYYPDOMXV3O8GHB2C9ONEFRKSXBYZ7MW7AWI0QK633QXHXVVQ5RCHBUYLNX56Q2DL1OUDXNW1U8ANB8QQLI2H40X52LQ4I0B6FSSN9J0OFI8ZW64MGJ3NJ94D3W9ONMGKMEKXKY7IYBB8CSU7YTK6766HUEULXXLLNQWA4TADK7JAMBOU8SEQ4AUIXYC21RHBHPDUTEKJ2WEJ70GR3CJ67SGY7UEKCDGFEEOMLNJUBF8APNO3R51ZEANKT8QSEYS5WHVHJCLCBBR6D9XT89C9IFHUXD47LYUOPQ9GPTGKH3RME5F7AD1EXDC6NYASGFHULWEDYKSJGR2RF</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002570</td></tr><tr><td>74</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>XE4WE5WUUA35A2JE4MH7RAIQRMF0V8CUE3DDMC3C5LUIX42KV0VAO2BRIH34Y87EY80A4DXW90HVJL4BJCVWRYH0EZQETXB3LMUL30BLN49V2F7M1P5RM76DL670EAIN6SOTG88HAPT50C18VP35OT68O80TRVXF3CXZZD8GAF77T1YW0TM0GXZ0ZPZ8CIDGF9GY71N26LY3U6YZ1DK7VAD15YPOWE52QVQANUNCROFHN1P5P2QS0Q4DBAB0VYIMFBH4PAM9SLJ4ARXJPT5ZLOMDKK0EX7JTFHAHKBCP6V5WKK36P3V50TCQRHDRNAJR4Q5HW0BC4CBCBPM4QP6OOLCV0CBAHSIZA9NGHD6WN3JFU7W3W4TX0XOL7LA87MZ6RFTE781FDU6KUVGHO90QBRO4FKFF7ZG4B5YBKPQ1RO2OKCNCANGOGRM3KSMQ5LHYEFZEAHNI28DZ0DP272GGU2EK0TQW9UW0ECBGI1PBAP16H1PM1NNJB8LZ22GGY299ZO7FVZWR05TU6MGIGYMO0WA8V0HH2IF7TSUTQPIDAZ64BX3ERWEUMHJXFAN7LSNT2WDRUN6BT36L2GXTUHZ6L1Z7W3E0ZDCVFJOLDCGUITLRGESM4XOA4C0GD0HH309T0DV7LRZNCOIZKW5UYZ4OG9K4ZG9T4ZYR9KV9S2UDCWRKFF18YR8AIGRCBQAFY4FZLPBFRHF98KLL2NCV2GLQ4EKO3EH62C0FW0IYDAQ5SOD7ZPKOQRRQ8DK4FXM7307S96I03JTX1Y4TILLPGGE7GQYNQPUA3RH9KO3ZPB3QN5QL9NJ7PCLE6WKZKI2GYD5B1P6YA9765RP227SZ9PO15CRSA0JRQOLSHOPWLQS3YULC5XDPMGI4RXJ4PJBBYAGYMX16YJYR8QXHUADKECETXQ7DO4SX4P9KD9Y4UD1XVVVO2RBU7G7OOAB31SF40VBURWU3IPW5MOF0AXXM8C2SMU02</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002498</td></tr><tr><td>75</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>XGH1ZU9TLW4AX4JN21NLCC8RUN5MEVVEYLVUL6BSDDOL8CBXCXUBL20BJ97Y471LREDSWMH9RWAL7NF6IF9NAUV1MOLEU8LMUVGVCHDCDH9H3EQK1VCET5PXWEJG47QUYRDGS7WQC8USU0QKCQTH1OGYSTYOOZ4HNQPMUFSWYR8CXYS651MM799NMVSAO6PWVS3B2K541SADVRN6WXUH81BBSDDIO02NVAND0R12PZ79HNHXLCNJ232UZ98AXR0EWQWS9EVHOTMNH4GE4U45NS1KLVL8S5X0EKQN9889PGWGV1ORURIP93SYTBAOPXI8RAUIENJB46JH4RF993ZN0QJP4Y8SP2ZSNGNJ62HVVPBJ8AJLXJ1ZXP1Z4014VKKJOAAVHYZN3CUF9GHC9A3YVYND4Y2098UW4F24ZACBPE4K42V2SCZC7YALGY3W6LVEU99204BHO856BETYP4U3VHZW2FXQGOA2U2EFNPJRRS7ITIZJTP7USE7A9AHSLOPC2J3RFGDEYEFLKC3AOB52OWU9Z1B4KWI167AN40I6JIPYOTY9Q7XD16HGHMLKLW0UF1L5CMTD7A5UEFI3SEVLUIIH98W1DNS1U2KC76AYRQMY1VNKEFO02DEO0O174QZ60FF3UXFZETT22WCRC854QB9V9IKVJ7KKGQAUPNZL6RWNBB3WRHXCRY24Y6DYDC9RO8QTNPJ6AVZPG4ODRA4TD0MFOLVJLB8KYOR6LJBE75J4Y6TW07NE2V1LU3I6O9DKUA1P0SR04P77MZFWAMVLD2VWSV7559S70FDJ8MVE4M9ARTFI26P98S4QC5E1CAISZ9NN82LS18J4MA3MIFCRO05GTWZGF7O2NL25DAEWVQGMG1547QS2DW1V2BFQ3CTOFISUQ3W5GUU4AQZJ5R9EAVHZHDOJ5CFM6X1YTEIC00DP83EHEJ3LVE46J7L59R35M397MBR214GMOTKD2ATC02HD</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002653</td></tr><tr><td>76</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>XWRVONDRDT9JLJ21Q4FP2M5QFGB87G9U9AACUWILXYQL27YNYGIGDRI7R8IUVAQZW1BEQ62TX2GVEFLV8QGNZNJEASIDYZI5X6D5OCGNGG9614C5B77CCORUSZ66CP7CSMAOGXCA95FVUGPRQOWU35QNB837M3PAQPJPXCRK1OZAU7XTN7L0XB9F3X5FG5UGQN8ZJSCHBOGEEKBGL8BFUPVECDVWAUN0TYXP9UQQ5M44KJ91FGE4SHW4QOH2XER37O3S95CCVHO5G65AR44JLSIYU8EPNYKJ68DM6VL82911QJ3MSBIT9DETZZ2IOFMV16M8CKGWOZWW33GCSEYEPEYUBTI8BFCOKPZ2UKBY4L67TE81MNVMT9VBX43338X5L84O7DNNNHRIEVR4WPZ46OOMYB8Z40XKON0ZJNXLKHVYYZ8699A21YMES3100HDOUF7GUCSGPRCMP0MS57C20V6IITXIUMP1Z08P84IR1FU9ZTEO23JTVNXI2IPW6P17ROR35UVMX1PCEE9X3MYGAGQ4AQT74W5BQOE94Z2AVTO5CKR555UI0OQQUFXMTQ5ZWWGUBRF49VMK6FWYSCOOJLI77QP2AURCHX6BLZECST5GBXZDI13SWTAL82ATOM3NMK3HCPLHVKZTOH22VD6JBI01NLR8ZUY7O2QUO0YH3EKCZHK12NIG8NKCEXS68WBQWU3ZD8OT88KVN37H8X07SVR7MO9RTXFV3RYD3725TDW20OA4GZ0ETCX3MLAJ0JNCUVQP3BPA7G9OYR9EBZNDYFMD2ID2VRQFQPLK4ZROBKDO8QJO4SWL49VFZHR48QAGXCUHL0IWESRUADRSSV2ZDS5ALWJYZLKLJ1BVONHJOC2KMG1IW2L2PRJ42R6VIDKJPKFXPMATR0FRN0SGVX2AJ6LOTYAMBBFWN441F8C6WXKV2R3IK0697YXAXQLKUB76V05TZ67OUJ5KFGSHQQYUW3LG</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002151</td></tr><tr><td>77</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>Z93ODRZ8DBIAEO70P819DPDZN632A6N8GATQSHO296Z008MOSBHBDNEY9635OOIUXP05W8ZHT9JEEXOO3NNX62P2NNWIAUCE8L1C8LCKKKCEEEQXQO15KQMGPR5VZXCLDGDDEE5YYTQUAI51LNQXOMDHDQQYOBNREX7DB8O2BHWNS5JV0U5PRBPGR884D1T5SF4CF2XGWTAV7FHADXCBSB5DQLMPFAPZDRH1PUMNXS910L93NUU87S6IKQX1XEB7BRTFL89VQGXA6S6CY32XPHU9YVXU18AW2K1GEGSKL86HJMV2VNKUUKGY80AKH6H2MDHWWPV65HGKCC9IEHUHA3QJCK8XTRP6NZHRBOT6QMRCBP1PT339IDF7ZE12OXF9ATWNF6UJZ39BY0IT8P6WCME49RV88ZCH3HJHOWO7ZMC4KQVGQAQ9THA1RC3N5CEC6X3RFQDYVO1IB1BLH8X8BXT21HJHPXJH1L7S5Y5DTHETRDS644MU7ND8EGJS323G0N267ZVJ6RFVGM76BA8Z5W8HO88WWZ2BW86FODFV3ZE4P1N2RD96HVQ93J4YH2CW4O82AEDVTY9SPSV2NSZZDQD92GRSY5LUKRNM141SPDS3P006I39UTDB49O0SBBR5P306VDBK8DUBD3I8QKINVYBGXVIV380ALPX1PKURPLBWT6F0I2NS8UNB63HQ9OYI9MZQJ7RFUEYREYWG3XD1SWTA6IQ00ZNSLVRO6T360LZITAIVN82ZVFTDN7JDRPZXRSKOFXA3KHM13F42EXR31V9LBHEG7FO41LLRKZYEZP3W5DZ9HV509P0JMBTDAA7K8G8AV8LKMXAX4KE3G81VGFPQIXI4WOSOPG5HZXZNFYASQZZE60YSDCRY073NN8X72MV2T5STRDO1LP2KSA8YMPSCCEIE901CXHHXAYMMA3F23L3CFFVKBQZ5DHF8TBWKQ4XP9N9U8Q4WSS3IDLS5CC9B</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002569</td></tr><tr><td>78</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>ZHUSDSUHHEIQ89DY3U7OP61KG8X8YDAAMEMEVBVBE4UOZOWG848NF118DQJ2ZKOW2EBZPEE43DVGLJV19BJ93CXN69FPYD2CXIEPB5620AXX0P81DTLGX1HPVLTZNRFU4LVC9NLQV3AN4AQ7PY6AJLWHCNQ382K3LKMF7C34A8HD9JHBE0O2AIZ5UBADYO8CHRDOCQYGY9KYDJS6OJCD8I3JVW26A5EGOYUYVWCEFZ29JUNT553GDY26A5ZFFTBCBCOVKIV0EBNVS8XS2A14QSSEY4I8URRVXUDUYNQUV6DUQD52I3G6TO38O8MJMQ4SVGKALWVB7GCFK8092YM4JBE3LA4Y9RQ7TTYNWL6WWOB8UO8JR6O7AFA9VKL9PA94MQPFZSIVMXYG0AEY7UTB277QDHD2HP5V0JUH5ZCW6DUDN939XB28O7I90XRC2MWZJDWYL0SGEPRE3T3BRB4UOBO5QA66MPZZYJZAVP8QBREUCUHX1D1L8AQ7LI46Z4ZGUFRZNFBZIC78X13DIEE0MZE0Q89JSTMHEF8L4NH6HDTYZMCJVUX7F2RFN92C035NQOBTPACA49H6H5XZ7GOYYEXVDSVCUR7NNPKYS9GF88URVF2P3XYT4YQZ7J06R5KZWX966FF76KGRKMWHIIISB1QI43WX42VZQYRBLMN9ZPTPGJEUXVK2FMXUSGDMU01AGSRCJAJG4OQEAD0975Z2CIBYPKSPF9LR659WKG1P1B36BJ5U8DAQSYQB9BYAATATVAQ01VMMY387LSBL7YNZSP3S9KMPJ7LIHNSG6MJFYG85XK9FMTSAZD0S7PHWZB1LDR3MI8DOZ3SCJ4IDU98JCT23MZYFYO6K824KG38BM5CKXRYP66QU7IDOQHCAWDUZXJWCXNWR03OIE1JYES7ETSTCH1LPCEC74CM3JC03JE0XARCA0SUVQOJ38WD0MQHL7LDFDD3HQDYE1NXN0W0Y7M8I</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-002157</td></tr></tbody></table>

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

**134 test cases · 138 test data files** (116 positive / 18 negative)<br>**DEV status of these test cases:** `pending_sme` 134 · `needs_client_input` 134 · `requires_review` 125 · `blocked_verification` 4<br>**Example:** **TC-002121**<br>**Test case IDs:** TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002476..TC-002487, TC-002489..TC-002504, TC-002562..TC-002573, TC-002600..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002649..TC-002662, TC-002678..TC-002684, TC-002689, TC-002691..TC-002693<br>

<details><summary>All 134 test cases (ID - name)</summary>

• **TC-002121** (BR4_TS1_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002123 (BR4_TS1_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002124 (BR4_TS1_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002125 (BR4_TS1_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002126 (BR4_TS1_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-002128 (BR4_TS1_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002129 (BR4_TS1_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002130 (BR4_TS1_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002131 (BR4_TS1_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002138 (BR4_TS1_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002139 (BR4_TS1_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved<br>• TC-002140 (BR4_TS1_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002141 (BR4_TS1_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002142 (BR4_TS1_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002143 (BR4_TS1_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002144 (BR4_TS1_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-002145 (BR4_TS1_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002149 (BR4_TS1_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-002150 (BR4_TS1_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002151 (BR4_TS1_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002152 (BR4_TS1_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002153 (BR4_TS1_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002154 (BR4_TS1_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002155 (BR4_TS1_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002156 (BR4_TS1_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002157 (BR4_TS1_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002158 (BR4_TS1_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002159 (BR4_TS1_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002160 (BR4_TS1_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002163 (BR4_TS1_TC33) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002164 (BR4_TS1_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002165 (BR4_TS1_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002169 (BR4_TS2_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002171 (BR4_TS2_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-002172 (BR4_TS2_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002173 (BR4_TS2_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-002174 (BR4_TS2_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-002176 (BR4_TS2_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002177 (BR4_TS2_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-002178 (BR4_TS2_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Transaction Link Identifier → approved<br>• TC-002179 (BR4_TS2_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Future Transaction Amount → approved<br>• TC-002185 (BR4_TS2_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-002186 (BR4_TS2_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved<br>• TC-002187 (BR4_TS2_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-002188 (BR4_TS2_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-002189 (BR4_TS2_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)<br>• TC-002190 (BR4_TS2_TC16) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm)<br>• TC-002191 (BR4_TS2_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002195 (BR4_TS2_TC18) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-002196 (BR4_TS2_TC19) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-002197 (BR4_TS2_TC20) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-002198 (BR4_TS2_TC21) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-002199 (BR4_TS2_TC22) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-002200 (BR4_TS2_TC23) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-002201 (BR4_TS2_TC24) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-002202 (BR4_TS2_TC25) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-002203 (BR4_TS2_TC26) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-002204 (BR4_TS2_TC27) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002205 (BR4_TS2_TC28) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-002206 (BR4_TS2_TC29) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002209 (BR4_TS2_TC30) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm)<br>• TC-002210 (BR4_TS2_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm)<br>• TC-002211 (BR4_TS2_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002476 (BR4_TS8_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002477 (BR4_TS8_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002478 (BR4_TS8_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002479 (BR4_TS8_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002480 (BR4_TS8_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002481 (BR4_TS8_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002482 (BR4_TS8_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-002483 (BR4_TS8_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002484 (BR4_TS8_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-002485 (BR4_TS8_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002486 (BR4_TS8_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002487 (BR4_TS8_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002489 (BR4_TS8_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002490 (BR4_TS8_TC15) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002491 (BR4_TS9_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002492 (BR4_TS9_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002493 (BR4_TS9_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002494 (BR4_TS9_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002495 (BR4_TS9_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-002496 (BR4_TS9_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002497 (BR4_TS9_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-002498 (BR4_TS9_TC8) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002499 (BR4_TS9_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-002500 (BR4_TS9_TC10) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-002501 (BR4_TS9_TC11) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-002502 (BR4_TS9_TC12) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-002503 (BR4_TS9_TC13) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-002504 (BR4_TS9_TC14) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm)<br>• TC-002562 (BR4_TS15_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-002563 (BR4_TS15_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002564 (BR4_TS15_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002565 (BR4_TS15_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002566 (BR4_TS15_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002567 (BR4_TS15_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002568 (BR4_TS16_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-002569 (BR4_TS16_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-002570 (BR4_TS16_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-002571 (BR4_TS16_TC5) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-002572 (BR4_TS16_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-002573 (BR4_TS16_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm)<br>• TC-002600 (BR4_TS163_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-002601 (BR4_TS163_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002606 (BR4_TS163_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002608 (BR4_TS164_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-002609 (BR4_TS164_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with optional Fleet Data Segment → approved<br>• TC-002614 (BR4_TS164_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm)<br>• TC-002649 (BR4_TS168_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-002650 (BR4_TS168_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002651 (BR4_TS168_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002652 (BR4_TS168_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002653 (BR4_TS168_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002654 (BR4_TS168_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002655 (BR4_TS168_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002656 (BR4_TS169_TC2) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-002657 (BR4_TS169_TC3) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm)<br>• TC-002658 (BR4_TS169_TC4) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-002659 (BR4_TS169_TC5) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002660 (BR4_TS169_TC6) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1]<br>• TC-002661 (BR4_TS169_TC7) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002662 (BR4_TS169_TC8) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2]<br>• TC-002678 (BR4_TS173_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002679 (BR4_TS174_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved (to confirm)<br>• TC-002680 (BR4_TS163_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Required field Sequence Number omitted → declined<br>• TC-002681 (BR4_TS169_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Sequence Number one byte over its documented maximum length (6) → declined<br>• TC-002682 (BR4_TS149_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Authorization Only Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-002683 (BR4_TS156_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined<br>• TC-002684 (BR4_TS143_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Required field Product Code sent empty → declined<br>• TC-002689 (BR4_TS1_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined<br>• TC-002691 (BR4_TS1_TC2) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined<br>• TC-002692 (BR4_TS2_TC1) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Variable Information Indicator value not in its documented valid values → declined<br>• TC-002693 (BR4_TS150_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-010` · Medium

</td>
<td align="left" valign="top">

**If EMV Chip Data contains tag 5F34, EMV Card Sequence Number equals its value as three digits; if tag 5F34 is absent, EMV Card Sequence Number is three spaces.**<br><br>**Why this is a defect:** 2026-5 says the field carries the card sequence number supplied by the EMV chip card, is required when the card includes it in the EMV data, and is sent as three spaces when tag 5F34 is not provided.<br><br>**Effect:** A card sequence number that disagrees with the chip data describes a different card, so the request is internally inconsistent.<br><br>**Fix:** Copy the tag 5F34 value into EMV Card Sequence Number as three digits, or send three spaces when the chip data has no tag 5F34.<br><br>**Review:** ❌ confirmed - EMV Card Sequence Number is populated although tag 5F34 is absent from the chip data; Element 188 (p.477) requires spaces when 5F34 is not provided.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "Identifies the card sequence number supplied by the EMV chip card." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "For transactions containing ICC Data, the Card Sequence Number is required when the card product includes the Card Sequence Number in the EMV data." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "Note: If EMV Tag 5F34 is not provided by the card, send three spaces" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
<td align="left" valign="top">

**Worked example - TC-002121** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021211",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVCardSequenceNumber**<br>• **Actual** = `025` ❌<br>• **Expected** =     ✅<br>• **Corrected value** = `   `<br>• **Note**: tag 5F34 not in EMV Chip Data<br><br>**Check by hand:** [TD-TC-002121.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVCardSequenceNumber` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 138 occurrences of D-EMV-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVCardSequenceNumber</code></td><td><code>025</code></td><td>   </td><td>138</td><td>TC-002121, TC-002123, TC-002124, TC-002125, TC-002126, TC-002128, TC-002129, TC-002130, TC-002131, TC-002138, TC-002139, TC-002140, TC-002141, TC-002142, TC-002143, TC-002144, TC-002145, TC-002149, TC-002150, TC-002151, TC-002152, TC-002153, TC-002154, TC-002154 (step 2), TC-002155, TC-002155 (step 3), TC-002156, TC-002157, TC-002158, TC-002159, TC-002160, TC-002163, TC-002164, TC-002165, TC-002169, TC-002171, TC-002172, TC-002173, TC-002174, TC-002176, TC-002177, TC-002178, TC-002179, TC-002185, TC-002186, TC-002187, TC-002188, TC-002189, TC-002190, TC-002191, TC-002195, TC-002196, TC-002197, TC-002198, TC-002199, TC-002200, TC-002200 (step 2), TC-002201, TC-002201 (step 3), TC-002202, TC-002203, TC-002204, TC-002205, TC-002206, TC-002209, TC-002210, TC-002211, TC-002476, TC-002477, TC-002478, TC-002479, TC-002480, TC-002481, TC-002482, TC-002483, TC-002484, TC-002485, TC-002486, TC-002487, TC-002489, TC-002490, TC-002491, TC-002492, TC-002493, TC-002494, TC-002495, TC-002496, TC-002497, TC-002498, TC-002499, TC-002500, TC-002501, TC-002502, TC-002503, TC-002504, TC-002562, TC-002563, TC-002564, TC-002565, TC-002566, TC-002567, TC-002568, TC-002569, TC-002570, TC-002571, TC-002572, TC-002573, TC-002600, TC-002601, TC-002606, TC-002608, TC-002609, TC-002614, TC-002649, TC-002650, TC-002651, TC-002652, TC-002653, TC-002654, TC-002655, TC-002656, TC-002657, TC-002658, TC-002659, TC-002660, TC-002661, TC-002662, TC-002678, TC-002679, TC-002680, TC-002681, TC-002682, TC-002683, TC-002684, TC-002689, TC-002691, TC-002692, TC-002693</td></tr></tbody></table>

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 3 · `requires_review` 7<br>**Example:** **TC-002165**<br>**Test case IDs:** TC-002165, TC-002211, TC-002260, TC-002335, TC-002381, TC-002426, TC-002472<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-002165** (BR4_TS1_TC35) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002211 (BR4_TS2_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002260 (BR4_TS3_TC34) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002335 (BR4_TS4_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002381 (BR4_TS5_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-002426 (BR4_TS6_TC31) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-002472 (BR4_TS7_TC32) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-002165** (BR4_TS1_TC35) · Positive · response_check<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002165.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002165.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021651",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-002165.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002165.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-002165, TC-002211</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>5</td><td>TC-002260, TC-002335, TC-002381, TC-002426, TC-002472</td></tr></tbody></table>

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 3 · `requires_review` 7<br>**Example:** **TC-002124**<br>**Test case IDs:** TC-002124, TC-002172, TC-002218, TC-002297, TC-002342, TC-002388, TC-002433<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-002124** (BR4_TS1_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002172 (BR4_TS2_TC4) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002218 (BR4_TS3_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002297 (BR4_TS4_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002342 (BR4_TS5_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-002388 (BR4_TS6_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-002433 (BR4_TS7_TC3) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-002124** (BR4_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002124.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002124.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021241",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-002124.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002124.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>2</td><td>TC-002124, TC-002172</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>5</td><td>TC-002218, TC-002297, TC-002342, TC-002388, TC-002433</td></tr></tbody></table>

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

**5 test cases · 5 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 5 · `requires_review` 5<br>**Example:** **TC-002128**<br>**Test case IDs:** TC-002128, TC-002176, TC-002222, TC-002301, TC-002392<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-002128** (BR4_TS1_TC9) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002176 (BR4_TS2_TC7) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002222 (BR4_TS3_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-002301 (BR4_TS4_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-002392 (BR4_TS6_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-002128** (BR4_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002128.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002128.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021281",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
          "VariableInformation": "86646892"  // ❌ ACTUAL "86646892" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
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
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `86646892` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '86646892' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-002128.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002128.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>09849924</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-002176</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>86646892</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-002128</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>52241223</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-002222</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>77435626</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-002301</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>87613271</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-002392</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-002455**<br>**Test case IDs:** TC-002455<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-002455** (BR4_TS7_TC17) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-002455** (BR4_TS7_TC17) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-002455.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002455.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5567313047278453",
      "CardDiscretionaryBlockData": "31082014966690206012",
      "EncryptedPINBlockData": "D21873045E03DBFF896C052E6DF3BC686931",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "024551",
      "ApprovalNumber": "5X07SR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "TokenPANSuffix": "5214",  // ❌ ACTUAL "5214" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `5214` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-002455.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002455.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>5214</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-002455</td></tr></tbody></table>

</details>

---

## Defect 22: Fleet card request is sent without the Fleet Data Segment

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-002683**<br>**Test case IDs:** TC-002683<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-002683** (BR4_TS156_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-013` · Medium

</td>
<td align="left" valign="top">

**A fleet card financial transaction request includes Data Segment No. 101.**<br><br>**Why this is a defect:** 2026-5 states that the Fleet Data Segment is included in all fleet card transaction requests.<br><br>**Effect:** The fleet prompts are missing, so the request does not represent a fleet transaction; a negative test targeting another field fails for this unintended reason.<br><br>**Fix:** Include the Fleet Data Segment; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - A fleet card request is sent without the Fleet Data Segment, which p.226 includes in all fleet card transaction requests (the test's declared target is the Prompt Code).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.226 (12-9)**, 12.2 Fleet Data Segment: "The Fleet Data Segment is included in all fleet card transaction requests." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=226>)

</td>
<td align="left" valign="top">

**Worked example - TC-002683** (BR4_TS156_TC1) · Negative · N-C2 · negative class length_exceeded<br>**Name:** *BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-002683.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002683.json>)) 🎯 negative target: Standard Message Data Segment/PromptCode

```jsonc
{
  "EMV Financial Transaction Request": {  // ❌ MISSING  → ✅ EXPECTED: Fleet Data Segment (Data Segment No. 101)
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "128",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": "AAAAA",
      "AccountNumber": "599256238382804644840863",
      "CardDiscretionaryBlockData": "904329273961613165774982721291182298661233260636895",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "026831",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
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
      "EMVAdditionalInformation": "SZMWY4VX0DK09GX18A7LS6DEP2JAMLG7XJABRM1VL51AJNLFG45A9PZG0WKH4KNT7PCH75601JM48S08AVE9BDUDPICIDXK2ME02WKNU52BR7KWZA4QJ65Z8KE4X7E1LN2N80P2613QK5T4MV5E1RZY7G2J6SGPLLQO617UTAOSWULI6K7HIB6MNZNC9B4B254PZYQ8Z1X6PB11UNP8XCSCNEEG90MDD4B4SR6D8H9BOL0A3SGLBK4JKHJTTJGMOKWLXRL7L120XU2G6LUYROS4PJC8XD4C43J27V1CIHSPVPD9T06THE2P7RBVIEU3FAG0232RZM6YB6T677GL4QXPN3TH8IDDE7HQHKOAK60NV1M2PG6M5X43WB6WGQWB5CFGWWK2WCIW80RZTS2PK7NVTHXEI5D8W4UYF42AMI3ZROSVMJZ8NKLD7CGBR7AJBHW116ICDSGP0QZHGI239TSUFJHLTPUBOXNEVNUIF7AARXTZOPUQDUEGDBG3VVYF46N0LHQII3WIXBYGVZ39WB43OX30JRA72SBON0T1A6MQHPGI9333L56K8EH6Y2CEYLBDE7ZQB3UXUL599HZZZ10NSAQD4SGV3ICXZZ422R8HDEP31X981375825VXSPDF4B1YM8Y88EVF88V8X0ML1UTYTNXA3CS9AMSHGYFGWZ0GB3ZFMQRJYY4V1ONOUFPEVU9FZ4QD11T7WQRPML59F907LZ61L0RPD1PI252YJBVA409WX4AFZC6WZA8I08UE88YRM6EWKO3H9GY5XNZJD9W6YOB2U5JB01B3ZXT2VL3OR3KLQN5ZJIS5PJHIV5MPJ0KI4VMRZO8AAYXJ2A7HBTC6LY5C11G15ZIW20Q3T3YUGB6QS5BYNPUM1B4Y7T8UAOM5859RZ55GQ0RO027YVTEC3D8EZCK4QISG392QNGTQRVQ9K2JO2FNMYI4UE98CIZWRXJGKUGNTEDRW05FP7N7L"
    }
  }
}
```

**What is wrong:** Step 1 **Fleet Data Segment → **<br>• **Actual** = `(absent)` ❌<br>• **Expected** = Fleet Data Segment (Data Segment No. 101) ✅<br>• **Note**: EMV Financial Transaction Request of a fleet card program<br><br>**Check by hand:** [TD-TC-002683.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002683.json>) → `/EMV Financial Transaction Request/Fleet Data Segment` → [PDF p.226](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=226>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Fleet Data Segment</code></td><td><code>(absent)</code></td><td>Fleet Data Segment (Data Segment No. 101)</td><td>1</td><td>TC-002683</td></tr></tbody></table>

</details>

---

## Defect 23: Loyalty card information sent on a transaction type that cannot carry it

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

23

</td>
<td align="left" valign="top">

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-002693**<br>**Test case IDs:** TC-002693<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-002693** (BR4_TS150_TC1) - BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-016` · Medium

</td>
<td align="left" valign="top">

**The Loyalty Card Data Segment accompanies only Purchase/Capture, Purchase Reversal and Time-out Reversal requests (besides the loyalty functions themselves).**<br><br>**Why this is a defect:** 2026-5 lists Purchase/Capture, Purchase Reversal and Time-out Reversal as the point-of-sale transactions that can include loyalty card information.<br><br>**Effect:** The loyalty data travels on a transaction that cannot carry it, so the loyalty behaviour under test is undefined.<br><br>**Fix:** Remove the loyalty segment from these steps or use a supported transaction type.<br><br>**Review:** ❌ confirmed - Loyalty card data is sent on Authorization Only, Mail/Phone, Merchandise Return, Cancellation, Balance Inquiry and Account Verification; 10.9.2 (p.135) allows it only on Purchase/Capture, Purchase Reversal and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.135 (10-56)**, 10.9.2 Supported Transaction Types: "The following point-of-sale transactions can include loyalty card information:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=135>)

</td>
<td align="left" valign="top">

**Worked example - TC-002693** (BR4_TS150_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contactless Chip Authorization Only Required field Payment Tender Type sent empty → declined*<br>**Test case design:** AUTH_ONLY / EMV_CONTACTLESS; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-002693.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002693.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "06",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "088",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "080"
      },
      "AccountNumber": "5533507878052991",
      "CardDiscretionaryBlockData": "31052011608336395112",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "026931",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
      "SegmentType": "",  // ❌ ACTUAL "" → ✅ EXPECTED: no Loyalty Card Data Segment on this transaction type  [D-PRG-016]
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
      "LoyaltyTrack2Data": "06444781108734218259443951260514906613",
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
          "VariableInformation": "071"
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
      "EMVAdditionalInformation": "QW4YAZP2G58QXJ027CQOM0YC1A7CMTPT425OEBG77XWGPMFJ58F5UAKMADU8Q0YDDCT446492HC1K611I9LHNIBWF030MJ26H6INA3919HRM5EJCTIUUJJ1IK4MHLUS4RU2FT5UWAPO41YSP0HZLGFLZRAA131GFOMI0FZGB1CGBF1MZSBIDFPDP5AD3YMYPUXBAJ7I9JO6JG51UL1IBGANFV64AY5KKU29JRBLA766CCCPUBMQ9V92D7JELSK701ACUD17OP3XG83XU7YB0LWFO65NCDPIONUGB6D5DAJ5S6WMZJPA4YDXSZ9KKXF5BN0PFDEXJUBW5DZHMSVWEAAUSLN5GO0B4WWFLKWH4S76EMIDHOOZANPUYZO5E2S5GP8PNH8SPJUV76XWPJH0AHEO9U24XTT9MK3WBP3NMOFC6C2370FIMV03WWLDFHP2EM2OZF0IZVBT9VOZAU68DDZPL5CHWXK530X3S0IU3QZS6H5NXAAFSMG4PO5IIBYCTS96OH3EG5V3DICYT1UPBNU06JWJ4G87P6B3EOM88DUL3X53AB4PQTXR6LDFPXRT4U9OYO5BJI3EZ8MGPGPYQEZ9OGBZ89ZKU63HFEDPNYTVAPXWWR523CB7X2G3E8LM1FUCYKIB0ZWARNDU0D7SSUXCC1C8VXFDDEHT82KU58SWZONCWMKTTBP6I3ZT8LOEUJNLAODLZ3DC0FRPOZW6ZLKWB409GGKB27MCUYCBCLT8HQYCSURTF29Q51H1CXH9Y0KL6PWQW615C9KW6LFXQGYHSWS2M955N1UFDNPGWV4G6WR5RTXUMCLQBYA7EL78VMBE9FF71F0WNZYCFICTU870S9LYTRXC8LLQ91BVRL5QCSU8WOH38RKBDO80QWYD1AZPAWEX2ITBRJFZKKZ72EDRYJ6SMGZ3RJQRRS24T0IVU03NL30VC3HYMXTVBQ50FMHZFFOJ8YM20AOU8AEN73XIC"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = no Loyalty Card Data Segment on this transaction type ✅<br>• **Note**: Transaction Type POS Authorization Only<br><br>**Check by hand:** [TD-TC-002693.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002693.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType` → [PDF p.135](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=135>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRG-016 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>no Loyalty Card Data Segment on this transaction type</td><td>1</td><td>TC-002693</td></tr></tbody></table>

</details>

---

## Defect 24: Step message label does not match the transaction actually sent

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

24

</td>
<td align="left" valign="top">

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>**Example:** **TC-002589**<br>**Test case IDs:** TC-002589<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-002589** (BR4_TS19_TC6) - BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-002589** (BR4_TS19_TC6) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MANUAL; step 1 return (Transaction Type 7, entry mode 01) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 01) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

```jsonc
{
  "step": 2,
  "category": "VOID_RETURN",
  "category_label": "Void of a Merchandise Return",
  "role": "void_return",
  "message": "Purchase Reversal",  // ❌ ACTUAL "Purchase Reversal" → ✅ EXPECTED: Void of a Merchandise Return  [D-DSN-002]
  "code": "U",
  "prompt_code": null,
  "entry_code": "01",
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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-002589.step1.return.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002589.step1.return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "110",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "080"
      },
      "AccountNumber": "5564877575367683",
      "CardDiscretionaryBlockData": "0631",
      "EncryptedPINBlockData": "B842B4C830AFC04812017B3FC89B8DBAE8B3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "025891",
      "ApprovalNumber": "H44BFU",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
          "VariableInformation": "011"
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-002589.step2.void-return.json](<../../../Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002589.step2.void-return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "110",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "U",
        "CardType": "080"
      },
      "AccountNumber": "5564877575367683",
      "CardDiscretionaryBlockData": "0631",
      "EncryptedPINBlockData": "3E8620FB63B8E5F2205A3B78B74C49757968",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "025891",
      "ApprovalNumber": "W02BS5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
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
          "VariableInformation": "011"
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/mastercard_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-002589 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 11 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)<br>• 21 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011555Z` · 2026-12-13 01:16 UTC
