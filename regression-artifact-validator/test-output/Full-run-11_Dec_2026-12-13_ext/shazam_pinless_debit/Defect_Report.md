# Full-run-11_Dec - shazam_pinless_debit (BR65 BUYPASS ATL105 Shazam PINless POS Debit): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/shazam_pinless_debit](<../../../Full-run-11_Dec/shazam_pinless_debit>) - BR `shazam_pinless_debit` (BR65 BUYPASS ATL105 Shazam PINless POS Debit, build `full-atl105-f9836370e0`), validated only from this run's own files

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

**158 test cases · 0 test data files** (158 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 158 · `needs_client_input` 158 · `requires_review` 158<br>**Example:** **TC-018752**<br>**Test case IDs:** TC-018752..TC-018765, TC-018767..TC-018777, TC-018779..TC-018806, TC-018808..TC-018826, TC-018828..TC-018837, TC-018839..TC-018872, TC-018874..TC-018900, TC-018902..TC-018907, TC-018909..TC-018911, TC-018913..TC-018914, TC-018917..TC-018918, TC-018920..TC-018921<br>

<details><summary>All 158 test cases (ID - name)</summary>

• **TC-018752** (BR65_TS1_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-018753 (BR65_TS1_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-018754 (BR65_TS1_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved<br>• TC-018755 (BR65_TS1_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018756 (BR65_TS1_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved<br>• TC-018757 (BR65_TS1_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-018758 (BR65_TS1_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018759 (BR65_TS1_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved<br>• TC-018760 (BR65_TS1_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-018761 (BR65_TS1_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-018762 (BR65_TS1_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-018763 (BR65_TS1_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018764 (BR65_TS1_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-018765 (BR65_TS1_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-018767 (BR65_TS1_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-018768 (BR65_TS1_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-018769 (BR65_TS1_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-018770 (BR65_TS1_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018771 (BR65_TS1_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-018772 (BR65_TS1_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-018773 (BR65_TS1_TC25) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-018774 (BR65_TS1_TC26) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018775 (BR65_TS1_TC27) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018776 (BR65_TS1_TC28) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-018777 (BR65_TS1_TC29) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-018779 (BR65_TS1_TC30) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018780 (BR65_TS1_TC31) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-018781 (BR65_TS1_TC32) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018782 (BR65_TS2_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-018783 (BR65_TS2_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-018784 (BR65_TS2_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved<br>• TC-018785 (BR65_TS2_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018786 (BR65_TS2_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved<br>• TC-018787 (BR65_TS2_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-018788 (BR65_TS2_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018789 (BR65_TS2_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved<br>• TC-018790 (BR65_TS2_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-018791 (BR65_TS2_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-018792 (BR65_TS2_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-018793 (BR65_TS2_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018794 (BR65_TS2_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved<br>• TC-018795 (BR65_TS2_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved<br>• TC-018796 (BR65_TS2_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved<br>• TC-018797 (BR65_TS2_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-018798 (BR65_TS2_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-018799 (BR65_TS2_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018800 (BR65_TS2_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-018801 (BR65_TS2_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-018802 (BR65_TS2_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-018803 (BR65_TS2_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018804 (BR65_TS2_TC25) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018805 (BR65_TS2_TC26) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-018806 (BR65_TS2_TC27) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved<br>• TC-018808 (BR65_TS2_TC28) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018809 (BR65_TS2_TC29) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-018810 (BR65_TS2_TC30) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018811 (BR65_TS3_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-018812 (BR65_TS3_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved<br>• TC-018813 (BR65_TS3_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved<br>• TC-018814 (BR65_TS3_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved<br>• TC-018815 (BR65_TS3_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved<br>• TC-018816 (BR65_TS3_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved<br>• TC-018817 (BR65_TS3_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved<br>• TC-018818 (BR65_TS3_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved<br>• TC-018819 (BR65_TS3_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved<br>• TC-018820 (BR65_TS3_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved<br>• TC-018821 (BR65_TS3_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved<br>• TC-018822 (BR65_TS3_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-018823 (BR65_TS3_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm)<br>• TC-018824 (BR65_TS3_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved<br>• TC-018825 (BR65_TS3_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved<br>• TC-018826 (BR65_TS3_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved<br>• TC-018828 (BR65_TS3_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-018829 (BR65_TS3_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved<br>• TC-018830 (BR65_TS3_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved<br>• TC-018831 (BR65_TS3_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-018832 (BR65_TS3_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-018833 (BR65_TS3_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-018834 (BR65_TS3_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-018835 (BR65_TS3_TC25) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-018836 (BR65_TS3_TC26) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm)<br>• TC-018837 (BR65_TS3_TC27) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved<br>• TC-018839 (BR65_TS3_TC28) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved<br>• TC-018840 (BR65_TS3_TC29) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved<br>• TC-018841 (BR65_TS3_TC30) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved<br>• TC-018842 (BR65_TS3_TC31) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-018843 (BR65_TS3_TC32) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018844 (BR65_TS3_TC33) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018845 (BR65_TS3_TC34) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-018846 (BR65_TS3_TC35) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018847 (BR65_TS3_TC36) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-018848 (BR65_TS3_TC37) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME<br>• TC-018849 (BR65_TS4_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018850 (BR65_TS4_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-018851 (BR65_TS4_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018852 (BR65_TS4_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018853 (BR65_TS4_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018854 (BR65_TS4_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-018855 (BR65_TS4_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018856 (BR65_TS4_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018857 (BR65_TS4_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-018858 (BR65_TS4_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-018859 (BR65_TS4_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-018860 (BR65_TS4_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018861 (BR65_TS4_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018862 (BR65_TS4_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018863 (BR65_TS4_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-018864 (BR65_TS4_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-018865 (BR65_TS4_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018866 (BR65_TS4_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-018867 (BR65_TS4_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-018868 (BR65_TS4_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-018869 (BR65_TS4_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018870 (BR65_TS4_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018871 (BR65_TS4_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-018872 (BR65_TS4_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-018874 (BR65_TS4_TC26) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018875 (BR65_TS4_TC27) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-018876 (BR65_TS4_TC28) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018877 (BR65_TS5_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-018878 (BR65_TS5_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm)<br>• TC-018879 (BR65_TS5_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm)<br>• TC-018880 (BR65_TS5_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-018881 (BR65_TS5_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm)<br>• TC-018882 (BR65_TS5_TC6) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm)<br>• TC-018883 (BR65_TS5_TC7) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm)<br>• TC-018884 (BR65_TS5_TC8) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm)<br>• TC-018885 (BR65_TS5_TC9) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm)<br>• TC-018886 (BR65_TS5_TC10) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm)<br>• TC-018887 (BR65_TS5_TC11) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm)<br>• TC-018888 (BR65_TS5_TC12) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm)<br>• TC-018889 (BR65_TS5_TC13) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm)<br>• TC-018890 (BR65_TS5_TC14) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm)<br>• TC-018891 (BR65_TS5_TC15) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-018892 (BR65_TS5_TC16) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm)<br>• TC-018893 (BR65_TS5_TC17) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-018894 (BR65_TS5_TC18) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-018895 (BR65_TS5_TC19) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-018896 (BR65_TS5_TC20) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-018897 (BR65_TS5_TC21) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018898 (BR65_TS5_TC22) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018899 (BR65_TS5_TC23) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm)<br>• TC-018900 (BR65_TS5_TC24) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm)<br>• TC-018902 (BR65_TS5_TC26) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-018903 (BR65_TS5_TC27) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm)<br>• TC-018904 (BR65_TS5_TC28) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm)<br>• TC-018905 (BR65_TS6_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-018906 (BR65_TS6_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-018907 (BR65_TS6_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-018909 (BR65_TS7_TC3) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-018910 (BR65_TS7_TC4) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-018911 (BR65_TS7_TC5) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-018913 (BR65_TS8_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-018914 (BR65_TS8_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-018917 (BR65_TS9_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018918 (BR65_TS9_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-018920 (BR65_TS10_TC1) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-018921 (BR65_TS10_TC2) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-011` · High

</td>
<td align="left" valign="top">

**PINless POS Debit test cases send no Cash Amount.**<br><br>**Why this is a defect:** 2026-5 excludes transactions with cashback from PINless POS Debit.<br><br>**Effect:** Every such request is a transaction the PINless program excludes, so the test cannot pass as designed.<br><br>**Fix:** Leave Cash Amount empty in PINless POS Debit test cases (or design a negative test expecting the exclusion).<br><br>**Review:** ❌ confirmed - Every PINless test case requests a Cash Amount, but transactions with cashback are excluded from PINless POS Debit (p.106).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following exclusions are applicable for PINless POS Debit transactions:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "Transactions with cashback" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-018752** (BR65_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /request/Standard Message Data Segment):**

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
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '0' of 'Information Byte' valid for PINLESS_DEBIT/SHAZAM? No promoted capability gate (element.Information Byte) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Information Byte='0' - Is QE-sample value '0' of 'Information Byte' valid for {'program': 'PINLESS_DEBIT', 'network': 'SHAZAM'}? No promoted capability gate (element.Information Byte) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Information Byte' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '0' of 'Information Byte' valid for PINLESS_DEBIT/SHAZAM? No promoted capability gate (element.Information Byte) decides it",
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
    "provisional_value": "1863",
    "provisional_basis": "format-only stand-in from the element's own layout; awaiting client/device value, not evidence"
  },
  "Account Number": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: client card profile for network SHAZAM, program PINLESS_DEBIT"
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
        "AWAITING_CLIENT_VALUE: client card profile for network SHAZAM, program PINLESS_DEBIT"
      ]
    },
    "awaiting_reason": "client card profile for network SHAZAM, program PINLESS_DEBIT",
    "provisional_value": "939831721729180865918154",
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
    "provisional_value": "455426025853963872940855652772546516132988660175544",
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
    "provisional_value": "B43B3AAAEAD6A7E1D95A668D039664391C8E",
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
    "value": "187521",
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
        "test_case": "TC-018752"
      }
    }
  },
  "Approval Number": {
    "value": "V8GCS7",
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
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '1' of 'Partial Approval Indicator' valid for PINLESS_DEBIT/SHAZAM? No promoted capability gate (element.Partial Approval Indicator) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Partial Approval Indicator='1' - Is QE-sample value '1' of 'Partial Approval Indicator' valid for {'program': 'PINLESS_DEBIT', 'network': 'SHAZAM'}? No promoted capability gate (element.Partial Approval Indicator) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Partial Approval Indicator' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '1' of 'Partial Approval Indicator' valid for PINLESS_DEBIT/SHAZAM? No promoted capability gate (element.Partial Approval Indicator) decides it",
    "element_no": "121",
    "data_ref": {
      "segment": "100",
      "element": "Partial Approval Indicator",
      "variant": "valid"
    }
  }
}
```

**What is wrong:** `/request/Standard Message Data Segment/Cash Amount/value`<br>• **Actual** = `1` ❌<br>• **Expected** = (empty) - no cash back ✅<br>• **Note**: PINless POS Debit: Cash Amount requested at request<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/shazam_pinless_debit/test_cases/test_cases.jsonl>) → `/request/Standard Message Data Segment/Cash Amount/value` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 158 occurrences of D-PRG-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/request/Standard Message Data Segment/Cash Amount/value</code></td><td><code>1</code></td><td>(empty) - no cash back</td><td>113</td><td>TC-018752, TC-018753, TC-018754, TC-018755, TC-018756, TC-018757, TC-018758, TC-018759, TC-018760, TC-018761, TC-018762, TC-018763, TC-018764, TC-018765, TC-018767, TC-018776, TC-018777, TC-018779, TC-018780, TC-018781, TC-018782, TC-018783, TC-018784, TC-018785, TC-018786, TC-018787, TC-018788, TC-018789, TC-018790, TC-018791, TC-018792, TC-018793, TC-018794, TC-018795, TC-018796, TC-018805, TC-018806, TC-018808, TC-018809, TC-018810, TC-018811, TC-018812, TC-018813, TC-018814, TC-018815, TC-018816, TC-018817, TC-018818, TC-018819, TC-018820, TC-018821, TC-018822, TC-018823, TC-018824, TC-018825, TC-018826, TC-018836, TC-018837, TC-018839, TC-018840, TC-018841, TC-018842, TC-018843, TC-018844, TC-018845, TC-018846, TC-018847, TC-018848, TC-018849, TC-018850, TC-018851, TC-018852, TC-018853, TC-018854, TC-018855, TC-018856, TC-018857, TC-018858, TC-018859, TC-018860, TC-018861, TC-018862, TC-018871, TC-018872, TC-018874, TC-018875, TC-018876, TC-018877, TC-018878, TC-018879, TC-018880, TC-018881, TC-018882, TC-018883, TC-018884, TC-018885, TC-018886, TC-018887, TC-018888, TC-018889, TC-018890, TC-018899, TC-018900, TC-018902, TC-018903, TC-018904, TC-018905, TC-018907, TC-018909, TC-018911, TC-018913, TC-018917, TC-018920</td></tr><tr><td>2</td><td><code>/steps/0/request/Standard Message Data Segment/Cash Amount/value</code></td><td><code>1</code></td><td>(empty) - no cash back</td><td>45</td><td>TC-018768, TC-018769, TC-018770, TC-018771, TC-018772, TC-018773, TC-018774, TC-018775, TC-018797, TC-018798, TC-018799, TC-018800, TC-018801, TC-018802, TC-018803, TC-018804, TC-018828, TC-018829, TC-018830, TC-018831, TC-018832, TC-018833, TC-018834, TC-018835, TC-018863, TC-018864, TC-018865, TC-018866, TC-018867, TC-018868, TC-018869, TC-018870, TC-018891, TC-018892, TC-018893, TC-018894, TC-018895, TC-018896, TC-018897, TC-018898, TC-018906, TC-018910, TC-018914, TC-018918, TC-018921</td></tr></tbody></table>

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

**6 test cases · 0 test data files** (6 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 6 · `needs_client_input` 6 · `requires_review` 6<br>**Example:** **TC-018843**<br>**Test case IDs:** TC-018843..TC-018848<br>

<details><summary>All 6 test cases (ID - name)</summary>

• **TC-018843** (BR65_TS3_TC32) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018844 (BR65_TS3_TC33) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-018845 (BR65_TS3_TC34) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME<br>• TC-018846 (BR65_TS3_TC35) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME<br>• TC-018847 (BR65_TS3_TC36) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-018848 (BR65_TS3_TC37) - BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - PINless test cases use Authorization Only, Purchase Reversal, Balance Inquiry, Cancellation, Mail/Phone and Account Verification; 10.3.2 (p.106) supports only Purchase, Merchandise Return and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
<td align="left" valign="top">

**Worked example - TC-018843** (BR65_TS3_TC32) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/shazam_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 6 occurrences of D-PRG-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/0/code</code></td><td><code>3</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-018843</td></tr><tr><td>2</td><td><code>/tx_legs/0/code</code></td><td><code>8</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-018845</td></tr><tr><td>3</td><td><code>/tx_legs/0/code</code></td><td><code>A</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-018848</td></tr><tr><td>4</td><td><code>/tx_legs/0/code</code></td><td><code>B</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-018844</td></tr><tr><td>5</td><td><code>/tx_legs/0/code</code></td><td><code>E</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-018847</td></tr><tr><td>6</td><td><code>/tx_legs/0/code</code></td><td><code>S</code></td><td>a transaction type supported for PINless POS Debit card processing</td><td>1</td><td>TC-018846</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 9 candidate(s) not reported: intended violation of a negative test class

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011701Z` · 2026-12-13 01:17 UTC
