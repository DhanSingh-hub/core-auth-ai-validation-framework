# Full-run-11_Dec - bank_of_america_deluxe_ebt (BR58 BUYPASS ATL105 Bank of America/Deluxe EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/bank_of_america_deluxe_ebt](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt>) - BR `bank_of_america_deluxe_ebt` (BR58 BUYPASS ATL105 Bank of America/Deluxe EBT, build `full-atl105-4bc1518c99`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

148 TCs (137 positive / 11 negative; 60 multi-step) · 232 test data files · 84 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 148; **status_reasons:** `pending_sme` 148 · `needs_client_input` 106 · `requires_review` 147 (of 148 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 147 of these test cases (status_reasons: `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147).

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

Rules on 100%: 232/232 test data files and 148/148 test cases evaluated by 142 rules; AI review: 32/32 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**14 defects** (12 test data · 2 test design · 0 BR / scenario) in 147 test cases and 231 test data files; High 9 · Medium 4 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>147</td><td>207</td></tr>
<tr><td>2</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>105</td><td>109</td></tr>
<tr><td>3</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>75</td><td>105</td></tr>
<tr><td>4</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>24</td><td>24</td></tr>
<tr><td>5</td><td><code>D-FLD-011</code> WIC Discount Amount does not follow Account Type 97 / Amount Type 52 / currency / amount</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>6</td><td><code>D-FLD-012</code> WIC Product Data is not a Total Length followed by WIC subelements</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>7</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>4</td><td>4</td></tr>
<tr><td>8</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>9</td><td><code>D-PRG-009</code> Transaction type not supported for EBT processing</td><td>Test design defect</td><td>High</td><td>5</td><td>0</td></tr>
<tr><td>10</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>55</td><td>63</td></tr>
<tr><td>11</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>12</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>4</td><td>4</td></tr>
<tr><td>13</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>14</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>8</td><td>0</td></tr>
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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-016784**<br>**Test case IDs:** TC-016784..TC-016785, TC-016787..TC-016789, TC-016791..TC-016792, TC-016796..TC-016800, TC-016802..TC-016814, TC-016817, TC-016819..TC-016826, TC-016828..TC-016830, TC-016832..TC-016833, TC-016837..TC-016840, TC-016842..TC-016852, TC-016854..TC-016855, TC-016857..TC-016859, TC-016861..TC-016863, TC-016865..TC-016866, TC-016870..TC-016873, TC-016875..TC-016886, TC-016888..TC-016889, TC-016891..TC-016893, TC-016895..TC-016897, TC-016899..TC-016900, TC-016904..TC-016907, TC-016909..TC-016920, TC-016922..TC-016923, TC-016925..TC-016930, TC-016932..TC-016952, TC-016954..TC-016965<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-016784** (BR58_TS1_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016785 (BR58_TS1_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016787 (BR58_TS1_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016788 (BR58_TS1_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016789 (BR58_TS1_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016791 (BR58_TS1_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016792 (BR58_TS1_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016796 (BR58_TS1_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016797 (BR58_TS1_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016798 (BR58_TS1_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016799 (BR58_TS1_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016800 (BR58_TS1_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016802 (BR58_TS1_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016803 (BR58_TS1_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016804 (BR58_TS1_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016805 (BR58_TS1_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016806 (BR58_TS1_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016807 (BR58_TS1_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016808 (BR58_TS1_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016809 (BR58_TS1_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016810 (BR58_TS1_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016811 (BR58_TS1_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016812 (BR58_TS1_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016813 (BR58_TS1_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016814 (BR58_TS1_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016817 (BR58_TS1_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016819 (BR58_TS1_TC27) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016820 (BR58_TS1_TC28) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016821 (BR58_TS1_TC29) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016822 (BR58_TS1_TC30) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016823 (BR58_TS1_TC31) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016824 (BR58_TS1_TC32) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016825 (BR58_TS2_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016826 (BR58_TS2_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016828 (BR58_TS2_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016829 (BR58_TS2_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016830 (BR58_TS2_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016832 (BR58_TS2_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016833 (BR58_TS2_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016837 (BR58_TS2_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016838 (BR58_TS2_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016839 (BR58_TS2_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016840 (BR58_TS2_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016842 (BR58_TS2_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016843 (BR58_TS2_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016844 (BR58_TS2_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016845 (BR58_TS2_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016846 (BR58_TS2_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016847 (BR58_TS2_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016848 (BR58_TS2_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016849 (BR58_TS2_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016850 (BR58_TS2_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016851 (BR58_TS2_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016852 (BR58_TS2_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016854 (BR58_TS2_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016855 (BR58_TS2_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016857 (BR58_TS2_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016858 (BR58_TS3_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016859 (BR58_TS3_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016861 (BR58_TS3_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016862 (BR58_TS3_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016863 (BR58_TS3_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016865 (BR58_TS3_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016866 (BR58_TS3_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016870 (BR58_TS3_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016871 (BR58_TS3_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016872 (BR58_TS3_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016873 (BR58_TS3_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016875 (BR58_TS3_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-016876 (BR58_TS3_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016877 (BR58_TS3_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016878 (BR58_TS3_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016879 (BR58_TS3_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016880 (BR58_TS3_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016881 (BR58_TS3_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016882 (BR58_TS3_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016883 (BR58_TS3_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016884 (BR58_TS3_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016885 (BR58_TS3_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016886 (BR58_TS3_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016888 (BR58_TS3_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016889 (BR58_TS3_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016891 (BR58_TS3_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016892 (BR58_TS4_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016893 (BR58_TS4_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016895 (BR58_TS4_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016896 (BR58_TS4_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016897 (BR58_TS4_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016899 (BR58_TS4_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016900 (BR58_TS4_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016904 (BR58_TS4_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016905 (BR58_TS4_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016906 (BR58_TS4_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016907 (BR58_TS4_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016909 (BR58_TS4_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-016910 (BR58_TS4_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016911 (BR58_TS4_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016912 (BR58_TS4_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016913 (BR58_TS4_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016914 (BR58_TS4_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016915 (BR58_TS4_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016916 (BR58_TS4_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016917 (BR58_TS4_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016918 (BR58_TS4_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016919 (BR58_TS4_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016920 (BR58_TS4_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016922 (BR58_TS4_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016923 (BR58_TS4_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016925 (BR58_TS4_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016926 (BR58_TS5_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016927 (BR58_TS5_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-016928 (BR58_TS5_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016929 (BR58_TS5_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016930 (BR58_TS5_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016932 (BR58_TS6_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016933 (BR58_TS6_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016934 (BR58_TS6_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016935 (BR58_TS6_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016936 (BR58_TS6_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016937 (BR58_TS6_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016938 (BR58_TS7_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016939 (BR58_TS7_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016940 (BR58_TS7_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016941 (BR58_TS7_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016942 (BR58_TS7_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016943 (BR58_TS7_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016944 (BR58_TS8_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016945 (BR58_TS8_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016946 (BR58_TS8_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016947 (BR58_TS8_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016948 (BR58_TS8_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016949 (BR58_TS8_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016950 (BR58_TS9_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016951 (BR58_TS9_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-016952 (BR58_TS9_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016954 (BR58_TS10_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016955 (BR58_TS10_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016956 (BR58_TS10_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016957 (BR58_TS10_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016958 (BR58_TS11_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-016959 (BR58_TS11_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016960 (BR58_TS11_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016961 (BR58_TS11_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016962 (BR58_TS12_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-016963 (BR58_TS12_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016964 (BR58_TS12_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016965 (BR58_TS12_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-016784** (BR58_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016784.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016784.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "985511346454965667997068",
      "CardDiscretionaryBlockData": "902425137256312643491847526741073996424166523738551",
      "EncryptedPINBlockData": "8485CF906766A7FEFB6503EC67A11E43E31E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167841",
      "ApprovalNumber": "5GIRX4",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-016784.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016784.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-016880 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-016958, TC-016959, TC-016960, TC-016961</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-016878 (step 2), TC-016879 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-016858, TC-016859, TC-016861, TC-016862, TC-016863, TC-016865, TC-016866, TC-016870, TC-016871, TC-016872, TC-016873, TC-016875, TC-016876, TC-016876 (step 2), TC-016877, TC-016877 (step 2), TC-016878, TC-016879, TC-016880, TC-016881, TC-016881 (step 2), TC-016881 (step 3), TC-016882, TC-016882 (step 2), TC-016883, TC-016883 (step 2), TC-016883 (step 3), TC-016883 (step 4), TC-016884, TC-016884 (step 2), TC-016885, TC-016885 (step 2), TC-016886, TC-016888, TC-016889, TC-016891, TC-016938, TC-016939, TC-016940, TC-016940 (step 2), TC-016941, TC-016941 (step 2), TC-016942, TC-016943</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-016808 (step 2), TC-016846 (step 2), TC-016914 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-016950, TC-016951, TC-016952, TC-016954, TC-016955, TC-016956, TC-016957, TC-016962, TC-016963, TC-016964, TC-016965</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-016806 (step 2), TC-016807 (step 2), TC-016844 (step 2), TC-016845 (step 2), TC-016912 (step 2), TC-016913 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-016784, TC-016785, TC-016787, TC-016788, TC-016789, TC-016791, TC-016792, TC-016796, TC-016797, TC-016798, TC-016799, TC-016800, TC-016802, TC-016803, TC-016804, TC-016804 (step 2), TC-016805, TC-016805 (step 2), TC-016806, TC-016807, TC-016808, TC-016809, TC-016809 (step 2), TC-016809 (step 3), TC-016810, TC-016810 (step 2), TC-016811, TC-016811 (step 2), TC-016811 (step 3), TC-016811 (step 4), TC-016812, TC-016812 (step 2), TC-016813, TC-016813 (step 2), TC-016814, TC-016817, TC-016819, TC-016820, TC-016821, TC-016822, TC-016823, TC-016824, TC-016825, TC-016826, TC-016828, TC-016829, TC-016830, TC-016832, TC-016833, TC-016837, TC-016838, TC-016839, TC-016840, TC-016842, TC-016842 (step 2), TC-016843, TC-016843 (step 2), TC-016844, TC-016845, TC-016846, TC-016847, TC-016847 (step 2), TC-016847 (step 3), TC-016848, TC-016848 (step 2), TC-016849, TC-016849 (step 2), TC-016849 (step 3), TC-016849 (step 4), TC-016850, TC-016850 (step 2), TC-016851, TC-016851 (step 2), TC-016852, TC-016854, TC-016855, TC-016857, TC-016892, TC-016893, TC-016895, TC-016896, TC-016897, TC-016899, TC-016900, TC-016904, TC-016905, TC-016906, TC-016907, TC-016909, TC-016910, TC-016910 (step 2), TC-016911, TC-016911 (step 2), TC-016912, TC-016913, TC-016914, TC-016915, TC-016915 (step 2), TC-016915 (step 3), TC-016916, TC-016916 (step 2), TC-016917, TC-016917 (step 2), TC-016917 (step 3), TC-016917 (step 4), TC-016918, TC-016918 (step 2), TC-016919, TC-016919 (step 2), TC-016920, TC-016922, TC-016923, TC-016925, TC-016926, TC-016927, TC-016928, TC-016928 (step 2), TC-016929, TC-016929 (step 2), TC-016930, TC-016932, TC-016933, TC-016934, TC-016934 (step 2), TC-016935, TC-016935 (step 2), TC-016936, TC-016937, TC-016944, TC-016945, TC-016946, TC-016946 (step 2), TC-016947, TC-016947 (step 2), TC-016948, TC-016949</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-016784**<br>**Test case IDs:** TC-016784..TC-016785, TC-016787..TC-016789, TC-016791..TC-016792, TC-016796..TC-016800, TC-016802..TC-016814, TC-016817, TC-016819..TC-016820, TC-016825..TC-016826, TC-016828..TC-016830, TC-016832..TC-016833, TC-016837..TC-016840, TC-016842..TC-016852, TC-016854..TC-016855, TC-016857..TC-016859, TC-016861..TC-016863, TC-016865..TC-016866, TC-016870..TC-016873, TC-016875..TC-016886, TC-016888..TC-016889, TC-016891..TC-016893, TC-016895..TC-016897, TC-016899..TC-016900, TC-016904..TC-016907, TC-016909..TC-016920, TC-016922..TC-016923, TC-016925<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-016784** (BR58_TS1_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016785 (BR58_TS1_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016787 (BR58_TS1_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016788 (BR58_TS1_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016789 (BR58_TS1_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016791 (BR58_TS1_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016792 (BR58_TS1_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016796 (BR58_TS1_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016797 (BR58_TS1_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016798 (BR58_TS1_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016799 (BR58_TS1_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016800 (BR58_TS1_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016802 (BR58_TS1_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016803 (BR58_TS1_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016804 (BR58_TS1_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016805 (BR58_TS1_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016806 (BR58_TS1_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016807 (BR58_TS1_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016808 (BR58_TS1_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016809 (BR58_TS1_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016810 (BR58_TS1_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016811 (BR58_TS1_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016812 (BR58_TS1_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016813 (BR58_TS1_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016814 (BR58_TS1_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016817 (BR58_TS1_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016819 (BR58_TS1_TC27) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016820 (BR58_TS1_TC28) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016825 (BR58_TS2_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016826 (BR58_TS2_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016828 (BR58_TS2_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016829 (BR58_TS2_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016830 (BR58_TS2_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016832 (BR58_TS2_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016833 (BR58_TS2_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016837 (BR58_TS2_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016838 (BR58_TS2_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016839 (BR58_TS2_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016840 (BR58_TS2_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016842 (BR58_TS2_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016843 (BR58_TS2_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016844 (BR58_TS2_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016845 (BR58_TS2_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016846 (BR58_TS2_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016847 (BR58_TS2_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016848 (BR58_TS2_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016849 (BR58_TS2_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016850 (BR58_TS2_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016851 (BR58_TS2_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016852 (BR58_TS2_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016854 (BR58_TS2_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016855 (BR58_TS2_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016857 (BR58_TS2_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016858 (BR58_TS3_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016859 (BR58_TS3_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016861 (BR58_TS3_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016862 (BR58_TS3_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016863 (BR58_TS3_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016865 (BR58_TS3_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016866 (BR58_TS3_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016870 (BR58_TS3_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016871 (BR58_TS3_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016872 (BR58_TS3_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016873 (BR58_TS3_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016875 (BR58_TS3_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-016876 (BR58_TS3_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016877 (BR58_TS3_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016878 (BR58_TS3_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016879 (BR58_TS3_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016880 (BR58_TS3_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016881 (BR58_TS3_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016882 (BR58_TS3_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016883 (BR58_TS3_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016884 (BR58_TS3_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016885 (BR58_TS3_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016886 (BR58_TS3_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016888 (BR58_TS3_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016889 (BR58_TS3_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016891 (BR58_TS3_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016892 (BR58_TS4_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016893 (BR58_TS4_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016895 (BR58_TS4_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016896 (BR58_TS4_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016897 (BR58_TS4_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016899 (BR58_TS4_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016900 (BR58_TS4_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016904 (BR58_TS4_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016905 (BR58_TS4_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016906 (BR58_TS4_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016907 (BR58_TS4_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016909 (BR58_TS4_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-016910 (BR58_TS4_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016911 (BR58_TS4_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016912 (BR58_TS4_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016913 (BR58_TS4_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016914 (BR58_TS4_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016915 (BR58_TS4_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016916 (BR58_TS4_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016917 (BR58_TS4_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016918 (BR58_TS4_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016919 (BR58_TS4_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016920 (BR58_TS4_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016922 (BR58_TS4_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016923 (BR58_TS4_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016925 (BR58_TS4_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-016784** (BR58_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016784.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016784.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "985511346454965667997068",
      "CardDiscretionaryBlockData": "902425137256312643491847526741073996424166523738551",
      "EncryptedPINBlockData": "8485CF906766A7FEFB6503EC67A11E43E31E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167841",
      "ApprovalNumber": "5GIRX4",  // ❌ ACTUAL "5GIRX4" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `5GIRX4` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-016784.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016784.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0P6MW6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016807</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2D33GQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016916</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2L6W1X</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016910</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2Y0653</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016877</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3GQFDE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016884</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3ITGDQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016812</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4YCRD0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016880</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>50O4F8</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-016858, TC-016859, TC-016861, TC-016862, TC-016863, TC-016865, TC-016866, TC-016870, TC-016871, TC-016872, TC-016873, TC-016875, TC-016888, TC-016889, TC-016891</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5GIRX4</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-016784, TC-016785, TC-016787, TC-016788, TC-016789, TC-016791, TC-016792, TC-016796, TC-016797, TC-016798, TC-016799, TC-016800, TC-016802, TC-016803, TC-016817, TC-016819, TC-016820</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>66OV29</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016881 (step 3)</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6R61A8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016919</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>86CCG1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016805</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8BAO2V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016882</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>93HFD1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016814</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>94WW9P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016808</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BBU494</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-016892, TC-016893, TC-016895, TC-016896, TC-016897, TC-016899, TC-016900, TC-016904, TC-016905, TC-016906, TC-016907, TC-016909, TC-016922, TC-016923, TC-016925</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BUB6CT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016848</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CDI4DX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016915 (step 3)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>D7OM36</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016847 (step 3)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DTZMZF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016847</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EFUCO6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016851</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FAR58Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016850</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GFQS82</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016917</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GYTEJY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016914</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HNMJAQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016915</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HXQGR8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016885</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HXSREW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016809 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IO81E4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016846</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>IZ0C52</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016881</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JMFTL6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016878</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KB1CZ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016806</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KP7VXB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016920</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LQ90VJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016883</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M2EQIW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016809</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M5WJDB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016912</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N1R4LZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016844</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O34859</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016813</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q4IGH8</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-016825, TC-016826, TC-016828, TC-016829, TC-016830, TC-016832, TC-016833, TC-016837, TC-016838, TC-016839, TC-016840, TC-016854, TC-016855, TC-016857</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R3HHL5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016811</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RWLBYX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016845</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>S81GC0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016804</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SASSRA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016918</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SLQDJ5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016810</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TALHX3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016913</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>URD7EM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016852</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VA1241</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016879</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VHOQBX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016911</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VR6J3B</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016876</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WJCWDB</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016843</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WSR5U8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016886</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YCMB5S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016849</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZA7WOW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-016842</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-016784**<br>**Test case IDs:** TC-016784..TC-016785, TC-016787..TC-016789, TC-016791..TC-016792, TC-016796..TC-016800, TC-016802..TC-016814, TC-016817, TC-016819..TC-016826, TC-016828..TC-016830, TC-016832..TC-016833, TC-016837..TC-016840, TC-016842..TC-016852, TC-016854..TC-016855, TC-016857, TC-016926..TC-016930, TC-016932..TC-016937, TC-016950..TC-016952, TC-016954..TC-016957<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-016784** (BR58_TS1_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-016785 (BR58_TS1_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-016787 (BR58_TS1_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-016788 (BR58_TS1_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-016789 (BR58_TS1_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-016791 (BR58_TS1_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016792 (BR58_TS1_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-016796 (BR58_TS1_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-016797 (BR58_TS1_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-016798 (BR58_TS1_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-016799 (BR58_TS1_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-016800 (BR58_TS1_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016802 (BR58_TS1_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-016803 (BR58_TS1_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-016804 (BR58_TS1_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016805 (BR58_TS1_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-016806 (BR58_TS1_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016807 (BR58_TS1_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-016808 (BR58_TS1_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-016809 (BR58_TS1_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-016810 (BR58_TS1_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-016811 (BR58_TS1_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-016812 (BR58_TS1_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016813 (BR58_TS1_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016814 (BR58_TS1_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016817 (BR58_TS1_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016819 (BR58_TS1_TC27) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016820 (BR58_TS1_TC28) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016821 (BR58_TS1_TC29) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016822 (BR58_TS1_TC30) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016823 (BR58_TS1_TC31) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016824 (BR58_TS1_TC32) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016825 (BR58_TS2_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-016826 (BR58_TS2_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016828 (BR58_TS2_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-016829 (BR58_TS2_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-016830 (BR58_TS2_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-016832 (BR58_TS2_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016833 (BR58_TS2_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-016837 (BR58_TS2_TC8) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-016838 (BR58_TS2_TC9) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-016839 (BR58_TS2_TC10) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-016840 (BR58_TS2_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016842 (BR58_TS2_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016843 (BR58_TS2_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-016844 (BR58_TS2_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016845 (BR58_TS2_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-016846 (BR58_TS2_TC16) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-016847 (BR58_TS2_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-016848 (BR58_TS2_TC18) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-016849 (BR58_TS2_TC19) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-016850 (BR58_TS2_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016851 (BR58_TS2_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016852 (BR58_TS2_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016854 (BR58_TS2_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016855 (BR58_TS2_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016857 (BR58_TS2_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016926 (BR58_TS5_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016927 (BR58_TS5_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-016928 (BR58_TS5_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016929 (BR58_TS5_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016930 (BR58_TS5_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016932 (BR58_TS6_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016933 (BR58_TS6_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016934 (BR58_TS6_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016935 (BR58_TS6_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016936 (BR58_TS6_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016937 (BR58_TS6_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016950 (BR58_TS9_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016951 (BR58_TS9_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-016952 (BR58_TS9_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016954 (BR58_TS10_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016955 (BR58_TS10_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016956 (BR58_TS10_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016957 (BR58_TS10_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-016784** (BR58_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016784.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016784.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "985511346454965667997068",
      "CardDiscretionaryBlockData": "902425137256312643491847526741073996424166523738551",  // ❌ ACTUAL "902425137256312643491847526741073996424166523738551" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "8485CF906766A7FEFB6503EC67A11E43E31E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167841",
      "ApprovalNumber": "5GIRX4",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `902425137256312643491847526741073996424166523738551` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-016784.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016784.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>049209859506212043880541955970288059648000582135467</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016952</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>081272432730278179766276511277045944846574512990751</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016826</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>100798656989081124497255885686086572287124988562884</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016821</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>103270427705818353102263244767856855399168253075238</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016807, TC-016807 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>127613141929032343587579485360877598329433148695715</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-016849, TC-016849 (step 2), TC-016849 (step 3), TC-016849 (step 4)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>134149924388914402055699395699215134234439827401685</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-016811, TC-016811 (step 2), TC-016811 (step 3), TC-016811 (step 4)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>138437136131154026877431195111698362985699181311741</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016934, TC-016934 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>142033643260863720930535198460104569057799144357582</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016927</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>146713769757031203251728065771195431337067540735185</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016928, TC-016928 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>159926233806433049958643653447895243797353285506662</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016852</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>165970078728151020790946780779973163163743801672111</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016956</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>178403817508380230578146798824317723122149550101404</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016840</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>188162281989225163052325378706972735900855935363757</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016800</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>188461099827782032074234605862310543001428429444700</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016805, TC-016805 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>203658283529220660489575683299333706271737972508976</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016809, TC-016809 (step 2), TC-016809 (step 3)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>252886719792973517654265502990747353136753001095495</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-016847, TC-016847 (step 2), TC-016847 (step 3)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>255497193190415898000130504310887055444642836621894</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016848, TC-016848 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>288172014706765478304057067928857691033021475433494</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016808 (step 2)</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>289743187829335086692296235615674443494273110426385</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016810, TC-016810 (step 2)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>290576615362782581607281408383658615736672481434872</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016851, TC-016851 (step 2)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>319916336418495962261932461259028552163248639324284</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016935, TC-016935 (step 2)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>359085840965459178932194401802261895822582866470346</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016845, TC-016845 (step 2)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>381070731022098774106094445440837356179155237436726</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016843, TC-016843 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>447081770909316564275796784063485573181436497995124</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016824</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>459666502004986001319279527734604951794183114930956</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016951</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>472869873828861018795951559098098038980141396684001</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016936</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>475524633525592004097349597662253374366184036382074</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016933</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>490872147471298839445178967748245903501835332751759</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016929, TC-016929 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>509251980731440852615176732053837129485787435929837</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016820</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>517515732009780110152882007717507333477986241025206</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016844, TC-016844 (step 2)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>546287379326540407982780341563529444336391854805254</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016932, TC-016937</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>561459737933749564483838243109910312926857683878159</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016926</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>564228561553063074599662491519547884357671554606852</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016846</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>597526561487132290611731807662342483884202347358021</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016785</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>614186375667941160102595594460345075711783327024190</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016955</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>638042500180557953730491600212096055180132416757050</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016950</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>644892911453731472898542612414879411265456957624850</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016808</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>660888094452135761612864995143916522818418729143412</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016930</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>720571114560128231523734927923368135042457847059003</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016842, TC-016842 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>752554592937394812978149562842293021811255846689512</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016846 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>758248693982997494224206454564262162372297886025590</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016822</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>804207692090288801817452232548030267321542529823547</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016812, TC-016812 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>876470703535182514104535865364890988120993669617085</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016813, TC-016813 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>902425137256312643491847526741073996424166523738551</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-016784, TC-016787, TC-016788, TC-016789, TC-016791, TC-016792, TC-016796, TC-016797, TC-016798, TC-016799, TC-016802, TC-016803, TC-016817, TC-016819</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>906649328873494072216450185737177381481617974460943</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016823</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>934238099247113373181791735199406489289556916855921</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-016825, TC-016828, TC-016829, TC-016830, TC-016832, TC-016833, TC-016837, TC-016838, TC-016839, TC-016854, TC-016855, TC-016857</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>942728733973753684139008994725427907910677679908183</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-016814</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>946866420293602927116949576251821600139774433598792</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016954, TC-016957</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>948624096205182645410906998920324639171866218309703</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016806, TC-016806 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>983088305810192703661028804394707845259964921243816</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016850, TC-016850 (step 2)</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>994168354171491240869552281938336689360096432015116</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-016804, TC-016804 (step 2)</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-016812**<br>**Test case IDs:** TC-016812..TC-016814, TC-016850..TC-016852, TC-016884..TC-016886, TC-016918..TC-016920, TC-016929..TC-016930, TC-016935..TC-016936, TC-016941..TC-016942, TC-016947..TC-016948, TC-016952, TC-016956, TC-016960, TC-016964<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-016812** (BR58_TS1_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016813 (BR58_TS1_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016814 (BR58_TS1_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-016850 (BR58_TS2_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016851 (BR58_TS2_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016852 (BR58_TS2_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016884 (BR58_TS3_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016885 (BR58_TS3_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016886 (BR58_TS3_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016918 (BR58_TS4_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016919 (BR58_TS4_TC22) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016920 (BR58_TS4_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016929 (BR58_TS5_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016930 (BR58_TS5_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016935 (BR58_TS6_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016936 (BR58_TS6_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016941 (BR58_TS7_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016942 (BR58_TS7_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016947 (BR58_TS8_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016948 (BR58_TS8_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016952 (BR58_TS9_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016956 (BR58_TS10_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016960 (BR58_TS11_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016964 (BR58_TS12_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-016812** (BR58_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016812.step1.purchase.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016812.step1.purchase.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "882335009662154295379687",
      "CardDiscretionaryBlockData": "804207692090288801817452232548030267321542529823547",
      "EncryptedPINBlockData": "A25F22908B4EBD54E36CC87BC87AE00FD0D3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "168121",
      "ApprovalNumber": "3ITGDQ",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-016812.step2.reversal.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016812.step2.reversal.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "882335009662154295379687",
      "CardDiscretionaryBlockData": "804207692090288801817452232548030267321542529823547",
      "EncryptedPINBlockData": "F1A337F8D6093A90D8478D7FB98A5A97EACA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "168121",
      "ApprovalNumber": "KJ72WA",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-016812.step3.totals.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016812.step3.totals.json>))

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
      "HardwareVersion": "IYI4FR92",
      "SoftwareVersion": "55PURAKP",
      "FirmwareVersion": "Y0PL2K70",
      "SequenceNumber": "168122",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-016812.step3.totals.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016812.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-016812 (step 3), TC-016813 (step 3), TC-016814 (step 2), TC-016850 (step 3), TC-016851 (step 3), TC-016852 (step 2), TC-016884 (step 3), TC-016885 (step 3), TC-016886 (step 2), TC-016918 (step 3), TC-016919 (step 3), TC-016920 (step 2), TC-016929 (step 3), TC-016930 (step 2), TC-016935 (step 3), TC-016936 (step 2), TC-016941 (step 3), TC-016942 (step 2), TC-016947 (step 3), TC-016948 (step 2), TC-016952 (step 2), TC-016956 (step 2), TC-016960 (step 2), TC-016964 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 5: WIC Discount Amount does not follow Account Type 97 / Amount Type 52 / currency / amount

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016800**<br>**Test case IDs:** TC-016800, TC-016840, TC-016873, TC-016907<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016800** (BR58_TS1_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016840 (BR58_TS2_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016873 (BR58_TS3_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016907 (BR58_TS4_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-016800** (BR58_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016800.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016800.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "828548450757087703765328",
      "CardDiscretionaryBlockData": "188162281989225163052325378706972735900855935363757",
      "EncryptedPINBlockData": "30A0C8A8C8806E7E13466BF1DF656B123E2A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "168001",
      "ApprovalNumber": "5GIRX4",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "8528497502",
      "WICDiscountAmount": "0000000000000000000000000000000013318986",  // ❌ ACTUAL "0000000000000000000000000000000013318986" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "CYGPBFVMRQSTJ45J6LOKURVNPWXZ6DQ7ZKJKLXL5LJQX06QES026HRFDRVQY1XLXIQI9NIONUGH39D1RFF9TVZPML5V7DNUI9AV2YKAP8FUZB9JSSXHPMJ2FMSKNJLR0JIWS9LMCNW244CA58XHBEOXSYML6PNVJTZG028JV6MESIAOKOUUORGGI7KZMK24CDR0NS0EV3PWZQXSDDHT5HF9A380OXDRZB5OT8N8CBPJ065YPH2QWO6SOWS7KW3HHTTNKORDWRF2CQ666QBR1WMBRVZA63AJSGKM7CK77MFOGNF7YMGKCGJSOTZ5033APGQ8MC1P8FS6M0B8SJPQWCOSSB7OS1N1SF8GFSX7QAVNWTQDQWRXXP7OERTBGBPS32UWJZC5N40WYI4TPJ6V95TRPFIYDOA2YRPWXRXYZVLHOT3JCW3DPLZDBPYDBFGMICXDTH2R3UYNVOHFWKNQ51RAEG2WX2Z3O9PELQFG2H0E8PM6FMSKEHG2IZNI257CP3PCKLX5P194EAJTAK35U466ZSKJBOJBIIPEJ1WY3AJ59NJDO2EEZRZVWTXSOL3Q9L38KX7F8LS598I4GMCFPR7VSDA2ZBZGC2MC4ANQRPC2QXCGFFDZOV3L9QJ9DBUCKM0TJ9W0GAM2L53NOEWN9A79CTA8BDY09V8R964TLFMCIVC3VLS4ODXOM3BC5CXJBSUJT9CH6EPRQWQMM0RG95EOCMNC65IRWLLHTGIWUDJHXU7IZRGBDK9LD33AYAKC6R9DH8VPDFRWY49NUT221G8WA07AJWJ8UNQBP297RZFVW16S3X2OHSZ00K63CIHP627X512CXWK67GIIDB10ZW6Z4EPZO5MP9XQNVRVQZTG4U97F9ZFKPXN4EEB4LVQQU858HKXAARYGE5NJ1HIIVRTNZ9P62F28VLPVBIUKTXO4NZTJ1ESR4DKMCSRY5W66GXDJ9DCTWH4Y2YW6PMHLCA1WQ8AYLLKG6KDSB2Y67Q1U3L0BCMMBFN51DERZVAIMRFCPT8GMISA5ZRN5CZVE2Y4Z5PPWDWJORV0VJML3SXW3NDKTHAUBKX567Q7F7ZFO4H00IOGR5VX2RWMTC7TIIHB94XS8SQ43VDJOLEK91PA9164DB99TP1ETLNGKP0Z2O3J6DLL44IX5QII3A0OHT3RV9EO577YUD99WRPXGPRCNZBZWTK0FXIM506ZB3G84Y5RXII9ZILHLJMB66HKI01BFDJDUTI9AD09ZLF67RZK0WR19CM147284SSQ0VZGDO6DO36J60GRKO65SXMNWCHTCVDTVU1DQJ10TK1YSBNNTP1BCLV6MEOMPVRK4MOEDMNZQSRQKNDS06UYWXS3TSACVXIAJLIQ4YUGZP9LH2SV7W2LGD2XNAIN870BGKMCLE4X7RY53N5FJ21ONFF7W0U828TUOB1WDHRNK1M3U77P0Q2XBS02AMA66HSC4SG111VEBYKO47P9OD8BKLM951QX8NERO91SUGIUGH41AIKHA2B23ECMPJQ8KO60IOFM59J524X9NEHCCJSBVJPQC4N4U7NA6VPQ5TOAV0Y817YM62PYXOZZL44S1GLI29CSA349VKDSCREI4QB115OMMRIIGKJUOZ4LWEB9TH4XUJ5KKOOTFJ4RVD7XL2EGPDMLQ6X9O2MZM72KALNWPMSHG60ZR08DDNRFOMUEQ2IMQ8JP1Q6VALLM387MVHLIN27NNEKD1UEHL24TEIA2EQCZ3DBF1MI91WPCDY8ONVJI139N3QLY67O9P4EFT9O9VZGYRX6TNMIW6GNBMPBTUR56RCQKPLIPE77BCU4B123ABLC3DC5HMKOUUOFGTF1Z259RWEKDWY7UUIHP2EX1XHWD91SFWSXK2ANYRBNXSBS7RRV8AOSYHKLYFOI276B647MPUV0ZD1DAQBAK8UIOCUV2O8Z034WLDYV8DWSR3XMKDVQ61ZXFG7DC4ID81Q9KOUADDBWUNBXS4ODMCQEYUHGKCAOL7T3IQKCVUH7REFHIDTYDH0DHSKKSDWK48RJV3EMSY2NPZ638ZKW5GL8G4AARZWMMYI4RIDA16H9O6P3RIVYMQ33DKGLVEC7RPVJZE8ZYOSPD4QUZ1QN6AD86INVQV6123D0MCXPOZAEFGVXSLYVUSRKPZ2XGQ75L860G8PN07JJ3WOPUEXP4SEHCBKW9KEQJK03G7BCAXD7S13UDQE06CN0X1ZD1AYAINYA6LXUUME5ZN6VUTSNHL7C4W54AB9XDR3WMDUG4KT5GCVBPFXJ46WQD4C5E1WQV3CYFPCKQMXEV771HADDBLKMZDOE2RE34FKKFTU6NFB06XZC3UAJBQD8VL4TA7FA9AVILV1AT0GI5JSEV815LZI360GFCVANL5J0X812AD6WCK3GVWD37IJK3TWPDMVNUW7Z8PBB777EPARPNB9MLPYUUUGU9E8C9BY2QIKN6ABBO5FHDDI4FT7MY6E5EKQ4UM6060Z9QD2D8KGX3SY9DAMB25593QEF1OD19V93DLX38LKBJUTJROTK94ORM5U8CPC3QJT0EHGNPRNVGZLQQ35EWLGJ86L3YSC99GQVJDTZYLVROBEC1WWZZOXAZHT2JIM1L1T95ZHSUGL4OJQJA1JBJ915EYGGI6PP1GN7Q1PJIL7PP0RHYMT6HWDQBBHY3SM715GAECYU0SONRKIOQ9P27L6UE8RJEUZYRTH2ZUFVF1VB0DMDN9I4634AKFHJ17NUW7YSCFW4IDKLVR17YTGG0XQAECCUFVZHZYQRV6REFHWUDN1TK18VZPDCBYVOHUKVHL04UUHDSYV1PK6OAFMI5WR7GUSM0EBBRC0FW4EAEOXSW68QITEJYYKG0LZ55Y0D0OTXCYBTN1IFR44Q93TM6J2EFB94C5NLI53OVUO36NNJ57UTZ7AJYL65S7OBVLTLS5K8I8YTL60V1Z5I881GA248FQ4GEXRGK60C50YO920XJEMZQMPXT9LUJ4Y3XGV7",
      "EBTProgramData": ""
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000013318986` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-016800.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016800.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000005023794</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016840</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000013318986</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016800</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000063008637</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016907</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000092933311</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-016873</td></tr></tbody></table>

</details>

---

## Defect 6: WIC Product Data is not a Total Length followed by WIC subelements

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016800**<br>**Test case IDs:** TC-016800, TC-016840, TC-016873, TC-016907<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016800** (BR58_TS1_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-016840 (BR58_TS2_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016873 (BR58_TS3_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-016907 (BR58_TS4_TC11) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-016800** (BR58_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016800.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016800.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "828548450757087703765328",
      "CardDiscretionaryBlockData": "188162281989225163052325378706972735900855935363757",
      "EncryptedPINBlockData": "30A0C8A8C8806E7E13466BF1DF656B123E2A",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "168001",
      "ApprovalNumber": "5GIRX4",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "8528497502",
      "WICDiscountAmount": "0000000000000000000000000000000013318986",
      "WICProductData": "CYGPBFVMRQSTJ45J6LOKURVNPWXZ6DQ7ZKJKLXL5LJQX06QES026HRFDRVQY1XLXIQI9NIONUGH39D1RFF9TVZPML5V7DNUI9AV2YKAP8FUZB9JSSXHPMJ2FMSKNJLR0JIWS9LMCNW244CA58XHBEOXSYML6PNVJTZG028JV6MESIAOKOUUORGGI7KZMK24CDR0NS0EV3PWZQXSDDHT5HF9A380OXDRZB5OT8N8CBPJ065YPH2QWO6SOWS7KW3HHTTNKORDWRF2CQ666QBR1WMBRVZA63AJSGKM7CK77MFOGNF7YMGKCGJSOTZ5033APGQ8MC1P8FS6M0B8SJPQWCOSSB7OS1N1SF8GFSX7QAVNWTQDQWRXXP7OERTBGBPS32UWJZC5N40WYI4TPJ6V95TRPFIYDOA2YRPWXRXYZVLHOT3JCW3DPLZDBPYDBFGMICXDTH2R3UYNVOHFWKNQ51RAEG2WX2Z3O9PELQFG2H0E8PM6FMSKEHG2IZNI257CP3PCKLX5P194EAJTAK35U466ZSKJBOJBIIPEJ1WY3AJ59NJDO2EEZRZVWTXSOL3Q9L38KX7F8LS598I4GMCFPR7VSDA2ZBZGC2MC4ANQRPC2QXCGFFDZOV3L9QJ9DBUCKM0TJ9W0GAM2L53NOEWN9A79CTA8BDY09V8R964TLFMCIVC3VLS4ODXOM3BC5CXJBSUJT9CH6EPRQWQMM0RG95EOCMNC65IRWLLHTGIWUDJHXU7IZRGBDK9LD33AYAKC6R9DH8VPDFRWY49NUT221G8WA07AJWJ8UNQBP297RZFVW16S3X2OHSZ00K63CIHP627X512CXWK67GIIDB10ZW6Z4EPZO5MP9XQNVRVQZTG4U97F9ZFKPXN4EEB4LVQQU858HKXAARYGE5NJ1HIIVRTNZ9P62F28VLPVBIUKTXO4NZTJ1ESR4DKMCSRY5W66GXDJ9DCTWH4Y2YW6PMHLCA1WQ8AYLLKG6KDSB2Y67Q1U3L0BCMMBFN51DERZVAIMRFCPT8GMISA5ZRN5CZVE2Y4Z5PPWDWJORV0VJML3SXW3NDKTHAUBKX567Q7F7ZFO4H00IOGR5VX2RWMTC7TIIHB94XS8SQ43VDJOLEK91PA9164DB99TP1ETLNGKP0Z2O3J6DLL44IX5QII3A0OHT3RV9EO577YUD99WRPXGPRCNZBZWTK0FXIM506ZB3G84Y5RXII9ZILHLJMB66HKI01BFDJDUTI9AD09ZLF67RZK0WR19CM147284SSQ0VZGDO6DO36J60GRKO65SXMNWCHTCVDTVU1DQJ10TK1YSBNNTP1BCLV6MEOMPVRK4MOEDMNZQSRQKNDS06UYWXS3TSACVXIAJLIQ4YUGZP9LH2SV7W2LGD2XNAIN870BGKMCLE4X7RY53N5FJ21ONFF7W0U828TUOB1WDHRNK1M3U77P0Q2XBS02AMA66HSC4SG111VEBYKO47P9OD8BKLM951QX8NERO91SUGIUGH41AIKHA2B23ECMPJQ8KO60IOFM59J524X9NEHCCJSBVJPQC4N4U7NA6VPQ5TOAV0Y817YM62PYXOZZL44S1GLI29CSA349VKDSCREI4QB115OMMRIIGKJUOZ4LWEB9TH4XUJ5KKOOTFJ4RVD7XL2EGPDMLQ6X9O2MZM72KALNWPMSHG60ZR08DDNRFOMUEQ2IMQ8JP1Q6VALLM387MVHLIN27NNEKD1UEHL24TEIA2EQCZ3DBF1MI91WPCDY8ONVJI139N3QLY67O9P4EFT9O9VZGYRX6TNMIW6GNBMPBTUR56RCQKPLIPE77BCU4B123ABLC3DC5HMKOUUOFGTF1Z259RWEKDWY7UUIHP2EX1XHWD91SFWSXK2ANYRBNXSBS7RRV8AOSYHKLYFOI276B647MPUV0ZD1DAQBAK8UIOCUV2O8Z034WLDYV8DWSR3XMKDVQ61ZXFG7DC4ID81Q9KOUADDBWUNBXS4ODMCQEYUHGKCAOL7T3IQKCVUH7REFHIDTYDH0DHSKKSDWK48RJV3EMSY2NPZ638ZKW5GL8G4AARZWMMYI4RIDA16H9O6P3RIVYMQ33DKGLVEC7RPVJZE8ZYOSPD4QUZ1QN6AD86INVQV6123D0MCXPOZAEFGVXSLYVUSRKPZ2XGQ75L860G8PN07JJ3WOPUEXP4SEHCBKW9KEQJK03G7BCAXD7S13UDQE06CN0X1ZD1AYAINYA6LXUUME5ZN6VUTSNHL7C4W54AB9XDR3WMDUG4KT5GCVBPFXJ46WQD4C5E1WQV3CYFPCKQMXEV771HADDBLKMZDOE2RE34FKKFTU6NFB06XZC3UAJBQD8VL4TA7FA9AVILV1AT0GI5JSEV815LZI360GFCVANL5J0X812AD6WCK3GVWD37IJK3TWPDMVNUW7Z8PBB777EPARPNB9MLPYUUUGU9E8C9BY2QIKN6ABBO5FHDDI4FT7MY6E5EKQ4UM6060Z9QD2D8KGX3SY9DAMB25593QEF1OD19V93DLX38LKBJUTJROTK94ORM5U8CPC3QJT0EHGNPRNVGZLQQ35EWLGJ86L3YSC99GQVJDTZYLVROBEC1WWZZOXAZHT2JIM1L1T95ZHSUGL4OJQJA1JBJ915EYGGI6PP1GN7Q1PJIL7PP0RHYMT6HWDQBBHY3SM715GAECYU0SONRKIOQ9P27L6UE8RJEUZYRTH2ZUFVF1VB0DMDN9I4634AKFHJ17NUW7YSCFW4IDKLVR17YTGG0XQAECCUFVZHZYQRV6REFHWUDN1TK18VZPDCBYVOHUKVHL04UUHDSYV1PK6OAFMI5WR7GUSM0EBBRC0FW4EAEOXSW68QITEJYYKG0LZ55Y0D0OTXCYBTN1IFR44Q93TM6J2EFB94C5NLI53OVUO36NNJ57UTZ7AJYL65S7OBVLTLS5K8I8YTL60V1Z5I881GA248FQ4GEXRGK60C50YO920XJEMZQMPXT9LUJ4Y3XGV7",  // ❌ ACTUAL "CYGPBFVMRQSTJ45J6LOKURVNPWXZ6DQ7ZKJKLXL5LJQX06QES026HRFDRVQY1XLXIQI9NIONUGH39D1RFF9TVZPML5V7DNUI9AV2YKAP8FUZB9JSSXHPMJ2FMSKNJLR0JIWS9LMCNW244CA58XHBEOXSYML6PNVJTZG028JV6MESIAOKOUUORGGI7KZMK24CDR0NS0EV3PWZQXSDDHT5HF9A380OXDRZB5OT8N8CBPJ065YPH2QWO6SOWS7KW3HHTTNKORDWRF2CQ666QBR1WMBRVZA63AJSGKM7CK77MFOGNF7YMGKCGJSOTZ5033APGQ8MC1P8FS6M0B8SJPQWCOSSB7OS1N1SF8GFSX7QAVNWTQDQWRXXP7OERTBGBPS32UWJZC5N40WYI4TPJ6V95TRPFIYDOA2YRPWXRXYZVLHOT3JCW3DPLZDBPYDBFGMICXDTH2R3UYNVOHFWKNQ51RAEG2WX2Z3O9PELQFG2H0E8PM6FMSKEHG2IZNI257CP3PCKLX5P194EAJTAK35U466ZSKJBOJBIIPEJ1WY3AJ59NJDO2EEZRZVWTXSOL3Q9L38KX7F8LS598I4GMCFPR7VSDA2ZBZGC2MC4ANQRPC2QXCGFFDZOV3L9QJ9DBUCKM0TJ9W0GAM2L53NOEWN9A79CTA8BDY09V8R964TLFMCIVC3VLS4ODXOM3BC5CXJBSUJT9CH6EPRQWQMM0RG95EOCMNC65IRWLLHTGIWUDJHXU7IZRGBDK9LD33AYAKC6R9DH8VPDFRWY49NUT221G8WA07AJWJ8UNQBP297RZFVW16S3X2OHSZ00K63CIHP627X512CXWK67GIIDB10ZW6Z4EPZO5MP9XQNVRVQZTG4U97F9ZFKPXN4EEB4LVQQU858HKXAARYGE5NJ1HIIVRTNZ9P62F28VLPVBIUKTXO4NZTJ1ESR4DKMCSRY5W66GXDJ9DCTWH4Y2YW6PMHLCA1WQ8AYLLKG6KDSB2Y67Q1U3L0BCMMBFN51DERZVAIMRFCPT8GMISA5ZRN5CZVE2Y4Z5PPWDWJORV0VJML3SXW3NDKTHAUBKX567Q7F7ZFO4H00IOGR5VX2RWMTC7TIIHB94XS8SQ43VDJOLEK91PA9164DB99TP1ETLNGKP0Z2O3J6DLL44IX5QII3A0OHT3RV9EO577YUD99WRPXGPRCNZBZWTK0FXIM506ZB3G84Y5RXII9ZILHLJMB66HKI01BFDJDUTI9AD09ZLF67RZK0WR19CM147284SSQ0VZGDO6DO36J60GRKO65SXMNWCHTCVDTVU1DQJ10TK1YSBNNTP1BCLV6MEOMPVRK4MOEDMNZQSRQKNDS06UYWXS3TSACVXIAJLIQ4YUGZP9LH2SV7W2LGD2XNAIN870BGKMCLE4X7RY53N5FJ21ONFF7W0U828TUOB1WDHRNK1M3U77P0Q2XBS02AMA66HSC4SG111VEBYKO47P9OD8BKLM951QX8NERO91SUGIUGH41AIKHA2B23ECMPJQ8KO60IOFM59J524X9NEHCCJSBVJPQC4N4U7NA6VPQ5TOAV0Y817YM62PYXOZZL44S1GLI29CSA349VKDSCREI4QB115OMMRIIGKJUOZ4LWEB9TH4XUJ5KKOOTFJ4RVD7XL2EGPDMLQ6X9O2MZM72KALNWPMSHG60ZR08DDNRFOMUEQ2IMQ8JP1Q6VALLM387MVHLIN27NNEKD1UEHL24TEIA2EQCZ3DBF1MI91WPCDY8ONVJI139N3QLY67O9P4EFT9O9VZGYRX6TNMIW6GNBMPBTUR56RCQKPLIPE77BCU4B123ABLC3DC5HMKOUUOFGTF1Z259RWEKDWY7UUIHP2EX1XHWD91SFWSXK2ANYRBNXSBS7RRV8AOSYHKLYFOI276B647MPUV0ZD1DAQBAK8UIOCUV2O8Z034WLDYV8DWSR3XMKDVQ61ZXFG7DC4ID81Q9KOUADDBWUNBXS4ODMCQEYUHGKCAOL7T3IQKCVUH7REFHIDTYDH0DHSKKSDWK48RJV3EMSY2NPZ638ZKW5GL8G4AARZWMMYI4RIDA16H9O6P3RIVYMQ33DKGLVEC7RPVJZE8ZYOSPD4QUZ1QN6AD86INVQV6123D0MCXPOZAEFGVXSLYVUSRKPZ2XGQ75L860G8PN07JJ3WOPUEXP4SEHCBKW9KEQJK03G7BCAXD7S13UDQE06CN0X1ZD1AYAINYA6LXUUME5ZN6VUTSNHL7C4W54AB9XDR3WMDUG4KT5GCVBPFXJ46WQD4C5E1WQV3CYFPCKQMXEV771HADDBLKMZDOE2RE34FKKFTU6NFB06XZC3UAJBQD8VL4TA7FA9AVILV1AT0GI5JSEV815LZI360GFCVANL5J0X812AD6WCK3GVWD37IJK3TWPDMVNUW7Z8PBB777EPARPNB9MLPYUUUGU9E8C9BY2QIKN6ABBO5FHDDI4FT7MY6E5EKQ4UM6060Z9QD2D8KGX3SY9DAMB25593QEF1OD19V93DLX38LKBJUTJROTK94ORM5U8CPC3QJT0EHGNPRNVGZLQQ35EWLGJ86L3YSC99GQVJDTZYLVROBEC1WWZZOXAZHT2JIM1L1T95ZHSUGL4OJQJA1JBJ915EYGGI6PP1GN7Q1PJIL7PP0RHYMT6HWDQBBHY3SM715GAECYU0SONRKIOQ9P27L6UE8RJEUZYRTH2ZUFVF1VB0DMDN9I4634AKFHJ17NUW7YSCFW4IDKLVR17YTGG0XQAECCUFVZHZYQRV6REFHWUDN1TK18VZPDCBYVOHUKVHL04UUHDSYV1PK6OAFMI5WR7GUSM0EBBRC0FW4EAEOXSW68QITEJYYKG0LZ55Y0D0OTXCYBTN1IFR44Q93TM6J2EFB94C5NLI53OVUO36NNJ57UTZ7AJYL65S7OBVLTLS5K8I8YTL60V1Z5I881GA248FQ4GEXRGK60C50YO920XJEMZQMPXT9LUJ4Y3XGV7" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
      "EBTProgramData": ""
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `CYGPBFVMRQSTJ45J6LOKURVNPWXZ6DQ7ZKJKLXL5LJQX06QES026HRFDRVQY1XLXIQI9NIONUGH39D1RFF9TVZPML5V7DNUI9AV2YKAP8FUZB9JSSXHPMJ2FMSKNJLR0JIWS9LMCNW244CA58XHBEOXSYML6PNVJTZG028JV6MESIAOKOUUORGGI7KZMK24CDR0NS0EV3PWZQXSDDHT5HF9A380OXDRZB5OT8N8CBPJ065YPH2QWO6SOWS7KW3HHTTNKORDWRF2CQ666QBR1WMBRVZA63AJSGKM7CK77MFOGNF7YMGKCGJSOTZ5033APGQ8MC1P8FS6M0B8SJPQWCOSSB7OS1N1SF8GFSX7QAVNWTQDQWRXXP7OERTBGBPS32UWJZC5N40WYI4TPJ6V95TRPFIYDOA2YRPWXRXYZVLHOT3JCW3DPLZDBPYDBFGMICXDTH2R3UYNVOHFWKNQ51RAEG2WX2Z3O9PELQFG2H0E8PM6FMSKEHG2IZNI257CP3PCKLX5P194EAJTAK35U466ZSKJBOJBIIPEJ1WY3AJ59NJDO2EEZRZVWTXSOL3Q9L38KX7F8LS598I4GMCFPR7VSDA2ZBZGC2MC4ANQRPC2QXCGFFDZOV3L9QJ9DBUCKM0TJ9W0GAM2L53NOEWN9A79CTA8BDY09V8R964TLFMCIVC3VLS4ODXOM3BC5CXJBSUJT9CH6EPRQWQMM0RG95EOCMNC65IRWLLHTGIWUDJHXU7IZRGBDK9LD33AYAKC6R9DH8VPDFRWY49NUT221G8WA07AJWJ8UNQBP297RZFVW16S3X2OHSZ00K63CIHP627X512CXWK67GIIDB10ZW6Z4EPZO5MP9XQNVRVQZTG4U97F9ZFKPXN4EEB4LVQQU858HKXAARYGE5NJ1HIIVRTNZ9P62F28VLPVBIUKTXO4NZTJ1ESR4DKMCSRY5W66GXDJ9DCTWH4Y2YW6PMHLCA1WQ8AYLLKG6KDSB2Y67Q1U3L0BCMMBFN51DERZVAIMRFCPT8GMISA5ZRN5CZVE2Y4Z5PPWDWJORV0VJML3SXW3NDKTHAUBKX567Q7F7ZFO4H00IOGR5VX2RWMTC7TIIHB94XS8SQ43VDJOLEK91PA9164DB99TP1ETLNGKP0Z2O3J6DLL44IX5QII3A0OHT3RV9EO577YUD99WRPXGPRCNZBZWTK0FXIM506ZB3G84Y5RXII9ZILHLJMB66HKI01BFDJDUTI9AD09ZLF67RZK0WR19CM147284SSQ0VZGDO6DO36J60GRKO65SXMNWCHTCVDTVU1DQJ10TK1YSBNNTP1BCLV6MEOMPVRK4MOEDMNZQSRQKNDS06UYWXS3TSACVXIAJLIQ4YUGZP9LH2SV7W2LGD2XNAIN870BGKMCLE4X7RY53N5FJ21ONFF7W0U828TUOB1WDHRNK1M3U77P0Q2XBS02AMA66HSC4SG111VEBYKO47P9OD8BKLM951QX8NERO91SUGIUGH41AIKHA2B23ECMPJQ8KO60IOFM59J524X9NEHCCJSBVJPQC4N4U7NA6VPQ5TOAV0Y817YM62PYXOZZL44S1GLI29CSA349VKDSCREI4QB115OMMRIIGKJUOZ4LWEB9TH4XUJ5KKOOTFJ4RVD7XL2EGPDMLQ6X9O2MZM72KALNWPMSHG60ZR08DDNRFOMUEQ2IMQ8JP1Q6VALLM387MVHLIN27NNEKD1UEHL24TEIA2EQCZ3DBF1MI91WPCDY8ONVJI139N3QLY67O9P4EFT9O9VZGYRX6TNMIW6GNBMPBTUR56RCQKPLIPE77BCU4B123ABLC3DC5HMKOUUOFGTF1Z259RWEKDWY7UUIHP2EX1XHWD91SFWSXK2ANYRBNXSBS7RRV8AOSYHKLYFOI276B647MPUV0ZD1DAQBAK8UIOCUV2O8Z034WLDYV8DWSR3XMKDVQ61ZXFG7DC4ID81Q9KOUADDBWUNBXS4ODMCQEYUHGKCAOL7T3IQKCVUH7REFHIDTYDH0DHSKKSDWK48RJV3EMSY2NPZ638ZKW5GL8G4AARZWMMYI4RIDA16H9O6P3RIVYMQ33DKGLVEC7RPVJZE8ZYOSPD4QUZ1QN6AD86INVQV6123D0MCXPOZAEFGVXSLYVUSRKPZ2XGQ75L860G8PN07JJ3WOPUEXP4SEHCBKW9KEQJK03G7BCAXD7S13UDQE06CN0X1ZD1AYAINYA6LXUUME5ZN6VUTSNHL7C4W54AB9XDR3WMDUG4KT5GCVBPFXJ46WQD4C5E1WQV3CYFPCKQMXEV771HADDBLKMZDOE2RE34FKKFTU6NFB06XZC3UAJBQD8VL4TA7FA9AVILV1AT0GI5JSEV815LZI360GFCVANL5J0X812AD6WCK3GVWD37IJK3TWPDMVNUW7Z8PBB777EPARPNB9MLPYUUUGU9E8C9BY2QIKN6ABBO5FHDDI4FT7MY6E5EKQ4UM6060Z9QD2D8KGX3SY9DAMB25593QEF1OD19V93DLX38LKBJUTJROTK94ORM5U8CPC3QJT0EHGNPRNVGZLQQ35EWLGJ86L3YSC99GQVJDTZYLVROBEC1WWZZOXAZHT2JIM1L1T95ZHSUGL4OJQJA1JBJ915EYGGI6PP1GN7Q1PJIL7PP0RHYMT6HWDQBBHY3SM715GAECYU0SONRKIOQ9P27L6UE8RJEUZYRTH2ZUFVF1VB0DMDN9I4634AKFHJ17NUW7YSCFW4IDKLVR17YTGG0XQAECCUFVZHZYQRV6REFHWUDN1TK18VZPDCBYVOHUKVHL04UUHDSYV1PK6OAFMI5WR7GUSM0EBBRC0FW4EAEOXSW68QITEJYYKG0LZ55Y0D0OTXCYBTN1IFR44Q93TM6J2EFB94C5NLI53OVUO36NNJ57UTZ7AJYL65S7OBVLTLS5K8I8YTL60V1Z5I881GA248FQ4GEXRGK60C50YO920XJEMZQMPXT9LUJ4Y3XGV7` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'CYGP'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-016800.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016800.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>69OJ3Q2G58II5J42X38SYUGZT9V1Q5M2YWOIY4OE64MMRCRWDCW1CHB95K97YEXVOQ6HQHBPW9RGR5I1ZXRCJMJRKHRX93I8ZMSY72VSMAVNJHQA4G9IFPW5NXU8AMNKMTW55H1KJ1DBJG6ZF63AT8LVTSYB1OSJ8QNUP3RVSUSPEZDUP9BGEO8845ALQCQG74EXPW0V5DVRIERMNWINXWX4E59OAEZ7H6WUMB7NI0DZ321NSOGCKK9O6HV6HV4XV364SEEF5E69YU80CR7VM8GQL6CB86GGJK05GJP7P4VIKF2YR6604LUE4X6LUBGHM52XCB5RJD1NFH8YJSWCPL3LK9RSQAYUCGBH0JD0P1IPAOCZIH6VDH6QG56DI02ODBLGCD5SFS2RMUMZF2Z2SN3JGD2TJTIK9APTJBFRCESFQL9C60N2RZ26E29R7V090NCB2S2IEKZ89J0DSSK815M7CKWJ2S0YIP6J95CXVR3BJ0U1COZ5U3WDO4TJOVD7G2XPMYN119LCBVLCVW2UP9GMEAGXL228H3YVCVZE2ZLCUARD319B3FSK02KGN95QQSPUPMNQ0VUJSUGDHT2K0HTCURVHAGPEWNY7K0BUUH9C43EGHTEHHFBV8DLTTRUZZKLJ0S56DQRNCN2JCRHCREAJ9Y4J8DBZKMXKX8Q7MFM0QVZRR7FO418RKOHRVVZG52F3TQ5D8GPF18HHRIZWVAZSHRRQD01MFP26TD0C72PDJRTNDRU3WQCZ24G6D4ADYS74DF763ACAR21S0J7X5PVR2B4F20M83UQWNHSS1A85WEHG564SOY0JZCKH7H1M81UG4XEZPDKCXI1CJNXMFEBY43W28FJAMYQSX0IEIMJ1A1I6H1DIUQNLP4TH03G8XXM81ELRKL7WFTD5QQ7WQ1U661JSYAOT7SNFFJJQJBCMFHDX7KK9KFAC482ZH3FUS5QK6IWQNEFH5TUN3OY01NAQVWZZKHZWAMREMM4FL5SMT4WWFMQXFWAWN6O35I0T4APR4AVOTOZX3EZPTUSA2IRWVYRBLUIGW2PZUFKTU1JL02J4SH42Z9IMITIAL6Y9LHQXO84N51CCFFYRWIRVZF94KJ26XNZGZBWC2JVYKWB0D3C4JNDHV2GR6W5URTVHOAA42YHW7FZC1CCA773HATHFA9CKNSMHJDJCFH5F5UITTD2GM3H0M6L11QFUJYUXSNDGGPNAHNV3LEN3DX1RNONUZELT6GF6I5OXG6LKAB4SPGV54HPHCSJVD4EWEA0GLDP4WK4CMDQC7YEW8RCY8OG6GT2W3AKRIQ9NCI4ZOWJGTKYMWBV7G89W62KWSTS07NDMXF96LO269NWBB36PM22823FBLV5B35E5IC16L6MSUCQX2C5BNOSDQ2NF6PPAX1U6BRRV6VSAKON5IA21QV2Y44YDS0PF2X431SNWU6FPOSA62QF54D03G4A8QEBYZQ6G5O16RU5854YMB5H2OSAZVN0WZC1RC9TIFKVUN2LNP5BXS48TFP2LW1LJXCKADW6YK2WX3ATU75MMO0G1JME5C97V9NYEZV6R4XJAM2W73ZWZ2HAXUUCM0GDR8FKEH0BHA2MNCIKOGRHAXZSRN1OVQN164ZIXX3F4H2FE5Z8X3G1CM6X6W3C6A6K4RXBT4H0FR7ZCP1EV7EHDWYKI762PUMQ4RJ59LV0T7LF29JDPP1G1K111G2P8VHFT04MFD6M6N5XL4U9RHCKBT8JCMW5I2AC702YC1WLD86JGSFWAHKS3AW0Y8XAFORER4S0SRHRBO0OQFWF0TB46Q8AO5WNFDJQ30SBY2YRMJ4W83QB60GZSF7CNSTA2Z6LYRE0O9BEK1FZOVANQ5AH2CST9MRVQUKUHEXJQEZWSZSCCDFYE3JPQ478OE7O4PDBYQP4CD00SMT6GJWH9Q839XZF02SN6X2NZ20O6DG0M7ON9Q7O7J0A75XEUWYNPINEFQYARTVJ6FIWL42MKXGADS3S6SEZHRVBS2MN8BC9J32W5O72TUHQXVMMLHSXJOF8PXCFLOYMWW7OM97BH6QDCZW4C1P72CQ2NIESCIUG4A336LEDZP326Y6XVDCQL0GL4H9059GSUOCTBUW2H84BU3ALSGBIGGNXQZC0FVUJC15PKAV0I3DDM1CKR47PKZKIRYY7GXNY6HZRAH0YVGTHD86VDDLTGVNGNLQ5R38ZC4AXYGB0IVTNZKV4SFPZDSKGDDELRDP7323NGELPJXMOKY6L9GPXCQYY9GKYDK46564E81F10R8PFGP5PWC0W2I20GZ6TKGOUDDOPT777FPANGG0V07IFW09WMHNW1041LO65TRF1V8VK3Z3TKC3TH1O5QTX39YX2ZB4UF5D5KXSC01X19HV2MCW5W9JSQYJ5STANWLS0CQ7TXYWNP0RKA56ITENZ31FBD5MLWOZL0VZB9WWHEKOXLDQFVTO7I071RXQQ5EMMPWGU7SWYLZBB00XYNZOEJZ2IXJ0K0J8RBR52VDTULCPKDU81549M6DKTDBSPJ72KAGFBGTQHOCGJOK9VLMOQWWTR8CXBO99OFJGE753JJC6K2S7XH7ADWTGLNTXC9K8W9JKY6MVTCUQU1MUYO7JF3GWS5XPQCJ1ZJSOJBVL5WNYH5UQGXDEUBWTY1B5EBOUMM1ATB64UA0LZF5QYS7C1RQ1AM62CF5YYRMXUJAIL5XY79R1UPH1WH9P3SPNJII209MIFVEBIPYOQ2LTI0JL950NWVYWFMDJ4JCYME6FYGZZ2L06UKAKSCBN8TH7MZXJ9EZPRQP4OAQ2NSDTWNIG0KMV5FIRS0ULJTL79VCO9P7P78CZA4E6DEDQOQC0GNUEHHGCLB27TZQIB6K4F7CKMQJ6TGFP79T9A8I2KYIENXDDB7DF5GZFIQVN8ESMZABZ7L1BR0DSC9PIB3GNGG2Q6X4T0WY22MB6GA1XJ1A3VBDZR4OWW16ZOT65NGLCG750CGUVGWH9G3YWC9</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016873</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>A6GBVNIBV8BX62FH04F1Z2CSMH5D0U59AIFGSVD4C6N7Z0A0ZG1S63XUTEXZHBZ4B0LE2UYE487CUD2502LNVVAABG12GKY52LCYMHMJQ8AH4ZIN7G2GJZERPS1TRHMU89H0KCUHNZCH184Z3XYAHT9UCZSOS9RKM00G2069CJCOB4ZVWGD0T10I1GUIQJF2B698EG6XTZ3JNSIYMZT79DQ6IUSSXA5NBQJ3ICSZ0DZOY062FLT7JI1DT35L3C55PGS4AFDJQ8KYSQ26JL5JR2XPR1HQRY74NAVGGNF3Z8F9DQ28OIKA1FCXHIXJGCTIINROGRYE79GM8VZO3ZZADX7G2T0Q3S9Z5YESCF6N395VINQ56Z9H1UEWLVJB156FDLZDTUVIOFW8P0YXWUBZO0O69Q8JZS754QA74UHBWLPG5TKSTMBCM4IB3KTW8O8YS231MMLGCS1IKK6458LTF4FXG6A0JVTIBJ6HVBHJAT5MXDWHN7FVJSOXSWEWH3F4EMNXZRCTCWJW3AMLWWNT27DPB6SCIQ64X6AL7FXA9A8ADD60ZYEXBX4FG0VTSEREMUVKSRFQPGN0BAMX2NBHWAGPYUG8HUBUT5W7JNOISBKWHFO719QEZMO6KCLH920EWNKF3GE5YIOV0J2KS5URI1ZBXV5UV47HHQ7NCJHRD8PIXHLMRYXY6DEZFUWZ56S7QG5GX4L9EXI2MH2IF1X95MXRCIANHD8F1RKTAPX981FXFEWIO8836SIHJN81RMH47W0AOWG4WS2W01ZCHVPL4F86Y5NJOI8Q66VIA1JEX9S4HJKDIIY7X2GMJG3LKZUHQ0DDV2VFKJAM9V5GEAQZOYUVVO49E9X5OUE4XFLW3C5Q2B4KPUZIA7UR9ZDSJUBY1C15A7X80HWBS633XOAACG34IBHZ4GKJFVR04ZRN7VY4S7PKQKXAW96B5AAL7KZEYENGD6LVTVSR1RA205HPSOIENW8XZNXXC0CSN44BYPYAS8VI8HZIR149CQE7F2ROYTRM2W715TLPL7E4XNQCMF7U7HVVGNYB7DYX4ALGZD3GP35RCDLV9XSUIU82LGJWFO3EKEAIPEAX0AE4PAWAITJBA8YSG1RB2OG2PA817BQ79E4S8GTQZ354UCI5U0DJGAGBBCQM2BH058FRCUKQ033N4GOW8IZBJ7NNSHSZ4BDOX72KW2QJ9ACOLKV2T2ZDI2CASZ9MBZ8HF2I64JNVXMM3ZIHFX4R8TXRAAWP9WD1NO6MOE37MSDKJ3J37QRPQ4WP0YN68GEWDNPPLC448O7OBXA4ND77JNDBIKG5WET38FJQTBF1HK03ERLUI1SNKB1TK1PIJB2ZD20IVEM8AWW0L3LNUN9XAW4ZKN9V0G7D9F2I0S746PDRN9OABWLWYVX0UCF1K2F09M3JXAB8J43B35JSETSG2D02SM41BT0BBXTWTLEHTCGPO368OMB35PZFTV63I8SOX3XTM2OCTKX485ONIHHLKK3PIVGJDSE78KXDRBN5AZFDZWMQZ56W8BJE0Z0B4NNUMXPBTMR8UZGECZ2RN60VNUCDTB9I6X971SXBR6PL7DDT90PBMOEX1UOW8BGW8MOJ9O4W96V9ZKU8PQBL1I6EOEJ5W3UALUPT3DIJELY4L5E3U3AXKYSVAYUEKFE0JR0FB6OY3S4JHYGNXWUAEN9JV4M50IZDQWME3SZTKQRMETJ9CPBJ71FALEUGSJ6DKF4G1E4C4KUF8Y9BBWBZDI2JPKSK1MQWWC2THCVNI945LG783XH9L49XW2RES995HFAE2XP337PCL7V0YGORPPYZYB1BNHPS55YAYAKXSKO05GUF7DU4HUE4XC7QQQTYSRNAYA6BXBEKD51YI75OG01ZW3E3XDHH9EADQDAH4OUTWWJ5EJ5JFK52IO5425NBDOH48HB7HQYGB589R7IPK7RHABP2VFQ53XD93VKHFS7RXFOW58J30YDZ1RAVNPRRM5B67BBQCCU01LVKTTXXG36XDIRJ4953WB1TBB0QAHAVF13DO6RMEP3DCE1KX8PMDWK4CRD9BTZBL73607BJRILXO469WZOZUBPKB7VI47TPKC5BM29DVU7O9HJ2NXUZG5LAVYZU67T536LBKTLC9VVJM7T0D121CHRZRX35264YPXMYS19OI96S3BM40WKCFF4XJ2NBK4X4LTHFIA8GCFP96NG710ZCIXXADGC49GJFJFKQVO08DOVFOGF3JXX2AD25ON2D97KX2GNKMAKR1DQ7U43FUQS86S5DOJFK3UNSXSTNK6GMH3D8UWDZWZCCGNZQ5FGOAS9LTNM98AK7L1GHUCEDEISIKPAIWC1LXGC280FX4GANAU23AWCWJSBW3OMIK5CS1UTZGQO1A7S0LYX6FNP3N2G0RGV0XR8IHOIOSB6L093NB1V5UA0934CT775P6KBUD1T2R1YF8ACDY9C9HN7A0KIN2M47ITZ8E4KJWYOVG7ANYW5DMVL8ZKTIAILNI0RR373HRBEYDLN8H1ZBT7XCS9LH35EH98TJ8M58LG56770LIC7E2RP18PF8R4SGZ00BGC5GDEYZ4S612KVVHHFRQNKP7QSKSVA1EBTD15E3TYTRNZTRKTCNP82YTQO8UYGXDRRNA0D6L956US2TKQRY9JE0ZIXGOD6X8CM82DEZ98OFW0EXFSZ1B1BETF1KLYGYNMX11VEBMNNGG6OAMVUNMR8O5JXKJ41XVR1URNCFDRDKY2NBHQBQE3BNT9ANYB6JXJ1AAB6NGYTG2HMO1KMKIDWNF8UL2LHYN4C7HDY44I1DFPECBIPPR7DJC8S2KYKV0O0WIA57OUFFIPTH2SN0IHBWAOBD5UXM9LXTALPRARXMFZTWYIKQ7F6HLZDCB96DZQ1B89KAFB0W0UG0MIXB0NP7DOID16IYBEYUOVFVSF57P5UCGLXWK2GC8X1CCLDM0D5XM8RC18W7N3WTMRACP1GKJBCMG6OWBXFDHO8JYL</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016840</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>CYGPBFVMRQSTJ45J6LOKURVNPWXZ6DQ7ZKJKLXL5LJQX06QES026HRFDRVQY1XLXIQI9NIONUGH39D1RFF9TVZPML5V7DNUI9AV2YKAP8FUZB9JSSXHPMJ2FMSKNJLR0JIWS9LMCNW244CA58XHBEOXSYML6PNVJTZG028JV6MESIAOKOUUORGGI7KZMK24CDR0NS0EV3PWZQXSDDHT5HF9A380OXDRZB5OT8N8CBPJ065YPH2QWO6SOWS7KW3HHTTNKORDWRF2CQ666QBR1WMBRVZA63AJSGKM7CK77MFOGNF7YMGKCGJSOTZ5033APGQ8MC1P8FS6M0B8SJPQWCOSSB7OS1N1SF8GFSX7QAVNWTQDQWRXXP7OERTBGBPS32UWJZC5N40WYI4TPJ6V95TRPFIYDOA2YRPWXRXYZVLHOT3JCW3DPLZDBPYDBFGMICXDTH2R3UYNVOHFWKNQ51RAEG2WX2Z3O9PELQFG2H0E8PM6FMSKEHG2IZNI257CP3PCKLX5P194EAJTAK35U466ZSKJBOJBIIPEJ1WY3AJ59NJDO2EEZRZVWTXSOL3Q9L38KX7F8LS598I4GMCFPR7VSDA2ZBZGC2MC4ANQRPC2QXCGFFDZOV3L9QJ9DBUCKM0TJ9W0GAM2L53NOEWN9A79CTA8BDY09V8R964TLFMCIVC3VLS4ODXOM3BC5CXJBSUJT9CH6EPRQWQMM0RG95EOCMNC65IRWLLHTGIWUDJHXU7IZRGBDK9LD33AYAKC6R9DH8VPDFRWY49NUT221G8WA07AJWJ8UNQBP297RZFVW16S3X2OHSZ00K63CIHP627X512CXWK67GIIDB10ZW6Z4EPZO5MP9XQNVRVQZTG4U97F9ZFKPXN4EEB4LVQQU858HKXAARYGE5NJ1HIIVRTNZ9P62F28VLPVBIUKTXO4NZTJ1ESR4DKMCSRY5W66GXDJ9DCTWH4Y2YW6PMHLCA1WQ8AYLLKG6KDSB2Y67Q1U3L0BCMMBFN51DERZVAIMRFCPT8GMISA5ZRN5CZVE2Y4Z5PPWDWJORV0VJML3SXW3NDKTHAUBKX567Q7F7ZFO4H00IOGR5VX2RWMTC7TIIHB94XS8SQ43VDJOLEK91PA9164DB99TP1ETLNGKP0Z2O3J6DLL44IX5QII3A0OHT3RV9EO577YUD99WRPXGPRCNZBZWTK0FXIM506ZB3G84Y5RXII9ZILHLJMB66HKI01BFDJDUTI9AD09ZLF67RZK0WR19CM147284SSQ0VZGDO6DO36J60GRKO65SXMNWCHTCVDTVU1DQJ10TK1YSBNNTP1BCLV6MEOMPVRK4MOEDMNZQSRQKNDS06UYWXS3TSACVXIAJLIQ4YUGZP9LH2SV7W2LGD2XNAIN870BGKMCLE4X7RY53N5FJ21ONFF7W0U828TUOB1WDHRNK1M3U77P0Q2XBS02AMA66HSC4SG111VEBYKO47P9OD8BKLM951QX8NERO91SUGIUGH41AIKHA2B23ECMPJQ8KO60IOFM59J524X9NEHCCJSBVJPQC4N4U7NA6VPQ5TOAV0Y817YM62PYXOZZL44S1GLI29CSA349VKDSCREI4QB115OMMRIIGKJUOZ4LWEB9TH4XUJ5KKOOTFJ4RVD7XL2EGPDMLQ6X9O2MZM72KALNWPMSHG60ZR08DDNRFOMUEQ2IMQ8JP1Q6VALLM387MVHLIN27NNEKD1UEHL24TEIA2EQCZ3DBF1MI91WPCDY8ONVJI139N3QLY67O9P4EFT9O9VZGYRX6TNMIW6GNBMPBTUR56RCQKPLIPE77BCU4B123ABLC3DC5HMKOUUOFGTF1Z259RWEKDWY7UUIHP2EX1XHWD91SFWSXK2ANYRBNXSBS7RRV8AOSYHKLYFOI276B647MPUV0ZD1DAQBAK8UIOCUV2O8Z034WLDYV8DWSR3XMKDVQ61ZXFG7DC4ID81Q9KOUADDBWUNBXS4ODMCQEYUHGKCAOL7T3IQKCVUH7REFHIDTYDH0DHSKKSDWK48RJV3EMSY2NPZ638ZKW5GL8G4AARZWMMYI4RIDA16H9O6P3RIVYMQ33DKGLVEC7RPVJZE8ZYOSPD4QUZ1QN6AD86INVQV6123D0MCXPOZAEFGVXSLYVUSRKPZ2XGQ75L860G8PN07JJ3WOPUEXP4SEHCBKW9KEQJK03G7BCAXD7S13UDQE06CN0X1ZD1AYAINYA6LXUUME5ZN6VUTSNHL7C4W54AB9XDR3WMDUG4KT5GCVBPFXJ46WQD4C5E1WQV3CYFPCKQMXEV771HADDBLKMZDOE2RE34FKKFTU6NFB06XZC3UAJBQD8VL4TA7FA9AVILV1AT0GI5JSEV815LZI360GFCVANL5J0X812AD6WCK3GVWD37IJK3TWPDMVNUW7Z8PBB777EPARPNB9MLPYUUUGU9E8C9BY2QIKN6ABBO5FHDDI4FT7MY6E5EKQ4UM6060Z9QD2D8KGX3SY9DAMB25593QEF1OD19V93DLX38LKBJUTJROTK94ORM5U8CPC3QJT0EHGNPRNVGZLQQ35EWLGJ86L3YSC99GQVJDTZYLVROBEC1WWZZOXAZHT2JIM1L1T95ZHSUGL4OJQJA1JBJ915EYGGI6PP1GN7Q1PJIL7PP0RHYMT6HWDQBBHY3SM715GAECYU0SONRKIOQ9P27L6UE8RJEUZYRTH2ZUFVF1VB0DMDN9I4634AKFHJ17NUW7YSCFW4IDKLVR17YTGG0XQAECCUFVZHZYQRV6REFHWUDN1TK18VZPDCBYVOHUKVHL04UUHDSYV1PK6OAFMI5WR7GUSM0EBBRC0FW4EAEOXSW68QITEJYYKG0LZ55Y0D0OTXCYBTN1IFR44Q93TM6J2EFB94C5NLI53OVUO36NNJ57UTZ7AJYL65S7OBVLTLS5K8I8YTL60V1Z5I881GA248FQ4GEXRGK60C50YO920XJEMZQMPXT9LUJ4Y3XGV7</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016800</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>NE8EBNR4PASGW9GZUGIL1PYUC1BWFJ22K5OBYMU7DT11IQKRWCHQUXUG7A02SNW09HPCVOOUZQ01JUOFZX83VUY25VBB7F8B2DCCHQ9ADZ2WHBFUBLWGHEGU13E6LLSOPGWP1N1181VKFODXAPL1NZ5O8R6N57SXIA3T5ELS7508TG649J7IFMA9HQCKDAYF84O2N4TGWJPSFFMHZ2XK83EJ6BB0G8A9IQA5H2DZY7V2WKNYQ6DVELP39SHBGWDL6OWTG8BO41GJEN2G403SAPTJAF7THBJNTMM7NR7JSUGSCX5MZYPOWZEDMUBGEVFVQQHLYSIDJ368X1B2W4CX7H6DA5CEUCFUVQVXL3S0UL11AD4QI73XG5B41TLFCQYF9KTTCNM9DV1C3CS2S7ECHDZFTR0XUZXSUE06FCAUOONKEDDLQMPBWYSJR7URFDHWZSIEXNSZLYW1TA7OS4UD8UASDHNA6CI98P6TQOYFQ4GP9NMIK8ZNNCM1QCIG3RMTB8IYCT1VWNP4SS1BSTZWY02AON5XXKXV92XE87II9TFPV6NV1CVYPF98GIMQL96IIZJHAV3HGW1332CNOB1PRUNB3LVA09W3MFAUSUZQ2ZOYFB6DRYJJFK7O8OVTMYALSPN33LQ4SVW5U6GYVF00BQNO9XCWYBQO5LPZRAAWE22Y0G7ZJHCWKBANC25WSAXH1IMC17VH60XHV8R89O6M2ZGIPUIV58DFLYJ8JH1Q4MHK88HS1W79JOWVLSAIRL97HAALWOEODASHMTOQQDF8IF0DQ1U5NA3OBT12S4MV0NOMR2F5LP0ZZEHYP76SVZO5NQCRC6QMJ1S719HOUTPSX1R1UNZO8Q4ZZB08RD98XMQWMU8QYOD4ZP5CJKDL5UBR57BYTDK1SZ5WKB4H23257TAFQK6729XHJ0DCUHIZEBAYHLOCYT2YJ2X5F6QW9FUA7ZLUULD741AJV8TU3IRI3VSZO376O9C453RBH4S5BP5HCE62S39Z89RT6L1QSL4P5CJX28X8PWXN6KD1CYHPR6FPHZWKRLXO6T8JIRAZXH41JBFE1QFL02Y8I7K6GGW9TL5S3HVOQAO2VEOE17ALA3KVUL5SHGJL0KM46M73ZPL8L7NAJQO4QQOZAD3JLPS6PUCL53TCYPYBI5GHR7CZBKLYBOFAFU4M3R9PVR2CKMONRV9A4VI1Y6GXH4D4PQ08KGJZ6ECLPR01LNT9QQA0BBUNICTJJ0M33REWSZYCH63IEQGFVYHLZHX0MIZ1CZLO21R1309VE9Q1XSKUI9VD16PSGL0IJA6UANIQ8R2JY3B9R1P8UMYJ4MC3JJO52ZOC1CIUPSN9XMYL3QNFQ9ATDEBRWCVM5AAIHC7WRRPN653IZITMP27B2W0G5MKQPU730O9LXBBTGQOS4B123BI9YS9W0HR44DPGAX9H8HH2L01A8E88I3HRVQDHG6EHF6MH66KBGDOJ6TEYCJ7VDM8S0XXJWN55WFBOAXO3B9J2CBEMWMT6Z88992IR64INHLES08AZRQUX56OOG60Q4R54MAQ2JN8QYIQESGXYBRZYEXCCJQB8UC51FCWIQVBB8KOH8PC4G6K61OHEWWYMJSNRSTZ4PKAAFV102BEGA1333ZC9MW8LDBQXHU7ZCB2WKMPN3R1AU0S8P5G4KOG5IK17K5VO9SDIM8RZZTZ34367R0IXHEP3WHI96XJ9CX9U5NR0GKXV335D3XA3BMLASXTBCYI8DV1XKX9F3EY5O9K7S69U289C9ZHDLYWE1K8PHG5SEYYSLFF6833ACC1DPCQ8RCH57SB82K03SJJNZNDAN7ABE4VQ03FCPFDSSUNMRDC1DBZYK8VY0CY0EB955WHJMPR9T8YNHRQFJF2AHPI6D3DVA2QQ2XY6LIAZWADUECR2XAPWDTO4MUO4LMRXU2U6HJAV2R61KA9KL6PKA8V1N7VAEJCH4G41V7QPVCQHEUBQSGU9U1MFDYOK1L598Q1PBRX054W7LE0APSRTXFYFUHTNSTBTEU0CFC44GX3DEBX6P2TQ2RBBO39U2PW44WXJV1XXMQCMUKFDRUJ5OCYNIZ27ANJWID0HA1TLPEFNFCICJZGMBQ164XVFHB5VNBFKU0MMPZJRO4RZF4AXBKP9OKYO5N53WHSILQKS1B49CTSJ2KKQZ1GY4ZG4JOGMEMRGH9Q43IA6Z093MSQHCFKT8ZZUO9FSM43EM720KMN4ZK4AKR27GHNDT3HXO4HSEWDLFMJKPXGNG1YZ0J37QZXHMGZA8MQ1B0I6CBQIVSJ3K926RBOFKKPHVPFYW6Z3SGARHJSNV0YOEB9IPAD0NV6C1J50QM10WBIMJDICEWKJFRWBKDQLGEM59HBPSAOWBOE6LIJW69JLRE15MRW8NLIVPSW8ENH5JA7J7983HC1XO7VUGGV2KWSI715RL09B6RXDUFESZI9W7M4A2WJ1U3LGCUCG5TXI37XHUPV90RGMZ0RR9VEKY2GCWGFNNOR9WD013M9MF1FBA32G9ZSNTLJS679DY2CEX09K8IWROWOLL7GU5TVJWRFJPUUUTMCGQIJ3LT5JPIUU95UNULRZUKAW39XWQEOP3IAV06MUP8DW44LNOCFOJV6B4OZ5M9QHYUQRA8VHH40N30QILR6NI8CGO7FDJYAK5A2XK9C8WM2PTJRL8620Z1O0VAUAT6DYLBVQ9J9KKRFRQN1XZW0XYWZSE9JF7B88D05WJIM4B0DA5CYCSY2MV1MQM1DE0OXVP9HQDMGA9QCD70P1NSNB2O9IWO363PWFKE7HNOXUWR7Z4IGFV99ZYWEWITWL533RYSYK15521G07TD6ZHX4EBKCMK7RI94DGCCS99IG66AYA9UCILZ125R59OS5H70Y9R1J0P05Z2CYSSFBX7V39B0PODMSWW0E8JTOTFDOGVWHH8C9FVJ4WO4HKU38MM38SM8AV3DH4VJCZ6CD43TOLQPCR2LKYCU4FGXDGAP3BI</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-016907</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016819**<br>**Test case IDs:** TC-016819, TC-016857, TC-016891, TC-016925<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016819** (BR58_TS1_TC27) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-016857 (BR58_TS2_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016891 (BR58_TS3_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-016925 (BR58_TS4_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-016819** (BR58_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016819.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016819.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "985511346454965667997068",
      "CardDiscretionaryBlockData": "902425137256312643491847526741073996424166523738551",
      "EncryptedPINBlockData": "8485CF906766A7FEFB6503EC67A11E43E31E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "168191",
      "ApprovalNumber": "5GIRX4",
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
          "VariableInformation": "7188"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-016819.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016819.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-016819, TC-016857, TC-016891, TC-016925</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-016909**<br>**Test case IDs:** TC-016909<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-016909** (BR58_TS4_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-016909** (BR58_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016909.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016909.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "000336922477380445074764",
      "CardDiscretionaryBlockData": "314777107146462932662476026251208981851090516937348",
      "EncryptedPINBlockData": "402B1DCA390BDF22E6597E2D9B3FB7899615",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169091",
      "ApprovalNumber": "BBU494",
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
      "TokenPANSuffix": "0238",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-016909.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016909.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-016909</td></tr></tbody></table>

</details>

---

## Defect 9: Transaction type not supported for EBT processing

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-016820**<br>**Test case IDs:** TC-016820..TC-016824<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-016820** (BR58_TS1_TC28) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016821 (BR58_TS1_TC29) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016822 (BR58_TS1_TC30) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016823 (BR58_TS1_TC31) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016824 (BR58_TS1_TC32) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-016820** (BR58_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for EBT processing  [D-PRG-009]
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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-016820.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016820.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "346655168106685794722561",
      "CardDiscretionaryBlockData": "509251980731440852615176732053837129485787435929837",
      "EncryptedPINBlockData": "FB6DB26887AC242E3FA01B1D989384035A15",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "168201",
      "ApprovalNumber": "5GIRX4",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016821</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016820</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016824</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016822</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-016823</td></tr></tbody></table>

</details>

---

## Defect 10: Local Date and Local Time sent on a transaction that does not carry it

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-016926**<br>**Test case IDs:** TC-016804, TC-016806, TC-016812, TC-016820..TC-016824, TC-016842, TC-016844, TC-016850, TC-016876, TC-016878, TC-016884, TC-016910, TC-016912, TC-016918, TC-016926..TC-016930, TC-016932..TC-016952, TC-016954..TC-016965<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-016804 (BR58_TS1_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-016806 (BR58_TS1_TC17) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-016812 (BR58_TS1_TC23) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-016820 (BR58_TS1_TC28) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-016821 (BR58_TS1_TC29) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016822 (BR58_TS1_TC30) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-016823 (BR58_TS1_TC31) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-016824 (BR58_TS1_TC32) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-016842 (BR58_TS2_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016844 (BR58_TS2_TC14) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016850 (BR58_TS2_TC20) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016876 (BR58_TS3_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016878 (BR58_TS3_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016884 (BR58_TS3_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016910 (BR58_TS4_TC13) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-016912 (BR58_TS4_TC15) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-016918 (BR58_TS4_TC21) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-016926** (BR58_TS5_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-016927 (BR58_TS5_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-016928 (BR58_TS5_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016929 (BR58_TS5_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016930 (BR58_TS5_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016932 (BR58_TS6_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016933 (BR58_TS6_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016934 (BR58_TS6_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016935 (BR58_TS6_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016936 (BR58_TS6_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016937 (BR58_TS6_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016938 (BR58_TS7_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016939 (BR58_TS7_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016940 (BR58_TS7_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016941 (BR58_TS7_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016942 (BR58_TS7_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016943 (BR58_TS7_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016944 (BR58_TS8_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-016945 (BR58_TS8_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-016946 (BR58_TS8_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016947 (BR58_TS8_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016948 (BR58_TS8_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016949 (BR58_TS8_TC7) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-016950 (BR58_TS9_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-016951 (BR58_TS9_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-016952 (BR58_TS9_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-016954 (BR58_TS10_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-016955 (BR58_TS10_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016956 (BR58_TS10_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016957 (BR58_TS10_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016958 (BR58_TS11_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-016959 (BR58_TS11_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016960 (BR58_TS11_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016961 (BR58_TS11_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-016962 (BR58_TS12_TC1) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-016963 (BR58_TS12_TC2) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-016964 (BR58_TS12_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016965 (BR58_TS12_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-016926** (BR58_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-016926.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016926.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "341911053607974321540780",
      "CardDiscretionaryBlockData": "561459737933749564483838243109910312926857683878159",
      "EncryptedPINBlockData": "7BA4B1678213D503E665632FB745BC62F6CC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169261",
      "ApprovalNumber": "CHIN6J",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-016926.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016926.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-016804 (step 2), TC-016806 (step 2), TC-016812 (step 2), TC-016820, TC-016821, TC-016822, TC-016823, TC-016824, TC-016842 (step 2), TC-016844 (step 2), TC-016850 (step 2), TC-016876 (step 2), TC-016878 (step 2), TC-016884 (step 2), TC-016910 (step 2), TC-016912 (step 2), TC-016918 (step 2), TC-016926, TC-016927, TC-016928, TC-016928 (step 2), TC-016929, TC-016929 (step 2), TC-016930, TC-016932, TC-016933, TC-016934, TC-016934 (step 2), TC-016935, TC-016935 (step 2), TC-016936, TC-016937, TC-016938, TC-016939, TC-016940, TC-016940 (step 2), TC-016941, TC-016941 (step 2), TC-016942, TC-016943, TC-016944, TC-016945, TC-016946, TC-016946 (step 2), TC-016947, TC-016947 (step 2), TC-016948, TC-016949, TC-016950, TC-016951, TC-016952, TC-016954, TC-016955, TC-016956, TC-016957, TC-016958, TC-016959, TC-016960, TC-016961, TC-016962, TC-016963, TC-016964, TC-016965</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-016791**<br>**Test case IDs:** TC-016791, TC-016832, TC-016865, TC-016899<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016791** (BR58_TS1_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-016832 (BR58_TS2_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016865 (BR58_TS3_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-016899 (BR58_TS4_TC6) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-016791** (BR58_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016791.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016791.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "985511346454965667997068",
      "CardDiscretionaryBlockData": "902425137256312643491847526741073996424166523738551",
      "EncryptedPINBlockData": "8485CF906766A7FEFB6503EC67A11E43E31E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "167911",
      "ApprovalNumber": "5GIRX4",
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
          "VariableInformation": "21853424"  // ❌ ACTUAL "21853424" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `21853424` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '21853424' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-016791.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016791.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>11441056</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016899</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>21853424</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016791</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>69181972</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016865</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>91230690</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-016832</td></tr></tbody></table>

</details>

---

## Defect 12: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-016817**<br>**Test case IDs:** TC-016817, TC-016855, TC-016889, TC-016923<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-016817** (BR58_TS1_TC26) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-016855 (BR58_TS2_TC24) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016889 (BR58_TS3_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-016923 (BR58_TS4_TC25) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-016817** (BR58_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016817.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016817.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "985511346454965667997068",
      "CardDiscretionaryBlockData": "902425137256312643491847526741073996424166523738551",
      "EncryptedPINBlockData": "8485CF906766A7FEFB6503EC67A11E43E31E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "168171",
      "ApprovalNumber": "5GIRX4",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-016817.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016817.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-016817, TC-016855, TC-016889, TC-016923</td></tr></tbody></table>

</details>

---

## Defect 13: Token PAN Suffix is sent in the request although the authorizer returns it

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-016909**<br>**Test case IDs:** TC-016909<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-016909** (BR58_TS4_TC12) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-016909** (BR58_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-016909.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016909.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "000336922477380445074764",
      "CardDiscretionaryBlockData": "314777107146462932662476026251208981851090516937348",
      "EncryptedPINBlockData": "402B1DCA390BDF22E6597E2D9B3FB7899615",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169091",
      "ApprovalNumber": "BBU494",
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
      "TokenPANSuffix": "0238",  // ❌ ACTUAL "0238" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `0238` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-016909.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016909.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>0238</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-016909</td></tr></tbody></table>

</details>

---

## Defect 14: Step message label does not match the transaction actually sent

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-016928**<br>**Test case IDs:** TC-016928..TC-016929, TC-016934..TC-016935, TC-016940..TC-016941, TC-016946..TC-016947<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-016928** (BR58_TS5_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-016929 (BR58_TS5_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-016934 (BR58_TS6_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016935 (BR58_TS6_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016940 (BR58_TS7_TC3) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016941 (BR58_TS7_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-016946 (BR58_TS8_TC4) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-016947 (BR58_TS8_TC5) - BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-016928** (BR58_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-016928.step1.return.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016928.step1.return.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "226651738205749478297088",
      "CardDiscretionaryBlockData": "146713769757031203251728065771195431337067540735185",
      "EncryptedPINBlockData": "5098B11ACF2DD0B5CD66F6C312C3ADCFBCEC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169281",
      "ApprovalNumber": "QCWN8H",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-016928.step2.void-return.json](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_data/TD-TC-016928.step2.void-return.json>))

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
        "CardType": "073"
      },
      "AccountNumber": "226651738205749478297088",
      "CardDiscretionaryBlockData": "146713769757031203251728065771195431337067540735185",
      "EncryptedPINBlockData": "A3060B312625836803999E75603077ABF885",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "169281",
      "ApprovalNumber": "VPG24F",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/bank_of_america_deluxe_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-016928 (step 2), TC-016929 (step 2), TC-016934 (step 2), TC-016935 (step 2), TC-016940 (step 2), TC-016941 (step 2), TC-016946 (step 2), TC-016947 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011346Z` · 2026-12-13 01:13 UTC
