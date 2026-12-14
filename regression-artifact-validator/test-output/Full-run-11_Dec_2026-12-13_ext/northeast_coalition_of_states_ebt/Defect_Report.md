# Full-run-11_Dec - northeast_coalition_of_states_ebt (BR71 BUYPASS ATL105 Northeast Coalition of States EBT): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/northeast_coalition_of_states_ebt](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt>) - BR `northeast_coalition_of_states_ebt` (BR71 BUYPASS ATL105 Northeast Coalition of States EBT, build `full-atl105-c8682b073f`), validated only from this run's own files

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

**147 test cases · 207 test data files** (137 positive / 10 negative)<br>**DEV status of these test cases:** `pending_sme` 147 · `needs_client_input` 105 · `requires_review` 147<br>**Example:** **TC-019780**<br>**Test case IDs:** TC-019780..TC-019781, TC-019783..TC-019785, TC-019787..TC-019788, TC-019792..TC-019796, TC-019798..TC-019810, TC-019813, TC-019815..TC-019822, TC-019824..TC-019826, TC-019828..TC-019829, TC-019833..TC-019836, TC-019838..TC-019848, TC-019850..TC-019851, TC-019853..TC-019855, TC-019857..TC-019859, TC-019861..TC-019862, TC-019866..TC-019869, TC-019871..TC-019882, TC-019884..TC-019885, TC-019887..TC-019889, TC-019891..TC-019893, TC-019895..TC-019896, TC-019900..TC-019903, TC-019905..TC-019916, TC-019918..TC-019919, TC-019921..TC-019926, TC-019928..TC-019948, TC-019950..TC-019961<br>

<details><summary>All 147 test cases (ID - name)</summary>

• **TC-019780** (BR71_TS1_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019781 (BR71_TS1_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019783 (BR71_TS1_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019784 (BR71_TS1_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019785 (BR71_TS1_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019787 (BR71_TS1_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019788 (BR71_TS1_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019792 (BR71_TS1_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019793 (BR71_TS1_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019794 (BR71_TS1_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019795 (BR71_TS1_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019796 (BR71_TS1_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019798 (BR71_TS1_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019799 (BR71_TS1_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019800 (BR71_TS1_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019801 (BR71_TS1_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019802 (BR71_TS1_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019803 (BR71_TS1_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019804 (BR71_TS1_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019805 (BR71_TS1_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019806 (BR71_TS1_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019807 (BR71_TS1_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019808 (BR71_TS1_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019809 (BR71_TS1_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019810 (BR71_TS1_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019813 (BR71_TS1_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019815 (BR71_TS1_TC27) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019816 (BR71_TS1_TC28) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019817 (BR71_TS1_TC29) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019818 (BR71_TS1_TC30) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019819 (BR71_TS1_TC31) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019820 (BR71_TS1_TC32) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019821 (BR71_TS2_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019822 (BR71_TS2_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019824 (BR71_TS2_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019825 (BR71_TS2_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019826 (BR71_TS2_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019828 (BR71_TS2_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019829 (BR71_TS2_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019833 (BR71_TS2_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019834 (BR71_TS2_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019835 (BR71_TS2_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019836 (BR71_TS2_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019838 (BR71_TS2_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019839 (BR71_TS2_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019840 (BR71_TS2_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019841 (BR71_TS2_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019842 (BR71_TS2_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019843 (BR71_TS2_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019844 (BR71_TS2_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019845 (BR71_TS2_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019846 (BR71_TS2_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019847 (BR71_TS2_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019848 (BR71_TS2_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019850 (BR71_TS2_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019851 (BR71_TS2_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019853 (BR71_TS2_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019854 (BR71_TS3_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019855 (BR71_TS3_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019857 (BR71_TS3_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019858 (BR71_TS3_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019859 (BR71_TS3_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019861 (BR71_TS3_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019862 (BR71_TS3_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019866 (BR71_TS3_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019867 (BR71_TS3_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019868 (BR71_TS3_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019869 (BR71_TS3_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019871 (BR71_TS3_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019872 (BR71_TS3_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019873 (BR71_TS3_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019874 (BR71_TS3_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019875 (BR71_TS3_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019876 (BR71_TS3_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019877 (BR71_TS3_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019878 (BR71_TS3_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019879 (BR71_TS3_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019880 (BR71_TS3_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019881 (BR71_TS3_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019882 (BR71_TS3_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019884 (BR71_TS3_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019885 (BR71_TS3_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019887 (BR71_TS3_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019888 (BR71_TS4_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019889 (BR71_TS4_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019891 (BR71_TS4_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019892 (BR71_TS4_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019893 (BR71_TS4_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019895 (BR71_TS4_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019896 (BR71_TS4_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019900 (BR71_TS4_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019901 (BR71_TS4_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019902 (BR71_TS4_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019903 (BR71_TS4_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019905 (BR71_TS4_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019906 (BR71_TS4_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019907 (BR71_TS4_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019908 (BR71_TS4_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019909 (BR71_TS4_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019910 (BR71_TS4_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019911 (BR71_TS4_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019912 (BR71_TS4_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019913 (BR71_TS4_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019914 (BR71_TS4_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019915 (BR71_TS4_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019916 (BR71_TS4_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019918 (BR71_TS4_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019919 (BR71_TS4_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019921 (BR71_TS4_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019922 (BR71_TS5_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019923 (BR71_TS5_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019924 (BR71_TS5_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019925 (BR71_TS5_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019926 (BR71_TS5_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019928 (BR71_TS6_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019929 (BR71_TS6_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019930 (BR71_TS6_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019931 (BR71_TS6_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019932 (BR71_TS6_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019933 (BR71_TS6_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019934 (BR71_TS7_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019935 (BR71_TS7_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019936 (BR71_TS7_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019937 (BR71_TS7_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019938 (BR71_TS7_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019939 (BR71_TS7_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019940 (BR71_TS8_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019941 (BR71_TS8_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019942 (BR71_TS8_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019943 (BR71_TS8_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019944 (BR71_TS8_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019945 (BR71_TS8_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019946 (BR71_TS9_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019947 (BR71_TS9_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019948 (BR71_TS9_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019950 (BR71_TS10_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019951 (BR71_TS10_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019952 (BR71_TS10_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019953 (BR71_TS10_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019954 (BR71_TS11_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-019955 (BR71_TS11_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019956 (BR71_TS11_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019957 (BR71_TS11_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019958 (BR71_TS12_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019959 (BR71_TS12_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019960 (BR71_TS12_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019961 (BR71_TS12_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-019780** (BR71_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019780.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019780.json>))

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
      "AccountNumber": "495623957941516042408080",
      "CardDiscretionaryBlockData": "249796619898421996298274509433885493000843212639121",
      "EncryptedPINBlockData": "8675572F6404825F632F40C4BB4C55DE8C08",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197801",
      "ApprovalNumber": "5VBKFS",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-019780.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019780.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 207 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>1</td><td>TC-019876 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>115</code></td><td>133</td><td>4</td><td>TC-019954, TC-019955, TC-019956, TC-019957</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>117</code></td><td>135</td><td>2</td><td>TC-019874 (step 2), TC-019875 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>44</td><td>TC-019854, TC-019855, TC-019857, TC-019858, TC-019859, TC-019861, TC-019862, TC-019866, TC-019867, TC-019868, TC-019869, TC-019871, TC-019872, TC-019872 (step 2), TC-019873, TC-019873 (step 2), TC-019874, TC-019875, TC-019876, TC-019877, TC-019877 (step 2), TC-019877 (step 3), TC-019878, TC-019878 (step 2), TC-019879, TC-019879 (step 2), TC-019879 (step 3), TC-019879 (step 4), TC-019880, TC-019880 (step 2), TC-019881, TC-019881 (step 2), TC-019882, TC-019884, TC-019885, TC-019887, TC-019934, TC-019935, TC-019936, TC-019936 (step 2), TC-019937, TC-019937 (step 2), TC-019938, TC-019939</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-019804 (step 2), TC-019842 (step 2), TC-019910 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>11</td><td>TC-019946, TC-019947, TC-019948, TC-019950, TC-019951, TC-019952, TC-019953, TC-019958, TC-019959, TC-019960, TC-019961</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>6</td><td>TC-019802 (step 2), TC-019803 (step 2), TC-019840 (step 2), TC-019841 (step 2), TC-019908 (step 2), TC-019909 (step 2)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>136</td><td>TC-019780, TC-019781, TC-019783, TC-019784, TC-019785, TC-019787, TC-019788, TC-019792, TC-019793, TC-019794, TC-019795, TC-019796, TC-019798, TC-019799, TC-019800, TC-019800 (step 2), TC-019801, TC-019801 (step 2), TC-019802, TC-019803, TC-019804, TC-019805, TC-019805 (step 2), TC-019805 (step 3), TC-019806, TC-019806 (step 2), TC-019807, TC-019807 (step 2), TC-019807 (step 3), TC-019807 (step 4), TC-019808, TC-019808 (step 2), TC-019809, TC-019809 (step 2), TC-019810, TC-019813, TC-019815, TC-019816, TC-019817, TC-019818, TC-019819, TC-019820, TC-019821, TC-019822, TC-019824, TC-019825, TC-019826, TC-019828, TC-019829, TC-019833, TC-019834, TC-019835, TC-019836, TC-019838, TC-019838 (step 2), TC-019839, TC-019839 (step 2), TC-019840, TC-019841, TC-019842, TC-019843, TC-019843 (step 2), TC-019843 (step 3), TC-019844, TC-019844 (step 2), TC-019845, TC-019845 (step 2), TC-019845 (step 3), TC-019845 (step 4), TC-019846, TC-019846 (step 2), TC-019847, TC-019847 (step 2), TC-019848, TC-019850, TC-019851, TC-019853, TC-019888, TC-019889, TC-019891, TC-019892, TC-019893, TC-019895, TC-019896, TC-019900, TC-019901, TC-019902, TC-019903, TC-019905, TC-019906, TC-019906 (step 2), TC-019907, TC-019907 (step 2), TC-019908, TC-019909, TC-019910, TC-019911, TC-019911 (step 2), TC-019911 (step 3), TC-019912, TC-019912 (step 2), TC-019913, TC-019913 (step 2), TC-019913 (step 3), TC-019913 (step 4), TC-019914, TC-019914 (step 2), TC-019915, TC-019915 (step 2), TC-019916, TC-019918, TC-019919, TC-019921, TC-019922, TC-019923, TC-019924, TC-019924 (step 2), TC-019925, TC-019925 (step 2), TC-019926, TC-019928, TC-019929, TC-019930, TC-019930 (step 2), TC-019931, TC-019931 (step 2), TC-019932, TC-019933, TC-019940, TC-019941, TC-019942, TC-019942 (step 2), TC-019943, TC-019943 (step 2), TC-019944, TC-019945</td></tr></tbody></table>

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

**105 test cases · 109 test data files** (101 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 105 · `needs_client_input` 70 · `requires_review` 105<br>**Example:** **TC-019780**<br>**Test case IDs:** TC-019780..TC-019781, TC-019783..TC-019785, TC-019787..TC-019788, TC-019792..TC-019796, TC-019798..TC-019810, TC-019813, TC-019815..TC-019816, TC-019821..TC-019822, TC-019824..TC-019826, TC-019828..TC-019829, TC-019833..TC-019836, TC-019838..TC-019848, TC-019850..TC-019851, TC-019853..TC-019855, TC-019857..TC-019859, TC-019861..TC-019862, TC-019866..TC-019869, TC-019871..TC-019882, TC-019884..TC-019885, TC-019887..TC-019889, TC-019891..TC-019893, TC-019895..TC-019896, TC-019900..TC-019903, TC-019905..TC-019916, TC-019918..TC-019919, TC-019921<br>

<details><summary>All 105 test cases (ID - name)</summary>

• **TC-019780** (BR71_TS1_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019781 (BR71_TS1_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019783 (BR71_TS1_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019784 (BR71_TS1_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019785 (BR71_TS1_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019787 (BR71_TS1_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019788 (BR71_TS1_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019792 (BR71_TS1_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019793 (BR71_TS1_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019794 (BR71_TS1_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019795 (BR71_TS1_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019796 (BR71_TS1_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019798 (BR71_TS1_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019799 (BR71_TS1_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019800 (BR71_TS1_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019801 (BR71_TS1_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019802 (BR71_TS1_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019803 (BR71_TS1_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019804 (BR71_TS1_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019805 (BR71_TS1_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019806 (BR71_TS1_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019807 (BR71_TS1_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019808 (BR71_TS1_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019809 (BR71_TS1_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019810 (BR71_TS1_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019813 (BR71_TS1_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019815 (BR71_TS1_TC27) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019816 (BR71_TS1_TC28) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019821 (BR71_TS2_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019822 (BR71_TS2_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019824 (BR71_TS2_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019825 (BR71_TS2_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019826 (BR71_TS2_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019828 (BR71_TS2_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019829 (BR71_TS2_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019833 (BR71_TS2_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019834 (BR71_TS2_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019835 (BR71_TS2_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019836 (BR71_TS2_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019838 (BR71_TS2_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019839 (BR71_TS2_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019840 (BR71_TS2_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019841 (BR71_TS2_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019842 (BR71_TS2_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019843 (BR71_TS2_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019844 (BR71_TS2_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019845 (BR71_TS2_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019846 (BR71_TS2_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019847 (BR71_TS2_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019848 (BR71_TS2_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019850 (BR71_TS2_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019851 (BR71_TS2_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019853 (BR71_TS2_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019854 (BR71_TS3_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019855 (BR71_TS3_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019857 (BR71_TS3_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019858 (BR71_TS3_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019859 (BR71_TS3_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019861 (BR71_TS3_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019862 (BR71_TS3_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019866 (BR71_TS3_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019867 (BR71_TS3_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019868 (BR71_TS3_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019869 (BR71_TS3_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019871 (BR71_TS3_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-019872 (BR71_TS3_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019873 (BR71_TS3_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019874 (BR71_TS3_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019875 (BR71_TS3_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019876 (BR71_TS3_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019877 (BR71_TS3_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019878 (BR71_TS3_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019879 (BR71_TS3_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019880 (BR71_TS3_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019881 (BR71_TS3_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019882 (BR71_TS3_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019884 (BR71_TS3_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019885 (BR71_TS3_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019887 (BR71_TS3_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019888 (BR71_TS4_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019889 (BR71_TS4_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019891 (BR71_TS4_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019892 (BR71_TS4_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019893 (BR71_TS4_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019895 (BR71_TS4_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019896 (BR71_TS4_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019900 (BR71_TS4_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019901 (BR71_TS4_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019902 (BR71_TS4_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019903 (BR71_TS4_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019905 (BR71_TS4_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-019906 (BR71_TS4_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019907 (BR71_TS4_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019908 (BR71_TS4_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019909 (BR71_TS4_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019910 (BR71_TS4_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019911 (BR71_TS4_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019912 (BR71_TS4_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019913 (BR71_TS4_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019914 (BR71_TS4_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019915 (BR71_TS4_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019916 (BR71_TS4_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019918 (BR71_TS4_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019919 (BR71_TS4_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019921 (BR71_TS4_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019780** (BR71_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019780.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019780.json>))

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
      "AccountNumber": "495623957941516042408080",
      "CardDiscretionaryBlockData": "249796619898421996298274509433885493000843212639121",
      "EncryptedPINBlockData": "8675572F6404825F632F40C4BB4C55DE8C08",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197801",
      "ApprovalNumber": "5VBKFS",  // ❌ ACTUAL "5VBKFS" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `5VBKFS` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-019780.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019780.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 109 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0IJGR1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019916</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0LM6O0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019808</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>0RI16T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019843 (step 3)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>26VN1P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019805 (step 3)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2EHVUK</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019910</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>39UI5C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019906</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>3ZW4EX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019881</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4ENO8R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019803</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4FNIRC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019801</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4NFKDA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019846</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4PXADD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019843</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5VBKFS</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-019780, TC-019781, TC-019783, TC-019784, TC-019785, TC-019787, TC-019788, TC-019792, TC-019793, TC-019794, TC-019795, TC-019796, TC-019798, TC-019799, TC-019813, TC-019815, TC-019816</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>61CVSW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019800</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>64WLZ4</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019807</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>70DHMS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019907</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8XHN05</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019805</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>99DHJD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019848</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>A24NMH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019878</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AK10EI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019841</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AQF5ER</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019874</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CIYN7Y</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019872</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CQ1D3Q</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019908</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DNGR3R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019882</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DVQBHJ</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-019854, TC-019855, TC-019857, TC-019858, TC-019859, TC-019861, TC-019862, TC-019866, TC-019867, TC-019868, TC-019869, TC-019871, TC-019884, TC-019885, TC-019887</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EU14SN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019838</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EXSS0U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019802</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EYS25Z</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019879</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FPTAGQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019912</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G7MPFX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019873</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GWSNRD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019909</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HBZC56</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019875</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HJ852U</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019876</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I0XJE8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019839</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I4Y69C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019880</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K0IVB0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019913</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>L14LVG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019810</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LAU1RU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019847</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LSZNHZ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019809</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LZDOM7</code></td><td>(not populated on an original Purchase request)</td><td>15</td><td>TC-019888, TC-019889, TC-019891, TC-019892, TC-019893, TC-019895, TC-019896, TC-019900, TC-019901, TC-019902, TC-019903, TC-019905, TC-019918, TC-019919, TC-019921</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M2MYJY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019915</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>M8P4P8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019804</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ML533A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019877 (step 3)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N06QOD</code></td><td>(not populated on an original Purchase request)</td><td>14</td><td>TC-019821, TC-019822, TC-019824, TC-019825, TC-019826, TC-019828, TC-019829, TC-019833, TC-019834, TC-019835, TC-019836, TC-019850, TC-019851, TC-019853</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>O0IR6G</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019806</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OCI1YX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019911</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Q2XRB0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019877</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T66K8D</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019845</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TIQLFX</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019844</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V0HDRJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019914</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XFJRTW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019840</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XWQ25R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019842</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YSSJY6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-019911 (step 3)</td></tr></tbody></table>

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

**75 test cases · 105 test data files** (71 positive / 4 negative)<br>**DEV status of these test cases:** `pending_sme` 75 · `needs_client_input` 46 · `requires_review` 75<br>**Example:** **TC-019780**<br>**Test case IDs:** TC-019780..TC-019781, TC-019783..TC-019785, TC-019787..TC-019788, TC-019792..TC-019796, TC-019798..TC-019810, TC-019813, TC-019815..TC-019822, TC-019824..TC-019826, TC-019828..TC-019829, TC-019833..TC-019836, TC-019838..TC-019848, TC-019850..TC-019851, TC-019853, TC-019922..TC-019926, TC-019928..TC-019933, TC-019946..TC-019948, TC-019950..TC-019953<br>

<details><summary>All 75 test cases (ID - name)</summary>

• **TC-019780** (BR71_TS1_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-019781 (BR71_TS1_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074]<br>• TC-019783 (BR71_TS1_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-019784 (BR71_TS1_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-019785 (BR71_TS1_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-019787 (BR71_TS1_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019788 (BR71_TS1_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-019792 (BR71_TS1_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-019793 (BR71_TS1_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-019794 (BR71_TS1_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-019795 (BR71_TS1_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-019796 (BR71_TS1_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019798 (BR71_TS1_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-019799 (BR71_TS1_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-019800 (BR71_TS1_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019801 (BR71_TS1_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-019802 (BR71_TS1_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019803 (BR71_TS1_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-019804 (BR71_TS1_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-019805 (BR71_TS1_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-019806 (BR71_TS1_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-019807 (BR71_TS1_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-019808 (BR71_TS1_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019809 (BR71_TS1_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019810 (BR71_TS1_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019813 (BR71_TS1_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019815 (BR71_TS1_TC27) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019816 (BR71_TS1_TC28) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019817 (BR71_TS1_TC29) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019818 (BR71_TS1_TC30) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019819 (BR71_TS1_TC31) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019820 (BR71_TS1_TC32) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019821 (BR71_TS2_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-019822 (BR71_TS2_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019824 (BR71_TS2_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-019825 (BR71_TS2_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-019826 (BR71_TS2_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-019828 (BR71_TS2_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019829 (BR71_TS2_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-019833 (BR71_TS2_TC8) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-019834 (BR71_TS2_TC9) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-019835 (BR71_TS2_TC10) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-019836 (BR71_TS2_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019838 (BR71_TS2_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019839 (BR71_TS2_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-019840 (BR71_TS2_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019841 (BR71_TS2_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-019842 (BR71_TS2_TC16) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-019843 (BR71_TS2_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-019844 (BR71_TS2_TC18) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-019845 (BR71_TS2_TC19) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-019846 (BR71_TS2_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019847 (BR71_TS2_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019848 (BR71_TS2_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019850 (BR71_TS2_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019851 (BR71_TS2_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019853 (BR71_TS2_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019922 (BR71_TS5_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019923 (BR71_TS5_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019924 (BR71_TS5_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019925 (BR71_TS5_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019926 (BR71_TS5_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019928 (BR71_TS6_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019929 (BR71_TS6_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019930 (BR71_TS6_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019931 (BR71_TS6_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019932 (BR71_TS6_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019933 (BR71_TS6_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019946 (BR71_TS9_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019947 (BR71_TS9_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019948 (BR71_TS9_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019950 (BR71_TS10_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019951 (BR71_TS10_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019952 (BR71_TS10_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019953 (BR71_TS10_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-019780** (BR71_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019780.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019780.json>))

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
      "AccountNumber": "495623957941516042408080",
      "CardDiscretionaryBlockData": "249796619898421996298274509433885493000843212639121",  // ❌ ACTUAL "249796619898421996298274509433885493000843212639121" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "8675572F6404825F632F40C4BB4C55DE8C08",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197801",
      "ApprovalNumber": "5VBKFS",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `249796619898421996298274509433885493000843212639121` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 90: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-019780.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019780.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 105 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>011861932032550330370665883607428510890926724308837</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019950, TC-019953</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>040232813539104328895342748705760978172052923273026</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019796</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>045278970903600061841353488396903966037322065053475</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019781</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>075968563895715982310747076767733137628826853142580</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019952</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>082932274258264980504425425142173747029735003063223</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-019821, TC-019824, TC-019825, TC-019826, TC-019828, TC-019829, TC-019833, TC-019834, TC-019835, TC-019850, TC-019851, TC-019853</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>098911185881617044263336518307915420742608267442917</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019948</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>108170728241481527914177619754462912777336812711026</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019922</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>110060172209464620327477861429406305013780897753021</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019809, TC-019809 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>125337186184107230311258809690416419874395354138722</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019924, TC-019924 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>167361552375522832458608849484641093028133037675668</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019818</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>170608901975213773368647132192841676600851876837302</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019930, TC-019930 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>174931107588787023527122282915051908755467993343801</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019801, TC-019801 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>193002254431300933707204754087575713841107341341905</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019819</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>215188672701635679145794998134979164828117743108924</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019807, TC-019807 (step 2), TC-019807 (step 3), TC-019807 (step 4)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>240456989617314047081323967363049563896046090611970</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019810</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>247074946113855034262761238632844996136225915393631</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019844, TC-019844 (step 2)</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>249796619898421996298274509433885493000843212639121</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>14</td><td>TC-019780, TC-019783, TC-019784, TC-019785, TC-019787, TC-019788, TC-019792, TC-019793, TC-019794, TC-019795, TC-019798, TC-019799, TC-019813, TC-019815</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>279086747314993238611176049002891179244626506963511</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019951</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>281413209464724781446018204369148174933994976229170</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019817</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>296164338615340734419482556770314428807933018165048</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019929</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>299152595504764263464250184130352595891716972797712</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019947</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>306442465435016202383005314107806838589168314209026</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-019845, TC-019845 (step 2), TC-019845 (step 3), TC-019845 (step 4)</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>312501901162227565050115713824859334872506384944176</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019800, TC-019800 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>325890023816127169048941242160883586236711677837652</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019923</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>353304225487447935824558042142898483152182674233645</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019804</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>375052816700039011598311499116507281826111111687263</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019843, TC-019843 (step 2), TC-019843 (step 3)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>417966331291142872217411038059182932192383332943449</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019822</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>442679027022898588031243835806046602683389356328124</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019820</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>444325310286199724645841400892694179060545234150983</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019842 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>478402249092224061310326674130328048313177753286967</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019842</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>507791328552650881677484249819734394161141447647969</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019802, TC-019802 (step 2)</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>514850223349031823037684563039488898757988528703849</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019931, TC-019931 (step 2)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>565324242748807853732806030374836806330967449940084</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019816</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>576617531049812001417531760987476003875157020423514</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019847, TC-019847 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>593674787083948670050813760227390614325982069666256</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019946</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>614646232730849856154164609547188460136227716619112</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019848</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>681869796605875241030648389050504638679671368741344</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019925, TC-019925 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>722966841837191838806636758375976233748001475690995</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019804 (step 2)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>745199569900993417468066166310631624737453658567351</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019839, TC-019839 (step 2)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>749808135695192236497846437321446592280542450996510</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019838, TC-019838 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>759899306694803152082190814628589865486000532898810</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019932</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>761784400915931386353485365545300913200532971967001</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019846, TC-019846 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>778885916305618045983856803665851394985034454229177</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019806, TC-019806 (step 2)</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>784602534824889160566486266391778772292167199875284</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019840, TC-019840 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>820358454395175886388044347128124321211368695714497</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019808, TC-019808 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>847816444484878257612731143207193908932111124173562</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-019805, TC-019805 (step 2), TC-019805 (step 3)</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>860730239744320853114447990221102565282784935524423</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019926</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>912635447817654404029356898098606839879857683017117</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-019836</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>934911459462686273122461109953981297546503262979044</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019841, TC-019841 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>968391412809116844237046470698174194808362631400252</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019928, TC-019933</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>979955689458387891975924297014858871921019870084864</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-019803, TC-019803 (step 2)</td></tr></tbody></table>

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

**24 test cases · 24 test data files** (24 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 24 · `needs_client_input` 15 · `requires_review` 24<br>**Example:** **TC-019808**<br>**Test case IDs:** TC-019808..TC-019810, TC-019846..TC-019848, TC-019880..TC-019882, TC-019914..TC-019916, TC-019925..TC-019926, TC-019931..TC-019932, TC-019937..TC-019938, TC-019943..TC-019944, TC-019948, TC-019952, TC-019956, TC-019960<br>

<details><summary>All 24 test cases (ID - name)</summary>

• **TC-019808** (BR71_TS1_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019809 (BR71_TS1_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019810 (BR71_TS1_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-019846 (BR71_TS2_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019847 (BR71_TS2_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019848 (BR71_TS2_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019880 (BR71_TS3_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019881 (BR71_TS3_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019882 (BR71_TS3_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019914 (BR71_TS4_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019915 (BR71_TS4_TC22) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019916 (BR71_TS4_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019925 (BR71_TS5_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019926 (BR71_TS5_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019931 (BR71_TS6_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019932 (BR71_TS6_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019937 (BR71_TS7_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019938 (BR71_TS7_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019943 (BR71_TS8_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019944 (BR71_TS8_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019948 (BR71_TS9_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019952 (BR71_TS10_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019956 (BR71_TS11_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019960 (BR71_TS12_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-019808** (BR71_TS1_TC23) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019808.step1.purchase.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019808.step1.purchase.json>))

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
      "AccountNumber": "767863380080967421372564",
      "CardDiscretionaryBlockData": "820358454395175886388044347128124321211368695714497",
      "EncryptedPINBlockData": "626B29973FBDCACA9A74FD66FAC79465CE14",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "198081",
      "ApprovalNumber": "0LM6O0",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-019808.step2.reversal.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019808.step2.reversal.json>))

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
      "AccountNumber": "767863380080967421372564",
      "CardDiscretionaryBlockData": "820358454395175886388044347128124321211368695714497",
      "EncryptedPINBlockData": "3566A71BBBC725726C340BA6686C4B231C61",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "198081",
      "ApprovalNumber": "IA6AVM",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-019808.step3.totals.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019808.step3.totals.json>))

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
      "HardwareVersion": "UYVSYJQ4",
      "SoftwareVersion": "WYQVWZQS",
      "FirmwareVersion": "VDO0OATW",
      "SequenceNumber": "198082",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-019808.step3.totals.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019808.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 24 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>24</td><td>TC-019808 (step 3), TC-019809 (step 3), TC-019810 (step 2), TC-019846 (step 3), TC-019847 (step 3), TC-019848 (step 2), TC-019880 (step 3), TC-019881 (step 3), TC-019882 (step 2), TC-019914 (step 3), TC-019915 (step 3), TC-019916 (step 2), TC-019925 (step 3), TC-019926 (step 2), TC-019931 (step 3), TC-019932 (step 2), TC-019937 (step 3), TC-019938 (step 2), TC-019943 (step 3), TC-019944 (step 2), TC-019948 (step 2), TC-019952 (step 2), TC-019956 (step 2), TC-019960 (step 2)</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019796**<br>**Test case IDs:** TC-019796, TC-019836, TC-019869, TC-019903<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019796** (BR71_TS1_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019836 (BR71_TS2_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019869 (BR71_TS3_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019903 (BR71_TS4_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
<td align="left" valign="top">

**Worked example - TC-019796** (BR71_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019796.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019796.json>))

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
      "AccountNumber": "670997186157558033265881",
      "CardDiscretionaryBlockData": "040232813539104328895342748705760978172052923273026",
      "EncryptedPINBlockData": "F7E4D61A815EDF082712D2A72B9A6E2F1FB7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197961",
      "ApprovalNumber": "5VBKFS",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "8138073318",
      "WICDiscountAmount": "0000000000000000000000000000000009137656",  // ❌ ACTUAL "0000000000000000000000000000000009137656" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "06FAJOMXF6CIHKWBA7NXA6CNWWLP4X6TAD1K4KL8C8PLEX19U5V2PXGRO4XTZM2CDT6DGTPAXNXGJCFC96BKR8WQLISX20JD8BD1IOCN32TM6I0VY1FVDFQWAYNABKYD3LXW54J02EQVRRQRA85UWL02NEVB17MAXPLYH1LX4C9MJFZDYBED4Q185QED608G6HPKF8Z5Y1HN8FTCO6FLWH7TTXQKSUX1TQF4MV4W7YTA0ZB4XVR7E6A6ALBJ9B9VUSCLPLC01E03VM1ENT5AY3BKVRDPT1BBQDFAB9A0V3RVRNXK6TDRZ5MVG4GRIBWF0HAMD2WW0KQVDDS8YDYI3YJ5B1S2DM0IT5T6M74WB1CXI6ZXHCPAOBXFCB70C8S3T71DRYIRLI8VSZFLPI8QO6LBVHRQT88VUCHYVIXX99BO8JTD5EZR6XZAI78CWEOCQJLVLCC4H16VMRX7CH4BY45NLNDF0R98SEEA3V5QD3N0BC46LQAO3O4TKBDHW0O04RIFU93QZ0PG8IBDLU1WL6YFLU39M76EVFA5PKTV49NHC1QLXURK5CA8OICJSNR47XQUASUC3FG6MEJVYQ7D5SWC6OBV6SYFR8KCFSZTSRI23227O1085WWM7UCT6B16WAXOJSNGJL12KZ1X4RYQY94TW8K8AU2H165RN0H6D41LLT2NTJ4SL5AE6RO0F4V58K54R52MZ3RL4G1YZNY2UJ2EA5CSGNGGRDUVAZE0ECPUA4JY4ESHC1R9A8QI9Q0M50NAGFDGDAQQ1UGVVBLJXRPQGD77GPUF25BJ3AE25N1YORWOXNVTK9ROY24B10OJIZPI286Z6V0VMHFT2H3EYYJXXUGH0A24VL56IS68JSM36K86NF8T56O1G0Z1SMF6MCTRSEQMB4VHUG5KU70RIBBKF321WZU2YR9ENQB4ON3C973B2JAM70EOG636OQ1H6GBGMLSA6BS8Q3CUMUK935KA97CD2A9CJYT5W25ORY8WD3R37XM2U1AV2O4ZDJ17B6Q1GDKGADMB6U0TEYXKKX871XO28QPB5K6EST0CECN3QVVOO556CIPMSBN2WLZ34TL4PDTPWPUVUD6U99WBN0T3SQ234X0PAO8QQRLN46D83YHYD7888YZE1D83HFWT63OJMH50B32E2H8RHDV1L8HGZTXP20GMCHLI4YYS0NHGQTQE8AJWXNB8MA6KSTRAN9KDXEPDEUNPKDLW3FBO87CQSCVXC138K9P3YIGHPPJBAUGE3GRIQPNCLO3DKEBBFBMULRB91OKTJ18MWCLTQR7SXJXK25HZ6RV7VQ04HNONCD8X4EVUNV1HBQ6Z6MSCAZ3BT2BMWKNWH2QW402CQ65AXHLZYXT5PQ00HZLMDCKV7LDS6F7BJ761A1YY7F0EX257MGNU6U548L2Z09E8CO5H46W7BA1V78DDW7RN0EVQQE3M7WM7ORG3JTPI2RDCWVE0CB4JQFZDLT44DM8JWFR5U1NRN4HKUYQ69CXV287JUEKDU3PQKLD209R2CLXKOFDLWQ72WEDBEKCUME3977JD3NSKRD78EGCW3ODF8M0PH9ADJBOS583C7UH0LAQJNK5KC1CZXBJXK94VMCEXNQZ4I4ZV4OF55T5H7EDPF526RILCELADH4CA056PGXTAOZEVIYWCCDONQAECDCFLOZU2LX800C1MWNS0VL4J22QVIKHKL64T2IE1EFJICT4H7DHXEPF2DUM7D8VEXBQY4TUHLOEU09EZ8BK59Y10X21YIYJRDSTR3J8SQ4SQY67YETDXA7D2AD0EJIQ9CKP0IL8IQ0CJP3O5BILCEKUTKW659CTJGUO0FV5EHPRLKKWO25AJDNGTQUMQ7GYW0O67PH0XW5399MJEEXAMISMAA8ESHA5T7PVEYKDLOQ417OGLPINNKWLMN5O42A1I9B30XCA6D5RYFFKK7V5SKJNJI2BCRA0Q4YGALLF07KIO7EM6HORS7320R1ULDOGQV29W3G4OJ6X459X6952IKJ6URAUA02YK6VD9JLB9HD2CO13Q1NZDYNSH6HFX8STBNB7KIYNHMF21U0BOY3ITWP5EPAYW5YMMCWTJUHHYGCPUP3PLV9B0MHBN625WJ4OXVLT98XYKNBNEURMMCATHQE5G5NW950NDTSHARLRGMCI5JDYA8I0W3JEZFJ5YSRWRMJPLPTX8JZJT2AWR23ODYDU3XFZ00M1H68751K3W2FWC2QZKUKBBQAFKAIZLQ1DTW69CKF1HKI54SUYQL6S11XA29QHQQO1RPX50OAIJBEP9FCCNNKF365S4VBMVKP0KT26IB3QZGEXLU5PCPGOD0S4BFLBJS5NGRYH0PIZHPLA87M8Z0X1LGTL505KORRYAZYR4CTE6XEKKT04JI11NP6Z2F9YAPYU4X8LHSKQTSID3FEY0ARZ9MM8F1INKRIW5XT7RWDPZIZAPQ1Y2LOYWTCDEOTZKQ6W546N10U7TEFSB1F4D9B5ELFEDCK3OV07MZYBTTCP6H1COO93N0ZXKXDXRP8XMASMIY3VVEOH0G7VEGYQG6MAOQSID6I2LNO3OPQVNEY8LOO36D615UNY9O2V8STBBLXS3BFCQ6D479JPSOR113C8TTBWP37RF1M0LBXD39WA7CI3Y1UEJT3OLDTZ5044OOOD8PX6BO28L7PHBI6OQNCNDL0K43FA33OC7IF3BFQAMNF1JREOZ301XL0YCFP1JVXM5MN2J0AEUBJUPYHXOT31MOKTQS9NYFOL8NQ4R0VCRK8ASENRE8B4NWEDFPP3ASMPZ0RNOT9GK7GYNJZS1MDAKXB7ETNRP1FM4791I4A5X102TH270WR2ACBQ4CX7BO4EP28MTJY0ZX8F5WJ404C6LMGDCYEM2BYRLW5JKUCMN7DQC4J6SRPQXCGO90K6PL1J1FHQ8CGASKMCS70I9TM66JTM8NI72NJZO4HRX10US1DO8SJWF536WWZVZ1BBA4BJJ500G0OGF2",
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

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000009137656` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-019796.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019796.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000009137656</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019796</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000013623702</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019836</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000023861411</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019903</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICDiscountAmount</code></td><td><code>0000000000000000000000000000000091270398</code></td><td>97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)</td><td>1</td><td>TC-019869</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019796**<br>**Test case IDs:** TC-019796, TC-019836, TC-019869, TC-019903<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019796** (BR71_TS1_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved<br>• TC-019836 (BR71_TS2_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019869 (BR71_TS3_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm)<br>• TC-019903 (BR71_TS4_TC11) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
<td align="left" valign="top">

**Worked example - TC-019796** (BR71_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019796.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019796.json>))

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
      "AccountNumber": "670997186157558033265881",
      "CardDiscretionaryBlockData": "040232813539104328895342748705760978172052923273026",
      "EncryptedPINBlockData": "F7E4D61A815EDF082712D2A72B9A6E2F1FB7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197961",
      "ApprovalNumber": "5VBKFS",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "8138073318",
      "WICDiscountAmount": "0000000000000000000000000000000009137656",
      "WICProductData": "06FAJOMXF6CIHKWBA7NXA6CNWWLP4X6TAD1K4KL8C8PLEX19U5V2PXGRO4XTZM2CDT6DGTPAXNXGJCFC96BKR8WQLISX20JD8BD1IOCN32TM6I0VY1FVDFQWAYNABKYD3LXW54J02EQVRRQRA85UWL02NEVB17MAXPLYH1LX4C9MJFZDYBED4Q185QED608G6HPKF8Z5Y1HN8FTCO6FLWH7TTXQKSUX1TQF4MV4W7YTA0ZB4XVR7E6A6ALBJ9B9VUSCLPLC01E03VM1ENT5AY3BKVRDPT1BBQDFAB9A0V3RVRNXK6TDRZ5MVG4GRIBWF0HAMD2WW0KQVDDS8YDYI3YJ5B1S2DM0IT5T6M74WB1CXI6ZXHCPAOBXFCB70C8S3T71DRYIRLI8VSZFLPI8QO6LBVHRQT88VUCHYVIXX99BO8JTD5EZR6XZAI78CWEOCQJLVLCC4H16VMRX7CH4BY45NLNDF0R98SEEA3V5QD3N0BC46LQAO3O4TKBDHW0O04RIFU93QZ0PG8IBDLU1WL6YFLU39M76EVFA5PKTV49NHC1QLXURK5CA8OICJSNR47XQUASUC3FG6MEJVYQ7D5SWC6OBV6SYFR8KCFSZTSRI23227O1085WWM7UCT6B16WAXOJSNGJL12KZ1X4RYQY94TW8K8AU2H165RN0H6D41LLT2NTJ4SL5AE6RO0F4V58K54R52MZ3RL4G1YZNY2UJ2EA5CSGNGGRDUVAZE0ECPUA4JY4ESHC1R9A8QI9Q0M50NAGFDGDAQQ1UGVVBLJXRPQGD77GPUF25BJ3AE25N1YORWOXNVTK9ROY24B10OJIZPI286Z6V0VMHFT2H3EYYJXXUGH0A24VL56IS68JSM36K86NF8T56O1G0Z1SMF6MCTRSEQMB4VHUG5KU70RIBBKF321WZU2YR9ENQB4ON3C973B2JAM70EOG636OQ1H6GBGMLSA6BS8Q3CUMUK935KA97CD2A9CJYT5W25ORY8WD3R37XM2U1AV2O4ZDJ17B6Q1GDKGADMB6U0TEYXKKX871XO28QPB5K6EST0CECN3QVVOO556CIPMSBN2WLZ34TL4PDTPWPUVUD6U99WBN0T3SQ234X0PAO8QQRLN46D83YHYD7888YZE1D83HFWT63OJMH50B32E2H8RHDV1L8HGZTXP20GMCHLI4YYS0NHGQTQE8AJWXNB8MA6KSTRAN9KDXEPDEUNPKDLW3FBO87CQSCVXC138K9P3YIGHPPJBAUGE3GRIQPNCLO3DKEBBFBMULRB91OKTJ18MWCLTQR7SXJXK25HZ6RV7VQ04HNONCD8X4EVUNV1HBQ6Z6MSCAZ3BT2BMWKNWH2QW402CQ65AXHLZYXT5PQ00HZLMDCKV7LDS6F7BJ761A1YY7F0EX257MGNU6U548L2Z09E8CO5H46W7BA1V78DDW7RN0EVQQE3M7WM7ORG3JTPI2RDCWVE0CB4JQFZDLT44DM8JWFR5U1NRN4HKUYQ69CXV287JUEKDU3PQKLD209R2CLXKOFDLWQ72WEDBEKCUME3977JD3NSKRD78EGCW3ODF8M0PH9ADJBOS583C7UH0LAQJNK5KC1CZXBJXK94VMCEXNQZ4I4ZV4OF55T5H7EDPF526RILCELADH4CA056PGXTAOZEVIYWCCDONQAECDCFLOZU2LX800C1MWNS0VL4J22QVIKHKL64T2IE1EFJICT4H7DHXEPF2DUM7D8VEXBQY4TUHLOEU09EZ8BK59Y10X21YIYJRDSTR3J8SQ4SQY67YETDXA7D2AD0EJIQ9CKP0IL8IQ0CJP3O5BILCEKUTKW659CTJGUO0FV5EHPRLKKWO25AJDNGTQUMQ7GYW0O67PH0XW5399MJEEXAMISMAA8ESHA5T7PVEYKDLOQ417OGLPINNKWLMN5O42A1I9B30XCA6D5RYFFKK7V5SKJNJI2BCRA0Q4YGALLF07KIO7EM6HORS7320R1ULDOGQV29W3G4OJ6X459X6952IKJ6URAUA02YK6VD9JLB9HD2CO13Q1NZDYNSH6HFX8STBNB7KIYNHMF21U0BOY3ITWP5EPAYW5YMMCWTJUHHYGCPUP3PLV9B0MHBN625WJ4OXVLT98XYKNBNEURMMCATHQE5G5NW950NDTSHARLRGMCI5JDYA8I0W3JEZFJ5YSRWRMJPLPTX8JZJT2AWR23ODYDU3XFZ00M1H68751K3W2FWC2QZKUKBBQAFKAIZLQ1DTW69CKF1HKI54SUYQL6S11XA29QHQQO1RPX50OAIJBEP9FCCNNKF365S4VBMVKP0KT26IB3QZGEXLU5PCPGOD0S4BFLBJS5NGRYH0PIZHPLA87M8Z0X1LGTL505KORRYAZYR4CTE6XEKKT04JI11NP6Z2F9YAPYU4X8LHSKQTSID3FEY0ARZ9MM8F1INKRIW5XT7RWDPZIZAPQ1Y2LOYWTCDEOTZKQ6W546N10U7TEFSB1F4D9B5ELFEDCK3OV07MZYBTTCP6H1COO93N0ZXKXDXRP8XMASMIY3VVEOH0G7VEGYQG6MAOQSID6I2LNO3OPQVNEY8LOO36D615UNY9O2V8STBBLXS3BFCQ6D479JPSOR113C8TTBWP37RF1M0LBXD39WA7CI3Y1UEJT3OLDTZ5044OOOD8PX6BO28L7PHBI6OQNCNDL0K43FA33OC7IF3BFQAMNF1JREOZ301XL0YCFP1JVXM5MN2J0AEUBJUPYHXOT31MOKTQS9NYFOL8NQ4R0VCRK8ASENRE8B4NWEDFPP3ASMPZ0RNOT9GK7GYNJZS1MDAKXB7ETNRP1FM4791I4A5X102TH270WR2ACBQ4CX7BO4EP28MTJY0ZX8F5WJ404C6LMGDCYEM2BYRLW5JKUCMN7DQC4J6SRPQXCGO90K6PL1J1FHQ8CGASKMCS70I9TM66JTM8NI72NJZO4HRX10US1DO8SJWF536WWZVZ1BBA4BJJ500G0OGF2",  // ❌ ACTUAL "06FAJOMXF6CIHKWBA7NXA6CNWWLP4X6TAD1K4KL8C8PLEX19U5V2PXGRO4XTZM2CDT6DGTPAXNXGJCFC96BKR8WQLISX20JD8BD1IOCN32TM6I0VY1FVDFQWAYNABKYD3LXW54J02EQVRRQRA85UWL02NEVB17MAXPLYH1LX4C9MJFZDYBED4Q185QED608G6HPKF8Z5Y1HN8FTCO6FLWH7TTXQKSUX1TQF4MV4W7YTA0ZB4XVR7E6A6ALBJ9B9VUSCLPLC01E03VM1ENT5AY3BKVRDPT1BBQDFAB9A0V3RVRNXK6TDRZ5MVG4GRIBWF0HAMD2WW0KQVDDS8YDYI3YJ5B1S2DM0IT5T6M74WB1CXI6ZXHCPAOBXFCB70C8S3T71DRYIRLI8VSZFLPI8QO6LBVHRQT88VUCHYVIXX99BO8JTD5EZR6XZAI78CWEOCQJLVLCC4H16VMRX7CH4BY45NLNDF0R98SEEA3V5QD3N0BC46LQAO3O4TKBDHW0O04RIFU93QZ0PG8IBDLU1WL6YFLU39M76EVFA5PKTV49NHC1QLXURK5CA8OICJSNR47XQUASUC3FG6MEJVYQ7D5SWC6OBV6SYFR8KCFSZTSRI23227O1085WWM7UCT6B16WAXOJSNGJL12KZ1X4RYQY94TW8K8AU2H165RN0H6D41LLT2NTJ4SL5AE6RO0F4V58K54R52MZ3RL4G1YZNY2UJ2EA5CSGNGGRDUVAZE0ECPUA4JY4ESHC1R9A8QI9Q0M50NAGFDGDAQQ1UGVVBLJXRPQGD77GPUF25BJ3AE25N1YORWOXNVTK9ROY24B10OJIZPI286Z6V0VMHFT2H3EYYJXXUGH0A24VL56IS68JSM36K86NF8T56O1G0Z1SMF6MCTRSEQMB4VHUG5KU70RIBBKF321WZU2YR9ENQB4ON3C973B2JAM70EOG636OQ1H6GBGMLSA6BS8Q3CUMUK935KA97CD2A9CJYT5W25ORY8WD3R37XM2U1AV2O4ZDJ17B6Q1GDKGADMB6U0TEYXKKX871XO28QPB5K6EST0CECN3QVVOO556CIPMSBN2WLZ34TL4PDTPWPUVUD6U99WBN0T3SQ234X0PAO8QQRLN46D83YHYD7888YZE1D83HFWT63OJMH50B32E2H8RHDV1L8HGZTXP20GMCHLI4YYS0NHGQTQE8AJWXNB8MA6KSTRAN9KDXEPDEUNPKDLW3FBO87CQSCVXC138K9P3YIGHPPJBAUGE3GRIQPNCLO3DKEBBFBMULRB91OKTJ18MWCLTQR7SXJXK25HZ6RV7VQ04HNONCD8X4EVUNV1HBQ6Z6MSCAZ3BT2BMWKNWH2QW402CQ65AXHLZYXT5PQ00HZLMDCKV7LDS6F7BJ761A1YY7F0EX257MGNU6U548L2Z09E8CO5H46W7BA1V78DDW7RN0EVQQE3M7WM7ORG3JTPI2RDCWVE0CB4JQFZDLT44DM8JWFR5U1NRN4HKUYQ69CXV287JUEKDU3PQKLD209R2CLXKOFDLWQ72WEDBEKCUME3977JD3NSKRD78EGCW3ODF8M0PH9ADJBOS583C7UH0LAQJNK5KC1CZXBJXK94VMCEXNQZ4I4ZV4OF55T5H7EDPF526RILCELADH4CA056PGXTAOZEVIYWCCDONQAECDCFLOZU2LX800C1MWNS0VL4J22QVIKHKL64T2IE1EFJICT4H7DHXEPF2DUM7D8VEXBQY4TUHLOEU09EZ8BK59Y10X21YIYJRDSTR3J8SQ4SQY67YETDXA7D2AD0EJIQ9CKP0IL8IQ0CJP3O5BILCEKUTKW659CTJGUO0FV5EHPRLKKWO25AJDNGTQUMQ7GYW0O67PH0XW5399MJEEXAMISMAA8ESHA5T7PVEYKDLOQ417OGLPINNKWLMN5O42A1I9B30XCA6D5RYFFKK7V5SKJNJI2BCRA0Q4YGALLF07KIO7EM6HORS7320R1ULDOGQV29W3G4OJ6X459X6952IKJ6URAUA02YK6VD9JLB9HD2CO13Q1NZDYNSH6HFX8STBNB7KIYNHMF21U0BOY3ITWP5EPAYW5YMMCWTJUHHYGCPUP3PLV9B0MHBN625WJ4OXVLT98XYKNBNEURMMCATHQE5G5NW950NDTSHARLRGMCI5JDYA8I0W3JEZFJ5YSRWRMJPLPTX8JZJT2AWR23ODYDU3XFZ00M1H68751K3W2FWC2QZKUKBBQAFKAIZLQ1DTW69CKF1HKI54SUYQL6S11XA29QHQQO1RPX50OAIJBEP9FCCNNKF365S4VBMVKP0KT26IB3QZGEXLU5PCPGOD0S4BFLBJS5NGRYH0PIZHPLA87M8Z0X1LGTL505KORRYAZYR4CTE6XEKKT04JI11NP6Z2F9YAPYU4X8LHSKQTSID3FEY0ARZ9MM8F1INKRIW5XT7RWDPZIZAPQ1Y2LOYWTCDEOTZKQ6W546N10U7TEFSB1F4D9B5ELFEDCK3OV07MZYBTTCP6H1COO93N0ZXKXDXRP8XMASMIY3VVEOH0G7VEGYQG6MAOQSID6I2LNO3OPQVNEY8LOO36D615UNY9O2V8STBBLXS3BFCQ6D479JPSOR113C8TTBWP37RF1M0LBXD39WA7CI3Y1UEJT3OLDTZ5044OOOD8PX6BO28L7PHBI6OQNCNDL0K43FA33OC7IF3BFQAMNF1JREOZ301XL0YCFP1JVXM5MN2J0AEUBJUPYHXOT31MOKTQS9NYFOL8NQ4R0VCRK8ASENRE8B4NWEDFPP3ASMPZ0RNOT9GK7GYNJZS1MDAKXB7ETNRP1FM4791I4A5X102TH270WR2ACBQ4CX7BO4EP28MTJY0ZX8F5WJ404C6LMGDCYEM2BYRLW5JKUCMN7DQC4J6SRPQXCGO90K6PL1J1FHQ8CGASKMCS70I9TM66JTM8NI72NJZO4HRX10US1DO8SJWF536WWZVZ1BBA4BJJ500G0OGF2" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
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

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `06FAJOMXF6CIHKWBA7NXA6CNWWLP4X6TAD1K4KL8C8PLEX19U5V2PXGRO4XTZM2CDT6DGTPAXNXGJCFC96BKR8WQLISX20JD8BD1IOCN32TM6I0VY1FVDFQWAYNABKYD3LXW54J02EQVRRQRA85UWL02NEVB17MAXPLYH1LX4C9MJFZDYBED4Q185QED608G6HPKF8Z5Y1HN8FTCO6FLWH7TTXQKSUX1TQF4MV4W7YTA0ZB4XVR7E6A6ALBJ9B9VUSCLPLC01E03VM1ENT5AY3BKVRDPT1BBQDFAB9A0V3RVRNXK6TDRZ5MVG4GRIBWF0HAMD2WW0KQVDDS8YDYI3YJ5B1S2DM0IT5T6M74WB1CXI6ZXHCPAOBXFCB70C8S3T71DRYIRLI8VSZFLPI8QO6LBVHRQT88VUCHYVIXX99BO8JTD5EZR6XZAI78CWEOCQJLVLCC4H16VMRX7CH4BY45NLNDF0R98SEEA3V5QD3N0BC46LQAO3O4TKBDHW0O04RIFU93QZ0PG8IBDLU1WL6YFLU39M76EVFA5PKTV49NHC1QLXURK5CA8OICJSNR47XQUASUC3FG6MEJVYQ7D5SWC6OBV6SYFR8KCFSZTSRI23227O1085WWM7UCT6B16WAXOJSNGJL12KZ1X4RYQY94TW8K8AU2H165RN0H6D41LLT2NTJ4SL5AE6RO0F4V58K54R52MZ3RL4G1YZNY2UJ2EA5CSGNGGRDUVAZE0ECPUA4JY4ESHC1R9A8QI9Q0M50NAGFDGDAQQ1UGVVBLJXRPQGD77GPUF25BJ3AE25N1YORWOXNVTK9ROY24B10OJIZPI286Z6V0VMHFT2H3EYYJXXUGH0A24VL56IS68JSM36K86NF8T56O1G0Z1SMF6MCTRSEQMB4VHUG5KU70RIBBKF321WZU2YR9ENQB4ON3C973B2JAM70EOG636OQ1H6GBGMLSA6BS8Q3CUMUK935KA97CD2A9CJYT5W25ORY8WD3R37XM2U1AV2O4ZDJ17B6Q1GDKGADMB6U0TEYXKKX871XO28QPB5K6EST0CECN3QVVOO556CIPMSBN2WLZ34TL4PDTPWPUVUD6U99WBN0T3SQ234X0PAO8QQRLN46D83YHYD7888YZE1D83HFWT63OJMH50B32E2H8RHDV1L8HGZTXP20GMCHLI4YYS0NHGQTQE8AJWXNB8MA6KSTRAN9KDXEPDEUNPKDLW3FBO87CQSCVXC138K9P3YIGHPPJBAUGE3GRIQPNCLO3DKEBBFBMULRB91OKTJ18MWCLTQR7SXJXK25HZ6RV7VQ04HNONCD8X4EVUNV1HBQ6Z6MSCAZ3BT2BMWKNWH2QW402CQ65AXHLZYXT5PQ00HZLMDCKV7LDS6F7BJ761A1YY7F0EX257MGNU6U548L2Z09E8CO5H46W7BA1V78DDW7RN0EVQQE3M7WM7ORG3JTPI2RDCWVE0CB4JQFZDLT44DM8JWFR5U1NRN4HKUYQ69CXV287JUEKDU3PQKLD209R2CLXKOFDLWQ72WEDBEKCUME3977JD3NSKRD78EGCW3ODF8M0PH9ADJBOS583C7UH0LAQJNK5KC1CZXBJXK94VMCEXNQZ4I4ZV4OF55T5H7EDPF526RILCELADH4CA056PGXTAOZEVIYWCCDONQAECDCFLOZU2LX800C1MWNS0VL4J22QVIKHKL64T2IE1EFJICT4H7DHXEPF2DUM7D8VEXBQY4TUHLOEU09EZ8BK59Y10X21YIYJRDSTR3J8SQ4SQY67YETDXA7D2AD0EJIQ9CKP0IL8IQ0CJP3O5BILCEKUTKW659CTJGUO0FV5EHPRLKKWO25AJDNGTQUMQ7GYW0O67PH0XW5399MJEEXAMISMAA8ESHA5T7PVEYKDLOQ417OGLPINNKWLMN5O42A1I9B30XCA6D5RYFFKK7V5SKJNJI2BCRA0Q4YGALLF07KIO7EM6HORS7320R1ULDOGQV29W3G4OJ6X459X6952IKJ6URAUA02YK6VD9JLB9HD2CO13Q1NZDYNSH6HFX8STBNB7KIYNHMF21U0BOY3ITWP5EPAYW5YMMCWTJUHHYGCPUP3PLV9B0MHBN625WJ4OXVLT98XYKNBNEURMMCATHQE5G5NW950NDTSHARLRGMCI5JDYA8I0W3JEZFJ5YSRWRMJPLPTX8JZJT2AWR23ODYDU3XFZ00M1H68751K3W2FWC2QZKUKBBQAFKAIZLQ1DTW69CKF1HKI54SUYQL6S11XA29QHQQO1RPX50OAIJBEP9FCCNNKF365S4VBMVKP0KT26IB3QZGEXLU5PCPGOD0S4BFLBJS5NGRYH0PIZHPLA87M8Z0X1LGTL505KORRYAZYR4CTE6XEKKT04JI11NP6Z2F9YAPYU4X8LHSKQTSID3FEY0ARZ9MM8F1INKRIW5XT7RWDPZIZAPQ1Y2LOYWTCDEOTZKQ6W546N10U7TEFSB1F4D9B5ELFEDCK3OV07MZYBTTCP6H1COO93N0ZXKXDXRP8XMASMIY3VVEOH0G7VEGYQG6MAOQSID6I2LNO3OPQVNEY8LOO36D615UNY9O2V8STBBLXS3BFCQ6D479JPSOR113C8TTBWP37RF1M0LBXD39WA7CI3Y1UEJT3OLDTZ5044OOOD8PX6BO28L7PHBI6OQNCNDL0K43FA33OC7IF3BFQAMNF1JREOZ301XL0YCFP1JVXM5MN2J0AEUBJUPYHXOT31MOKTQS9NYFOL8NQ4R0VCRK8ASENRE8B4NWEDFPP3ASMPZ0RNOT9GK7GYNJZS1MDAKXB7ETNRP1FM4791I4A5X102TH270WR2ACBQ4CX7BO4EP28MTJY0ZX8F5WJ404C6LMGDCYEM2BYRLW5JKUCMN7DQC4J6SRPQXCGO90K6PL1J1FHQ8CGASKMCS70I9TM66JTM8NI72NJZO4HRX10US1DO8SJWF536WWZVZ1BBA4BJJ500G0OGF2` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with '06FA'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-019796.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019796.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-FLD-012 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>06FAJOMXF6CIHKWBA7NXA6CNWWLP4X6TAD1K4KL8C8PLEX19U5V2PXGRO4XTZM2CDT6DGTPAXNXGJCFC96BKR8WQLISX20JD8BD1IOCN32TM6I0VY1FVDFQWAYNABKYD3LXW54J02EQVRRQRA85UWL02NEVB17MAXPLYH1LX4C9MJFZDYBED4Q185QED608G6HPKF8Z5Y1HN8FTCO6FLWH7TTXQKSUX1TQF4MV4W7YTA0ZB4XVR7E6A6ALBJ9B9VUSCLPLC01E03VM1ENT5AY3BKVRDPT1BBQDFAB9A0V3RVRNXK6TDRZ5MVG4GRIBWF0HAMD2WW0KQVDDS8YDYI3YJ5B1S2DM0IT5T6M74WB1CXI6ZXHCPAOBXFCB70C8S3T71DRYIRLI8VSZFLPI8QO6LBVHRQT88VUCHYVIXX99BO8JTD5EZR6XZAI78CWEOCQJLVLCC4H16VMRX7CH4BY45NLNDF0R98SEEA3V5QD3N0BC46LQAO3O4TKBDHW0O04RIFU93QZ0PG8IBDLU1WL6YFLU39M76EVFA5PKTV49NHC1QLXURK5CA8OICJSNR47XQUASUC3FG6MEJVYQ7D5SWC6OBV6SYFR8KCFSZTSRI23227O1085WWM7UCT6B16WAXOJSNGJL12KZ1X4RYQY94TW8K8AU2H165RN0H6D41LLT2NTJ4SL5AE6RO0F4V58K54R52MZ3RL4G1YZNY2UJ2EA5CSGNGGRDUVAZE0ECPUA4JY4ESHC1R9A8QI9Q0M50NAGFDGDAQQ1UGVVBLJXRPQGD77GPUF25BJ3AE25N1YORWOXNVTK9ROY24B10OJIZPI286Z6V0VMHFT2H3EYYJXXUGH0A24VL56IS68JSM36K86NF8T56O1G0Z1SMF6MCTRSEQMB4VHUG5KU70RIBBKF321WZU2YR9ENQB4ON3C973B2JAM70EOG636OQ1H6GBGMLSA6BS8Q3CUMUK935KA97CD2A9CJYT5W25ORY8WD3R37XM2U1AV2O4ZDJ17B6Q1GDKGADMB6U0TEYXKKX871XO28QPB5K6EST0CECN3QVVOO556CIPMSBN2WLZ34TL4PDTPWPUVUD6U99WBN0T3SQ234X0PAO8QQRLN46D83YHYD7888YZE1D83HFWT63OJMH50B32E2H8RHDV1L8HGZTXP20GMCHLI4YYS0NHGQTQE8AJWXNB8MA6KSTRAN9KDXEPDEUNPKDLW3FBO87CQSCVXC138K9P3YIGHPPJBAUGE3GRIQPNCLO3DKEBBFBMULRB91OKTJ18MWCLTQR7SXJXK25HZ6RV7VQ04HNONCD8X4EVUNV1HBQ6Z6MSCAZ3BT2BMWKNWH2QW402CQ65AXHLZYXT5PQ00HZLMDCKV7LDS6F7BJ761A1YY7F0EX257MGNU6U548L2Z09E8CO5H46W7BA1V78DDW7RN0EVQQE3M7WM7ORG3JTPI2RDCWVE0CB4JQFZDLT44DM8JWFR5U1NRN4HKUYQ69CXV287JUEKDU3PQKLD209R2CLXKOFDLWQ72WEDBEKCUME3977JD3NSKRD78EGCW3ODF8M0PH9ADJBOS583C7UH0LAQJNK5KC1CZXBJXK94VMCEXNQZ4I4ZV4OF55T5H7EDPF526RILCELADH4CA056PGXTAOZEVIYWCCDONQAECDCFLOZU2LX800C1MWNS0VL4J22QVIKHKL64T2IE1EFJICT4H7DHXEPF2DUM7D8VEXBQY4TUHLOEU09EZ8BK59Y10X21YIYJRDSTR3J8SQ4SQY67YETDXA7D2AD0EJIQ9CKP0IL8IQ0CJP3O5BILCEKUTKW659CTJGUO0FV5EHPRLKKWO25AJDNGTQUMQ7GYW0O67PH0XW5399MJEEXAMISMAA8ESHA5T7PVEYKDLOQ417OGLPINNKWLMN5O42A1I9B30XCA6D5RYFFKK7V5SKJNJI2BCRA0Q4YGALLF07KIO7EM6HORS7320R1ULDOGQV29W3G4OJ6X459X6952IKJ6URAUA02YK6VD9JLB9HD2CO13Q1NZDYNSH6HFX8STBNB7KIYNHMF21U0BOY3ITWP5EPAYW5YMMCWTJUHHYGCPUP3PLV9B0MHBN625WJ4OXVLT98XYKNBNEURMMCATHQE5G5NW950NDTSHARLRGMCI5JDYA8I0W3JEZFJ5YSRWRMJPLPTX8JZJT2AWR23ODYDU3XFZ00M1H68751K3W2FWC2QZKUKBBQAFKAIZLQ1DTW69CKF1HKI54SUYQL6S11XA29QHQQO1RPX50OAIJBEP9FCCNNKF365S4VBMVKP0KT26IB3QZGEXLU5PCPGOD0S4BFLBJS5NGRYH0PIZHPLA87M8Z0X1LGTL505KORRYAZYR4CTE6XEKKT04JI11NP6Z2F9YAPYU4X8LHSKQTSID3FEY0ARZ9MM8F1INKRIW5XT7RWDPZIZAPQ1Y2LOYWTCDEOTZKQ6W546N10U7TEFSB1F4D9B5ELFEDCK3OV07MZYBTTCP6H1COO93N0ZXKXDXRP8XMASMIY3VVEOH0G7VEGYQG6MAOQSID6I2LNO3OPQVNEY8LOO36D615UNY9O2V8STBBLXS3BFCQ6D479JPSOR113C8TTBWP37RF1M0LBXD39WA7CI3Y1UEJT3OLDTZ5044OOOD8PX6BO28L7PHBI6OQNCNDL0K43FA33OC7IF3BFQAMNF1JREOZ301XL0YCFP1JVXM5MN2J0AEUBJUPYHXOT31MOKTQS9NYFOL8NQ4R0VCRK8ASENRE8B4NWEDFPP3ASMPZ0RNOT9GK7GYNJZS1MDAKXB7ETNRP1FM4791I4A5X102TH270WR2ACBQ4CX7BO4EP28MTJY0ZX8F5WJ404C6LMGDCYEM2BYRLW5JKUCMN7DQC4J6SRPQXCGO90K6PL1J1FHQ8CGASKMCS70I9TM66JTM8NI72NJZO4HRX10US1DO8SJWF536WWZVZ1BBA4BJJ500G0OGF2</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019796</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>DA8QH1QT3A0YRJIVS508OWU9WR7EDRH1JNW8MMOF5FXT1R5P34PONVB5T9RJ5E0GI6GNEQPF0SYI3YITS4CPOTEH5D6QCK48JULYC09H0T5D5S8G8O5Q14VOBDCZ3VZMH5N1MAP0A2FMMCA5M2B3XBZAYWQEHNYSTT9GUBP7ME70Z77CZO0M8TWX2Z05NUUJ5Y87ID8PL02OX6GRBIBYUZCOPI7MZU694DO1JQDKNTGJLO9A1U00SJWMDZMY0N3RRKBBZ33418DF85Z759ZLZ7Y60O45AOXNWCX7J9FJ48JR51EL7OAB2BTXPZ9N2O1O67JAK5JCUEOB6EIETLL2G5OHUXKI9E2398DAPU3QK2UZ6PQQ6MQX8GX87673SPADDO8JM5TQWW8AMMC1T4UXTJI2UG7YSE0LNPWHRPDWBS1VG8EHKPKP51JK1ZZPTXPX1KWX1J5BTKBUYTLDMYXQ3K1C1BLR92BNNRO4QV0MP8SI22A23DCR4T99AOU43XJPT4ZUEK0XL88PTSNN3OEABOAHBJOW69Q8ECLHODDXPOYM7R5GL2MTFCAWLXJ6BWGJZGFRTSTJ2CXCIDFCLGROCQHDMERXDARBOX3HYU0GD6VAE8OF0JCON2ZC3CUM0SE37ECI6EUBZMVHTFP4VRIDZORC3O5I3S6EAWK94LCP5JOK5CS2G9GORWRV1009CY5LOJPP7VFDQ7I1KI4J0CIGM2506LTJ7VSFGVFKR9B6U8Z5IYGYV439GWM57KYYR7TH76I8BFD388D57GV9B23SBHBMWFCDDAGZ0G47JW0R80EC3S78I1G8R8QNNQCIKW2UXQBBLFNF8Q5DB25VLRDPHZ18DS4VOR7LP14442Z6DWLGZW8SKW9POFNSPB1FFI4W0DYD2KD6E1LFNYJ4G1YU8I35SR445ESQOK0UWM9VGYF41EGDALHHHZ5A5GT8IW6AWK5ZRP8GMZ9IE5LG0QBXS9WOI3FX8DDN10B9QCW8HYUUK5ISA4MXZN66103PANK4Y5K3DVJCHX4R201OKBY1RJDS60Z3N4BY9GSUEUQR8H2SC1TKGI4BI7544E7PTPZ7CFES21W6BR0WRBXW3ZPB2CAXJ68J1UN3EZVX6GWAVW2092IETWAI3HNJWW9IM3X2P168HJBMKYDYAAT1GF7P6OZPQOCQV5EN7AT8KHW0KUHINMECGCD5D3KWKNJ7SBKS98V036M8AJDULCY3Y7LEJKMIY3WC9R48HZIZP6SCW27V30PMUMJYTVRM9GH6OZ67AEBB9M3R63XC6GX2488GUV57O6FHYIIL3OJJT71HFGQXEHUWR752IZ13DSQXRLBRUN6M8NAL2W8VQYTS1QH93LTUIKUPEWJ36ACKDX15N74V6JFXQHP59BC1XER84HI352QVA7UYNC86ZK6SZ3J6E26VMJ4VBGRVJW0N3R9EQVVQ1HAZC973REBVD1JJ6OMVAQ3GRZ1MLII7SOCDUZ5MMQOI9F77WVBDLMLNR3KBT6JR0G1KWNFNJL12BCCTGTK499592DVQ1V8H5JNV3CA9TPARTAC5BUER1IXENN9TBNR0LKV8F8K5MCHEORGGGEK9MADVVX0CFNZ0S60JR7SKC8O2RUY06CYL8UFZYMX9U58M1LQJOJBDG9WQGVVTZMAXED0LERVU5MAEOT4FILC8UJNQUTMUO20VSU036AAWEAEDN0SE95BKK355JSMVCFYI8X3NIWIPMLM97HT50VN9QYGPV961N4298T1WEYPATQD6OT38EYD1N8RZLQOBDRI4NYW9IWPROFU2YOBQTH621QHWWT8A7GL12JG2SZ4FADQ0V5OCSHBPI5EOT7J0C35PCQGHD1MIOOD782XILPEARHGSMV4EXX09PDX87XZKCQDOYCAZRP3VL30X9OLDC3YTWS1QIR68BNYW92Q2PVGFZ5CJZ01LG67YLAU775HUDJUT40BDEGFX6WLA11X30DXG95BXW2T8RX0VU8LM0IR7BEUIQN0LG06FXQN6CO9V4W6KFEP0I49IPDQL8BOY4ECWYM58DHN54YV8HFMD140EXE875M32EQ10F5OKSYVS94PV9UR2OREMTU4N8NSUZSGMUF5TP1XCMW60G5MEE3P2LC2X7ZXTQW8V00GYT81HXEP0L5AVIE9R0YZDBFIGO24MUST47A3EV45WG7SGUJKXCDZNURJNDOQ47PTD29BC4QBMCL4KL2K95T1PF57C39GWQGV8ONYH4EKE853S029HCE6BITL8RZIK1X3ENDSFQ2G8WA1YH41YUGVZKB20FJ68ZH3K38O3677L5KS44I10J4LI3JYAISG4IP8B57BO0EX7BHO18UXEN0NMQKK4ZO17SSCAF6TFXCAS6IVYDYAPEB5HN5ZV2KLU4TA0GEEB8Z3LU4KODXZWHABL47B9MF45I0KRY8LRQLBVAXWT0Y82OQFWM66LPSHDFEFPDXRY9FB0D3A8JNE3AWSYCAQ15OZQ8597KOYX6JVJ176QAEUVS6GVO2B3YU69TH83NP5B1FR0A3JC8SMJBUCGDCWI2431B64CNARJDAD442NZMOCPPM44YRJ17SCTVYXFS41A6ADNIBXVJBAPF0UUH350J5IELD7MVGTGAHJC4GARGHBB477QE9CSGAHZWB32S6KF4MLYY3TFH6BBKEL6G5P7B2KTFWXQ3MDKXD7TN03IAABWR7U1PMLWJZBQDV5WA34KPNFRYAV7VHEU0MDY3KC34453KBT3A2AMJTY92CO4F7Q8KDX377KXAV2BG001OXOZ576Y8LE78O14N5YYBM8CUKB5CBRHYTDDTU3QKRMP40C7MQODR92IIKZLA3EW0AXTTRO0O94TCFGG2L42SFN7GU4BJ1YY9IQOGAN4BE63BCR6JMF1N2T23KH3JOCPB4Q7OHRT27GTB7MPDSWRP4U06MPFGR2O4BFUKZGC97521FLJILLTJMG3QYW26QHQOAIZSPFBX1PNIJNJ39G47</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019836</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>G4ZLC87BC72O4ZSWRLJ4QFILWPSB9SDPTH7GC317V9YAPE2TVAQHA7XCP05W1PFDIELRGU00EL8C8TCWTZV9S7H9NY5IB04I6EAWUXYMDTBQ6KQJ3GH68UKJP7LNFPV10N2X4H1CYC44H6RT2CL7R7G805WGT88BK9T61O6VWD14AENUFMLH5BMXBX5N5LQ5BLKFV2MNSO79TU9RP6LLCB4LJDZPDWPNCRB2F7HAPHQWSHNAJ978YBWXXT1947JBRGLYNDCFW083H3T3I08PGFXZN43OXCCY4RSH6PKDQQ8Z3VXRIB9MCLA8ZYQZTQ5CYJVNE0CZAM73MWMYAD5Q41OBQ4BEJQHRBRHXEQO4FD35C4J90923LXD2JWN1OYY76KC96D1GPMBUUQXB0PDFGIBW87588VJBB9YY9YWO6J21HODLNA6OHEHV4TXZH6KCHQKX70XGPAX39AYE1KOGUUO5QKS5QEE93VBY0I6EJJ4AK82NB9GWB0MY2P6AOI59XVOA8XT2HKWSPWYIE6TBMS36RLKDMO3CUQMEZU9VCK5692QBJXIZ3Q5GV3IH1OINBMAXALZU0GOFPNQAWVQA64TRDF50N7O27ZXT3XAXDG4BYUG1SIO0V2I68B5K0J8NZJ866AMJ8G1B2QC2W9LGKIID31LKDGME37Z1EB6T386Z7XM2PFOH4EGJ4PGJCJ8CE3QYI3NKPZPCO5IZMMNB9X1TK61A92T2NYQ0IOQAEDT5TWNOVW8BG7W8CFJYLGY7G36EABL9QHN2RIZZPLYE5EM5JOM4MS126YIX85C3A7YHWV9DWQSENX9JO9PCR5S2B0ULL0EWXBZYROAXN03O60ZRI5CJPGGY3O57M8BCNWGMHJNY9G8U9W8Z55UMHU5JUJTSVRC2DMX94UFR74N377BBKUPKMGCSM5B205QR8U7E4O1CETDPB7QUUJHMQTI9TNKBVPLUXU5BAPFQFUXACRB62MSYDDAQ2FR5GHN642BPS3NOPNXPDYHGE1BI8GVTDRMTSLEJKGMOJPOC41S65QUDDUV7QF6T8LZU8FJI439808FE9HNDXY8GGXK1UPFSIFO59TKVREOLYJ5LSN6B26YP9J8ISH6M2GN725NGVEKS2V1CX062LEYYIJBEYGCIO1LAQSL26BTH70NG5IPSC70YTXLQDOIOZWG0OUREWYEB5QCZ7JYK3IIE3YHYV2UEXESJ94XC0NEVO2DSHFZZQ1O6HGGVOQXRMPI1E0XGRTBSABW8OYRWB1RBVJKPIWMA5RNLKG6BP72ML76GHJJLG4JWJ53GDX4V5KNTAX0C3PJO1KGAHUHV5I42YN7BLK4Q2AAUFF75F4HO7GMRYGO1H3VWFCSTPJWOT00W7BKM6GWGER0JTIVL3TWQ44032J5PYRIN1TT6P49FMGM0FZ3BKCITCAB9RGR0EEX9CU87W7SXOFF0I1ALGQ39YWJOL55TJI43AB51G4NK62N8MRISYOOWENTP6XPNG5VLJ0DJNWJ14OL6YWRSYY570SEABFROKIVDN37CJ277UR8Z70J5D87LK2R0O06UKO4T038O4PHI7XCS6FW54CAL4U2B7002ECON19MZX1AFASQ34UK15OIOG2UAHN0QX55PWZ67MNU8P8KWCZTJFKBXAML1HQGOMYLNOZHKN7UD6NLP8271D9PPSMSTMZNIUXERLOAD5SVCU5ZCO3RELQ4X26XMZ37VB8NCBO7XITUJDO5BETBPK0Q9Z3M31R85MADSM7DTY9AQVMCLQ35QHAEXR9WIY0ZYVCFK0SM9RGQXGJHU09AHMDABA3CFW9GB0167QOWD8SLT1D3320JA2H3LHK376DSBP2V19WBV602KGYSSGGEV06HJZLO2U7GTBS3DZAPO9BTGU62TYCYDJCFWBCVMUGDDTGYNG6V42X4BW7CEV0R6E79TV131XNH1606ERE9AXSOTJYJ67V2ASL1HHUFB8NLUFH4MLMBMY7C6VL9DLD0J3DO6X63E65JWU0I9F9LEASORTYTJZALGIK13Z5DV6IZ75Z2CRJQ6HM9TGS30MIU31QPQ2VL6P90OEDOG82F1D84CE8EA8FCSVMUMVAVFQWO1RS50FMJ4O9KCKI8JXQWKVG1TRAASFM3J0XA9E335NF5EYF8OKX1BR5506M8PL1CFVJ0NMNGFJX3ZHLVGUL8TU0F69Z4RK4JL16CB2KGV8VVJ28G9NMJQWZRBAVDKTRSFDFESYJ9DYGYIL9BL10KIMFRPASZ4E12JP4772KJZ7HRLLQWZ8AKJPBIF36JUQQFON1KR4IDSVVXK0DHNF4KYYI3OEVF7IWLDMIFHO2BI0QJZ9SB0JJ1AGL3RO3IPJNL7811X9BZBXMSQ4TU05E5B6E2B9T9ZZ5XK1W9AKD3NHTDFNG6QEL736W41JJUVPT6PLZOUFCB1661FD5OTQON6LKBRBZ893I33BX38MBFT017YT6M5U9KO5F3L5IHYZ0OTWYL49U97IMM9KFR3Y2OVV4AMOTNEEIHBWOLR7CYJS2NZ0EJR1JPN4IDIHUILMX1NO0NZMB9NIKPP15GM9UB70IFSRGOQQGX2QH4ERCDR9QD8EXX3E1E0BNE9A29QMU839GMDAMCULSQKZUHTELVB78RP4EKNZK824XSQGKI4SD6J35TJF0XK7SJMKZOS2C48CGJX3D3WVI1K9SR0EU8TNDI66T8OPWEJL6ALB39Q4AFVENQ1X7FP7RIM2E62N3QJV3ONSSP28AWTHFH40DCJ7M5JP2205UBO8W4P531B8YQJEDNPMWND227Z1Z0JZJXCJENU3QTBH1UDLL2XK8GJIBH4VNXU6E3TF2THZ4J8F6DSK86IBMYID091OPISOTIB18U7FOJPITQ6H70EWDCKE54K2TFC76ZEBINZV7E88SW8W9GQU18XKTBN2KAW5F1DI7MZ108Q29LX5GVL5D5F4DCLHGJWO4W80XJFBXSGOWU2Y8Y8BKLHDA9VY</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019869</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/EBT Data Segment/WICProductData</code></td><td><code>KT48UYTPHK2DWA3N8U9Q50K6J2T3MFH3EMLOSTBFAV0FK1Q4X4IVNXFVEVO8ZAEMIANQ6BTM2HV13RJCWQG8HNO7D0GM2Q5KB2IOHRZ7BJTZ3FH9XRLD9LHWXZ9CTYSUBAH2GW6E11KJ3N8GI10XFH8LKEBAH2C3AX1NAWO2FSQXEZTRFJEZ1OE8MLD827NJL4R5QM2GJL2XNX8PG0L3XDNXAMJWDBSGOGVJTOD97QCDCIHWEUQ6404U2BXIBPYYULQA8I3BCBJ8VXNWPS01811M6QEJ66AV5KAKYOUHNTM49EQYXASNRKI8CDB4GOHHL7EPY1OVBJDBOEGX2Q8KVXUXKCYDCZU1QS6DDWYPTSI8UCBCGXUSNOFNQTIFEX5A56STDH2XVQVVW3U6DJ0TVZRGA0J4Y8TJ6C855Y5G70JB9BGZXQKPO0XHMKV7K7IJBQBHA8BDN3OTX298PPBE2540MAE5PDO7HAFV4V7JX125BKSM48GJVZHYWSG58KAG90SKPHD1XO6C0U35RPU0G0CAMA5QKZCW5LDI06CDF1LOCPU4UFWJ5324RL8PGB2SIF9PUJZM7NRBWEHONG2306W2WJRIRQDNBP2NBDH51V3MD0OXJ9C1OFSTMYTRLIUEZAX8CPVW7P4KREQLFN1Y6Q0XS5636CG37M18VYT0ESG60IGRSL46VSCC79RIE9UB467XFBQ2JY79CMNZN3TFPKAY5VNN4NX1IBWNXRN233RKU8ZFWPTOU116UJNB2IJ0CWLOR1CRO7TJKXET4BU2GHYUS9514AGG8FKVERYKHY9QTRSA3KLCA1BEJSWBAL6KX80D8KLCH1CMUNMSBKHX0VNMVKQ2Q9ZPTPJZ55DBAG4YX4SC9E1QG8ZI6WDL5NFY0VBPHEKWHQZ1GPLQFLOHR27MFDAE1CQ5LAPOC1EQQI3DU9G0I2ZFX56NZAXHCEBH55NK8VOW05OJBBQYNXZY3J21DJXA1HXNLJ07Y2H4YK1S081PTA9M5DIWKUQY5BXH19I727G9R94RNUVW90KQ2QPQVM8ZRJ13R6AVBNZ368OTDOIXM32K036NB7HU59WDPLTW139DDTE63VYHNXIVWU7UPHD3OAZGA5A48Z6861I7FP6EKFQBRE4E5V86ZD614TR504GTCDSBELF7SC8ZUF84SCWSC5ORQQZ54HM2TYQ01K83CASOXQBNOXCS3YK4P7W5FBF34LYCVSXZXXRK76VMVP8UWA3MA6AO3MS97W1W6MLIB7XHEISJTH2AZIBV3VH2QFC51HVX33ZF6ZVA7ZPFEL3EGLY7U8USP4D4QA901ZT2XU8WF7C3ZI0L376O366ERP13VMBB2CB6AX4HS3BOOSDJF6R2MBLLPESJOPLNIE5QW2M4TMY9ZJVKM6NZ5MSGWOO1QT16WX45KR8GEURAK1ZPUHRBIQXXVTW6N32JOAN5N0N1UVJCK9BIN347DQTRSEYRUOWHRNJGSYCM2JFY6T5RDB52B4CLK93XJQPXPYLX2TB1G9RD6AGH4E3GXIMSKFMLCRN8UK672PIYVJNEZYRIGKPK6FSHSG5A08PNQSGOTA61QCH0E84E26105PY1TGBSJLNCW7U0WKC3BZM0SOYM8UDZOWMKW9CZ6Y3HBZEBM5Y55M9FQIF4JIMFV2X9BZLA5HUCZZZDN8OUDI56KXT7OZEIXGR19XXQ9PEZ9AONYCI3B68VSNF8LHDQ5FCE80SWZ72MVEONWOSG420JMCIJQ645MSO1SDKTX7CYX0V3FVOHQZWI5CRKKXF7I6K38ELHFBEWG8N9SA037YGFMF31MFZ4QZEQ8WO96RGEE1DX53S2JEL42QZI26QQMJ0BURQ9CBX3BJJTLPY9WO2H7CTKRASIG3TMXM3GYI7UMOOJKLVM00WDRG0QPL2KKH17A1G1ICUXB3B19OVEJ9I5S63ABIAKX6KLN0DVAHN5MXXXJNRHCW35D70DJAU67CS278KWWGSQSFIWQUPTYVEMWMAFND474LS7X93QD5T147ZTVDB1UFBGF1T8SVA3RDHFNQ8O86Y6TE084233EBAU4IPVIRVD9VAT3CVPDI7OPHHD7D4XZB8Y2HJZ19A9RHAA2FL9V3Z7LA7D373UP9WZF3VFZDEGR5W4AMZF663U3HIVU5XHY45019EVFD06617NPRUS8N28A6R8KWZ790MD20O08KDHBB7R3PDTKFNBPXNP6U8QTM5BVAK02VHT8EB2XIR6Y977M7V4L8MYFEH8THVZ6WJOHKI28OBVMBPOJXHLGHWE5JW4RM26X95QTPU6T5BLGNJ17N8MD7R30MT8QZB2NSDKXSBT9P6C2HJEVSGT7W4A9VN766NHYKHMHUIEUZSX49CFXWMUMS8TURAGVP8IE37QI28TUJ1JWMF6LHW48TE4GOWVOYZO7528WA3GHMVWJFFYFLLPYC8Q46XTZ3S196S9ZP1B0BCVMGZV8HT6VCPD5RQYI0EQD81G3DMF7P9ZTIZWD5MAEK5T6IJYA50VKDXR5GSPNN2RNUQYF725LHL10E90LVFT9B766DMU2OYCKMXXB1TDA27EL3Y6MHTKXJMYLF8FEE4HEJ8VT0JZO1TZO66HFN2SKQ9CKA9H1G1518ZN8TOJ18ASRUX6NQEP0EF2ZDIUENH5GUJU1T0OP96RR65PF30NKTDQ9XGU60W6H8EE7J1S73ZG3VLOJXAMIXN11E8UFSOK10501QFSRPW250TJ2PPEZA3YKBWCOW1DJV07LKH2MDN2B9TDCU9HH4YCIPTC2SVRGMCC746WLVEGEUQUVJY4ULUUVIW6TMJJLCE8NHEUSCLJUTSBDNXSSEK7YZJN96TYC9II9S9ABESMY838ZUJKARSVP5M06FAGPG1C5K68E3CYY8QBSRCSVNP87CDYGKDZLEKO2Q3VFN0DRVFMTS9R3MFQGGWFZ5Q8C91L8HFFIS90FT2TB8323E54Y716XN70Q1S5I8DJFGYBEERWX</code></td><td>a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements</td><td>1</td><td>TC-019903</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019815**<br>**Test case IDs:** TC-019815, TC-019853, TC-019887, TC-019921<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019815** (BR71_TS1_TC27) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-019853 (BR71_TS2_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019887 (BR71_TS3_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-019921 (BR71_TS4_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-019815** (BR71_TS1_TC27) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019815.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019815.json>))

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
      "AccountNumber": "495623957941516042408080",
      "CardDiscretionaryBlockData": "249796619898421996298274509433885493000843212639121",
      "EncryptedPINBlockData": "8675572F6404825F632F40C4BB4C55DE8C08",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "198151",
      "ApprovalNumber": "5VBKFS",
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
          "VariableInformation": "1389"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-019815.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019815.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>4</td><td>TC-019815, TC-019853, TC-019887, TC-019921</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019905**<br>**Test case IDs:** TC-019905<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019905** (BR71_TS4_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-019905** (BR71_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019905.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019905.json>))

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
      "AccountNumber": "194751092567602718326617",
      "CardDiscretionaryBlockData": "736856414101549564512241038294796264842480696562895",
      "EncryptedPINBlockData": "ADDFE20E572A8ABEBCCE89887F85ABE16C01",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199051",
      "ApprovalNumber": "LZDOM7",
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
      "TokenPANSuffix": "9767",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-019905.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019905.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-019905</td></tr></tbody></table>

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

**5 test cases · 0 test data files** (5 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>**Example:** **TC-019816**<br>**Test case IDs:** TC-019816..TC-019820<br>

<details><summary>All 5 test cases (ID - name)</summary>

• **TC-019816** (BR71_TS1_TC28) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019817 (BR71_TS1_TC29) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019818 (BR71_TS1_TC30) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019819 (BR71_TS1_TC31) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019820 (BR71_TS1_TC32) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
<td align="left" valign="top">

**Worked example - TC-019816** (BR71_TS1_TC28) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-019816.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019816.json>))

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
      "AccountNumber": "737512219660691411770833",
      "CardDiscretionaryBlockData": "565324242748807853732806030374836806330967449940084",
      "EncryptedPINBlockData": "7D4B931C05C7017B27D980500FCA385678E5",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "198161",
      "ApprovalNumber": "5VBKFS",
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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 5 occurrences of D-PRG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019817</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>6</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019816</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019820</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019818</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for EBT processing</td><td>1</td><td>TC-019819</td></tr></tbody></table>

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

**55 test cases · 63 test data files** (49 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 41 · `requires_review` 55<br>**Example:** **TC-019922**<br>**Test case IDs:** TC-019800, TC-019802, TC-019808, TC-019816..TC-019820, TC-019838, TC-019840, TC-019846, TC-019872, TC-019874, TC-019880, TC-019906, TC-019908, TC-019914, TC-019922..TC-019926, TC-019928..TC-019948, TC-019950..TC-019961<br>

<details><summary>All 55 test cases (ID - name)</summary>

• TC-019800 (BR71_TS1_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-019802 (BR71_TS1_TC17) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-019808 (BR71_TS1_TC23) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-019816 (BR71_TS1_TC28) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-019817 (BR71_TS1_TC29) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019818 (BR71_TS1_TC30) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-019819 (BR71_TS1_TC31) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-019820 (BR71_TS1_TC32) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-019838 (BR71_TS2_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019840 (BR71_TS2_TC14) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019846 (BR71_TS2_TC20) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019872 (BR71_TS3_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019874 (BR71_TS3_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019880 (BR71_TS3_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019906 (BR71_TS4_TC13) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-019908 (BR71_TS4_TC15) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-019914 (BR71_TS4_TC21) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-019922** (BR71_TS5_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-019923 (BR71_TS5_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074]<br>• TC-019924 (BR71_TS5_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019925 (BR71_TS5_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019926 (BR71_TS5_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019928 (BR71_TS6_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019929 (BR71_TS6_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019930 (BR71_TS6_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019931 (BR71_TS6_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019932 (BR71_TS6_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019933 (BR71_TS6_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019934 (BR71_TS7_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019935 (BR71_TS7_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019936 (BR71_TS7_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019937 (BR71_TS7_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019938 (BR71_TS7_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019939 (BR71_TS7_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019940 (BR71_TS8_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-019941 (BR71_TS8_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm)<br>• TC-019942 (BR71_TS8_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019943 (BR71_TS8_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019944 (BR71_TS8_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019945 (BR71_TS8_TC7) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-019946 (BR71_TS9_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-019947 (BR71_TS9_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074]<br>• TC-019948 (BR71_TS9_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-019950 (BR71_TS10_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-019951 (BR71_TS10_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019952 (BR71_TS10_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019953 (BR71_TS10_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019954 (BR71_TS11_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm)<br>• TC-019955 (BR71_TS11_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019956 (BR71_TS11_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019957 (BR71_TS11_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-019958 (BR71_TS12_TC1) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-019959 (BR71_TS12_TC2) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm)<br>• TC-019960 (BR71_TS12_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019961 (BR71_TS12_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-019922** (BR71_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019922.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019922.json>))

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
      "AccountNumber": "766454191442626463195432",
      "CardDiscretionaryBlockData": "108170728241481527914177619754462912777336812711026",
      "EncryptedPINBlockData": "A1A0152E7EF4A7DBDD83E157FE4509AEFDE7",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199221",
      "ApprovalNumber": "7SUNQ4",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (7 (Merchandise return))<br><br>**Check by hand:** [TD-TC-019922.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019922.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 63 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>63</td><td>TC-019800 (step 2), TC-019802 (step 2), TC-019808 (step 2), TC-019816, TC-019817, TC-019818, TC-019819, TC-019820, TC-019838 (step 2), TC-019840 (step 2), TC-019846 (step 2), TC-019872 (step 2), TC-019874 (step 2), TC-019880 (step 2), TC-019906 (step 2), TC-019908 (step 2), TC-019914 (step 2), TC-019922, TC-019923, TC-019924, TC-019924 (step 2), TC-019925, TC-019925 (step 2), TC-019926, TC-019928, TC-019929, TC-019930, TC-019930 (step 2), TC-019931, TC-019931 (step 2), TC-019932, TC-019933, TC-019934, TC-019935, TC-019936, TC-019936 (step 2), TC-019937, TC-019937 (step 2), TC-019938, TC-019939, TC-019940, TC-019941, TC-019942, TC-019942 (step 2), TC-019943, TC-019943 (step 2), TC-019944, TC-019945, TC-019946, TC-019947, TC-019948, TC-019950, TC-019951, TC-019952, TC-019953, TC-019954, TC-019955, TC-019956, TC-019957, TC-019958, TC-019959, TC-019960, TC-019961</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4 · `requires_review` 4<br>**Example:** **TC-019787**<br>**Test case IDs:** TC-019787, TC-019828, TC-019861, TC-019895<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019787** (BR71_TS1_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-019828 (BR71_TS2_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019861 (BR71_TS3_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-019895 (BR71_TS4_TC6) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-019787** (BR71_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019787.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019787.json>))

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
      "AccountNumber": "495623957941516042408080",
      "CardDiscretionaryBlockData": "249796619898421996298274509433885493000843212639121",
      "EncryptedPINBlockData": "8675572F6404825F632F40C4BB4C55DE8C08",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "197871",
      "ApprovalNumber": "5VBKFS",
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
          "VariableInformation": "43457132"  // ❌ ACTUAL "43457132" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `43457132` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '43457132' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-019787.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019787.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>40021296</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019828</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>43457132</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019787</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>58548415</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019895</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>75567189</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-019861</td></tr></tbody></table>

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

**4 test cases · 4 test data files** (4 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 1 · `requires_review` 4<br>**Example:** **TC-019813**<br>**Test case IDs:** TC-019813, TC-019851, TC-019885, TC-019919<br>

<details><summary>All 4 test cases (ID - name)</summary>

• **TC-019813** (BR71_TS1_TC26) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-019851 (BR71_TS2_TC24) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019885 (BR71_TS3_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-019919 (BR71_TS4_TC25) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-019813** (BR71_TS1_TC26) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019813.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019813.json>))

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
      "AccountNumber": "495623957941516042408080",
      "CardDiscretionaryBlockData": "249796619898421996298274509433885493000843212639121",
      "EncryptedPINBlockData": "8675572F6404825F632F40C4BB4C55DE8C08",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "198131",
      "ApprovalNumber": "5VBKFS",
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

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-019813.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019813.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 4 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>4</td><td>TC-019813, TC-019851, TC-019885, TC-019919</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-019905**<br>**Test case IDs:** TC-019905<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-019905** (BR71_TS4_TC12) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-019905** (BR71_TS4_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-019905.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019905.json>))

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
      "AccountNumber": "194751092567602718326617",
      "CardDiscretionaryBlockData": "736856414101549564512241038294796264842480696562895",
      "EncryptedPINBlockData": "ADDFE20E572A8ABEBCCE89887F85ABE16C01",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199051",
      "ApprovalNumber": "LZDOM7",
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
      "TokenPANSuffix": "9767",  // ❌ ACTUAL "9767" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `9767` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-019905.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019905.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>9767</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-019905</td></tr></tbody></table>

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

**8 test cases · 0 test data files** (8 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 5 · `requires_review` 8<br>**Example:** **TC-019924**<br>**Test case IDs:** TC-019924..TC-019925, TC-019930..TC-019931, TC-019936..TC-019937, TC-019942..TC-019943<br>

<details><summary>All 8 test cases (ID - name)</summary>

• **TC-019924** (BR71_TS5_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-019925 (BR71_TS5_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-019930 (BR71_TS6_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019931 (BR71_TS6_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019936 (BR71_TS7_TC3) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019937 (BR71_TS7_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-019942 (BR71_TS8_TC4) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-019943 (BR71_TS8_TC5) - BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-019924** (BR71_TS5_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-019924.step1.return.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019924.step1.return.json>))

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
      "AccountNumber": "682507319837622795090360",
      "CardDiscretionaryBlockData": "125337186184107230311258809690416419874395354138722",
      "EncryptedPINBlockData": "68A53A30DD7EFA37EBD805633A0554663778",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199241",
      "ApprovalNumber": "WKU7UL",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-019924.step2.void-return.json](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_data/TD-TC-019924.step2.void-return.json>))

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
      "AccountNumber": "682507319837622795090360",
      "CardDiscretionaryBlockData": "125337186184107230311258809690416419874395354138722",
      "EncryptedPINBlockData": "7C6CE7E27CFBFF6E731F062DA9C02AAD17D3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "199241",
      "ApprovalNumber": "2KQ3DA",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/northeast_coalition_of_states_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 8 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>8</td><td>TC-019924 (step 2), TC-019925 (step 2), TC-019930 (step 2), TC-019931 (step 2), TC-019936 (step 2), TC-019937 (step 2), TC-019942 (step 2), TC-019943 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011641Z` · 2026-12-13 01:16 UTC
