# Full-run-11_Dec - interlink_debit (BR54 BUYPASS ATL105 Interlink Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/interlink_debit](<../../../Full-run-11_Dec/interlink_debit>) - BR `interlink_debit` (BR54 BUYPASS ATL105 Interlink Debit, build `full-atl105-fae21512b7`), validated only from this run's own files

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

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 398; **status_reasons:** `pending_sme` 398 · `needs_client_input` 231 · `requires_review` 389 (of 398 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 398 of these test cases (status_reasons: `pending_sme` 398 · `needs_client_input` 231 · `requires_review` 389).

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

Rules on 100%: 648/648 test data files and 398/398 test cases evaluated by 142 rules; AI review: 43/43 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**19 defects** (15 test data · 4 test design · 0 BR / scenario) in 398 test cases and 648 test data files; High 10 · Medium 8 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>177</td><td>273</td></tr>
<tr><td>3</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>200</td><td>206</td></tr>
<tr><td>4</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>158</td><td>164</td></tr>
<tr><td>5</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>54</td><td>54</td></tr>
<tr><td>6</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>6</td><td>6</td></tr>
<tr><td>7</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>8</td><td><code>D-PRG-008</code> Time-out reversal of a debit completion</td><td>Test design defect</td><td>High</td><td>6</td><td>0</td></tr>
<tr><td>9</td><td><code>D-PRG-004</code> EMV request sent for a transaction type not supported for EMV</td><td>Test design defect</td><td>High</td><td>3</td><td>3</td></tr>
<tr><td>10</td><td><code>D-PRG-007</code> Transaction type not supported for debit card processing</td><td>Test design defect</td><td>High</td><td>3</td><td>0</td></tr>
<tr><td>11</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>208</td><td>232</td></tr>
<tr><td>12</td><td><code>D-LIF-019</code> Debit void or completion sends full card discretionary (track) data</td><td>Test data defect</td><td>Medium</td><td>64</td><td>70</td></tr>
<tr><td>13</td><td><code>D-LIF-008</code> Follow-up POS entry mode does not persist from the original transaction</td><td>Test data defect</td><td>Medium</td><td>10</td><td>11</td></tr>
<tr><td>14</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>6</td><td>6</td></tr>
<tr><td>15</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>6</td><td>6</td></tr>
<tr><td>16</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>6</td><td>6</td></tr>
<tr><td>17</td><td><code>D-EMV-011</code> EMV Additional Information must use indicator 001 with EMVYES or EMVNOT</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>18</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>19</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>12</td><td>0</td></tr>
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

**398 test cases · 594 test data files** (356 positive / 42 negative)<br>**DEV status of these test cases:** `pending_sme` 398 · `needs_client_input` 231 · `requires_review` 389<br>**Example:** **TC-015704**<br>**Test case IDs:** TC-015704..TC-015743, TC-015745..TC-015786, TC-015788..TC-015793, TC-015795..TC-015799, TC-015801..TC-015802, TC-015809..TC-015824, TC-015827, TC-015829..TC-015832, TC-015834..TC-015838, TC-015840..TC-015841, TC-015848..TC-015863, TC-015865..TC-015866, TC-015868..TC-015871, TC-015873..TC-015877, TC-015879..TC-015880, TC-015887..TC-015902, TC-015904..TC-015905, TC-015907..TC-015910, TC-015912..TC-015916, TC-015918..TC-015919, TC-015926..TC-015942, TC-015944..TC-015945, TC-015947..TC-015968, TC-015970..TC-015990, TC-015992..TC-016009, TC-016011..TC-016074, TC-016076..TC-016082, TC-016084..TC-016089, TC-016091..TC-016116, TC-016118..TC-016122, TC-016124..TC-016127, TC-016129..TC-016145, TC-016147..TC-016154<br>

<details><summary>All 398 test cases (ID - name)</summary>

• **TC-015704** (BR54_TS1_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-015705 (BR54_TS1_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015706 (BR54_TS1_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015707 (BR54_TS1_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-015708 (BR54_TS1_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-015709 (BR54_TS1_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015710 (BR54_TS1_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015711 (BR54_TS1_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015712 (BR54_TS1_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-015713 (BR54_TS1_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-015714 (BR54_TS1_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015715 (BR54_TS1_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-015716 (BR54_TS1_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-015717 (BR54_TS1_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-015718 (BR54_TS1_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015719 (BR54_TS1_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-015720 (BR54_TS1_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-015721 (BR54_TS1_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-015722 (BR54_TS1_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015723 (BR54_TS1_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015724 (BR54_TS1_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-015725 (BR54_TS1_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-015726 (BR54_TS1_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-015727 (BR54_TS1_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-015728 (BR54_TS1_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015729 (BR54_TS1_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015730 (BR54_TS1_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-015731 (BR54_TS1_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015732 (BR54_TS1_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-015733 (BR54_TS1_TC31) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015734 (BR54_TS1_TC32) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015735 (BR54_TS1_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015736 (BR54_TS1_TC34) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015737 (BR54_TS1_TC35) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015738 (BR54_TS1_TC36) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015739 (BR54_TS1_TC37) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015740 (BR54_TS1_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015741 (BR54_TS1_TC39) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015742 (BR54_TS1_TC40) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015743 (BR54_TS1_TC41) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-015745 (BR54_TS1_TC42) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015746 (BR54_TS1_TC43) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-015747 (BR54_TS1_TC44) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015748 (BR54_TS1_TC45) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015749 (BR54_TS1_TC46) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015750 (BR54_TS1_TC47) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-015751 (BR54_TS2_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-015752 (BR54_TS2_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015753 (BR54_TS2_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015754 (BR54_TS2_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-015755 (BR54_TS2_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-015756 (BR54_TS2_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015757 (BR54_TS2_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015758 (BR54_TS2_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015759 (BR54_TS2_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-015760 (BR54_TS2_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-015761 (BR54_TS2_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015762 (BR54_TS2_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-015763 (BR54_TS2_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-015764 (BR54_TS2_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-015765 (BR54_TS2_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015766 (BR54_TS2_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-015767 (BR54_TS2_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-015768 (BR54_TS2_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-015769 (BR54_TS2_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015770 (BR54_TS2_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-015771 (BR54_TS2_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-015772 (BR54_TS2_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-015773 (BR54_TS2_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-015774 (BR54_TS2_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015775 (BR54_TS2_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-015776 (BR54_TS2_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015777 (BR54_TS2_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015778 (BR54_TS2_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015779 (BR54_TS2_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015780 (BR54_TS2_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015781 (BR54_TS2_TC31) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015782 (BR54_TS2_TC32) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015783 (BR54_TS2_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015784 (BR54_TS2_TC34) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015785 (BR54_TS2_TC35) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015786 (BR54_TS2_TC36) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-015788 (BR54_TS2_TC37) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015789 (BR54_TS2_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-015790 (BR54_TS2_TC39) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015791 (BR54_TS3_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015792 (BR54_TS3_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015793 (BR54_TS3_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015795 (BR54_TS3_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015796 (BR54_TS3_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015797 (BR54_TS3_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015798 (BR54_TS3_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015799 (BR54_TS3_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015801 (BR54_TS3_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015802 (BR54_TS3_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015809 (BR54_TS3_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015810 (BR54_TS3_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015811 (BR54_TS3_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015812 (BR54_TS3_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-015813 (BR54_TS3_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015814 (BR54_TS3_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-015815 (BR54_TS3_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015816 (BR54_TS3_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015817 (BR54_TS3_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015818 (BR54_TS3_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015819 (BR54_TS3_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015820 (BR54_TS3_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015821 (BR54_TS3_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015822 (BR54_TS3_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015823 (BR54_TS3_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015824 (BR54_TS3_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015827 (BR54_TS3_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015829 (BR54_TS3_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015830 (BR54_TS4_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015831 (BR54_TS4_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015832 (BR54_TS4_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015834 (BR54_TS4_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015835 (BR54_TS4_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015836 (BR54_TS4_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015837 (BR54_TS4_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015838 (BR54_TS4_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015840 (BR54_TS4_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015841 (BR54_TS4_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015848 (BR54_TS4_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015849 (BR54_TS4_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015850 (BR54_TS4_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015851 (BR54_TS4_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015852 (BR54_TS4_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015853 (BR54_TS4_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015854 (BR54_TS4_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015855 (BR54_TS4_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015856 (BR54_TS4_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015857 (BR54_TS4_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015858 (BR54_TS4_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015859 (BR54_TS4_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015860 (BR54_TS4_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015861 (BR54_TS4_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015862 (BR54_TS4_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015863 (BR54_TS4_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015865 (BR54_TS4_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015866 (BR54_TS4_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015868 (BR54_TS4_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015869 (BR54_TS5_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015870 (BR54_TS5_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015871 (BR54_TS5_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015873 (BR54_TS5_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015874 (BR54_TS5_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015875 (BR54_TS5_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015876 (BR54_TS5_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015877 (BR54_TS5_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015879 (BR54_TS5_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015880 (BR54_TS5_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015887 (BR54_TS5_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015888 (BR54_TS5_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015889 (BR54_TS5_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015890 (BR54_TS5_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015891 (BR54_TS5_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015892 (BR54_TS5_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015893 (BR54_TS5_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015894 (BR54_TS5_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015895 (BR54_TS5_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015896 (BR54_TS5_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015897 (BR54_TS5_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015898 (BR54_TS5_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015899 (BR54_TS5_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015900 (BR54_TS5_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015901 (BR54_TS5_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015902 (BR54_TS5_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015904 (BR54_TS5_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015905 (BR54_TS5_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015907 (BR54_TS5_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015908 (BR54_TS6_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015909 (BR54_TS6_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015910 (BR54_TS6_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015912 (BR54_TS6_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015913 (BR54_TS6_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015914 (BR54_TS6_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015915 (BR54_TS6_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015916 (BR54_TS6_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015918 (BR54_TS6_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015919 (BR54_TS6_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015926 (BR54_TS6_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015927 (BR54_TS6_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015928 (BR54_TS6_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015929 (BR54_TS6_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015930 (BR54_TS6_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015931 (BR54_TS6_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015932 (BR54_TS6_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015933 (BR54_TS6_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015934 (BR54_TS6_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015935 (BR54_TS6_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015936 (BR54_TS6_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015937 (BR54_TS6_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015938 (BR54_TS6_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015939 (BR54_TS6_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015940 (BR54_TS6_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015941 (BR54_TS6_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015942 (BR54_TS6_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015944 (BR54_TS6_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015945 (BR54_TS6_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015947 (BR54_TS6_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015948 (BR54_TS7_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-015949 (BR54_TS7_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015950 (BR54_TS7_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015951 (BR54_TS7_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-015952 (BR54_TS7_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Enabler Verification Value → approved<br>• TC-015953 (BR54_TS7_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-015954 (BR54_TS7_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-015955 (BR54_TS7_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015956 (BR54_TS7_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015957 (BR54_TS7_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-015958 (BR54_TS7_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-015959 (BR54_TS7_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015960 (BR54_TS7_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015961 (BR54_TS7_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015962 (BR54_TS7_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015963 (BR54_TS7_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015964 (BR54_TS7_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015965 (BR54_TS7_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015966 (BR54_TS7_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015967 (BR54_TS7_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-015968 (BR54_TS7_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015970 (BR54_TS8_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-015971 (BR54_TS8_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015972 (BR54_TS8_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015973 (BR54_TS8_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-015974 (BR54_TS8_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Enabler Verification Value → approved<br>• TC-015975 (BR54_TS8_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-015976 (BR54_TS8_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-015977 (BR54_TS8_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015978 (BR54_TS8_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015979 (BR54_TS8_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-015980 (BR54_TS8_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-015981 (BR54_TS8_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015982 (BR54_TS8_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015983 (BR54_TS8_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015984 (BR54_TS8_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015985 (BR54_TS8_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015986 (BR54_TS8_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015987 (BR54_TS8_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015988 (BR54_TS8_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015989 (BR54_TS8_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-015990 (BR54_TS8_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015992 (BR54_TS9_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-015993 (BR54_TS9_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015994 (BR54_TS9_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015995 (BR54_TS9_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-015996 (BR54_TS9_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Enabler Verification Value → approved<br>• TC-015997 (BR54_TS9_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-015998 (BR54_TS9_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015999 (BR54_TS9_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016000 (BR54_TS9_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016001 (BR54_TS9_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-016002 (BR54_TS9_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-016003 (BR54_TS9_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-016004 (BR54_TS9_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-016005 (BR54_TS9_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-016006 (BR54_TS9_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-016007 (BR54_TS9_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016008 (BR54_TS9_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-016009 (BR54_TS9_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-016011 (BR54_TS10_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016012 (BR54_TS10_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016013 (BR54_TS10_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016014 (BR54_TS10_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016015 (BR54_TS10_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Enabler Verification Value → approved (support to confirm)<br>• TC-016016 (BR54_TS10_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016017 (BR54_TS10_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016018 (BR54_TS10_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016019 (BR54_TS10_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016020 (BR54_TS10_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016021 (BR54_TS10_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016022 (BR54_TS10_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-016023 (BR54_TS10_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016024 (BR54_TS10_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016025 (BR54_TS10_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016026 (BR54_TS10_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016027 (BR54_TS10_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016028 (BR54_TS10_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016029 (BR54_TS10_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016030 (BR54_TS11_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016031 (BR54_TS11_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016032 (BR54_TS11_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016033 (BR54_TS11_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016034 (BR54_TS11_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Enabler Verification Value → approved (support to confirm)<br>• TC-016035 (BR54_TS11_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016036 (BR54_TS11_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016037 (BR54_TS11_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016038 (BR54_TS11_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016039 (BR54_TS11_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016040 (BR54_TS11_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016041 (BR54_TS11_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-016042 (BR54_TS11_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016043 (BR54_TS11_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016044 (BR54_TS11_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016045 (BR54_TS11_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016046 (BR54_TS11_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016047 (BR54_TS11_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016048 (BR54_TS11_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016049 (BR54_TS12_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016050 (BR54_TS12_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016051 (BR54_TS12_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016052 (BR54_TS12_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016053 (BR54_TS12_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Enabler Verification Value → approved (support to confirm)<br>• TC-016054 (BR54_TS12_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016055 (BR54_TS12_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016056 (BR54_TS12_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016057 (BR54_TS12_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016058 (BR54_TS12_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016059 (BR54_TS12_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016060 (BR54_TS12_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-016061 (BR54_TS12_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016062 (BR54_TS12_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016063 (BR54_TS12_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016064 (BR54_TS12_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016065 (BR54_TS12_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016066 (BR54_TS12_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016067 (BR54_TS12_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016068 (BR54_TS13_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-016069 (BR54_TS13_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016070 (BR54_TS13_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016071 (BR54_TS13_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016072 (BR54_TS13_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016073 (BR54_TS13_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016074 (BR54_TS13_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-016076 (BR54_TS14_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-016077 (BR54_TS14_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016078 (BR54_TS14_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016079 (BR54_TS14_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016080 (BR54_TS14_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016081 (BR54_TS14_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016082 (BR54_TS14_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-016084 (BR54_TS15_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016085 (BR54_TS15_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016086 (BR54_TS15_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016087 (BR54_TS15_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016088 (BR54_TS15_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016089 (BR54_TS15_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016091 (BR54_TS16_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016092 (BR54_TS16_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016093 (BR54_TS16_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016094 (BR54_TS16_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016095 (BR54_TS16_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016096 (BR54_TS16_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016097 (BR54_TS16_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016098 (BR54_TS17_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016099 (BR54_TS17_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016100 (BR54_TS17_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016101 (BR54_TS17_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016102 (BR54_TS17_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016103 (BR54_TS17_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016104 (BR54_TS17_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016105 (BR54_TS18_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016106 (BR54_TS18_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016107 (BR54_TS18_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016108 (BR54_TS18_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016109 (BR54_TS18_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016110 (BR54_TS18_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016111 (BR54_TS18_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016112 (BR54_TS19_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved<br>• TC-016113 (BR54_TS19_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 012]<br>• TC-016114 (BR54_TS19_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 013]<br>• TC-016115 (BR54_TS19_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016116 (BR54_TS19_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-016118 (BR54_TS20_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved<br>• TC-016119 (BR54_TS20_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 012]<br>• TC-016120 (BR54_TS20_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 013]<br>• TC-016121 (BR54_TS20_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016122 (BR54_TS20_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-016124 (BR54_TS21_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016125 (BR54_TS21_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-016126 (BR54_TS21_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-016127 (BR54_TS21_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016129 (BR54_TS22_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016130 (BR54_TS22_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-016131 (BR54_TS22_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-016132 (BR54_TS22_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016133 (BR54_TS22_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016134 (BR54_TS23_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved (support to confirm)<br>• TC-016135 (BR54_TS23_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-016136 (BR54_TS23_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-016137 (BR54_TS23_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016138 (BR54_TS23_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016139 (BR54_TS24_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-016140 (BR54_TS24_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-016141 (BR54_TS24_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-016142 (BR54_TS24_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016143 (BR54_TS24_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016144 (BR54_TS8_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined<br>• TC-016145 (BR54_TS3_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture Required field Prompt Code omitted → declined<br>• TC-016147 (BR54_TS19_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Account Number omitted → declined<br>• TC-016148 (BR54_TS13_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-016149 (BR54_TS14_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Card Sequence Number one byte over its documented maximum length (3) → declined<br>• TC-016150 (BR54_TS19_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Terminal Identifier sent empty → declined<br>• TC-016151 (BR54_TS1_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined<br>• TC-016152 (BR54_TS8_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number one byte over its documented maximum length (6) → declined<br>• TC-016153 (BR54_TS20_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Local Date and Local Time one byte over its documented maximum length (10) → declined<br>• TC-016154 (BR54_TS7_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-015704** (BR54_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-015704.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015704.json>))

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
      "AccountNumber": "224069083684153839367791",
      "CardDiscretionaryBlockData": "337594429013313090723707259597543057658303006895729",
      "EncryptedPINBlockData": "06B56647A9A77E400CA668BFC7FDA6482D19",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157041",
      "ApprovalNumber": "DY5KBW",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601269C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086B229217E0D5C7679F2701809F3303E0F0C89F34034203009F3501229F3602CD289F37048F0D5C889F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-015704.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015704.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 594 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>1</td><td>TC-016147</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>128</code></td><td>146</td><td>1</td><td>TC-016150</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-016144</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>145</code></td><td>163</td><td>3</td><td>TC-016148, TC-016149, TC-016154</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>152</code></td><td>170</td><td>2</td><td>TC-016152, TC-016153</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>4</td><td>TC-015735 (step 2), TC-015778 (step 2), TC-015960 (step 2), TC-015982 (step 2)</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>10</td><td>TC-016112, TC-016113, TC-016114, TC-016115, TC-016116, TC-016118, TC-016119, TC-016120, TC-016121, TC-016122</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>144</td><td>TC-015704, TC-015705, TC-015706, TC-015707, TC-015708, TC-015709, TC-015710, TC-015711, TC-015712, TC-015713, TC-015714, TC-015715, TC-015716, TC-015717, TC-015718, TC-015719, TC-015720, TC-015721, TC-015722, TC-015723, TC-015724, TC-015725, TC-015726, TC-015727, TC-015728, TC-015729, TC-015730, TC-015731, TC-015732, TC-015733, TC-015734, TC-015735, TC-015736, TC-015737, TC-015737 (step 3), TC-015738, TC-015739, TC-015740, TC-015741, TC-015742, TC-015743, TC-015745, TC-015746, TC-015747, TC-015748, TC-015749, TC-015750, TC-015751, TC-015752, TC-015753, TC-015754, TC-015755, TC-015756, TC-015757, TC-015758, TC-015759, TC-015760, TC-015761, TC-015762, TC-015763, TC-015764, TC-015765, TC-015766, TC-015767, TC-015768, TC-015769, TC-015770, TC-015771, TC-015772, TC-015773, TC-015774, TC-015775, TC-015776, TC-015777, TC-015778, TC-015779, TC-015780, TC-015780 (step 3), TC-015781, TC-015782, TC-015783, TC-015784, TC-015785, TC-015786, TC-015788, TC-015789, TC-015790, TC-015948, TC-015949, TC-015950, TC-015951, TC-015952, TC-015953, TC-015954, TC-015955, TC-015956, TC-015957, TC-015958, TC-015959, TC-015960, TC-015961, TC-015962, TC-015963, TC-015964, TC-015965, TC-015966, TC-015967, TC-015968, TC-015970, TC-015971, TC-015972, TC-015973, TC-015974, TC-015975, TC-015976, TC-015977, TC-015978, TC-015979, TC-015980, TC-015981, TC-015982, TC-015983, TC-015984, TC-015985, TC-015986, TC-015987, TC-015988, TC-015989, TC-015990, TC-016068, TC-016069, TC-016070, TC-016071, TC-016072, TC-016073, TC-016074, TC-016076, TC-016077, TC-016078, TC-016079, TC-016080, TC-016081, TC-016082, TC-016151</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-016145</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>8</td><td>TC-015817 (step 2), TC-015856 (step 2), TC-015895 (step 2), TC-015935 (step 2), TC-016004 (step 2), TC-016023 (step 2), TC-016042 (step 2), TC-016061 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>19</td><td>TC-016124, TC-016125, TC-016126, TC-016127, TC-016129, TC-016130, TC-016131, TC-016132, TC-016133, TC-016134, TC-016135, TC-016136, TC-016137, TC-016138, TC-016139, TC-016140, TC-016141, TC-016142, TC-016143</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>18</td><td>TC-015733 (step 2), TC-015734 (step 2), TC-015776 (step 2), TC-015777 (step 2), TC-015815 (step 2), TC-015816 (step 2), TC-015854 (step 2), TC-015855 (step 2), TC-015893 (step 2), TC-015894 (step 2), TC-015933 (step 2), TC-015934 (step 2), TC-015959 (step 2), TC-015981 (step 2), TC-016003 (step 2), TC-016022 (step 2), TC-016041 (step 2), TC-016060 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>382</td><td>TC-015731 (step 2), TC-015732 (step 2), TC-015736 (step 2), TC-015736 (step 3), TC-015737 (step 2), TC-015738 (step 2), TC-015739 (step 2), TC-015739 (step 3), TC-015739 (step 4), TC-015740 (step 2), TC-015741 (step 2), TC-015774 (step 2), TC-015775 (step 2), TC-015779 (step 2), TC-015779 (step 3), TC-015780 (step 2), TC-015781 (step 2), TC-015782 (step 2), TC-015782 (step 3), TC-015782 (step 4), TC-015783 (step 2), TC-015784 (step 2), TC-015791, TC-015792, TC-015793, TC-015795, TC-015796, TC-015797, TC-015798, TC-015799, TC-015801, TC-015802, TC-015809, TC-015810, TC-015811, TC-015812, TC-015813, TC-015813 (step 2), TC-015814, TC-015814 (step 2), TC-015815, TC-015816, TC-015817, TC-015818, TC-015818 (step 2), TC-015818 (step 3), TC-015819, TC-015819 (step 2), TC-015819 (step 3), TC-015820, TC-015820 (step 2), TC-015821, TC-015821 (step 2), TC-015821 (step 3), TC-015821 (step 4), TC-015822, TC-015822 (step 2), TC-015823, TC-015823 (step 2), TC-015824, TC-015827, TC-015829, TC-015830, TC-015831, TC-015832, TC-015834, TC-015835, TC-015836, TC-015837, TC-015838, TC-015840, TC-015841, TC-015848, TC-015849, TC-015850, TC-015851, TC-015852, TC-015852 (step 2), TC-015853, TC-015853 (step 2), TC-015854, TC-015855, TC-015856, TC-015857, TC-015857 (step 2), TC-015857 (step 3), TC-015858, TC-015858 (step 2), TC-015858 (step 3), TC-015859, TC-015859 (step 2), TC-015860, TC-015860 (step 2), TC-015860 (step 3), TC-015860 (step 4), TC-015861, TC-015861 (step 2), TC-015862, TC-015862 (step 2), TC-015863, TC-015865, TC-015866, TC-015868, TC-015869, TC-015870, TC-015871, TC-015873, TC-015874, TC-015875, TC-015876, TC-015877, TC-015879, TC-015880, TC-015887, TC-015888, TC-015889, TC-015890, TC-015891, TC-015891 (step 2), TC-015892, TC-015892 (step 2), TC-015893, TC-015894, TC-015895, TC-015896, TC-015896 (step 2), TC-015896 (step 3), TC-015897, TC-015897 (step 2), TC-015897 (step 3), TC-015898, TC-015898 (step 2), TC-015899, TC-015899 (step 2), TC-015899 (step 3), TC-015899 (step 4), TC-015900, TC-015900 (step 2), TC-015901, TC-015901 (step 2), TC-015902, TC-015904, TC-015905, TC-015907, TC-015908, TC-015909, TC-015910, TC-015912, TC-015913, TC-015914, TC-015915, TC-015916, TC-015918, TC-015919, TC-015926, TC-015927, TC-015928, TC-015929, TC-015930, TC-015931, TC-015931 (step 2), TC-015932, TC-015932 (step 2), TC-015933, TC-015934, TC-015935, TC-015936, TC-015936 (step 2), TC-015936 (step 3), TC-015937, TC-015937 (step 2), TC-015937 (step 3), TC-015938, TC-015938 (step 2), TC-015939, TC-015939 (step 2), TC-015939 (step 3), TC-015939 (step 4), TC-015940, TC-015940 (step 2), TC-015941, TC-015941 (step 2), TC-015942, TC-015944, TC-015945, TC-015947, TC-015953 (step 2), TC-015954 (step 2), TC-015955 (step 2), TC-015955 (step 3), TC-015956 (step 2), TC-015956 (step 3), TC-015957 (step 2), TC-015958 (step 2), TC-015961 (step 2), TC-015962 (step 2), TC-015963 (step 2), TC-015963 (step 3), TC-015964 (step 2), TC-015965 (step 2), TC-015968 (step 2), TC-015975 (step 2), TC-015976 (step 2), TC-015977 (step 2), TC-015977 (step 3), TC-015978 (step 2), TC-015978 (step 3), TC-015979 (step 2), TC-015980 (step 2), TC-015983 (step 2), TC-015984 (step 2), TC-015985 (step 2), TC-015985 (step 3), TC-015986 (step 2), TC-015987 (step 2), TC-015990 (step 2), TC-015992, TC-015993, TC-015994, TC-015995, TC-015996, TC-015997, TC-015997 (step 2), TC-015998, TC-015998 (step 2), TC-015999, TC-015999 (step 2), TC-015999 (step 3), TC-016000, TC-016000 (step 2), TC-016000 (step 3), TC-016001, TC-016001 (step 2), TC-016002, TC-016002 (step 2), TC-016003, TC-016004, TC-016005, TC-016005 (step 2), TC-016005 (step 3), TC-016006, TC-016006 (step 2), TC-016007, TC-016007 (step 2), TC-016008, TC-016009, TC-016009 (step 2), TC-016011, TC-016012, TC-016013, TC-016014, TC-016015, TC-016016, TC-016016 (step 2), TC-016017, TC-016017 (step 2), TC-016018, TC-016018 (step 2), TC-016018 (step 3), TC-016019, TC-016019 (step 2), TC-016019 (step 3), TC-016020, TC-016020 (step 2), TC-016021, TC-016021 (step 2), TC-016022, TC-016023, TC-016024, TC-016024 (step 2), TC-016024 (step 3), TC-016025, TC-016025 (step 2), TC-016026, TC-016026 (step 2), TC-016027, TC-016028, TC-016028 (step 2), TC-016029, TC-016030, TC-016031, TC-016032, TC-016033, TC-016034, TC-016035, TC-016035 (step 2), TC-016036, TC-016036 (step 2), TC-016037, TC-016037 (step 2), TC-016037 (step 3), TC-016038, TC-016038 (step 2), TC-016038 (step 3), TC-016039, TC-016039 (step 2), TC-016040, TC-016040 (step 2), TC-016041, TC-016042, TC-016043, TC-016043 (step 2), TC-016043 (step 3), TC-016044, TC-016044 (step 2), TC-016045, TC-016045 (step 2), TC-016046, TC-016047, TC-016047 (step 2), TC-016048, TC-016049, TC-016050, TC-016051, TC-016052, TC-016053, TC-016054, TC-016054 (step 2), TC-016055, TC-016055 (step 2), TC-016056, TC-016056 (step 2), TC-016056 (step 3), TC-016057, TC-016057 (step 2), TC-016057 (step 3), TC-016058, TC-016058 (step 2), TC-016059, TC-016059 (step 2), TC-016060, TC-016061, TC-016062, TC-016062 (step 2), TC-016062 (step 3), TC-016063, TC-016063 (step 2), TC-016064, TC-016064 (step 2), TC-016065, TC-016066, TC-016066 (step 2), TC-016067, TC-016071 (step 2), TC-016072 (step 2), TC-016079 (step 2), TC-016080 (step 2), TC-016084, TC-016085, TC-016086, TC-016087, TC-016087 (step 2), TC-016088, TC-016088 (step 2), TC-016089, TC-016091, TC-016092, TC-016093, TC-016094, TC-016094 (step 2), TC-016095, TC-016095 (step 2), TC-016096, TC-016097, TC-016098, TC-016099, TC-016100, TC-016101, TC-016101 (step 2), TC-016102, TC-016102 (step 2), TC-016103, TC-016104, TC-016105, TC-016106, TC-016107, TC-016108, TC-016108 (step 2), TC-016109, TC-016109 (step 2), TC-016110, TC-016111</td></tr></tbody></table>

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

**177 test cases · 273 test data files** (159 positive / 18 negative)<br>**DEV status of these test cases:** `pending_sme` 177 · `needs_client_input` 101 · `requires_review` 176<br>**Example:** **TC-015830**<br>**Test case IDs:** TC-015791..TC-015793, TC-015795..TC-015799, TC-015801..TC-015802, TC-015809..TC-015824, TC-015827, TC-015829..TC-015832, TC-015834..TC-015838, TC-015840..TC-015841, TC-015848..TC-015863, TC-015865..TC-015866, TC-015868..TC-015871, TC-015873..TC-015877, TC-015879..TC-015880, TC-015887..TC-015902, TC-015904..TC-015905, TC-015907, TC-015992..TC-016009, TC-016011..TC-016048, TC-016084..TC-016089, TC-016091..TC-016104, TC-016124..TC-016127, TC-016129..TC-016138, TC-016145<br>

<details><summary>All 177 test cases (ID - name)</summary>

• TC-015791 (BR54_TS3_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015792 (BR54_TS3_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015793 (BR54_TS3_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015795 (BR54_TS3_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015796 (BR54_TS3_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015797 (BR54_TS3_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015798 (BR54_TS3_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015799 (BR54_TS3_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015801 (BR54_TS3_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015802 (BR54_TS3_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015809 (BR54_TS3_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015810 (BR54_TS3_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015811 (BR54_TS3_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015812 (BR54_TS3_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-015813 (BR54_TS3_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015814 (BR54_TS3_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-015815 (BR54_TS3_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015816 (BR54_TS3_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015817 (BR54_TS3_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015818 (BR54_TS3_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015819 (BR54_TS3_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015820 (BR54_TS3_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015821 (BR54_TS3_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015822 (BR54_TS3_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015823 (BR54_TS3_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015824 (BR54_TS3_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015827 (BR54_TS3_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015829 (BR54_TS3_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• **TC-015830** (BR54_TS4_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015831 (BR54_TS4_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015832 (BR54_TS4_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015834 (BR54_TS4_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015835 (BR54_TS4_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015836 (BR54_TS4_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015837 (BR54_TS4_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015838 (BR54_TS4_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015840 (BR54_TS4_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015841 (BR54_TS4_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015848 (BR54_TS4_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015849 (BR54_TS4_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015850 (BR54_TS4_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015851 (BR54_TS4_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015852 (BR54_TS4_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015853 (BR54_TS4_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015854 (BR54_TS4_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015855 (BR54_TS4_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015856 (BR54_TS4_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015857 (BR54_TS4_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015858 (BR54_TS4_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015859 (BR54_TS4_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015860 (BR54_TS4_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015861 (BR54_TS4_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015862 (BR54_TS4_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015863 (BR54_TS4_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015865 (BR54_TS4_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015866 (BR54_TS4_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015868 (BR54_TS4_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015869 (BR54_TS5_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015870 (BR54_TS5_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015871 (BR54_TS5_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015873 (BR54_TS5_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015874 (BR54_TS5_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015875 (BR54_TS5_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015876 (BR54_TS5_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015877 (BR54_TS5_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015879 (BR54_TS5_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015880 (BR54_TS5_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015887 (BR54_TS5_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015888 (BR54_TS5_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015889 (BR54_TS5_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015890 (BR54_TS5_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015891 (BR54_TS5_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015892 (BR54_TS5_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015893 (BR54_TS5_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015894 (BR54_TS5_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015895 (BR54_TS5_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015896 (BR54_TS5_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015897 (BR54_TS5_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015898 (BR54_TS5_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015899 (BR54_TS5_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015900 (BR54_TS5_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015901 (BR54_TS5_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015902 (BR54_TS5_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015904 (BR54_TS5_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015905 (BR54_TS5_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015907 (BR54_TS5_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015992 (BR54_TS9_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-015993 (BR54_TS9_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015994 (BR54_TS9_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015995 (BR54_TS9_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-015996 (BR54_TS9_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Enabler Verification Value → approved<br>• TC-015997 (BR54_TS9_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-015998 (BR54_TS9_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015999 (BR54_TS9_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016000 (BR54_TS9_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016001 (BR54_TS9_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-016002 (BR54_TS9_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-016003 (BR54_TS9_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-016004 (BR54_TS9_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-016005 (BR54_TS9_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-016006 (BR54_TS9_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-016007 (BR54_TS9_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016008 (BR54_TS9_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-016009 (BR54_TS9_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-016011 (BR54_TS10_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016012 (BR54_TS10_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016013 (BR54_TS10_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016014 (BR54_TS10_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016015 (BR54_TS10_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Enabler Verification Value → approved (support to confirm)<br>• TC-016016 (BR54_TS10_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016017 (BR54_TS10_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016018 (BR54_TS10_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016019 (BR54_TS10_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016020 (BR54_TS10_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016021 (BR54_TS10_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016022 (BR54_TS10_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-016023 (BR54_TS10_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016024 (BR54_TS10_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016025 (BR54_TS10_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016026 (BR54_TS10_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016027 (BR54_TS10_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016028 (BR54_TS10_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016029 (BR54_TS10_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016030 (BR54_TS11_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016031 (BR54_TS11_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016032 (BR54_TS11_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016033 (BR54_TS11_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016034 (BR54_TS11_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Enabler Verification Value → approved (support to confirm)<br>• TC-016035 (BR54_TS11_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016036 (BR54_TS11_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016037 (BR54_TS11_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016038 (BR54_TS11_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016039 (BR54_TS11_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016040 (BR54_TS11_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016041 (BR54_TS11_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-016042 (BR54_TS11_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016043 (BR54_TS11_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016044 (BR54_TS11_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016045 (BR54_TS11_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016046 (BR54_TS11_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016047 (BR54_TS11_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016048 (BR54_TS11_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016084 (BR54_TS15_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016085 (BR54_TS15_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016086 (BR54_TS15_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016087 (BR54_TS15_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016088 (BR54_TS15_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016089 (BR54_TS15_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016091 (BR54_TS16_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016092 (BR54_TS16_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016093 (BR54_TS16_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016094 (BR54_TS16_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016095 (BR54_TS16_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016096 (BR54_TS16_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016097 (BR54_TS16_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016098 (BR54_TS17_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016099 (BR54_TS17_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016100 (BR54_TS17_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016101 (BR54_TS17_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016102 (BR54_TS17_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016103 (BR54_TS17_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016104 (BR54_TS17_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016124 (BR54_TS21_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016125 (BR54_TS21_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-016126 (BR54_TS21_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-016127 (BR54_TS21_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016129 (BR54_TS22_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016130 (BR54_TS22_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-016131 (BR54_TS22_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-016132 (BR54_TS22_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016133 (BR54_TS22_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016134 (BR54_TS23_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved (support to confirm)<br>• TC-016135 (BR54_TS23_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-016136 (BR54_TS23_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-016137 (BR54_TS23_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016138 (BR54_TS23_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016145 (BR54_TS3_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture Required field Prompt Code omitted → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-015830** (BR54_TS4_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015830.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015830.json>))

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
      "AccountNumber": "194732088626854017259979",
      "CardDiscretionaryBlockData": "122488032829728697912105183684594430403654252637658",  // ❌ ACTUAL "122488032829728697912105183684594430403654252637658" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "D7E12B65B90D8D79498CED5545EC85B31F7D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "158301",
      "ApprovalNumber": "AIR7WM",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `122488032829728697912105183684594430403654252637658` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-015830.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015830.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 273 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>013790585810014824513840266055936595892741068447823</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016009, TC-016009 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>015152573933494345448986004885815475403685996208102</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-015899, TC-015899 (step 2), TC-015899 (step 3), TC-015899 (step 4)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>019346352319447346817488231660318949598578564244107</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-016011, TC-016014, TC-016015, TC-016029</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>034834591393449012610295559306478607418487928488735</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016125</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>036184660614131040173909444299745238007157554547131</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016005, TC-016005 (step 2), TC-016005 (step 3)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>037143995113564749685344995821338472557442524602544</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016134, TC-016138</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>038625808538844590873541437657871874745409577310474</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016025, TC-016025 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>047986401875881267237914656064900629575494977628431</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016126</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>049326342205931199702115826348971381103275626052010</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015891, TC-015891 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>058613700911933441297127184658668897156891479992142</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015999, TC-015999 (step 2), TC-015999 (step 3)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>060542504067761177163633195440796940071818321183041</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016045, TC-016045 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>065747362688800844781169722910997489368065620544889</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-015821, TC-015821 (step 2), TC-015821 (step 3), TC-015821 (step 4)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>068334260476591561167741113664227645118801272143799</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015820, TC-015820 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>075726555912703369951823195947584151165660732186923</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016038, TC-016038 (step 2), TC-016038 (step 3)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>083545401257215115713709979442763847838810508596459</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015819, TC-015819 (step 2), TC-015819 (step 3)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>085256314444373893463135416073976835125408289857076</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015871</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>087177961621513644412787254516726224194061744652715</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015859, TC-015859 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>092505635226912527338456050200382217262858087405607</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016042</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>094482629458262572202066441747567063784855049807475</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015824</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>094718832373284081704413616379231730615773911802762</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016127</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>120982915935369986200422993247183653984806128488913</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016016, TC-016016 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>122488032829728697912105183684594430403654252637658</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-015830, TC-015834, TC-015835, TC-015836, TC-015837, TC-015838, TC-015840, TC-015841, TC-015848, TC-015849, TC-015850, TC-015851, TC-015865, TC-015866, TC-015868</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>125820728750815883283087806915720533265767923735608</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016103</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>128624366726655244567136155468058533321236873302648</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016084</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>130820249443116643144734026704322160709983235905136</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016089</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>132888048733446873899892101806934343028235171256458</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016099</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>150356640416455400846402374797949793846495750544954</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-015791, TC-015795, TC-015796, TC-015797, TC-015798, TC-015799, TC-015801, TC-015802, TC-015809, TC-015810, TC-015811, TC-015812, TC-015827, TC-015829</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>153179813822838529250170779781388815329573549485027</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016006, TC-016006 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>161209080340374951347172310986956864863321780668410</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016035, TC-016035 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>168874067366996582329786121573586948077867103796367</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016085</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>171895175128863416517812883767475912192644355606251</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016022, TC-016022 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>173838839232362688307953969624447905780696340246167</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016088, TC-016088 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>176803354512804054256669508850079752461137300314201</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016024, TC-016024 (step 2), TC-016024 (step 3)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>208648891033048437403177287096467518255343522621798</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016098, TC-016104</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>235747148811167517785770273458520796041053475604167</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016032</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>237022693986295525620610870603197390380304352725169</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016002, TC-016002 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>248502328873413621574740204019702970868168271007067</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015793</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>252283696482000686195464092393032963545405683784498</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016023 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>252481218088188457608456366663211498425207976074554</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015817</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>255287543043867933800092698617219295198253599658897</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016131</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>278185647491959846400340190752585103190585059808502</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016028, TC-016028 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>304840933386108345627665339608233124051360074585822</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015855, TC-015855 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>306638756775956506294492135277273233657157248372464</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015858, TC-015858 (step 2), TC-015858 (step 3)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>307508734636690755230273995137043458730538574240150</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015857, TC-015857 (step 2), TC-015857 (step 3)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>317685135317682316898962074407453169255549886170437</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016092</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>324181401904958153535099444059210726325750000956505</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016047, TC-016047 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>338440533699758426831690462680685719558715035866810</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015862, TC-015862 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>343533185340452824183124414864849429571493681694072</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016004 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>354074412931538763580908139262466686801026862862941</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015994</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>357626338419197466388556972899575881077650184901969</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016124</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>359806044390478734757462682098601809921569290147233</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016003, TC-016003 (step 2)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>375759527584024280120337365450248049392107036048752</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016020, TC-016020 (step 2)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>385179003948726472053382688008749259921847961415321</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016007, TC-016007 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>387986384031408033403403370892663954488396250325934</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016031</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>388504249964240513846497385661877423859788346792423</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015816, TC-015816 (step 2)</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>394010863081382491830795462791003376400512539341671</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016091, TC-016097</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>394354616933155426766803684789073189108603137890543</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016044, TC-016044 (step 2)</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>400958102433783687245423602305726314229777287813205</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-015860, TC-015860 (step 2), TC-015860 (step 3), TC-015860 (step 4)</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>402859960005189333672945136715091055655151484583360</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015854, TC-015854 (step 2)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>406707608497172643016157424612211635866208972689304</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015792</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>414444649721694993894853663960284593198756211094477</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015901, TC-015901 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>416132445450077671894076967856901374549077546834156</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016000, TC-016000 (step 2), TC-016000 (step 3)</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>425576156776365420389631268455577040924085856235095</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015832</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>441631812425711701844927494850275272920741334185097</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016101, TC-016101 (step 2)</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>459104966813682197234058488900304826184699757179767</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015831</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>470128168610482074257591308483938982552430569056537</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016017, TC-016017 (step 2)</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>470301606544631353536537834252141089434957041500621</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015895</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>471591911576139246862813753258602821676526647415365</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016100</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>474420435918344719912534843403326325435951001678304</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015814, TC-015814 (step 2)</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>495959326838564203774192704991512631222020986280073</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016087, TC-016087 (step 2)</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>498181906357288608954750738280357945648601035060897</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016041, TC-016041 (step 2)</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>512360925540403324284924324094618519879778705084714</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015894, TC-015894 (step 2)</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>520723399462857532548440233688316200413192542176451</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015998, TC-015998 (step 2)</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>521163048204586304101786507656823701762220667808106</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016027</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>529676237994112099754744172347633424610935619417143</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016012</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>532513196386492044040935142828452677131180667440783</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016102, TC-016102 (step 2)</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>538400249603138951227362865089999917966368318963390</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016013</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>552026493575646755282395971303357160151195967060819</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016042 (step 2)</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>560143817421750208814618397503767366731742870034940</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016021, TC-016021 (step 2)</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>569220763646411092240153735451304640314364889006717</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015897, TC-015897 (step 2), TC-015897 (step 3)</td></tr><tr><td>81</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>579613044382977945472808134980430785900145328645104</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016094, TC-016094 (step 2)</td></tr><tr><td>82</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>584442089489891042061010043817798406247359389562914</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016001, TC-016001 (step 2)</td></tr><tr><td>83</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>587724564402103858630959772860039621657942328869209</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016086</td></tr><tr><td>84</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>594193929691250706349663602448261565233041954352487</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016037, TC-016037 (step 2), TC-016037 (step 3)</td></tr><tr><td>85</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>614907460282653363616136815265507851213724000924974</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015870</td></tr><tr><td>86</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>615773892451317986661436446780105288399322312274217</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015863</td></tr><tr><td>87</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>626987567123579194740754002462962364266577486565071</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016093</td></tr><tr><td>88</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>628577580102026544355681453836122057698665344064867</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016046</td></tr><tr><td>89</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>628667353058542744744889699056109995368789820374577</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015856</td></tr><tr><td>90</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>630580451871112935650242636444333904414560415716277</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015992, TC-015995, TC-015996</td></tr><tr><td>91</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>644595940129131052128432082799396099394745729276173</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016026, TC-016026 (step 2)</td></tr><tr><td>92</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>682946563924752781567770973072681249875099432345781</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015818, TC-015818 (step 2), TC-015818 (step 3)</td></tr><tr><td>93</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>686565232199111651088954218327493242951296916787047</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015852, TC-015852 (step 2)</td></tr><tr><td>94</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>694946275381612854832964939811165417037937185688562</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016004</td></tr><tr><td>95</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>695813418627590484364589417003706735322676899799194</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016136</td></tr><tr><td>96</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>710838194148148586418107797725312090904552225509818</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015895 (step 2)</td></tr><tr><td>97</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>725360116938692543357834503434805089081873512520892</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016039, TC-016039 (step 2)</td></tr><tr><td>98</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>727305757409849755943230336483046071675833254056696</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015856 (step 2)</td></tr><tr><td>99</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>728235807226199630822289876787371484525531380991706</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015997, TC-015997 (step 2)</td></tr><tr><td>100</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>740382588883278024392853068715220266246983594034218</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016096</td></tr><tr><td>101</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>746499101904983259264036415478378480132823547788303</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015853, TC-015853 (step 2)</td></tr><tr><td>102</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>752506343846328654710267508413414429978399638873635</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016132</td></tr><tr><td>103</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>754902128857302613460431328483363491797246400688255</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016145</td></tr><tr><td>104</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>757368651499567278382926467419788213218812824473555</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016008</td></tr><tr><td>105</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>764690801387672498335171992275602269861235016016285</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015822, TC-015822 (step 2)</td></tr><tr><td>106</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>768243333099718987356226059689988455046542721939924</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016130</td></tr><tr><td>107</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>776084099297848237691049411369781994948887256044114</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015898, TC-015898 (step 2)</td></tr><tr><td>108</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>796450759719062788133655616283204435834185041754005</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016018, TC-016018 (step 2), TC-016018 (step 3)</td></tr><tr><td>109</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>817700078478195337697061360131622362262082125086525</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016019, TC-016019 (step 2), TC-016019 (step 3)</td></tr><tr><td>110</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>833385059951629948797429369330402979191585545342862</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016023</td></tr><tr><td>111</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>837986517425212524965200018353664096154800110027745</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016129, TC-016133</td></tr><tr><td>112</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>850864654031823415141587418796493224715807050415315</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015892, TC-015892 (step 2)</td></tr><tr><td>113</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>862220548404973251476702496054140158081121765635512</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015893, TC-015893 (step 2)</td></tr><tr><td>114</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>887667313079171542168473596712773894173494840946178</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015823, TC-015823 (step 2)</td></tr><tr><td>115</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>889736480690283939270187015982411580566644855503595</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015993</td></tr><tr><td>116</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>903585055648021516764569840049928569328052668842917</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-015896, TC-015896 (step 2), TC-015896 (step 3)</td></tr><tr><td>117</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>913486323954154283285781274848591552556159805865354</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015902</td></tr><tr><td>118</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>915298694285928538726286277639062309265884502131020</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016036, TC-016036 (step 2)</td></tr><tr><td>119</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>920831534205277538921208122312746915234672959615779</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015900, TC-015900 (step 2)</td></tr><tr><td>120</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>925076810198282873520691325398530126382804405707022</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016135</td></tr><tr><td>121</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>927077145394343442170602430775443219012418793363227</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>15</td><td>TC-015869, TC-015873, TC-015874, TC-015875, TC-015876, TC-015877, TC-015879, TC-015880, TC-015887, TC-015888, TC-015889, TC-015890, TC-015904, TC-015905, TC-015907</td></tr><tr><td>122</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>942565896679362111231105239813302479989037653797967</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015861, TC-015861 (step 2)</td></tr><tr><td>123</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>962193940482238371011260381499258729150894604062519</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016043, TC-016043 (step 2), TC-016043 (step 3)</td></tr><tr><td>124</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>963325755323821024523495206357081309080535891765057</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016095, TC-016095 (step 2)</td></tr><tr><td>125</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>964098426756635000246317901476655622256141822145564</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015815, TC-015815 (step 2)</td></tr><tr><td>126</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>965555502385418194799080991548242441338293773678238</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016137</td></tr><tr><td>127</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>968538775792036525964181623992548117663290820834395</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-015817 (step 2)</td></tr><tr><td>128</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>969206336460020251690736772599727568326532766458066</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-016030, TC-016033, TC-016034, TC-016048</td></tr><tr><td>129</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>977008812883041127676071043558117751560740033812716</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-015813, TC-015813 (step 2)</td></tr><tr><td>130</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>996892869796308623653913426043085377910077195600150</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016040, TC-016040 (step 2)</td></tr></tbody></table>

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

**200 test cases · 206 test data files** (188 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 200 · `needs_client_input` 104 · `requires_review` 200<br>**Example:** **TC-015704**<br>**Test case IDs:** TC-015704..TC-015743, TC-015745..TC-015748, TC-015751..TC-015786, TC-015788..TC-015793, TC-015795..TC-015799, TC-015801..TC-015802, TC-015809..TC-015824, TC-015827, TC-015829..TC-015832, TC-015834..TC-015838, TC-015840..TC-015841, TC-015848..TC-015863, TC-015865..TC-015866, TC-015868..TC-015871, TC-015873..TC-015877, TC-015879..TC-015880, TC-015887..TC-015902, TC-015904..TC-015905, TC-015907..TC-015910, TC-015912..TC-015916, TC-015918..TC-015919, TC-015926..TC-015942, TC-015944..TC-015945, TC-015947, TC-016151<br>

<details><summary>All 200 test cases (ID - name)</summary>

• **TC-015704** (BR54_TS1_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-015705 (BR54_TS1_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015706 (BR54_TS1_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015707 (BR54_TS1_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-015708 (BR54_TS1_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-015709 (BR54_TS1_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015710 (BR54_TS1_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015711 (BR54_TS1_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015712 (BR54_TS1_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-015713 (BR54_TS1_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-015714 (BR54_TS1_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015715 (BR54_TS1_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-015716 (BR54_TS1_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-015717 (BR54_TS1_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-015718 (BR54_TS1_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015719 (BR54_TS1_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-015720 (BR54_TS1_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-015721 (BR54_TS1_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-015722 (BR54_TS1_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015723 (BR54_TS1_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015724 (BR54_TS1_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-015725 (BR54_TS1_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-015726 (BR54_TS1_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-015727 (BR54_TS1_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-015728 (BR54_TS1_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015729 (BR54_TS1_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015730 (BR54_TS1_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-015731 (BR54_TS1_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015732 (BR54_TS1_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-015733 (BR54_TS1_TC31) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015734 (BR54_TS1_TC32) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015735 (BR54_TS1_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015736 (BR54_TS1_TC34) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015737 (BR54_TS1_TC35) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015738 (BR54_TS1_TC36) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015739 (BR54_TS1_TC37) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015740 (BR54_TS1_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015741 (BR54_TS1_TC39) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015742 (BR54_TS1_TC40) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015743 (BR54_TS1_TC41) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-015745 (BR54_TS1_TC42) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015746 (BR54_TS1_TC43) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-015747 (BR54_TS1_TC44) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015748 (BR54_TS1_TC45) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015751 (BR54_TS2_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-015752 (BR54_TS2_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015753 (BR54_TS2_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015754 (BR54_TS2_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-015755 (BR54_TS2_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-015756 (BR54_TS2_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015757 (BR54_TS2_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015758 (BR54_TS2_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015759 (BR54_TS2_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-015760 (BR54_TS2_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-015761 (BR54_TS2_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015762 (BR54_TS2_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-015763 (BR54_TS2_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-015764 (BR54_TS2_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-015765 (BR54_TS2_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015766 (BR54_TS2_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-015767 (BR54_TS2_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-015768 (BR54_TS2_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-015769 (BR54_TS2_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015770 (BR54_TS2_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-015771 (BR54_TS2_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-015772 (BR54_TS2_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-015773 (BR54_TS2_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-015774 (BR54_TS2_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015775 (BR54_TS2_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-015776 (BR54_TS2_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015777 (BR54_TS2_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015778 (BR54_TS2_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015779 (BR54_TS2_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015780 (BR54_TS2_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015781 (BR54_TS2_TC31) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015782 (BR54_TS2_TC32) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015783 (BR54_TS2_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015784 (BR54_TS2_TC34) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015785 (BR54_TS2_TC35) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015786 (BR54_TS2_TC36) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-015788 (BR54_TS2_TC37) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015789 (BR54_TS2_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-015790 (BR54_TS2_TC39) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015791 (BR54_TS3_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-015792 (BR54_TS3_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015793 (BR54_TS3_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015795 (BR54_TS3_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-015796 (BR54_TS3_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015797 (BR54_TS3_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015798 (BR54_TS3_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015799 (BR54_TS3_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-015801 (BR54_TS3_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015802 (BR54_TS3_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-015809 (BR54_TS3_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015810 (BR54_TS3_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-015811 (BR54_TS3_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-015812 (BR54_TS3_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-015813 (BR54_TS3_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015814 (BR54_TS3_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-015815 (BR54_TS3_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015816 (BR54_TS3_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015817 (BR54_TS3_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015818 (BR54_TS3_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015819 (BR54_TS3_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015820 (BR54_TS3_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015821 (BR54_TS3_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015822 (BR54_TS3_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015823 (BR54_TS3_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015824 (BR54_TS3_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015827 (BR54_TS3_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015829 (BR54_TS3_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015830 (BR54_TS4_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015831 (BR54_TS4_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015832 (BR54_TS4_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015834 (BR54_TS4_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015835 (BR54_TS4_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015836 (BR54_TS4_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015837 (BR54_TS4_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015838 (BR54_TS4_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015840 (BR54_TS4_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015841 (BR54_TS4_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015848 (BR54_TS4_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015849 (BR54_TS4_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015850 (BR54_TS4_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015851 (BR54_TS4_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015852 (BR54_TS4_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015853 (BR54_TS4_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015854 (BR54_TS4_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015855 (BR54_TS4_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015856 (BR54_TS4_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015857 (BR54_TS4_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015858 (BR54_TS4_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015859 (BR54_TS4_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015860 (BR54_TS4_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015861 (BR54_TS4_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015862 (BR54_TS4_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015863 (BR54_TS4_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015865 (BR54_TS4_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015866 (BR54_TS4_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015868 (BR54_TS4_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015869 (BR54_TS5_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015870 (BR54_TS5_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015871 (BR54_TS5_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015873 (BR54_TS5_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015874 (BR54_TS5_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015875 (BR54_TS5_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015876 (BR54_TS5_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015877 (BR54_TS5_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015879 (BR54_TS5_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015880 (BR54_TS5_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015887 (BR54_TS5_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015888 (BR54_TS5_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015889 (BR54_TS5_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015890 (BR54_TS5_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015891 (BR54_TS5_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015892 (BR54_TS5_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015893 (BR54_TS5_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015894 (BR54_TS5_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015895 (BR54_TS5_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015896 (BR54_TS5_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015897 (BR54_TS5_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015898 (BR54_TS5_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015899 (BR54_TS5_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015900 (BR54_TS5_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015901 (BR54_TS5_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015902 (BR54_TS5_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015904 (BR54_TS5_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015905 (BR54_TS5_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015907 (BR54_TS5_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015908 (BR54_TS6_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-015909 (BR54_TS6_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-015910 (BR54_TS6_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-015912 (BR54_TS6_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-015913 (BR54_TS6_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015914 (BR54_TS6_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-015915 (BR54_TS6_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-015916 (BR54_TS6_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-015918 (BR54_TS6_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015919 (BR54_TS6_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-015926 (BR54_TS6_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-015927 (BR54_TS6_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-015928 (BR54_TS6_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-015929 (BR54_TS6_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-015930 (BR54_TS6_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-015931 (BR54_TS6_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015932 (BR54_TS6_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-015933 (BR54_TS6_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015934 (BR54_TS6_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-015935 (BR54_TS6_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-015936 (BR54_TS6_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-015937 (BR54_TS6_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-015938 (BR54_TS6_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-015939 (BR54_TS6_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-015940 (BR54_TS6_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015941 (BR54_TS6_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015942 (BR54_TS6_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015944 (BR54_TS6_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-015945 (BR54_TS6_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015947 (BR54_TS6_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016151 (BR54_TS1_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-015704** (BR54_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-015704.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015704.json>))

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
      "AccountNumber": "224069083684153839367791",
      "CardDiscretionaryBlockData": "337594429013313090723707259597543057658303006895729",
      "EncryptedPINBlockData": "06B56647A9A77E400CA668BFC7FDA6482D19",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157041",
      "ApprovalNumber": "DY5KBW",  // ❌ ACTUAL "DY5KBW" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601269C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086B229217E0D5C7679F2701809F3303E0F0C89F34034203009F3501229F3602CD289F37048F0D5C889F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `DY5KBW` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-015704.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015704.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 206 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2G2B7D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015734</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2RAAGP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015780</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2VC3TW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015779</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3SI08I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015782</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>55LYAQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015736</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>65YN0C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015732</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7BTR8P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015775</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8W7LRX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015777</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9BAL3D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015780 (step 3)</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9SABX3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015781</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A1U6SE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015784</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BYHNSK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015742</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CFALUP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015737 (step 3)</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DY5KBW</code></td><td>(not populated on an original Purchase request)</td><td>33</td><td>TC-015704, TC-015705, TC-015706, TC-015707, TC-015708, TC-015709, TC-015710, TC-015711, TC-015712, TC-015713, TC-015714, TC-015715, TC-015716, TC-015717, TC-015718, TC-015719, TC-015720, TC-015721, TC-015722, TC-015723, TC-015724, TC-015725, TC-015726, TC-015727, TC-015728, TC-015729, TC-015730, TC-015743, TC-015745, TC-015746, TC-015747, TC-015748, TC-016151</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G3O9RS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015774</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HTB5S8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015739</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IH79QU</code></td><td>(not populated on an original Purchase request)</td><td>27</td><td>TC-015751, TC-015752, TC-015753, TC-015754, TC-015755, TC-015756, TC-015757, TC-015758, TC-015759, TC-015760, TC-015761, TC-015762, TC-015763, TC-015764, TC-015765, TC-015766, TC-015767, TC-015768, TC-015769, TC-015770, TC-015771, TC-015772, TC-015773, TC-015786, TC-015788, TC-015789, TC-015790</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KJJP63</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015733</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MCH6PM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015735</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MU3S9M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015776</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N1RRD3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015778</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NW848Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015741</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SOM9XG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015785</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UR14KT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015731</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X1T0UT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015737</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XH5YN6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015738</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YG4FIA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015740</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YSWYYP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015783</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0XMIDY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015893</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1IN0VE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015892</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2VNY9H</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015938</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>33X849</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015853</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3R9BYB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015939</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5DEP1Z</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-015908, TC-015909, TC-015910, TC-015912, TC-015913, TC-015914, TC-015915, TC-015916, TC-015918, TC-015919, TC-015926, TC-015927, TC-015928, TC-015929, TC-015930, TC-015944, TC-015945, TC-015947</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>7IEBM5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015937</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>85FJ0J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015861</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9ABBGR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015817</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A3XY0M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015898</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AIR7WM</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-015830, TC-015831, TC-015832, TC-015834, TC-015835, TC-015836, TC-015837, TC-015838, TC-015840, TC-015841, TC-015848, TC-015849, TC-015850, TC-015851, TC-015865, TC-015866, TC-015868</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CFD5CP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015935</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CH3YHI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015859</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CRR09D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015894</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D9K7K2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015818</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DD9S59</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015897</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DJ1DRN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015813</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DTA99F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015856</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DVWG96</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015822</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E03KHH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015824</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EBPAZ7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015936</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EBZ63S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015815</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ESXMVA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015863</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G6BJUH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015819</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GTV4WC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015823</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HGCGRD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015933</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HTCRC2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015900</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JKID0G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015852</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JNL4FY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015855</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LBFDEI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015854</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LGL6PN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015940</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LZI19M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015897 (step 3)</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MP3DEM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015934</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N2JO3F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015932</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O3ZL2B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015901</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O7SZCB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015858 (step 3)</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OH55K9</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-015869, TC-015870, TC-015871, TC-015873, TC-015874, TC-015875, TC-015876, TC-015877, TC-015879, TC-015880, TC-015887, TC-015888, TC-015889, TC-015890, TC-015904, TC-015905, TC-015907</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OTAAAU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015860</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P662UA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015862</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q3STKX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015899</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QSO06L</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015942</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QU6B7T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015891</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SIULJZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015941</td></tr><tr><td>72</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TKJXVG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015819 (step 3)</td></tr><tr><td>73</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TLI8PQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015858</td></tr><tr><td>74</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TTROQX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015816</td></tr><tr><td>75</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TZ9QU2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015937 (step 3)</td></tr><tr><td>76</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U6XODN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015896</td></tr><tr><td>77</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>U7KCC7</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015814</td></tr><tr><td>78</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UVEZIR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015820</td></tr><tr><td>79</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V4U9KX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015821</td></tr><tr><td>80</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VC6DAN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015895</td></tr><tr><td>81</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WCPK8J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015931</td></tr><tr><td>82</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WQY883</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015857</td></tr><tr><td>83</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XBODDJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-015902</td></tr><tr><td>84</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YXY0P9</code></td><td>(not populated on an original Purchase request)</td><td>16</td><td>TC-015791, TC-015792, TC-015793, TC-015795, TC-015796, TC-015797, TC-015798, TC-015799, TC-015801, TC-015802, TC-015809, TC-015810, TC-015811, TC-015812, TC-015827, TC-015829</td></tr></tbody></table>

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

**158 test cases · 164 test data files** (143 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 158 · `needs_client_input` 69 · `requires_review` 151<br>**Example:** **TC-015704**<br>**Test case IDs:** TC-015704..TC-015743, TC-015745..TC-015786, TC-015788..TC-015790, TC-015948..TC-015968, TC-015970..TC-015990, TC-016068..TC-016074, TC-016076..TC-016082, TC-016112..TC-016116, TC-016118..TC-016122, TC-016144, TC-016147..TC-016150, TC-016152..TC-016153<br>

<details><summary>All 158 test cases (ID - name)</summary>

• **TC-015704** (BR54_TS1_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-015705 (BR54_TS1_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015706 (BR54_TS1_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015707 (BR54_TS1_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-015708 (BR54_TS1_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-015709 (BR54_TS1_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015710 (BR54_TS1_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015711 (BR54_TS1_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015712 (BR54_TS1_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-015713 (BR54_TS1_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-015714 (BR54_TS1_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015715 (BR54_TS1_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-015716 (BR54_TS1_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-015717 (BR54_TS1_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-015718 (BR54_TS1_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015719 (BR54_TS1_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-015720 (BR54_TS1_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-015721 (BR54_TS1_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-015722 (BR54_TS1_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-015723 (BR54_TS1_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015724 (BR54_TS1_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-015725 (BR54_TS1_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-015726 (BR54_TS1_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides<br>• TC-015727 (BR54_TS1_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-015728 (BR54_TS1_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-015729 (BR54_TS1_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-015730 (BR54_TS1_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved<br>• TC-015731 (BR54_TS1_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015732 (BR54_TS1_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-015733 (BR54_TS1_TC31) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015734 (BR54_TS1_TC32) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015735 (BR54_TS1_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015736 (BR54_TS1_TC34) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015737 (BR54_TS1_TC35) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015738 (BR54_TS1_TC36) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015739 (BR54_TS1_TC37) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015740 (BR54_TS1_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015741 (BR54_TS1_TC39) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015742 (BR54_TS1_TC40) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015743 (BR54_TS1_TC41) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-015745 (BR54_TS1_TC42) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015746 (BR54_TS1_TC43) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-015747 (BR54_TS1_TC44) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015748 (BR54_TS1_TC45) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015749 (BR54_TS1_TC46) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015750 (BR54_TS1_TC47) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-015751 (BR54_TS2_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-015752 (BR54_TS2_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-015753 (BR54_TS2_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-015754 (BR54_TS2_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-015755 (BR54_TS2_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-015756 (BR54_TS2_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015757 (BR54_TS2_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-015758 (BR54_TS2_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-015759 (BR54_TS2_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-015760 (BR54_TS2_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-015761 (BR54_TS2_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015762 (BR54_TS2_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-015763 (BR54_TS2_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-015764 (BR54_TS2_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1]<br>• TC-015765 (BR54_TS2_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015766 (BR54_TS2_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved<br>• TC-015767 (BR54_TS2_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-015768 (BR54_TS2_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-015769 (BR54_TS2_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-015770 (BR54_TS2_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-015771 (BR54_TS2_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-015772 (BR54_TS2_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-015773 (BR54_TS2_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved<br>• TC-015774 (BR54_TS2_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015775 (BR54_TS2_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-015776 (BR54_TS2_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015777 (BR54_TS2_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-015778 (BR54_TS2_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-015779 (BR54_TS2_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015780 (BR54_TS2_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-015781 (BR54_TS2_TC31) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-015782 (BR54_TS2_TC32) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-015783 (BR54_TS2_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015784 (BR54_TS2_TC34) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015785 (BR54_TS2_TC35) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015786 (BR54_TS2_TC36) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-015788 (BR54_TS2_TC37) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015789 (BR54_TS2_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-015790 (BR54_TS2_TC39) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015948 (BR54_TS7_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-015949 (BR54_TS7_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015950 (BR54_TS7_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015951 (BR54_TS7_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-015952 (BR54_TS7_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Enabler Verification Value → approved<br>• TC-015953 (BR54_TS7_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-015954 (BR54_TS7_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-015955 (BR54_TS7_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015956 (BR54_TS7_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015957 (BR54_TS7_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-015958 (BR54_TS7_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-015959 (BR54_TS7_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015960 (BR54_TS7_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015961 (BR54_TS7_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015962 (BR54_TS7_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015963 (BR54_TS7_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015964 (BR54_TS7_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015965 (BR54_TS7_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015966 (BR54_TS7_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015967 (BR54_TS7_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-015968 (BR54_TS7_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015970 (BR54_TS8_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-015971 (BR54_TS8_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015972 (BR54_TS8_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015973 (BR54_TS8_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-015974 (BR54_TS8_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Enabler Verification Value → approved<br>• TC-015975 (BR54_TS8_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-015976 (BR54_TS8_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-015977 (BR54_TS8_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015978 (BR54_TS8_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015979 (BR54_TS8_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-015980 (BR54_TS8_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-015981 (BR54_TS8_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015982 (BR54_TS8_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015983 (BR54_TS8_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015984 (BR54_TS8_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015985 (BR54_TS8_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015986 (BR54_TS8_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015987 (BR54_TS8_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015988 (BR54_TS8_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015989 (BR54_TS8_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-015990 (BR54_TS8_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-016068 (BR54_TS13_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-016069 (BR54_TS13_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016070 (BR54_TS13_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016071 (BR54_TS13_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016072 (BR54_TS13_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016073 (BR54_TS13_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016074 (BR54_TS13_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-016076 (BR54_TS14_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-016077 (BR54_TS14_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016078 (BR54_TS14_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016079 (BR54_TS14_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016080 (BR54_TS14_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016081 (BR54_TS14_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016082 (BR54_TS14_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-016112 (BR54_TS19_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved<br>• TC-016113 (BR54_TS19_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 012]<br>• TC-016114 (BR54_TS19_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 013]<br>• TC-016115 (BR54_TS19_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016116 (BR54_TS19_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-016118 (BR54_TS20_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved<br>• TC-016119 (BR54_TS20_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 012]<br>• TC-016120 (BR54_TS20_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 013]<br>• TC-016121 (BR54_TS20_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016122 (BR54_TS20_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-016144 (BR54_TS8_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined<br>• TC-016147 (BR54_TS19_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Account Number omitted → declined<br>• TC-016148 (BR54_TS13_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-016149 (BR54_TS14_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Card Sequence Number one byte over its documented maximum length (3) → declined<br>• TC-016150 (BR54_TS19_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Terminal Identifier sent empty → declined<br>• TC-016152 (BR54_TS8_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number one byte over its documented maximum length (6) → declined<br>• TC-016153 (BR54_TS20_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Local Date and Local Time one byte over its documented maximum length (10) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-015704** (BR54_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-015704.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015704.json>))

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
      "AccountNumber": "224069083684153839367791",
      "CardDiscretionaryBlockData": "337594429013313090723707259597543057658303006895729",
      "EncryptedPINBlockData": "06B56647A9A77E400CA668BFC7FDA6482D19",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157041",
      "ApprovalNumber": "DY5KBW",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601269C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26086B229217E0D5C7679F2701809F3303E0F0C89F34034203009F3501229F3602CD289F37048F0D5C889F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `294` ❌<br>• **Expected** = 147 ✅<br>• **Corrected value** = `147`<br>• **Note**: EMV Chip Data has 294 hex characters = 147 bytes<br><br>**Check by hand:** [TD-TC-015704.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015704.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 164 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>294</code></td><td>147</td><td>164</td><td>TC-015704, TC-015705, TC-015706, TC-015707, TC-015708, TC-015709, TC-015710, TC-015711, TC-015712, TC-015713, TC-015714, TC-015715, TC-015716, TC-015717, TC-015718, TC-015719, TC-015720, TC-015721, TC-015722, TC-015723, TC-015724, TC-015725, TC-015726, TC-015727, TC-015728, TC-015729, TC-015730, TC-015731, TC-015732, TC-015733, TC-015734, TC-015735, TC-015735 (step 2), TC-015736, TC-015737, TC-015737 (step 3), TC-015738, TC-015739, TC-015740, TC-015741, TC-015742, TC-015743, TC-015745, TC-015746, TC-015747, TC-015748, TC-015749, TC-015750, TC-015751, TC-015752, TC-015753, TC-015754, TC-015755, TC-015756, TC-015757, TC-015758, TC-015759, TC-015760, TC-015761, TC-015762, TC-015763, TC-015764, TC-015765, TC-015766, TC-015767, TC-015768, TC-015769, TC-015770, TC-015771, TC-015772, TC-015773, TC-015774, TC-015775, TC-015776, TC-015777, TC-015778, TC-015778 (step 2), TC-015779, TC-015780, TC-015780 (step 3), TC-015781, TC-015782, TC-015783, TC-015784, TC-015785, TC-015786, TC-015788, TC-015789, TC-015790, TC-015948, TC-015949, TC-015950, TC-015951, TC-015952, TC-015953, TC-015954, TC-015955, TC-015956, TC-015957, TC-015958, TC-015959, TC-015960, TC-015960 (step 2), TC-015961, TC-015962, TC-015963, TC-015964, TC-015965, TC-015966, TC-015967, TC-015968, TC-015970, TC-015971, TC-015972, TC-015973, TC-015974, TC-015975, TC-015976, TC-015977, TC-015978, TC-015979, TC-015980, TC-015981, TC-015982, TC-015982 (step 2), TC-015983, TC-015984, TC-015985, TC-015986, TC-015987, TC-015988, TC-015989, TC-015990, TC-016068, TC-016069, TC-016070, TC-016071, TC-016072, TC-016073, TC-016074, TC-016076, TC-016077, TC-016078, TC-016079, TC-016080, TC-016081, TC-016082, TC-016112, TC-016113, TC-016114, TC-016115, TC-016116, TC-016118, TC-016119, TC-016120, TC-016121, TC-016122, TC-016144, TC-016147, TC-016148, TC-016149, TC-016150, TC-016152, TC-016153</td></tr></tbody></table>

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

**54 test cases · 54 test data files** (54 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 54 · `needs_client_input` 29 · `requires_review` 54<br>**Example:** **TC-015740**<br>**Test case IDs:** TC-015740..TC-015742, TC-015783..TC-015785, TC-015822..TC-015824, TC-015861..TC-015863, TC-015900..TC-015902, TC-015940..TC-015942, TC-015964..TC-015966, TC-015986..TC-015988, TC-016006..TC-016008, TC-016025..TC-016027, TC-016044..TC-016046, TC-016063..TC-016065, TC-016072..TC-016073, TC-016080..TC-016081, TC-016088..TC-016089, TC-016095..TC-016096, TC-016102..TC-016103, TC-016109..TC-016110, TC-016115, TC-016121, TC-016127, TC-016132, TC-016137, TC-016142<br>

<details><summary>All 54 test cases (ID - name)</summary>

• **TC-015740** (BR54_TS1_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015741 (BR54_TS1_TC39) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015742 (BR54_TS1_TC40) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015783 (BR54_TS2_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015784 (BR54_TS2_TC34) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015785 (BR54_TS2_TC35) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015822 (BR54_TS3_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015823 (BR54_TS3_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015824 (BR54_TS3_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015861 (BR54_TS4_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015862 (BR54_TS4_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015863 (BR54_TS4_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015900 (BR54_TS5_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015901 (BR54_TS5_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015902 (BR54_TS5_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015940 (BR54_TS6_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015941 (BR54_TS6_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015942 (BR54_TS6_TC27) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015964 (BR54_TS7_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015965 (BR54_TS7_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015966 (BR54_TS7_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015986 (BR54_TS8_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015987 (BR54_TS8_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015988 (BR54_TS8_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-016006 (BR54_TS9_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-016007 (BR54_TS9_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016008 (BR54_TS9_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-016025 (BR54_TS10_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016026 (BR54_TS10_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016027 (BR54_TS10_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016044 (BR54_TS11_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016045 (BR54_TS11_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016046 (BR54_TS11_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016063 (BR54_TS12_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016064 (BR54_TS12_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016065 (BR54_TS12_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016072 (BR54_TS13_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016073 (BR54_TS13_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016080 (BR54_TS14_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016081 (BR54_TS14_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016088 (BR54_TS15_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016089 (BR54_TS15_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016095 (BR54_TS16_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016096 (BR54_TS16_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016102 (BR54_TS17_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016103 (BR54_TS17_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016109 (BR54_TS18_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016110 (BR54_TS18_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016115 (BR54_TS19_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016121 (BR54_TS20_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016127 (BR54_TS21_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016132 (BR54_TS22_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016137 (BR54_TS23_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016142 (BR54_TS24_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-015740** (BR54_TS1_TC38) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-015740.step1.purchase.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015740.step1.purchase.json>))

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
      "AccountNumber": "818270303324749756344836",
      "CardDiscretionaryBlockData": "371552173489760277935888180888241265308904434363212",
      "EncryptedPINBlockData": "821792CDC3FE1E65A165C2D2E45D732CA8B5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157401",
      "ApprovalNumber": "YG4FIA",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601279C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26082C2F15DEF67BB8119F2701809F3303E0F0C89F34034203009F3501229F360209039F3704526DAA7A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-015740.step2.reversal.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015740.step2.reversal.json>))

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
      "AccountNumber": "818270303324749756344836",
      "CardDiscretionaryBlockData": "371552173489760277935888180888241265308904434363212",
      "EncryptedPINBlockData": "44329D917B495032B728FCCD531F2D670CCC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157401",
      "ApprovalNumber": "30J416",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-015740.step3.totals.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015740.step3.totals.json>))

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
      "HardwareVersion": "EG7YU5X8",
      "SoftwareVersion": "DFOWUHX1",
      "FirmwareVersion": "UFPEYQLS",
      "SequenceNumber": "157402",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-015740.step3.totals.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015740.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 54 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>54</td><td>TC-015740 (step 3), TC-015741 (step 3), TC-015742 (step 2), TC-015783 (step 3), TC-015784 (step 3), TC-015785 (step 2), TC-015822 (step 3), TC-015823 (step 3), TC-015824 (step 2), TC-015861 (step 3), TC-015862 (step 3), TC-015863 (step 2), TC-015900 (step 3), TC-015901 (step 3), TC-015902 (step 2), TC-015940 (step 3), TC-015941 (step 3), TC-015942 (step 2), TC-015964 (step 3), TC-015965 (step 3), TC-015966 (step 2), TC-015986 (step 3), TC-015987 (step 3), TC-015988 (step 2), TC-016006 (step 3), TC-016007 (step 3), TC-016008 (step 2), TC-016025 (step 3), TC-016026 (step 3), TC-016027 (step 2), TC-016044 (step 3), TC-016045 (step 3), TC-016046 (step 2), TC-016063 (step 3), TC-016064 (step 3), TC-016065 (step 2), TC-016072 (step 3), TC-016073 (step 2), TC-016080 (step 3), TC-016081 (step 2), TC-016088 (step 3), TC-016089 (step 2), TC-016095 (step 3), TC-016096 (step 2), TC-016102 (step 3), TC-016103 (step 2), TC-016109 (step 3), TC-016110 (step 2), TC-016115 (step 2), TC-016121 (step 2), TC-016127 (step 2), TC-016132 (step 2), TC-016137 (step 2), TC-016142 (step 2)</td></tr></tbody></table>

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

**6 test cases · 6 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 6 · `requires_review` 6<br>**Example:** **TC-015747**<br>**Test case IDs:** TC-015747, TC-015790, TC-015829, TC-015868, TC-015907, TC-015947<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-015747** (BR54_TS1_TC44) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015790 (BR54_TS2_TC39) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015829 (BR54_TS3_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-015868 (BR54_TS4_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015907 (BR54_TS5_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-015947 (BR54_TS6_TC30) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-015747** (BR54_TS1_TC44) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-015747.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015747.json>))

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
      "AccountNumber": "224069083684153839367791",
      "CardDiscretionaryBlockData": "337594429013313090723707259597543057658303006895729",
      "EncryptedPINBlockData": "06B56647A9A77E400CA668BFC7FDA6482D19",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157471",
      "ApprovalNumber": "DY5KBW",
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
          "VariableInformation": "7730"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601089C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A781038E046B19EA9F2701809F3303E0F0C89F34034203009F3501229F3602B7D09F3704DCCE5E6A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-015747.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015747.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>2</td><td>TC-015747, TC-015790</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-015829, TC-015868, TC-015907, TC-015947</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-015929**<br>**Test case IDs:** TC-015929<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-015929** (BR54_TS6_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-015929** (BR54_TS6_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015929.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015929.json>))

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
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "810285905333160854009252",
      "CardDiscretionaryBlockData": "778459438431152270139111036656277405450384007640087",
      "EncryptedPINBlockData": "DC95BC5DE81DBACF04D88784085748EA7E95",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159291",
      "ApprovalNumber": "5DEP1Z",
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
      "TokenPANSuffix": "8040",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-015929.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015929.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-015929</td></tr></tbody></table>

</details>

---

## Defect 8: Time-out reversal of a debit completion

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 1 · `requires_review` 6<br>**Example:** **TC-015956**<br>**Test case IDs:** TC-015956, TC-015978, TC-016000, TC-016019, TC-016038, TC-016057<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-015956** (BR54_TS7_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015978 (BR54_TS8_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016000 (BR54_TS9_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016019 (BR54_TS10_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016038 (BR54_TS11_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016057 (BR54_TS12_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-008` · High

</td>
<td align="left" valign="top">

**Debit test cases do not send a Time-out Reversal for a debit Completion.**<br><br>**Why this is a defect:** 2026-5 notes that a Time-out Reversal for a debit Completion transaction is not supported.<br><br>**Effect:** The flow tests a transaction the platform does not support; its outcome cannot be verified.<br><br>**Fix:** Remove the time-out reversal leg after the completion (or redesign as a negative test).<br><br>**Review:** ❌ confirmed - Debit flows send a Time-out Reversal of a Completion, which p.97 states is not supported.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-015956** (BR54_TS7_TC10) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 05) → Financial Transaction Request; step 3 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/2):**

```jsonc
{
  "step": 3,
  "category": "TIMEOUT_REVERSAL",
  "category_label": "Time-out Reversal",
  "role": "timeout_reversal",
  "message": "Time-out Reversal",
  "code": "Z",  // ❌ ACTUAL "Z" → ✅ EXPECTED: no Time-out Reversal of a debit Completion  [D-PRG-008]
  "prompt_code": null,
  "entry_code": "05",
  "of": 2,
  "links": "gen:PURCHASE>TIMEOUT_REVERSAL",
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
      "source_rule_id": "BR-40-9",
      "source_page": 40,
      "rule": "The Sequence Number of a TOR must be the same as the Sequence Number of the financial transaction being reversed.",
      "source_rule_ids": [
        "BR-40-9",
        "BR-45-4"
      ],
      "from_step": 2
    },
    {
      "type": "carry_request_field",
      "element_name": "Terminal Identifier",
      "source_rule_id": "BR-40-5",
      "source_page": 40,
      "rule": "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR.",
      "source_rule_ids": [
        "BR-40-5",
        "BR-45-1"
      ],
      "from_step": 2
    },
    {
      "type": "amount_relation",
      "element_name": "Nonfuel Amount",
      "source_rule_id": "BR-84-8",
      "source_page": 84,
      "rule": "Plan v7 W2: p.84 'The amount in a TOR request must be the amount requested in the original transaction'.",
      "relation": "equal",
      "source_rule_ids": [
        "BR-84-8"
      ],
      "from_step": 2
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
  "requires_prior_outcome": "no_response",
  "prior_outcome_basis": {
    "rule_id": "BR-43-3",
    "why": "a fault rule of its section that is not verified triggers it (SME)",
    "undecided": true
  },
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 403,
    "response_code": "0",
    "note": "the operation's applicable approved Response Code"
  }
}
```

<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-015956.step1.auth-only.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015956.step1.auth-only.json>))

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
      "AccountNumber": "888498451179224157869850",
      "CardDiscretionaryBlockData": "100823949505078139278955325416801155339608356324666",
      "EncryptedPINBlockData": "270AF90F569DEDC3C8247AABB300F99DAA66",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159561",
      "ApprovalNumber": "35VUXA",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601239C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608206A77EBC5B572589F2701809F3303E0F0C89F34034203009F3501229F3602C9859F370472D834039F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-015956.step2.completion.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015956.step2.completion.json>))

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
      "AccountNumber": "888498451179224157869850",
      "CardDiscretionaryBlockData": "100823949505078139278955325416801155339608356324666",
      "EncryptedPINBlockData": "5647084E72A8BC37123B86218A9A563E4950",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159561",
      "ApprovalNumber": "3BHQ8B",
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

<br>**Step 3 - timeout_reversal - Financial Transaction Request** ([TD-TC-015956.step3.timeout-reversal.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015956.step3.timeout-reversal.json>))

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
        "TransactionType": "Z",
        "CardType": "011"
      },
      "AccountNumber": "888498451179224157869850",
      "CardDiscretionaryBlockData": "100823949505078139278955325416801155339608356324666",
      "EncryptedPINBlockData": "57D49BEC13FE91DE9B09A8C531EEA84CC80A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159561",
      "ApprovalNumber": "6PROZP",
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

**What is wrong:** `/tx_legs/2/code`<br>• **Actual** = `Z` ❌<br>• **Expected** = no Time-out Reversal of a debit Completion ✅<br>• **Note**: step 3 time-out reverses the completion at step 2<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/interlink_debit/test_cases/test_cases.jsonl>) → `/tx_legs/2/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-PRG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/2/code</code></td><td><code>Z</code></td><td>no Time-out Reversal of a debit Completion</td><td>6</td><td>TC-015956, TC-015978, TC-016000, TC-016019, TC-016038, TC-016057</td></tr></tbody></table>

</details>

---

## Defect 9: EMV request sent for a transaction type not supported for EMV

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-015748**<br>**Test case IDs:** TC-015748..TC-015750<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-015748** (BR54_TS1_TC45) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015749 (BR54_TS1_TC46) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015750 (BR54_TS1_TC47) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-004` · High

</td>
<td align="left" valign="top">

**An EMV Financial Transaction Request may carry only transaction types supported for EMV: Purchase/Capture, Authorization Only, Merchandise Return, Purchase Reversal, Balance Inquiry, Cancellation and Time-out Reversal.**<br><br>**Why this is a defect:** ATL105 2026-5 section 10.14.2.4 lists the transactions supported for EMV card processing; mail/phone transactions, void of merchandise return and account verification are not listed.<br><br>**Effect:** The host does not support the EMV request for that transaction type.<br><br>**Fix:** Send the step as a Financial Transaction Request without EMV data, or use a transaction type supported for EMV.<br><br>**Review:** ❌ confirmed - A mail/phone or account-verification transaction type is sent as an EMV chip-read request, which section 10.14 does not list as an EMV point-of-sale transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.161 (10-82)**, 10.14.2.4 Supported Transaction Types: "The following point-of-sale transactions are supported for EMV card processing: • Purchase • Purchase/Capture • Authorization Only • Merchandise Return • Purchase Reversal • Balance Inquiry • Cancellation • Time-out Reversal (TOR)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=161>)

</td>
<td align="left" valign="top">

**Worked example - TC-015748** (BR54_TS1_TC45) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 moto_purchase (Transaction Type 6, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - moto_purchase - EMV Financial Transaction Request** ([TD-TC-015748.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015748.json>))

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
        "TransactionType": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)  [D-PRG-004]
        "CardType": "011"
      },
      "AccountNumber": "045683045671255534284932",
      "CardDiscretionaryBlockData": "670323155660516842392493403969451105557447082303031",
      "EncryptedPINBlockData": "EE1C2C76E63E165FF5291CD270A9106F851C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157481",
      "ApprovalNumber": "DY5KBW",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601249C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087CDF2006D31611979F2701809F3303E0F0C89F34034203009F3501229F3602A3FB9F370444FE00AD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → TransactionType**<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z) ✅<br>• **Note**: EMV Financial Transaction Request at step 1: 6 (Mail/Phone Purchase)<br><br>**Check by hand:** [TD-TC-015748.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015748.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType` → [PDF p.161](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=161>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-004 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>6</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-015748</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>A</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-015750</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>B</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-015749</td></tr></tbody></table>

</details>

---

## Defect 10: Transaction type not supported for debit card processing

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

**3 test cases · 0 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>**Example:** **TC-015748**<br>**Test case IDs:** TC-015748..TC-015750<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-015748** (BR54_TS1_TC45) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015749 (BR54_TS1_TC46) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015750 (BR54_TS1_TC47) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-007` · High

</td>
<td align="left" valign="top">

**Test cases for debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Debit test cases use Mail/Phone Purchase (6), Mail/Phone Authorization Only (B) and Account Verification (A), which 10.2.2 (p.97) does not list for debit.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following point-of-sale transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following customer-activated transactions are supported for debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
<td align="left" valign="top">

**Worked example - TC-015748** (BR54_TS1_TC45) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 moto_purchase (Transaction Type 6, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "EMV Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for debit card processing  [D-PRG-007]
  "prompt_code": null,
  "entry_code": "05",
  "of": null,
  "links": null,
  "amount": null,
  "follow_on": false,
  "independent": false,
  "required_segments": [
    "130",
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

<br>**Step 1 - moto_purchase - EMV Financial Transaction Request** ([TD-TC-015748.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015748.json>))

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
        "TransactionType": "6",
        "CardType": "011"
      },
      "AccountNumber": "045683045671255534284932",
      "CardDiscretionaryBlockData": "670323155660516842392493403969451105557447082303031",
      "EncryptedPINBlockData": "EE1C2C76E63E165FF5291CD270A9106F851C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157481",
      "ApprovalNumber": "DY5KBW",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601249C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26087CDF2006D31611979F2701809F3303E0F0C89F34034203009F3501229F3602A3FB9F370444FE00AD9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/interlink_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.97](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-015748</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-015750</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for debit card processing</td><td>1</td><td>TC-015749</td></tr></tbody></table>

</details>

---

## Defect 11: Local Date and Local Time sent on a transaction that does not carry it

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

**208 test cases · 232 test data files** (187 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 208 · `needs_client_input` 135 · `requires_review` 208<br>**Example:** **TC-015948**<br>**Test case IDs:** TC-015731, TC-015733, TC-015740, TC-015748..TC-015750, TC-015774, TC-015776, TC-015783, TC-015813, TC-015815, TC-015822, TC-015852, TC-015854, TC-015861, TC-015891, TC-015893, TC-015900, TC-015931, TC-015933, TC-015940, TC-015948..TC-015968, TC-015970..TC-015990, TC-015992..TC-016009, TC-016011..TC-016074, TC-016076..TC-016082, TC-016084..TC-016089, TC-016091..TC-016116, TC-016118..TC-016122, TC-016124..TC-016127, TC-016129..TC-016143<br>

<details><summary>All 208 test cases (ID - name)</summary>

• TC-015731 (BR54_TS1_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015733 (BR54_TS1_TC31) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015740 (BR54_TS1_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015748 (BR54_TS1_TC45) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-015749 (BR54_TS1_TC46) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-015750 (BR54_TS1_TC47) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-015774 (BR54_TS2_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015776 (BR54_TS2_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015783 (BR54_TS2_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015813 (BR54_TS3_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015815 (BR54_TS3_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015822 (BR54_TS3_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015852 (BR54_TS4_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015854 (BR54_TS4_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015861 (BR54_TS4_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015891 (BR54_TS5_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015893 (BR54_TS5_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015900 (BR54_TS5_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015931 (BR54_TS6_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015933 (BR54_TS6_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015940 (BR54_TS6_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-015948** (BR54_TS7_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-015949 (BR54_TS7_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015950 (BR54_TS7_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015951 (BR54_TS7_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-015952 (BR54_TS7_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Enabler Verification Value → approved<br>• TC-015953 (BR54_TS7_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved<br>• TC-015954 (BR54_TS7_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-015955 (BR54_TS7_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015956 (BR54_TS7_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015957 (BR54_TS7_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-015958 (BR54_TS7_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-015959 (BR54_TS7_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015960 (BR54_TS7_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015961 (BR54_TS7_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015962 (BR54_TS7_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015963 (BR54_TS7_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015964 (BR54_TS7_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015965 (BR54_TS7_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015966 (BR54_TS7_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015967 (BR54_TS7_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-015968 (BR54_TS7_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015970 (BR54_TS8_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-015971 (BR54_TS8_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015972 (BR54_TS8_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015973 (BR54_TS8_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-015974 (BR54_TS8_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Enabler Verification Value → approved<br>• TC-015975 (BR54_TS8_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved<br>• TC-015976 (BR54_TS8_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-015977 (BR54_TS8_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015978 (BR54_TS8_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015979 (BR54_TS8_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-015980 (BR54_TS8_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-015981 (BR54_TS8_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-015982 (BR54_TS8_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-015983 (BR54_TS8_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015984 (BR54_TS8_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015985 (BR54_TS8_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-015986 (BR54_TS8_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-015987 (BR54_TS8_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015988 (BR54_TS8_TC21) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-015989 (BR54_TS8_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved<br>• TC-015990 (BR54_TS8_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015992 (BR54_TS9_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-015993 (BR54_TS9_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-015994 (BR54_TS9_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-015995 (BR54_TS9_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-015996 (BR54_TS9_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Enabler Verification Value → approved<br>• TC-015997 (BR54_TS9_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-015998 (BR54_TS9_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015999 (BR54_TS9_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016000 (BR54_TS9_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016001 (BR54_TS9_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-016002 (BR54_TS9_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-016003 (BR54_TS9_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-016004 (BR54_TS9_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-016005 (BR54_TS9_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-016006 (BR54_TS9_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-016007 (BR54_TS9_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016008 (BR54_TS9_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-016009 (BR54_TS9_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-016011 (BR54_TS10_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016012 (BR54_TS10_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016013 (BR54_TS10_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016014 (BR54_TS10_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016015 (BR54_TS10_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Enabler Verification Value → approved (support to confirm)<br>• TC-016016 (BR54_TS10_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016017 (BR54_TS10_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016018 (BR54_TS10_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016019 (BR54_TS10_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016020 (BR54_TS10_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016021 (BR54_TS10_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016022 (BR54_TS10_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-016023 (BR54_TS10_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016024 (BR54_TS10_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016025 (BR54_TS10_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016026 (BR54_TS10_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016027 (BR54_TS10_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016028 (BR54_TS10_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016029 (BR54_TS10_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016030 (BR54_TS11_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016031 (BR54_TS11_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016032 (BR54_TS11_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016033 (BR54_TS11_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016034 (BR54_TS11_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Enabler Verification Value → approved (support to confirm)<br>• TC-016035 (BR54_TS11_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016036 (BR54_TS11_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016037 (BR54_TS11_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016038 (BR54_TS11_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016039 (BR54_TS11_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016040 (BR54_TS11_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016041 (BR54_TS11_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-016042 (BR54_TS11_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016043 (BR54_TS11_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016044 (BR54_TS11_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016045 (BR54_TS11_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016046 (BR54_TS11_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016047 (BR54_TS11_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016048 (BR54_TS11_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016049 (BR54_TS12_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-016050 (BR54_TS12_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016051 (BR54_TS12_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016052 (BR54_TS12_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-016053 (BR54_TS12_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Enabler Verification Value → approved (support to confirm)<br>• TC-016054 (BR54_TS12_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-016055 (BR54_TS12_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016056 (BR54_TS12_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016057 (BR54_TS12_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016058 (BR54_TS12_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016059 (BR54_TS12_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016060 (BR54_TS12_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-016061 (BR54_TS12_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016062 (BR54_TS12_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-016063 (BR54_TS12_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016064 (BR54_TS12_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016065 (BR54_TS12_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016066 (BR54_TS12_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016067 (BR54_TS12_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016068 (BR54_TS13_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-016069 (BR54_TS13_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016070 (BR54_TS13_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016071 (BR54_TS13_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016072 (BR54_TS13_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016073 (BR54_TS13_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016074 (BR54_TS13_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-016076 (BR54_TS14_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-016077 (BR54_TS14_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016078 (BR54_TS14_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016079 (BR54_TS14_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016080 (BR54_TS14_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016081 (BR54_TS14_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016082 (BR54_TS14_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-016084 (BR54_TS15_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016085 (BR54_TS15_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-016086 (BR54_TS15_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-016087 (BR54_TS15_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016088 (BR54_TS15_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016089 (BR54_TS15_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016091 (BR54_TS16_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016092 (BR54_TS16_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016093 (BR54_TS16_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016094 (BR54_TS16_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016095 (BR54_TS16_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016096 (BR54_TS16_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016097 (BR54_TS16_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016098 (BR54_TS17_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016099 (BR54_TS17_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016100 (BR54_TS17_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016101 (BR54_TS17_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016102 (BR54_TS17_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016103 (BR54_TS17_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016104 (BR54_TS17_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016105 (BR54_TS18_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016106 (BR54_TS18_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-016107 (BR54_TS18_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-016108 (BR54_TS18_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016109 (BR54_TS18_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016110 (BR54_TS18_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016111 (BR54_TS18_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016112 (BR54_TS19_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved<br>• TC-016113 (BR54_TS19_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 012]<br>• TC-016114 (BR54_TS19_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 013]<br>• TC-016115 (BR54_TS19_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016116 (BR54_TS19_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-016118 (BR54_TS20_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved<br>• TC-016119 (BR54_TS20_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 012]<br>• TC-016120 (BR54_TS20_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 013]<br>• TC-016121 (BR54_TS20_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016122 (BR54_TS20_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved<br>• TC-016124 (BR54_TS21_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016125 (BR54_TS21_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-016126 (BR54_TS21_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-016127 (BR54_TS21_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016129 (BR54_TS22_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016130 (BR54_TS22_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-016131 (BR54_TS22_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-016132 (BR54_TS22_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016133 (BR54_TS22_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016134 (BR54_TS23_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved (support to confirm)<br>• TC-016135 (BR54_TS23_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-016136 (BR54_TS23_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-016137 (BR54_TS23_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016138 (BR54_TS23_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016139 (BR54_TS24_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-016140 (BR54_TS24_TC2) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-016141 (BR54_TS24_TC3) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-016142 (BR54_TS24_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016143 (BR54_TS24_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-015948** (BR54_TS7_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-015948.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015948.json>))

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
      "AccountNumber": "371686308205691078770720",
      "CardDiscretionaryBlockData": "852981514572222693055067535819287628758484160144507",
      "EncryptedPINBlockData": "3ABF060348E6DB6EDEBD1755774B66BDD0D7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159481",
      "ApprovalNumber": "2WDQ8D",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601019C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260812AF7DE940C9F76A9F2701809F3303E0F0C89F34034203009F3501229F360256109F3704513476BC9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-015948.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015948.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 232 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>71</td><td>TC-015748, TC-015749, TC-015750, TC-015948, TC-015949, TC-015950, TC-015951, TC-015952, TC-015953, TC-015954, TC-015955, TC-015956, TC-015957, TC-015958, TC-015959, TC-015960, TC-015960 (step 2), TC-015961, TC-015962, TC-015963, TC-015964, TC-015965, TC-015966, TC-015967, TC-015968, TC-015970, TC-015971, TC-015972, TC-015973, TC-015974, TC-015975, TC-015976, TC-015977, TC-015978, TC-015979, TC-015980, TC-015981, TC-015982, TC-015982 (step 2), TC-015983, TC-015984, TC-015985, TC-015986, TC-015987, TC-015988, TC-015989, TC-015990, TC-016068, TC-016069, TC-016070, TC-016071, TC-016072, TC-016073, TC-016074, TC-016076, TC-016077, TC-016078, TC-016079, TC-016080, TC-016081, TC-016082, TC-016112, TC-016113, TC-016114, TC-016115, TC-016116, TC-016118, TC-016119, TC-016120, TC-016121, TC-016122</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>161</td><td>TC-015731 (step 2), TC-015733 (step 2), TC-015740 (step 2), TC-015774 (step 2), TC-015776 (step 2), TC-015783 (step 2), TC-015813 (step 2), TC-015815 (step 2), TC-015822 (step 2), TC-015852 (step 2), TC-015854 (step 2), TC-015861 (step 2), TC-015891 (step 2), TC-015893 (step 2), TC-015900 (step 2), TC-015931 (step 2), TC-015933 (step 2), TC-015940 (step 2), TC-015955 (step 3), TC-015977 (step 3), TC-015992, TC-015993, TC-015994, TC-015995, TC-015996, TC-015997, TC-015998, TC-015999, TC-015999 (step 3), TC-016000, TC-016001, TC-016002, TC-016003, TC-016004, TC-016004 (step 2), TC-016005, TC-016006, TC-016007, TC-016008, TC-016009, TC-016011, TC-016012, TC-016013, TC-016014, TC-016015, TC-016016, TC-016017, TC-016018, TC-016018 (step 3), TC-016019, TC-016020, TC-016021, TC-016022, TC-016023, TC-016023 (step 2), TC-016024, TC-016025, TC-016026, TC-016027, TC-016028, TC-016029, TC-016030, TC-016031, TC-016032, TC-016033, TC-016034, TC-016035, TC-016036, TC-016037, TC-016037 (step 3), TC-016038, TC-016039, TC-016040, TC-016041, TC-016042, TC-016042 (step 2), TC-016043, TC-016044, TC-016045, TC-016046, TC-016047, TC-016048, TC-016049, TC-016050, TC-016051, TC-016052, TC-016053, TC-016054, TC-016055, TC-016056, TC-016056 (step 3), TC-016057, TC-016058, TC-016059, TC-016060, TC-016061, TC-016061 (step 2), TC-016062, TC-016063, TC-016064, TC-016065, TC-016066, TC-016067, TC-016071 (step 2), TC-016072 (step 2), TC-016079 (step 2), TC-016080 (step 2), TC-016084, TC-016085, TC-016086, TC-016087, TC-016087 (step 2), TC-016088, TC-016088 (step 2), TC-016089, TC-016091, TC-016092, TC-016093, TC-016094, TC-016094 (step 2), TC-016095, TC-016095 (step 2), TC-016096, TC-016097, TC-016098, TC-016099, TC-016100, TC-016101, TC-016101 (step 2), TC-016102, TC-016102 (step 2), TC-016103, TC-016104, TC-016105, TC-016106, TC-016107, TC-016108, TC-016108 (step 2), TC-016109, TC-016109 (step 2), TC-016110, TC-016111, TC-016124, TC-016125, TC-016126, TC-016127, TC-016129, TC-016130, TC-016131, TC-016132, TC-016133, TC-016134, TC-016135, TC-016136, TC-016137, TC-016138, TC-016139, TC-016140, TC-016141, TC-016142, TC-016143</td></tr></tbody></table>

</details>

---

## Defect 12: Debit void or completion sends full card discretionary (track) data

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

**64 test cases · 70 test data files** (58 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 64 · `needs_client_input` 25 · `requires_review` 64<br>**Example:** **TC-015954**<br>**Test case IDs:** TC-015731, TC-015733, TC-015740, TC-015774, TC-015776, TC-015783, TC-015813, TC-015815, TC-015822, TC-015852, TC-015854, TC-015861, TC-015891, TC-015893, TC-015900, TC-015931, TC-015933, TC-015940, TC-015954..TC-015958, TC-015961..TC-015962, TC-015965, TC-015968, TC-015976..TC-015980, TC-015983..TC-015984, TC-015987, TC-015990, TC-015998..TC-016002, TC-016007, TC-016009, TC-016017..TC-016021, TC-016026, TC-016028, TC-016036..TC-016040, TC-016045, TC-016047, TC-016055..TC-016059, TC-016064, TC-016066<br>

<details><summary>All 64 test cases (ID - name)</summary>

• TC-015731 (BR54_TS1_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015733 (BR54_TS1_TC31) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015740 (BR54_TS1_TC38) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015774 (BR54_TS2_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-015776 (BR54_TS2_TC26) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015783 (BR54_TS2_TC33) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015813 (BR54_TS3_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015815 (BR54_TS3_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015822 (BR54_TS3_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-015852 (BR54_TS4_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015854 (BR54_TS4_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015861 (BR54_TS4_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015891 (BR54_TS5_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015893 (BR54_TS5_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015900 (BR54_TS5_TC24) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-015931 (BR54_TS6_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-015933 (BR54_TS6_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-015940 (BR54_TS6_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-015954** (BR54_TS7_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-015955 (BR54_TS7_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015956 (BR54_TS7_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015957 (BR54_TS7_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-015958 (BR54_TS7_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-015961 (BR54_TS7_TC15) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015962 (BR54_TS7_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-015965 (BR54_TS7_TC19) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015968 (BR54_TS7_TC22) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015976 (BR54_TS8_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-015977 (BR54_TS8_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015978 (BR54_TS8_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-015979 (BR54_TS8_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-015980 (BR54_TS8_TC13) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-015983 (BR54_TS8_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015984 (BR54_TS8_TC17) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-015987 (BR54_TS8_TC20) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-015990 (BR54_TS8_TC23) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-015998 (BR54_TS9_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015999 (BR54_TS9_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016000 (BR54_TS9_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016001 (BR54_TS9_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-016002 (BR54_TS9_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-016007 (BR54_TS9_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016009 (BR54_TS9_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-016017 (BR54_TS10_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016018 (BR54_TS10_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016019 (BR54_TS10_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016020 (BR54_TS10_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016021 (BR54_TS10_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016026 (BR54_TS10_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016028 (BR54_TS10_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016036 (BR54_TS11_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016037 (BR54_TS11_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016038 (BR54_TS11_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016039 (BR54_TS11_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016040 (BR54_TS11_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016045 (BR54_TS11_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016047 (BR54_TS11_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-016055 (BR54_TS12_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-016056 (BR54_TS12_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016057 (BR54_TS12_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-016058 (BR54_TS12_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-016059 (BR54_TS12_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-016064 (BR54_TS12_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016066 (BR54_TS12_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-019` · Medium

</td>
<td align="left" valign="top">

**A debit void or completion carries only the Account Number and the 4-digit expiration date, not the full track data.**<br><br>**Why this is a defect:** 2026-5 Appendix J states that previously authorized credit and debit transactions (voids and completions) can only pass the account number and expiration date.<br><br>**Effect:** Full track data is stored and resent against debit authorizer regulatory requirements.<br><br>**Fix:** Send only the 4-digit expiration date (YYMM) in Card Discretionary Block Data on debit voids and completions.<br><br>**Review:** ❌ confirmed - Debit voids/reversals and completions send 51 characters of card discretionary data although Appendix J (p.638) allows only the account number and expiration date.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-015954** (BR54_TS7_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 05) → Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-015954.step1.auth-only.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015954.step1.auth-only.json>))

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
      "AccountNumber": "498870354485815123451963",
      "CardDiscretionaryBlockData": "708221686869092173320561480260412102260543231283082",
      "EncryptedPINBlockData": "61F680598D51F2C396B1D78A806E6CA3DAC3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159541",
      "ApprovalNumber": "7DD3HC",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601189C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608F6867D837781334E9F2701809F3303E0F0C89F34034203009F3501229F3602B5679F3704CAAEF69F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-015954.step2.completion.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015954.step2.completion.json>))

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
      "AccountNumber": "498870354485815123451963",
      "CardDiscretionaryBlockData": "708221686869092173320561480260412102260543231283082",  // ❌ ACTUAL "708221686869092173320561480260412102260543231283082" → ✅ EXPECTED: 7082  [D-LIF-019]
      "EncryptedPINBlockData": "01C6B9B9661A2123D03C57259296F5F0C73C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159541",
      "ApprovalNumber": "RQZT4F",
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

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `708221686869092173320561480260412102260543231283082` ❌<br>• **Expected** = the 4-digit expiration date only (YYMM) ✅<br>• **Corrected value** = `7082`<br>• **Note**: completion at step 2: 51 characters of card discretionary data<br><br>**Check by hand:** [TD-TC-015954.step2.completion.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015954.step2.completion.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 70 occurrences of D-LIF-019 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>004975151131014290404607557078165656024723402817094</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015980 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>013790585810014824513840266055936595892741068447823</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016009 (step 2)</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>049326342205931199702115826348971381103275626052010</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015891 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>049700667554726038551493771577694011621389636297128</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015987 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>058613700911933441297127184658668897156891479992142</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-015999 (step 2), TC-015999 (step 3)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>060542504067761177163633195440796940071818321183041</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016045 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>067491599226004547726061180575906993653878752963715</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016064 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>075726555912703369951823195947584151165660732186923</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016038 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>080913293879216591701427524636052752409599348133939</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-016056 (step 2), TC-016056 (step 3)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>100823949505078139278955325416801155339608356324666</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015956 (step 2)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>109714095713704694485267803003980734916580577617949</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015968 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>182141065904107804208899866882725805931277896987188</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015958 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>197945738702338793391508462738001723106784098855374</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015733 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>221891197471468925079135229957402621205348645774722</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015962 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>237022693986295525620610870603197390380304352725169</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016002 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>242383802963168659114365356213511387741951364825678</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015931 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>278185647491959846400340190752585103190585059808502</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016028 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>291954281087477399775978579086761554258606296979375</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015940 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>324181401904958153535099444059210726325750000956505</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016047 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>371552173489760277935888180888241265308904434363212</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015740 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>375759527584024280120337365450248049392107036048752</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016020 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>383794990549376511249113573062739734668868114364010</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015933 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>384702881464474085979263846904354840192694867354103</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016059 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>385179003948726472053382688008749259921847961415321</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016007 (step 2)</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>386729281042563243626950877301189891389077187399021</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016066 (step 2)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>402859960005189333672945136715091055655151484583360</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015854 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>408806663744053448023533499160937616894772706527545</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015783 (step 2)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>416132445450077671894076967856901374549077546834156</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016000 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>439691403513245189806172750558859259627452406578810</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015731 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>445632478713521817791534867139722949194690733244297</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015961 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>470128168610482074257591308483938982552430569056537</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016017 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>473650625468595639619154438255773055596330056529800</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016055 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>520596362989958513846855971913233233052147409437421</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015957 (step 2)</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>520723399462857532548440233688316200413192542176451</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015998 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>525058784493302322261225684387798754553424069966293</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015774 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>534351418186256782520330827531099829219671699939023</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015978 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>560143817421750208814618397503767366731742870034940</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016021 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>584442089489891042061010043817798406247359389562914</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016001 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>594193929691250706349663602448261565233041954352487</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-016037 (step 2), TC-016037 (step 3)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>644595940129131052128432082799396099394745729276173</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016026 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>661993889556961410351873811320463956515695421469639</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015990 (step 2)</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>678400227300133235463790279444214822541851705692502</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-015955 (step 2), TC-015955 (step 3)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>686565232199111651088954218327493242951296916787047</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015852 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>708221686869092173320561480260412102260543231283082</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015954 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>725360116938692543357834503434805089081873512520892</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016039 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>731981675136880806036907673457623738355139686625547</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015979 (step 2)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>747697277803398046525705021506787151026442773106374</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015965 (step 2)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>764690801387672498335171992275602269861235016016285</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015822 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>782202955383673177881181265299115782282802906474773</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015976 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>796450759719062788133655616283204435834185041754005</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-016018 (step 2), TC-016018 (step 3)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>816724001727321820757039186718468973168538187154160</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015983 (step 2)</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>817700078478195337697061360131622362262082125086525</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016019 (step 2)</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>849646901120429623963116083859019516677568814840906</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015776 (step 2)</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>862220548404973251476702496054140158081121765635512</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015893 (step 2)</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>915298694285928538726286277639062309265884502131020</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016036 (step 2)</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>920166266649201992786831000772777816114549967508589</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015984 (step 2)</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>920831534205277538921208122312746915234672959615779</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015900 (step 2)</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>942565896679362111231105239813302479989037653797967</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015861 (step 2)</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>946889815045907474786742061584173728538508633512775</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016057 (step 2)</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>955358039343018082482859508509136493176771489361728</code></td><td>the 4-digit expiration date only (YYMM)</td><td>2</td><td>TC-015977 (step 2), TC-015977 (step 3)</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>964098426756635000246317901476655622256141822145564</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015815 (step 2)</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>977008812883041127676071043558117751560740033812716</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-015813 (step 2)</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>979718023407519846048025914478764161162322468184465</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016058 (step 2)</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>996892869796308623653913426043085377910077195600150</code></td><td>the 4-digit expiration date only (YYMM)</td><td>1</td><td>TC-016040 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 13: Follow-up POS entry mode does not persist from the original transaction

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-015998**<br>**Test case IDs:** TC-015813, TC-015815, TC-015822, TC-015998..TC-016002, TC-016007, TC-016009<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-015813 (BR54_TS3_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-015815 (BR54_TS3_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-015822 (BR54_TS3_TC25) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-015998** (BR54_TS9_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-015999 (BR54_TS9_TC8) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016000 (BR54_TS9_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-016001 (BR54_TS9_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-016002 (BR54_TS9_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-016007 (BR54_TS9_TC16) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016009 (BR54_TS9_TC18) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-015998** (BR54_TS9_TC7) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-015998.step1.auth-only.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015998.step1.auth-only.json>))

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
      "AccountNumber": "922141864934174533393997",
      "CardDiscretionaryBlockData": "520723399462857532548440233688316200413192542176451",
      "EncryptedPINBlockData": "88DF2C1FA420029A8CCC7D4175ABA0BD7414",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159981",
      "ApprovalNumber": "PNKX8B",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-015998.step2.completion.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015998.step2.completion.json>))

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
      "AccountNumber": "922141864934174533393997",
      "CardDiscretionaryBlockData": "520723399462857532548440233688316200413192542176451",
      "EncryptedPINBlockData": "2985FD8FB3F2E00FDEB3E6D0E13FB381FA08",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159981",
      "ApprovalNumber": "XLV5JU",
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-015998.step2.completion.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015998.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-015813 (step 2), TC-015815 (step 2), TC-015822 (step 2), TC-015998 (step 2), TC-015999 (step 2), TC-015999 (step 3), TC-016000 (step 2), TC-016001 (step 2), TC-016002 (step 2), TC-016007 (step 2), TC-016009 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 14: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**6 test cases · 6 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 6 · `requires_review` 6<br>**Example:** **TC-015714**<br>**Test case IDs:** TC-015714, TC-015761, TC-015801, TC-015840, TC-015879, TC-015918<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-015714** (BR54_TS1_TC12) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015761 (BR54_TS2_TC11) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015801 (BR54_TS3_TC10) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-015840 (BR54_TS4_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015879 (BR54_TS5_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-015918 (BR54_TS6_TC9) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-015714** (BR54_TS1_TC12) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-015714.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015714.json>))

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
      "AccountNumber": "224069083684153839367791",
      "CardDiscretionaryBlockData": "337594429013313090723707259597543057658303006895729",
      "EncryptedPINBlockData": "06B56647A9A77E400CA668BFC7FDA6482D19",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157141",
      "ApprovalNumber": "DY5KBW",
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
          "VariableInformation": "77537876"  // ❌ ACTUAL "77537876" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601149C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608B6DFA9CE2605E9A39F2701809F3303E0F0C89F34034203009F3501229F3602302C9F37042207966F9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `77537876` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '77537876' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-015714.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015714.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>36922691</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015761</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>77537876</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015714</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>23286025</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015801</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>40535716</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015840</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>56036494</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015879</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>69173823</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-015918</td></tr></tbody></table>

</details>

---

## Defect 15: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**6 test cases · 6 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 1 · `requires_review` 6<br>**Example:** **TC-015745**<br>**Test case IDs:** TC-015745, TC-015788, TC-015827, TC-015866, TC-015905, TC-015945<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-015745** (BR54_TS1_TC42) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015788 (BR54_TS2_TC37) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015827 (BR54_TS3_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-015866 (BR54_TS4_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015905 (BR54_TS5_TC28) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-015945 (BR54_TS6_TC29) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-015745** (BR54_TS1_TC42) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-015745.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015745.json>))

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
      "AccountNumber": "224069083684153839367791",
      "CardDiscretionaryBlockData": "337594429013313090723707259597543057658303006895729",
      "EncryptedPINBlockData": "06B56647A9A77E400CA668BFC7FDA6482D19",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157451",
      "ApprovalNumber": "DY5KBW",
      "LocalDateandLocalTime": "0615251430",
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
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601279C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260849EF3D4A087EB3719F2701809F3303E0F0C89F34034203009F3501229F3602CD409F3704A9F392819F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-015745.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015745.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-015745, TC-015788</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-015827, TC-015866, TC-015905, TC-015945</td></tr></tbody></table>

</details>

---

## Defect 16: Partial Approval Indicator in Table 009 contradicts Element 121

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

**6 test cases · 6 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 1 · `requires_review` 6<br>**Example:** **TC-015709**<br>**Test case IDs:** TC-015709, TC-015756, TC-015796, TC-015835, TC-015874, TC-015913<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-015709** (BR54_TS1_TC7) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015756 (BR54_TS2_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015796 (BR54_TS3_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-015835 (BR54_TS4_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015874 (BR54_TS5_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-015913 (BR54_TS6_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-015709** (BR54_TS1_TC7) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-015709.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015709.json>))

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
      "AccountNumber": "224069083684153839367791",
      "CardDiscretionaryBlockData": "337594429013313090723707259597543057658303006895729",
      "EncryptedPINBlockData": "06B56647A9A77E400CA668BFC7FDA6482D19",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "157091",
      "ApprovalNumber": "DY5KBW",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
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
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601049C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608E8012B52DC03103B9F2701809F3303E0F0C89F34034203009F3501229F360274A99F370419F95A029F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-015709.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015709.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>2</td><td>TC-015709, TC-015756</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>4</td><td>TC-015796, TC-015835, TC-015874, TC-015913</td></tr></tbody></table>

</details>

---

## Defect 17: EMV Additional Information must use indicator 001 with EMVYES or EMVNOT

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1<br>**Example:** **TC-016154**<br>**Test case IDs:** TC-016154<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-016154** (BR54_TS7_TC1) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-011` · Medium

</td>
<td align="left" valign="top">

**Segment 130 carries the EMV Additional Information Section; each repetition has Indicator 001 (EMV table data) and then Information EMVYES or EMVNOT.**<br><br>**Why this is a defect:** 2026-5 marks the indicator, length and information fields as required, lists 001 (EMV table data) as the indicator value, and lists EMVYES and EMVNOT as the EMV table data values sent in a request.<br><br>**Effect:** A missing section, an unknown indicator or an unknown table value cannot be interpreted by the host, so the device's EMV table-data capability is not exercised.<br><br>**Fix:** Send Indicator 001 with EMVYES (device can receive EMV table data) or EMVNOT (it cannot).<br><br>**Review:** ❌ confirmed - With EMV Additional Information Indicator 001 (EMV table data, p.479) the request value must be EMVYES or EMVNOT (Appendix T, p.701, maximum length 6); the DEV sent a 984-character synthesized string (format_synthesis, marked EMV_PROFILE_MISSING), which is not a request value in any program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.271 (12-54)**, 12.20 EMV Request Data Segment: "7 191 EMV Additional Information Indicator 3 R Identifies the type of EMV additional information being transmitted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.479 (13-139)**, 13.2 Element 191 EMV Additional Information Indicator: "Valid Codes/Values: Code Description 001 EMV table data" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=479>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.701 (T-1)**, Appendix T EMV Additional Information Data Layouts: "EMVYES This code indicates that the device is able to receive EMV Table Data. It is only sent in an EMV Transaction request. EMVNOT This code indicates that the device is unable to receive EMV Table Data. It is only sent in an EMV Transaction request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=701>)

</td>
<td align="left" valign="top">

**Worked example - TC-016154** (BR54_TS7_TC1) · Negative · N-C2 · negative class length_exceeded<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-016154.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-016154.json>)) 🎯 negative target: EMV Request Data Segment/EMVChipData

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
      "AccountNumber": "355324543650584715100446",
      "CardDiscretionaryBlockData": "826782504142314138951919946304633681178471129981056",
      "EncryptedPINBlockData": "464D4E62CF8EB23BF5262E25C56731FA94F0",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "161541",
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
      "EMVAdditionalInformation": "RI75QQZ9ZCGAIE802CV9KC2QJ0VQ5D7CQOVBJ5H12TPZKUKS9AR3WUV3CBVT6U526B1TUPPUOK7RQSB9MBN9DHVRZ5GCPYVKGBAY5FYKK26SBF41XPF2MZMW0B21OYG5L534EB3YNYZXJ7EG7WV0CYEWANBM8G6GWODPHBCFL1GMQUS4SUEH4VUFUJLYUCV3XUIBVTGDE4JRP46KIIO2GEELN0KJ1BEE4DAKVFJ3BBHFQ66BQGM9J2Z3FUPJT0H7HK7G30VB6W0GXXCTNVIOPZ4NPOGXYQ2LVJ8FUXMCDEAJ030NPRG2Z2JYK723DCX3C20FGFT2YABJ3IXDHFVP2E6VBOVD9N2LR9LQ4CQH0X3W15JC04UOKTIW4HXC0QPXBAQOBQQ0DTUJSS1XJ8GC0WVBT1L9BMNW4VBFKM6SN63RVD8EQ6L4WPEO9AYCN6XG55PFGJ4LAW4BE5HU251IGV85J8XJN0XUMMA80D6Y3U25KQUOJAEBREZCFW2XGQ57AROBRO8T5L8NEEXIPZULL4RCV3NPK3GMITTSDRO9UKO5QRCAZKKCD03PEQEDX11EB9P0KIPDYGS3OGHIIXKIXIL7FG0SLLKQ47M40QACXKEV3PVKBLXEDIGZM35XCL0H9Y6CMOGDI8NPGFBCAASXQVLL1REN0C5455JQHI0V542IRK50JLGLZL94SYOWK015HZFLBD5SGW0UX25VBG4SG11K6LCNCKQ67P7TTCJC2DBI3CW6F25U185FT82WBT3BOZ0B01HNON3VHFKE7HK0NK6FYYS5P1I57RF80RODKI7J3M2NYLM8RP7H8WUHF4VL7SS6MD2IZP9B2QE8W7ZSLREF2WGW8OY92LCDJ7TJWQ7M7OTHGHPCC6UPA9ZNRY134MDV68OSOCSNHVOYMS7SSCEVYZNRS16YG7YBR712TS7K08KU4YBTIHY0SRTQOC03OB4LFOF64R5ANFDUKJPL8ANN"  // ❌ ACTUAL "RI75QQZ9ZCGAIE802CV9KC2QJ0VQ5D7CQOVBJ5H12TPZKUKS9AR3WUV3CBVT6U526B1TUPPUOK7RQSB9MBN9DHVRZ5GCPYVKGBAY5FYKK26SBF41XPF2MZMW0B21OYG5L534EB3YNYZXJ7EG7WV0CYEWANBM8G6GWODPHBCFL1GMQUS4SUEH4VUFUJLYUCV3XUIBVTGDE4JRP46KIIO2GEELN0KJ1BEE4DAKVFJ3BBHFQ66BQGM9J2Z3FUPJT0H7HK7G30VB6W0GXXCTNVIOPZ4NPOGXYQ2LVJ8FUXMCDEAJ030NPRG2Z2JYK723DCX3C20FGFT2YABJ3IXDHFVP2E6VBOVD9N2LR9LQ4CQH0X3W15JC04UOKTIW4HXC0QPXBAQOBQQ0DTUJSS1XJ8GC0WVBT1L9BMNW4VBFKM6SN63RVD8EQ6L4WPEO9AYCN6XG55PFGJ4LAW4BE5HU251IGV85J8XJN0XUMMA80D6Y3U25KQUOJAEBREZCFW2XGQ57AROBRO8T5L8NEEXIPZULL4RCV3NPK3GMITTSDRO9UKO5QRCAZKKCD03PEQEDX11EB9P0KIPDYGS3OGHIIXKIXIL7FG0SLLKQ47M40QACXKEV3PVKBLXEDIGZM35XCL0H9Y6CMOGDI8NPGFBCAASXQVLL1REN0C5455JQHI0V542IRK50JLGLZL94SYOWK015HZFLBD5SGW0UX25VBG4SG11K6LCNCKQ67P7TTCJC2DBI3CW6F25U185FT82WBT3BOZ0B01HNON3VHFKE7HK0NK6FYYS5P1I57RF80RODKI7J3M2NYLM8RP7H8WUHF4VL7SS6MD2IZP9B2QE8W7ZSLREF2WGW8OY92LCDJ7TJWQ7M7OTHGHPCC6UPA9ZNRY134MDV68OSOCSNHVOYMS7SSCEVYZNRS16YG7YBR712TS7K08KU4YBTIHY0SRTQOC03OB4LFOF64R5ANFDUKJPL8ANN" → ✅ EXPECTED: EMVYES or EMVNOT  [D-EMV-011]
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVAdditionalInformation**<br>• **Actual** = `RI75QQZ9ZCGAIE802CV9KC2QJ0VQ5D7CQOVBJ5H12TPZKUKS9AR3WUV3CBVT6U526B1TUPPUOK7RQSB9MBN9DHVRZ5GCPYVKGBAY5FYKK26SBF41XPF2MZMW0B21OYG5L534EB3YNYZXJ7EG7WV0CYEWANBM8G6GWODPHBCFL1GMQUS4SUEH4VUFUJLYUCV3XUIBVTGDE4JRP46KIIO2GEELN0KJ1BEE4DAKVFJ3BBHFQ66BQGM9J2Z3FUPJT0H7HK7G30VB6W0GXXCTNVIOPZ4NPOGXYQ2LVJ8FUXMCDEAJ030NPRG2Z2JYK723DCX3C20FGFT2YABJ3IXDHFVP2E6VBOVD9N2LR9LQ4CQH0X3W15JC04UOKTIW4HXC0QPXBAQOBQQ0DTUJSS1XJ8GC0WVBT1L9BMNW4VBFKM6SN63RVD8EQ6L4WPEO9AYCN6XG55PFGJ4LAW4BE5HU251IGV85J8XJN0XUMMA80D6Y3U25KQUOJAEBREZCFW2XGQ57AROBRO8T5L8NEEXIPZULL4RCV3NPK3GMITTSDRO9UKO5QRCAZKKCD03PEQEDX11EB9P0KIPDYGS3OGHIIXKIXIL7FG0SLLKQ47M40QACXKEV3PVKBLXEDIGZM35XCL0H9Y6CMOGDI8NPGFBCAASXQVLL1REN0C5455JQHI0V542IRK50JLGLZL94SYOWK015HZFLBD5SGW0UX25VBG4SG11K6LCNCKQ67P7TTCJC2DBI3CW6F25U185FT82WBT3BOZ0B01HNON3VHFKE7HK0NK6FYYS5P1I57RF80RODKI7J3M2NYLM8RP7H8WUHF4VL7SS6MD2IZP9B2QE8W7ZSLREF2WGW8OY92LCDJ7TJWQ7M7OTHGHPCC6UPA9ZNRY134MDV68OSOCSNHVOYMS7SSCEVYZNRS16YG7YBR712TS7K08KU4YBTIHY0SRTQOC03OB4LFOF64R5ANFDUKJPL8ANN` ❌<br>• **Expected** = EMVYES or EMVNOT ✅<br><br>**Check by hand:** [TD-TC-016154.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-016154.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation` → [PDF p.271](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-EMV-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>RI75QQZ9ZCGAIE802CV9KC2QJ0VQ5D7CQOVBJ5H12TPZKUKS9AR3WUV3CBVT6U526B1TUPPUOK7RQSB9MBN9DHVRZ5GCPYVKGBAY5FYKK26SBF41XPF2MZMW0B21OYG5L534EB3YNYZXJ7EG7WV0CYEWANBM8G6GWODPHBCFL1GMQUS4SUEH4VUFUJLYUCV3XUIBVTGDE4JRP46KIIO2GEELN0KJ1BEE4DAKVFJ3BBHFQ66BQGM9J2Z3FUPJT0H7HK7G30VB6W0GXXCTNVIOPZ4NPOGXYQ2LVJ8FUXMCDEAJ030NPRG2Z2JYK723DCX3C20FGFT2YABJ3IXDHFVP2E6VBOVD9N2LR9LQ4CQH0X3W15JC04UOKTIW4HXC0QPXBAQOBQQ0DTUJSS1XJ8GC0WVBT1L9BMNW4VBFKM6SN63RVD8EQ6L4WPEO9AYCN6XG55PFGJ4LAW4BE5HU251IGV85J8XJN0XUMMA80D6Y3U25KQUOJAEBREZCFW2XGQ57AROBRO8T5L8NEEXIPZULL4RCV3NPK3GMITTSDRO9UKO5QRCAZKKCD03PEQEDX11EB9P0KIPDYGS3OGHIIXKIXIL7FG0SLLKQ47M40QACXKEV3PVKBLXEDIGZM35XCL0H9Y6CMOGDI8NPGFBCAASXQVLL1REN0C5455JQHI0V542IRK50JLGLZL94SYOWK015HZFLBD5SGW0UX25VBG4SG11K6LCNCKQ67P7TTCJC2DBI3CW6F25U185FT82WBT3BOZ0B01HNON3VHFKE7HK0NK6FYYS5P1I57RF80RODKI7J3M2NYLM8RP7H8WUHF4VL7SS6MD2IZP9B2QE8W7ZSLREF2WGW8OY92LCDJ7TJWQ7M7OTHGHPCC6UPA9ZNRY134MDV68OSOCSNHVOYMS7SSCEVYZNRS16YG7YBR712TS7K08KU4YBTIHY0SRTQOC03OB4LFOF64R5ANFDUKJPL8ANN</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-016154</td></tr></tbody></table>

</details>

---

## Defect 18: Token PAN Suffix is sent in the request although the authorizer returns it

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-015929**<br>**Test case IDs:** TC-015929<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-015929** (BR54_TS6_TC14) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-015929** (BR54_TS6_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015929.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015929.json>))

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
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "810285905333160854009252",
      "CardDiscretionaryBlockData": "778459438431152270139111036656277405450384007640087",
      "EncryptedPINBlockData": "DC95BC5DE81DBACF04D88784085748EA7E95",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "159291",
      "ApprovalNumber": "5DEP1Z",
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
      "TokenPANSuffix": "8040",  // ❌ ACTUAL "8040" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `8040` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-015929.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-015929.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>8040</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-015929</td></tr></tbody></table>

</details>

---

## Defect 19: Step message label does not match the transaction actually sent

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

**12 test cases · 0 test data files** (12 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 12 · `needs_client_input` 7 · `requires_review` 12<br>**Example:** **TC-016071**<br>**Test case IDs:** TC-016071..TC-016072, TC-016079..TC-016080, TC-016087..TC-016088, TC-016094..TC-016095, TC-016101..TC-016102, TC-016108..TC-016109<br>

<details><summary>All 12 test cases (ID - name)</summary>

• **TC-016071** (BR54_TS13_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016072 (BR54_TS13_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016079 (BR54_TS14_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016080 (BR54_TS14_TC6) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016087 (BR54_TS15_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016088 (BR54_TS15_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016094 (BR54_TS16_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016095 (BR54_TS16_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016101 (BR54_TS17_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016102 (BR54_TS17_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016108 (BR54_TS18_TC4) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016109 (BR54_TS18_TC5) - BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-016071** (BR54_TS13_TC5) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-016071.step1.return.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-016071.step1.return.json>))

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
      "AccountNumber": "041058317481588031784991",
      "CardDiscretionaryBlockData": "504535343261314493221052444668950221821312912768416",
      "EncryptedPINBlockData": "F575E273ABD264DB71B9DA3DE4966A59FC75",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "160711",
      "ApprovalNumber": "EXYJWP",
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
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000033010950580000080009A032601169C01099F02060000000015039F03060000000000019F0607A00000000330109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26084F31D9E776E608AA9F2701809F3303E0F0C89F34034203009F3501229F36026B559F3704B2C34B3C9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-016071.step2.void-return.json](<../../../Full-run-11_Dec/interlink_debit/test_data/TD-TC-016071.step2.void-return.json>))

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
      "AccountNumber": "041058317481588031784991",
      "CardDiscretionaryBlockData": "504535343261314493221052444668950221821312912768416",
      "EncryptedPINBlockData": "3FCAFF9E2466568AA1F9692AA8F98131E059",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "160711",
      "ApprovalNumber": "CMXY9B",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/interlink_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 12 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>12</td><td>TC-016071 (step 2), TC-016072 (step 2), TC-016079 (step 2), TC-016080 (step 2), TC-016087 (step 2), TC-016088 (step 2), TC-016094 (step 2), TC-016095 (step 2), TC-016101 (step 2), TC-016102 (step 2), TC-016108 (step 2), TC-016109 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 9 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011523Z` · 2026-12-13 01:15 UTC
