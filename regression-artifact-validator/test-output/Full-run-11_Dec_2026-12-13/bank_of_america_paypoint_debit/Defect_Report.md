# Full-run-11_Dec - bank_of_america_paypoint_debit (BR42 BUYPASS ATL105 Bank of America PayPoint Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/bank_of_america_paypoint_debit](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit>) - BR `bank_of_america_paypoint_debit` (BR42 BUYPASS ATL105 Bank of America PayPoint Debit, build `full-atl105-bcb591a66c`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

183 TCs (162 positive / 21 negative; 87 multi-step) · 306 test data files · 87 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 183; **status_reasons:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180 (of 183 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 183 of these test cases (status_reasons: `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180).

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

Rules on 100%: 306/306 test data files and 183/183 test cases evaluated by 112 rules; AI review: 20/20 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**8 defects** (7 test data · 1 test design · 0 BR / scenario) in 183 test cases and 306 test data files; High 4 · Medium 3 · Low 1. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>183</td><td>279</td></tr>
<tr><td>2</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>91</td><td>94</td></tr>
<tr><td>3</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>27</td><td>27</td></tr>
<tr><td>4</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>3</td><td>3</td></tr>
<tr><td>5</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>99</td><td>111</td></tr>
<tr><td>6</td><td><code>D-LIF-008</code> Follow-up POS entry mode does not persist from the original transaction</td><td>Test data defect</td><td>Medium</td><td>10</td><td>11</td></tr>
<tr><td>7</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>3</td><td>3</td></tr>
<tr><td>8</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>6</td><td>0</td></tr>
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

**183 test cases · 279 test data files** (162 positive / 21 negative)<br>**DEV status of these test cases:** `pending_sme` 183 · `needs_client_input` 128 · `requires_review` 180<br>**Example:** **TC-013820**<br>**Test case IDs:** TC-013820..TC-013822, TC-013824..TC-013828, TC-013830..TC-013831, TC-013838..TC-013856, TC-013859, TC-013861..TC-013867, TC-013869..TC-013873, TC-013875..TC-013876, TC-013883..TC-013898, TC-013900..TC-013901, TC-013903..TC-013906, TC-013908..TC-013912, TC-013914..TC-013915, TC-013922..TC-013938, TC-013940..TC-013941, TC-013943..TC-013960, TC-013962..TC-014003, TC-014005..TC-014022, TC-014024..TC-014034, TC-014036..TC-014037<br>

<details><summary>All 183 test cases (ID - name)</summary>

• **TC-013820** (BR42_TS1_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-013821 (BR42_TS1_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013822 (BR42_TS1_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013824 (BR42_TS1_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-013825 (BR42_TS1_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013826 (BR42_TS1_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013827 (BR42_TS1_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013828 (BR42_TS1_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-013830 (BR42_TS1_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013831 (BR42_TS1_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-013838 (BR42_TS1_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-013839 (BR42_TS1_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013840 (BR42_TS1_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-013841 (BR42_TS1_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-013842 (BR42_TS1_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-013843 (BR42_TS1_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-013844 (BR42_TS1_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-013845 (BR42_TS1_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-013846 (BR42_TS1_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-013847 (BR42_TS1_TC20) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013848 (BR42_TS1_TC21) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013849 (BR42_TS1_TC22) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013850 (BR42_TS1_TC23) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013851 (BR42_TS1_TC24) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013852 (BR42_TS1_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013853 (BR42_TS1_TC26) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013854 (BR42_TS1_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013855 (BR42_TS1_TC28) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013856 (BR42_TS1_TC29) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013859 (BR42_TS1_TC30) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013861 (BR42_TS1_TC31) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013862 (BR42_TS1_TC32) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-013863 (BR42_TS1_TC33) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-013864 (BR42_TS1_TC34) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-013865 (BR42_TS2_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013866 (BR42_TS2_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013867 (BR42_TS2_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013869 (BR42_TS2_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013870 (BR42_TS2_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013871 (BR42_TS2_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013872 (BR42_TS2_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013873 (BR42_TS2_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013875 (BR42_TS2_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013876 (BR42_TS2_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013883 (BR42_TS2_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013884 (BR42_TS2_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013885 (BR42_TS2_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013886 (BR42_TS2_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013887 (BR42_TS2_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013888 (BR42_TS2_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013889 (BR42_TS2_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013890 (BR42_TS2_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013891 (BR42_TS2_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013892 (BR42_TS2_TC20) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013893 (BR42_TS2_TC21) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013894 (BR42_TS2_TC22) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013895 (BR42_TS2_TC23) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013896 (BR42_TS2_TC24) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013897 (BR42_TS2_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013898 (BR42_TS2_TC26) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013900 (BR42_TS2_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013901 (BR42_TS2_TC28) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013903 (BR42_TS2_TC29) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013904 (BR42_TS3_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013905 (BR42_TS3_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013906 (BR42_TS3_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013908 (BR42_TS3_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013909 (BR42_TS3_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013910 (BR42_TS3_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013911 (BR42_TS3_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013912 (BR42_TS3_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013914 (BR42_TS3_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013915 (BR42_TS3_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013922 (BR42_TS3_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013923 (BR42_TS3_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013924 (BR42_TS3_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013925 (BR42_TS3_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-013926 (BR42_TS3_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013927 (BR42_TS3_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013928 (BR42_TS3_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013929 (BR42_TS3_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013930 (BR42_TS3_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013931 (BR42_TS3_TC20) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013932 (BR42_TS3_TC21) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013933 (BR42_TS3_TC22) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013934 (BR42_TS3_TC23) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013935 (BR42_TS3_TC24) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013936 (BR42_TS3_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013937 (BR42_TS3_TC26) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013938 (BR42_TS3_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013940 (BR42_TS3_TC28) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013941 (BR42_TS3_TC29) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013943 (BR42_TS3_TC30) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013944 (BR42_TS4_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-013945 (BR42_TS4_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013946 (BR42_TS4_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013947 (BR42_TS4_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-013948 (BR42_TS4_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-013949 (BR42_TS4_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-013950 (BR42_TS4_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013951 (BR42_TS4_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013952 (BR42_TS4_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-013953 (BR42_TS4_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-013954 (BR42_TS4_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013955 (BR42_TS4_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013956 (BR42_TS4_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013957 (BR42_TS4_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013958 (BR42_TS4_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013959 (BR42_TS4_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013960 (BR42_TS4_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013962 (BR42_TS5_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013963 (BR42_TS5_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013964 (BR42_TS5_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013965 (BR42_TS5_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013966 (BR42_TS5_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013967 (BR42_TS5_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013968 (BR42_TS5_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013969 (BR42_TS5_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013970 (BR42_TS5_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013971 (BR42_TS5_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013972 (BR42_TS5_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013973 (BR42_TS5_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013974 (BR42_TS5_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013975 (BR42_TS5_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013976 (BR42_TS5_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013977 (BR42_TS5_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013978 (BR42_TS5_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013979 (BR42_TS5_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013980 (BR42_TS6_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013981 (BR42_TS6_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013982 (BR42_TS6_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013983 (BR42_TS6_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013984 (BR42_TS6_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013985 (BR42_TS6_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013986 (BR42_TS6_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013987 (BR42_TS6_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013988 (BR42_TS6_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013989 (BR42_TS6_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013990 (BR42_TS6_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013991 (BR42_TS6_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013992 (BR42_TS6_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013993 (BR42_TS6_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013994 (BR42_TS6_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013995 (BR42_TS6_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013996 (BR42_TS6_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013997 (BR42_TS6_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013998 (BR42_TS7_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-013999 (BR42_TS7_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-014000 (BR42_TS7_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-014001 (BR42_TS7_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014002 (BR42_TS7_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014003 (BR42_TS7_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014005 (BR42_TS8_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014006 (BR42_TS8_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014007 (BR42_TS8_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014008 (BR42_TS8_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014009 (BR42_TS8_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014010 (BR42_TS8_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014011 (BR42_TS8_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014012 (BR42_TS9_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014013 (BR42_TS9_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014014 (BR42_TS9_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014015 (BR42_TS9_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014016 (BR42_TS9_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014017 (BR42_TS9_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014018 (BR42_TS9_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014019 (BR42_TS10_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-014020 (BR42_TS10_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-014021 (BR42_TS10_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-014022 (BR42_TS10_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014024 (BR42_TS11_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-014025 (BR42_TS11_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014026 (BR42_TS11_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014027 (BR42_TS11_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014028 (BR42_TS11_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014029 (BR42_TS12_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-014030 (BR42_TS12_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014031 (BR42_TS12_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014032 (BR42_TS12_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014033 (BR42_TS12_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014034 (BR42_TS6_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Prompt Code sent empty → declined (support to confirm)<br>• TC-014036 (BR42_TS4_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined<br>• TC-014037 (BR42_TS4_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-013820** (BR42_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-013820.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013820.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "587721848276655922227828",
      "CardDiscretionaryBlockData": "317490890815081162693434470071291440638583856800210",
      "EncryptedPINBlockData": "99FC08FAA216C2E2CF0A9FDDF51A8BC2E6F4",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "138201",
      "ApprovalNumber": "1VC3WL",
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

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-013820.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013820.json>) → `/Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 279 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>132</code></td><td>150</td><td>1</td><td>TC-014037</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>141</code></td><td>159</td><td>1</td><td>TC-014034</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>146</code></td><td>164</td><td>1</td><td>TC-014036</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>6</td><td>TC-013849 (step 2), TC-013891 (step 2), TC-013931 (step 2), TC-013955 (step 2), TC-013973 (step 2), TC-013991 (step 2)</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>162</code></td><td>180</td><td>14</td><td>TC-014019, TC-014020, TC-014021, TC-014022, TC-014024, TC-014025, TC-014026, TC-014027, TC-014028, TC-014029, TC-014030, TC-014031, TC-014032, TC-014033</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>164</code></td><td>182</td><td>9</td><td>TC-013847 (step 2), TC-013848 (step 2), TC-013889 (step 2), TC-013890 (step 2), TC-013929 (step 2), TC-013930 (step 2), TC-013954 (step 2), TC-013972 (step 2), TC-013990 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>247</td><td>TC-013820, TC-013821, TC-013822, TC-013824, TC-013825, TC-013826, TC-013827, TC-013828, TC-013830, TC-013831, TC-013838, TC-013839, TC-013840, TC-013841, TC-013842, TC-013843, TC-013844, TC-013845, TC-013845 (step 2), TC-013846, TC-013846 (step 2), TC-013847, TC-013848, TC-013849, TC-013850, TC-013850 (step 2), TC-013850 (step 3), TC-013851, TC-013851 (step 2), TC-013851 (step 3), TC-013852, TC-013852 (step 2), TC-013853, TC-013853 (step 2), TC-013853 (step 3), TC-013853 (step 4), TC-013854, TC-013854 (step 2), TC-013855, TC-013855 (step 2), TC-013856, TC-013859, TC-013861, TC-013862, TC-013863, TC-013864, TC-013865, TC-013866, TC-013867, TC-013869, TC-013870, TC-013871, TC-013872, TC-013873, TC-013875, TC-013876, TC-013883, TC-013884, TC-013885, TC-013886, TC-013887, TC-013887 (step 2), TC-013888, TC-013888 (step 2), TC-013889, TC-013890, TC-013891, TC-013892, TC-013892 (step 2), TC-013892 (step 3), TC-013893, TC-013893 (step 2), TC-013893 (step 3), TC-013894, TC-013894 (step 2), TC-013895, TC-013895 (step 2), TC-013895 (step 3), TC-013895 (step 4), TC-013896, TC-013896 (step 2), TC-013897, TC-013897 (step 2), TC-013898, TC-013900, TC-013901, TC-013903, TC-013904, TC-013905, TC-013906, TC-013908, TC-013909, TC-013910, TC-013911, TC-013912, TC-013914, TC-013915, TC-013922, TC-013923, TC-013924, TC-013925, TC-013926, TC-013927, TC-013927 (step 2), TC-013928, TC-013928 (step 2), TC-013929, TC-013930, TC-013931, TC-013932, TC-013932 (step 2), TC-013932 (step 3), TC-013933, TC-013933 (step 2), TC-013933 (step 3), TC-013934, TC-013934 (step 2), TC-013935, TC-013935 (step 2), TC-013935 (step 3), TC-013935 (step 4), TC-013936, TC-013936 (step 2), TC-013937, TC-013937 (step 2), TC-013938, TC-013940, TC-013941, TC-013943, TC-013944, TC-013945, TC-013946, TC-013947, TC-013948, TC-013948 (step 2), TC-013949, TC-013949 (step 2), TC-013950, TC-013950 (step 2), TC-013950 (step 3), TC-013951, TC-013951 (step 2), TC-013951 (step 3), TC-013952, TC-013952 (step 2), TC-013953, TC-013953 (step 2), TC-013954, TC-013955, TC-013956, TC-013956 (step 2), TC-013956 (step 3), TC-013957, TC-013957 (step 2), TC-013958, TC-013958 (step 2), TC-013959, TC-013960, TC-013960 (step 2), TC-013962, TC-013963, TC-013964, TC-013965, TC-013966, TC-013966 (step 2), TC-013967, TC-013967 (step 2), TC-013968, TC-013968 (step 2), TC-013968 (step 3), TC-013969, TC-013969 (step 2), TC-013969 (step 3), TC-013970, TC-013970 (step 2), TC-013971, TC-013971 (step 2), TC-013972, TC-013973, TC-013974, TC-013974 (step 2), TC-013974 (step 3), TC-013975, TC-013975 (step 2), TC-013976, TC-013976 (step 2), TC-013977, TC-013978, TC-013978 (step 2), TC-013979, TC-013980, TC-013981, TC-013982, TC-013983, TC-013984, TC-013984 (step 2), TC-013985, TC-013985 (step 2), TC-013986, TC-013986 (step 2), TC-013986 (step 3), TC-013987, TC-013987 (step 2), TC-013987 (step 3), TC-013988, TC-013988 (step 2), TC-013989, TC-013989 (step 2), TC-013990, TC-013991, TC-013992, TC-013992 (step 2), TC-013992 (step 3), TC-013993, TC-013993 (step 2), TC-013994, TC-013994 (step 2), TC-013995, TC-013996, TC-013996 (step 2), TC-013997, TC-013998, TC-013999, TC-014000, TC-014001, TC-014001 (step 2), TC-014002, TC-014002 (step 2), TC-014003, TC-014005, TC-014006, TC-014007, TC-014008, TC-014008 (step 2), TC-014009, TC-014009 (step 2), TC-014010, TC-014011, TC-014012, TC-014013, TC-014014, TC-014015, TC-014015 (step 2), TC-014016, TC-014016 (step 2), TC-014017, TC-014018</td></tr></tbody></table>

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

**91 test cases · 94 test data files** (85 positive / 6 negative)<br>**DEV status of these test cases:** `pending_sme` 91 · `needs_client_input` 60 · `requires_review` 91<br>**Example:** **TC-013820**<br>**Test case IDs:** TC-013820..TC-013822, TC-013824..TC-013828, TC-013830..TC-013831, TC-013838..TC-013856, TC-013859, TC-013861..TC-013862, TC-013865..TC-013867, TC-013869..TC-013873, TC-013875..TC-013876, TC-013883..TC-013898, TC-013900..TC-013901, TC-013903..TC-013906, TC-013908..TC-013912, TC-013914..TC-013915, TC-013922..TC-013938, TC-013940..TC-013941, TC-013943<br>

<details><summary>All 91 test cases (ID - name)</summary>

• **TC-013820** (BR42_TS1_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-013821 (BR42_TS1_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012]<br>• TC-013822 (BR42_TS1_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013]<br>• TC-013824 (BR42_TS1_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-013825 (BR42_TS1_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved<br>• TC-013826 (BR42_TS1_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved<br>• TC-013827 (BR42_TS1_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-013828 (BR42_TS1_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-013830 (BR42_TS1_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013831 (BR42_TS1_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-013838 (BR42_TS1_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-013839 (BR42_TS1_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-013840 (BR42_TS1_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-013841 (BR42_TS1_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-013842 (BR42_TS1_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-013843 (BR42_TS1_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm)<br>• TC-013844 (BR42_TS1_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved<br>• TC-013845 (BR42_TS1_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-013846 (BR42_TS1_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-013847 (BR42_TS1_TC20) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013848 (BR42_TS1_TC21) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-013849 (BR42_TS1_TC22) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-013850 (BR42_TS1_TC23) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013851 (BR42_TS1_TC24) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-013852 (BR42_TS1_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-013853 (BR42_TS1_TC26) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-013854 (BR42_TS1_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013855 (BR42_TS1_TC28) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013856 (BR42_TS1_TC29) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013859 (BR42_TS1_TC30) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-013861 (BR42_TS1_TC31) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013862 (BR42_TS1_TC32) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-013865 (BR42_TS2_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013866 (BR42_TS2_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013867 (BR42_TS2_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013869 (BR42_TS2_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013870 (BR42_TS2_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013871 (BR42_TS2_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013872 (BR42_TS2_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013873 (BR42_TS2_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013875 (BR42_TS2_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013876 (BR42_TS2_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013883 (BR42_TS2_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013884 (BR42_TS2_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013885 (BR42_TS2_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013886 (BR42_TS2_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013887 (BR42_TS2_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013888 (BR42_TS2_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013889 (BR42_TS2_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013890 (BR42_TS2_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013891 (BR42_TS2_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013892 (BR42_TS2_TC20) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013893 (BR42_TS2_TC21) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013894 (BR42_TS2_TC22) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013895 (BR42_TS2_TC23) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013896 (BR42_TS2_TC24) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013897 (BR42_TS2_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013898 (BR42_TS2_TC26) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013900 (BR42_TS2_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013901 (BR42_TS2_TC28) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013903 (BR42_TS2_TC29) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013904 (BR42_TS3_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-013905 (BR42_TS3_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013906 (BR42_TS3_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013908 (BR42_TS3_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-013909 (BR42_TS3_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-013910 (BR42_TS3_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm)<br>• TC-013911 (BR42_TS3_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-013912 (BR42_TS3_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-013914 (BR42_TS3_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013915 (BR42_TS3_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-013922 (BR42_TS3_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-013923 (BR42_TS3_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-013924 (BR42_TS3_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-013925 (BR42_TS3_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-013926 (BR42_TS3_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm)<br>• TC-013927 (BR42_TS3_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013928 (BR42_TS3_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-013929 (BR42_TS3_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013930 (BR42_TS3_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-013931 (BR42_TS3_TC20) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013932 (BR42_TS3_TC21) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013933 (BR42_TS3_TC22) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-013934 (BR42_TS3_TC23) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-013935 (BR42_TS3_TC24) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-013936 (BR42_TS3_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013937 (BR42_TS3_TC26) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013938 (BR42_TS3_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013940 (BR42_TS3_TC28) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013941 (BR42_TS3_TC29) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-013943 (BR42_TS3_TC30) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-013820** (BR42_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-013820.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013820.json>))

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
      "AccountNumber": "587721848276655922227828",
      "CardDiscretionaryBlockData": "317490890815081162693434470071291440638583856800210",
      "EncryptedPINBlockData": "99FC08FAA216C2E2CF0A9FDDF51A8BC2E6F4",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "138201",
      "ApprovalNumber": "1VC3WL",  // ❌ ACTUAL "1VC3WL" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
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

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `1VC3WL` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-013820.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013820.json>) → `/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 94 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1FHX6K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013898</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1VC3WL</code></td><td>(not populated on an original Purchase request)</td><td>20</td><td>TC-013820, TC-013821, TC-013822, TC-013824, TC-013825, TC-013826, TC-013827, TC-013828, TC-013830, TC-013831, TC-013838, TC-013839, TC-013840, TC-013841, TC-013842, TC-013843, TC-013844, TC-013859, TC-013861, TC-013862</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>573T9J</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013927</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6026ZW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013888</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6ATLE5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013853</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6L2QVS</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013934</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8R2WN0</code></td><td>(not populated on an original Purchase request)</td><td>18</td><td>TC-013904, TC-013905, TC-013906, TC-013908, TC-013909, TC-013910, TC-013911, TC-013912, TC-013914, TC-013915, TC-013922, TC-013923, TC-013924, TC-013925, TC-013926, TC-013940, TC-013941, TC-013943</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9QUUT1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013890</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ABJJEE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013850</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ATIOIQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013897</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>B1LSV3</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013854</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BA2H17</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013928</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BHAYCN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013894</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BJTRBN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013849</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CJIVMC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013938</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CVGP64</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013852</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ELCBN8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013887</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ENR5S6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013932</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F236OP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013848</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FPK55M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013935</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>G9LU25</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013846</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GXTNT0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013931</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GZU3FR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013847</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>HLU04V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013929</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>I4EGX0</code></td><td>(not populated on an original Purchase request)</td><td>17</td><td>TC-013865, TC-013866, TC-013867, TC-013869, TC-013870, TC-013871, TC-013872, TC-013873, TC-013875, TC-013876, TC-013883, TC-013884, TC-013885, TC-013886, TC-013900, TC-013901, TC-013903</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JV6RLF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013937</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KSKBSM</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013891</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>MBOPOV</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013936</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>NVTMD1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013933</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PZBKR5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013893 (step 3)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>QUJ2PH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013851</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VAD510</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013845</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VPYPER</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013892</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W7HMVL</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013855</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WMO5B2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013930</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WOOM2S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013893</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WT21YR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013856</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>XLPT7T</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013933 (step 3)</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y7PF3K</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013896</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YPG5TE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013889</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Z25CCY</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013895</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZU48MU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-013851 (step 3)</td></tr></tbody></table>

</details>

---

## Defect 3: Totals Request is sent without the merchant password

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

**27 test cases · 27 test data files** (27 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 27 · `needs_client_input` 17 · `requires_review` 27<br>**Example:** **TC-013854**<br>**Test case IDs:** TC-013854..TC-013856, TC-013896..TC-013898, TC-013936..TC-013938, TC-013957..TC-013959, TC-013975..TC-013977, TC-013993..TC-013995, TC-014002..TC-014003, TC-014009..TC-014010, TC-014016..TC-014017, TC-014022, TC-014027, TC-014032<br>

<details><summary>All 27 test cases (ID - name)</summary>

• **TC-013854** (BR42_TS1_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013855 (BR42_TS1_TC28) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013856 (BR42_TS1_TC29) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013896 (BR42_TS2_TC24) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013897 (BR42_TS2_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013898 (BR42_TS2_TC26) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013936 (BR42_TS3_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013937 (BR42_TS3_TC26) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013938 (BR42_TS3_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013957 (BR42_TS4_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013958 (BR42_TS4_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013959 (BR42_TS4_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013975 (BR42_TS5_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013976 (BR42_TS5_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013977 (BR42_TS5_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013993 (BR42_TS6_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013994 (BR42_TS6_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013995 (BR42_TS6_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014002 (BR42_TS7_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014003 (BR42_TS7_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014009 (BR42_TS8_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014010 (BR42_TS8_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014016 (BR42_TS9_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014017 (BR42_TS9_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014022 (BR42_TS10_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014027 (BR42_TS11_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014032 (BR42_TS12_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-013854** (BR42_TS1_TC27) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 90) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-013854.step1.purchase.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013854.step1.purchase.json>))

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
      "AccountNumber": "732636615891112793097886",
      "CardDiscretionaryBlockData": "464967231184049217613528759658633471164780384860359",
      "EncryptedPINBlockData": "EDFAD9BD2241B94B07C94660B39A6DC31F15",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "138541",
      "ApprovalNumber": "B1LSV3",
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

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-013854.step2.reversal.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013854.step2.reversal.json>))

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
      "AccountNumber": "732636615891112793097886",
      "CardDiscretionaryBlockData": "464967231184049217613528759658633471164780384860359",
      "EncryptedPINBlockData": "66B456D9E855995FF4BFD6F26E0088AC878E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "138541",
      "ApprovalNumber": "2UYV4W",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-013854.step3.totals.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013854.step3.totals.json>))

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
      "HardwareVersion": "5WGCO0TW",
      "SoftwareVersion": "6EZDA0O3",
      "FirmwareVersion": "9Z7RPM8V",
      "SequenceNumber": "138542",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-013854.step3.totals.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013854.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 27 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>27</td><td>TC-013854 (step 3), TC-013855 (step 3), TC-013856 (step 2), TC-013896 (step 3), TC-013897 (step 3), TC-013898 (step 2), TC-013936 (step 3), TC-013937 (step 3), TC-013938 (step 2), TC-013957 (step 3), TC-013958 (step 3), TC-013959 (step 2), TC-013975 (step 3), TC-013976 (step 3), TC-013977 (step 2), TC-013993 (step 3), TC-013994 (step 3), TC-013995 (step 2), TC-014002 (step 3), TC-014003 (step 2), TC-014009 (step 3), TC-014010 (step 2), TC-014016 (step 3), TC-014017 (step 2), TC-014022 (step 2), TC-014027 (step 2), TC-014032 (step 2)</td></tr></tbody></table>

</details>

---

## Defect 4: Variable Information Length is not the 3-digit length of its Variable Information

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-013861**<br>**Test case IDs:** TC-013861, TC-013903, TC-013943<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-013861** (BR42_TS1_TC31) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-013903 (BR42_TS2_TC29) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-013943 (BR42_TS3_TC30) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-013861** (BR42_TS1_TC31) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-013861.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013861.json>))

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
      "AccountNumber": "587721848276655922227828",
      "CardDiscretionaryBlockData": "317490890815081162693434470071291440638583856800210",
      "EncryptedPINBlockData": "99FC08FAA216C2E2CF0A9FDDF51A8BC2E6F4",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "138611",
      "ApprovalNumber": "1VC3WL",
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
          "VariableInformation": "9275"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-013861.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013861.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>3</td><td>TC-013861, TC-013903, TC-013943</td></tr></tbody></table>

</details>

---

## Defect 5: Local Date and Local Time sent on a transaction that does not carry it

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

**99 test cases · 111 test data files** (87 positive / 12 negative)<br>**DEV status of these test cases:** `pending_sme` 99 · `needs_client_input` 72 · `requires_review` 99<br>**Example:** **TC-013944**<br>**Test case IDs:** TC-013845, TC-013847, TC-013854, TC-013862..TC-013864, TC-013887, TC-013889, TC-013896, TC-013927, TC-013929, TC-013936, TC-013944..TC-013960, TC-013962..TC-014003, TC-014005..TC-014022, TC-014024..TC-014033<br>

<details><summary>All 99 test cases (ID - name)</summary>

• TC-013845 (BR42_TS1_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-013847 (BR42_TS1_TC20) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013854 (BR42_TS1_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-013862 (BR42_TS1_TC32) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-013863 (BR42_TS1_TC33) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-013864 (BR42_TS1_TC34) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-013887 (BR42_TS2_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013889 (BR42_TS2_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013896 (BR42_TS2_TC24) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013927 (BR42_TS3_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-013929 (BR42_TS3_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm)<br>• TC-013936 (BR42_TS3_TC25) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-013944** (BR42_TS4_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-013945 (BR42_TS4_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012]<br>• TC-013946 (BR42_TS4_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013]<br>• TC-013947 (BR42_TS4_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-013948 (BR42_TS4_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved<br>• TC-013949 (BR42_TS4_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-013950 (BR42_TS4_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013951 (BR42_TS4_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013952 (BR42_TS4_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-013953 (BR42_TS4_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-013954 (BR42_TS4_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved<br>• TC-013955 (BR42_TS4_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-013956 (BR42_TS4_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm)<br>• TC-013957 (BR42_TS4_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved<br>• TC-013958 (BR42_TS4_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013959 (BR42_TS4_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-013960 (BR42_TS4_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-013962 (BR42_TS5_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013963 (BR42_TS5_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013964 (BR42_TS5_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013965 (BR42_TS5_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013966 (BR42_TS5_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013967 (BR42_TS5_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013968 (BR42_TS5_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013969 (BR42_TS5_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013970 (BR42_TS5_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013971 (BR42_TS5_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013972 (BR42_TS5_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013973 (BR42_TS5_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013974 (BR42_TS5_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013975 (BR42_TS5_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013976 (BR42_TS5_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013977 (BR42_TS5_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013978 (BR42_TS5_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013979 (BR42_TS5_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013980 (BR42_TS6_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-013981 (BR42_TS6_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-013982 (BR42_TS6_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-013983 (BR42_TS6_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-013984 (BR42_TS6_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm)<br>• TC-013985 (BR42_TS6_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-013986 (BR42_TS6_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013987 (BR42_TS6_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-013988 (BR42_TS6_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-013989 (BR42_TS6_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-013990 (BR42_TS6_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm)<br>• TC-013991 (BR42_TS6_TC13) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-013992 (BR42_TS6_TC14) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm)<br>• TC-013993 (BR42_TS6_TC15) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013994 (BR42_TS6_TC16) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013995 (BR42_TS6_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-013996 (BR42_TS6_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-013997 (BR42_TS6_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-013998 (BR42_TS7_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-013999 (BR42_TS7_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012]<br>• TC-014000 (BR42_TS7_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013]<br>• TC-014001 (BR42_TS7_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014002 (BR42_TS7_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014003 (BR42_TS7_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014005 (BR42_TS8_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014006 (BR42_TS8_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014007 (BR42_TS8_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014008 (BR42_TS8_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014009 (BR42_TS8_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014010 (BR42_TS8_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014011 (BR42_TS8_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014012 (BR42_TS9_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-014013 (BR42_TS9_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm)<br>• TC-014014 (BR42_TS9_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm)<br>• TC-014015 (BR42_TS9_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014016 (BR42_TS9_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014017 (BR42_TS9_TC6) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014018 (BR42_TS9_TC7) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-014019 (BR42_TS10_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved<br>• TC-014020 (BR42_TS10_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012]<br>• TC-014021 (BR42_TS10_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013]<br>• TC-014022 (BR42_TS10_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved<br>• TC-014024 (BR42_TS11_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm)<br>• TC-014025 (BR42_TS11_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014026 (BR42_TS11_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014027 (BR42_TS11_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014028 (BR42_TS11_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm)<br>• TC-014029 (BR42_TS12_TC1) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm)<br>• TC-014030 (BR42_TS12_TC2) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm)<br>• TC-014031 (BR42_TS12_TC3) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm)<br>• TC-014032 (BR42_TS12_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014033 (BR42_TS12_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-013944** (BR42_TS4_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-013944.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013944.json>))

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
      "AccountNumber": "645293532983362848795462",
      "CardDiscretionaryBlockData": "480067056415104026907136946909475253394326940703211",
      "EncryptedPINBlockData": "6A51BE8ABE03D26437A7B39B5D4053E21A24",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "139441",
      "ApprovalNumber": "KF7W5V",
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

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-013944.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013944.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 111 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>111</td><td>TC-013845 (step 2), TC-013847 (step 2), TC-013854 (step 2), TC-013862, TC-013863, TC-013864, TC-013887 (step 2), TC-013889 (step 2), TC-013896 (step 2), TC-013927 (step 2), TC-013929 (step 2), TC-013936 (step 2), TC-013944, TC-013945, TC-013946, TC-013947, TC-013948, TC-013949, TC-013950, TC-013950 (step 3), TC-013951, TC-013952, TC-013953, TC-013954, TC-013955, TC-013955 (step 2), TC-013956, TC-013957, TC-013958, TC-013959, TC-013960, TC-013962, TC-013963, TC-013964, TC-013965, TC-013966, TC-013967, TC-013968, TC-013968 (step 3), TC-013969, TC-013970, TC-013971, TC-013972, TC-013973, TC-013973 (step 2), TC-013974, TC-013975, TC-013976, TC-013977, TC-013978, TC-013979, TC-013980, TC-013981, TC-013982, TC-013983, TC-013984, TC-013985, TC-013986, TC-013986 (step 3), TC-013987, TC-013988, TC-013989, TC-013990, TC-013991, TC-013991 (step 2), TC-013992, TC-013993, TC-013994, TC-013995, TC-013996, TC-013997, TC-013998, TC-013999, TC-014000, TC-014001, TC-014001 (step 2), TC-014002, TC-014002 (step 2), TC-014003, TC-014005, TC-014006, TC-014007, TC-014008, TC-014008 (step 2), TC-014009, TC-014009 (step 2), TC-014010, TC-014011, TC-014012, TC-014013, TC-014014, TC-014015, TC-014015 (step 2), TC-014016, TC-014016 (step 2), TC-014017, TC-014018, TC-014019, TC-014020, TC-014021, TC-014022, TC-014024, TC-014025, TC-014026, TC-014027, TC-014028, TC-014029, TC-014030, TC-014031, TC-014032, TC-014033</td></tr></tbody></table>

</details>

---

## Defect 6: Follow-up POS entry mode does not persist from the original transaction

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

**10 test cases · 11 test data files** (9 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 10 · `needs_client_input` 3 · `requires_review` 10<br>**Example:** **TC-013949**<br>**Test case IDs:** TC-013845, TC-013847, TC-013854, TC-013949..TC-013953, TC-013958, TC-013960<br>

<details><summary>All 10 test cases (ID - name)</summary>

• TC-013845 (BR42_TS1_TC18) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-013847 (BR42_TS1_TC20) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)<br>• TC-013854 (BR42_TS1_TC27) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• **TC-013949** (BR42_TS4_TC8) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-013950 (BR42_TS4_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013951 (BR42_TS4_TC10) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-013952 (BR42_TS4_TC11) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-013953 (BR42_TS4_TC12) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-013958 (BR42_TS4_TC17) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-013960 (BR42_TS4_TC19) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638, credit and debit authorizers).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-013949** (BR42_TS4_TC8) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-013949.step1.auth-only.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013949.step1.auth-only.json>))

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
      "AccountNumber": "381222803471570649284002",
      "CardDiscretionaryBlockData": "266433185424170406980906859461207872653174043888296",
      "EncryptedPINBlockData": "63E7097E7DC43255592ED065F6A0223CCAD1",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "139491",
      "ApprovalNumber": "JAO05T",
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

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-013949.step2.completion.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013949.step2.completion.json>))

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
      "AccountNumber": "381222803471570649284002",
      "CardDiscretionaryBlockData": "266433185424170406980906859461207872653174043888296",
      "EncryptedPINBlockData": "7BDA63257E5BED3D33C02B919835C7798E29",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "139491",
      "ApprovalNumber": "LXVEY9",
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

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-013949.step2.completion.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013949.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 11 occurrences of D-LIF-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation</code></td><td><code>901</code></td><td>PAN entry mode 02 in positions 1-2</td><td>11</td><td>TC-013845 (step 2), TC-013847 (step 2), TC-013854 (step 2), TC-013949 (step 2), TC-013950 (step 2), TC-013950 (step 3), TC-013951 (step 2), TC-013952 (step 2), TC-013953 (step 2), TC-013958 (step 2), TC-013960 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-013830**<br>**Test case IDs:** TC-013830, TC-013875, TC-013914<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-013830** (BR42_TS1_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-013875 (BR42_TS2_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-013914 (BR42_TS3_TC9) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-013830** (BR42_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-013830.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013830.json>))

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
      "AccountNumber": "587721848276655922227828",
      "CardDiscretionaryBlockData": "317490890815081162693434470071291440638583856800210",
      "EncryptedPINBlockData": "99FC08FAA216C2E2CF0A9FDDF51A8BC2E6F4",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "138301",
      "ApprovalNumber": "1VC3WL",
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
          "VariableInformation": "74895630"  // ❌ ACTUAL "74895630" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `74895630` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '74895630' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-013830.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-013830.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>28425495</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-013914</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>72398804</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-013875</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>74895630</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-013830</td></tr></tbody></table>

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 4 · `requires_review` 6<br>**Example:** **TC-014001**<br>**Test case IDs:** TC-014001..TC-014002, TC-014008..TC-014009, TC-014015..TC-014016<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-014001** (BR42_TS7_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved<br>• TC-014002 (BR42_TS7_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-014008 (BR42_TS8_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014009 (BR42_TS8_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-014015 (BR42_TS9_TC4) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm)<br>• TC-014016 (BR42_TS9_TC5) - BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-014001** (BR42_TS7_TC4) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Bank of America PayPoint Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-014001.step1.return.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-014001.step1.return.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "102931288561402401015305",
      "CardDiscretionaryBlockData": "900889347516080598485778734313734319588571470097696",
      "EncryptedPINBlockData": "F1C96048FD6C2E725A8110DE19839B54A209",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "140011",
      "ApprovalNumber": "WMBBBU",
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

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-014001.step2.void-return.json](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_data/TD-TC-014001.step2.void-return.json>))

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
      "AccountNumber": "102931288561402401015305",
      "CardDiscretionaryBlockData": "900889347516080598485778734313734319588571470097696",
      "EncryptedPINBlockData": "C8A743FF91A104818E54EB00E513B733F68F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "140011",
      "ApprovalNumber": "OG3VT9",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/bank_of_america_paypoint_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>6</td><td>TC-014001 (step 2), TC-014002 (step 2), TC-014008 (step 2), TC-014009 (step 2), TC-014015 (step 2), TC-014016 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 1 candidate(s) not reported: declared negative-test target (field)

Generated by atl105-request-validation 0.1.0 · rule book `65A1341D50B7` · run `R20261212T232743Z` · 2026-12-12 23:33 UTC
