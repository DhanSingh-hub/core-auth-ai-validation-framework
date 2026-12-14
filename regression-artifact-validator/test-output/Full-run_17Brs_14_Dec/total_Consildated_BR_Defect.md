# 17Brs_14_Dec: total_Consildated_BR_Defect - 7 unique defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

17Brs_14_Dec - 17 BRs, each validated separately from only this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

1,358 TCs across the 17 BRs; 1,980 test data files

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 1,358; **status_reasons:** `pending_sme` 1,358 · `needs_client_input` 960 · `requires_review` 1,286 (of 1,358 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 763 of these test cases (status_reasons: `pending_sme` 763 · `needs_client_input` 473 · `requires_review` 721).

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

**Spec BUYPASS_Platform_ATL105_Message** - BUYPASS Platform ATL105 Message Format Specifications **2026-5**; every quoted sentence below was found word for word on the cited PDF page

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

Deterministic rules on 100% of every BR's test data files and test cases; every failure pattern AI-reviewed against the cited page; rejected patterns are listed per BR under "Not defects" and not counted

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**7 unique defects** (5 test data · 2 test design · 0 BR / scenario); High 3 · Medium 2 · Low 2. A defect that repeats in several BRs is listed once here (Scope "Common - k of 17 BRs"); the per-BR sheets hold **99 BR-level defect entries** (17 BRs with defects, 0 without); 763 test cases affected. See "Defects per BR" below

</td>
</tr>
<tr>
<td align="left" valign="top">

Per-BR defect sheets (all defects)

</td>
<td align="left" valign="top">

[a_toda_hora_banco_popular_pinless_debit](<a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>) • [a_toda_hora_global_pinless_debit](<a_toda_hora_global_pinless_debit/Defect_Report.md>) • [accel_pinless_debit](<accel_pinless_debit/Defect_Report.md>) • [bank_of_america_direct_pinless_debit](<bank_of_america_direct_pinless_debit/Defect_Report.md>) • [bank_of_america_paypoint_pinless_debit](<bank_of_america_paypoint_pinless_debit/Defect_Report.md>) • [connectpay_pinless_debit](<connectpay_pinless_debit/Defect_Report.md>) • [credit_union_24_fid_pinless_debit](<credit_union_24_fid_pinless_debit/Defect_Report.md>) • [interlink_pinless_debit](<interlink_pinless_debit/Defect_Report.md>) • [jeanie_direct_pinless_debit](<jeanie_direct_pinless_debit/Defect_Report.md>) • [maestro_direct_pinless_debit](<maestro_direct_pinless_debit/Defect_Report.md>) • [nyce_pinless_debit](<nyce_pinless_debit/Defect_Report.md>) • [optis_omaha_cycle_pinless_debit](<optis_omaha_cycle_pinless_debit/Defect_Report.md>) • [pulse_pinless_debit](<pulse_pinless_debit/Defect_Report.md>) • [shazam_pinless_debit](<shazam_pinless_debit/Defect_Report.md>) • [star_pinless_debit](<star_pinless_debit/Defect_Report.md>) • [wells_fargo_direct_pinless_debit](<wells_fargo_direct_pinless_debit/Defect_Report.md>) • [wells_fargo_paypoint_pinless_debit](<wells_fargo_paypoint_pinless_debit/Defect_Report.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

Signs used in the examples

</td>
<td align="left" valign="top">

❌ = actual value that breaks the rule · ✅ = the value ATL105 2026-5 requires (comment on the same line) · bold TC = the worked example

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
<th align="left" valign="top">Scope</th>
<th align="left" valign="top">Test cases</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><code>D-PRG-010</code> Transaction type not supported for PINless POS Debit card processing</td><td>Test design defect</td><td>High</td><td>Common - 17 of 17 BRs</td><td>68</td></tr>
<tr><td>2</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>Common - 7 of 17 BRs</td><td>393</td></tr>
<tr><td>3</td><td><code>D-EMV-008</code> EMV Chip Data must include tag 9F06 (AID) or tag 84</td><td>Test data defect</td><td>High</td><td>Common - 7 of 17 BRs</td><td>393</td></tr>
<tr><td>4</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>Common - 17 of 17 BRs</td><td>51</td></tr>
<tr><td>5</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>Common - 17 of 17 BRs</td><td>55</td></tr>
<tr><td>6</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>Common - 17 of 17 BRs</td><td>17</td></tr>
<tr><td>7</td><td><code>D-LIF-016</code> Time-out reversal does not carry the terminal local date and time</td><td>Test data defect</td><td>Low</td><td>Common - 17 of 17 BRs</td><td>275</td></tr>
</tbody>
</table>

## Defects per BR (how the unique defects add up to the per-BR sheets)

Each row is one BR: its number of defects and, in this sheet's numbering, every defect number; the BR link opens its per-BR sheet with all of them.

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Program</th>
<th align="left" valign="top">Total defects</th>
<th align="left" valign="top">Defect numbers in this sheet</th>
<th align="left" valign="top">Test cases with defects</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><a href="a_toda_hora_banco_popular_pinless_debit/Defect_Report.md">a_toda_hora_banco_popular_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>19</td></tr>
<tr><td>2</td><td><a href="a_toda_hora_global_pinless_debit/Defect_Report.md">a_toda_hora_global_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>18</td></tr>
<tr><td>3</td><td><a href="accel_pinless_debit/Defect_Report.md">accel_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>7</td><td>1 <code>D-PRG-010</code> · 2 <code>D-EMV-003</code> · 3 <code>D-EMV-008</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>81</td></tr>
<tr><td>4</td><td><a href="bank_of_america_direct_pinless_debit/Defect_Report.md">bank_of_america_direct_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>19</td></tr>
<tr><td>5</td><td><a href="bank_of_america_paypoint_pinless_debit/Defect_Report.md">bank_of_america_paypoint_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>19</td></tr>
<tr><td>6</td><td><a href="connectpay_pinless_debit/Defect_Report.md">connectpay_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>18</td></tr>
<tr><td>7</td><td><a href="credit_union_24_fid_pinless_debit/Defect_Report.md">credit_union_24_fid_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>19</td></tr>
<tr><td>8</td><td><a href="interlink_pinless_debit/Defect_Report.md">interlink_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>7</td><td>1 <code>D-PRG-010</code> · 2 <code>D-EMV-003</code> · 3 <code>D-EMV-008</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>81</td></tr>
<tr><td>9</td><td><a href="jeanie_direct_pinless_debit/Defect_Report.md">jeanie_direct_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>19</td></tr>
<tr><td>10</td><td><a href="maestro_direct_pinless_debit/Defect_Report.md">maestro_direct_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>7</td><td>1 <code>D-PRG-010</code> · 2 <code>D-EMV-003</code> · 3 <code>D-EMV-008</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>83</td></tr>
<tr><td>11</td><td><a href="nyce_pinless_debit/Defect_Report.md">nyce_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>7</td><td>1 <code>D-PRG-010</code> · 2 <code>D-EMV-003</code> · 3 <code>D-EMV-008</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>83</td></tr>
<tr><td>12</td><td><a href="optis_omaha_cycle_pinless_debit/Defect_Report.md">optis_omaha_cycle_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>19</td></tr>
<tr><td>13</td><td><a href="pulse_pinless_debit/Defect_Report.md">pulse_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>7</td><td>1 <code>D-PRG-010</code> · 2 <code>D-EMV-003</code> · 3 <code>D-EMV-008</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>83</td></tr>
<tr><td>14</td><td><a href="shazam_pinless_debit/Defect_Report.md">shazam_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>7</td><td>1 <code>D-PRG-010</code> · 2 <code>D-EMV-003</code> · 3 <code>D-EMV-008</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>81</td></tr>
<tr><td>15</td><td><a href="star_pinless_debit/Defect_Report.md">star_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>7</td><td>1 <code>D-PRG-010</code> · 2 <code>D-EMV-003</code> · 3 <code>D-EMV-008</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>83</td></tr>
<tr><td>16</td><td><a href="wells_fargo_direct_pinless_debit/Defect_Report.md">wells_fargo_direct_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>19</td></tr>
<tr><td>17</td><td><a href="wells_fargo_paypoint_pinless_debit/Defect_Report.md">wells_fargo_paypoint_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>5</td><td>1 <code>D-PRG-010</code> · 4 <code>D-VI-034</code> · 5 <code>D-VI-054</code> · 6 <code>D-DSN-002</code> · 7 <code>D-LIF-016</code></td><td>19</td></tr>
<tr><td></td><td><b>Total (17 BRs)</b></td><td></td><td><b>99</b></td><td><b>7 unique defect numbers</b></td><td><b>763</b></td></tr>
</tbody>
</table>

---

## Defect 1: Transaction type not supported for PINless POS Debit card processing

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

**17 of 17 BRs; 68 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 68 · `requires_review` 68<br>• `a_toda_hora_banco_popular_pinless_debit` - 4 TC / 0 TD: **TC-051937**..TC-051940 ([BR sheet](<a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>))<br>• `a_toda_hora_global_pinless_debit` - 4 TC / 0 TD: TC-052752..TC-052755 ([BR sheet](<a_toda_hora_global_pinless_debit/Defect_Report.md>))<br>• `accel_pinless_debit` - 4 TC / 0 TD: TC-051691..TC-051694 ([BR sheet](<accel_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_direct_pinless_debit` - 4 TC / 0 TD: TC-052275..TC-052278 ([BR sheet](<bank_of_america_direct_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_pinless_debit` - 4 TC / 0 TD: TC-052149..TC-052152 ([BR sheet](<bank_of_america_paypoint_pinless_debit/Defect_Report.md>))<br>• `connectpay_pinless_debit` - 4 TC / 0 TD: TC-052338..TC-052341 ([BR sheet](<connectpay_pinless_debit/Defect_Report.md>))<br>• `credit_union_24_fid_pinless_debit` - 4 TC / 0 TD: TC-052815..TC-052818 ([BR sheet](<credit_union_24_fid_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 4 TC / 0 TD: TC-052511..TC-052514 ([BR sheet](<interlink_pinless_debit/Defect_Report.md>))<br>• `jeanie_direct_pinless_debit` - 4 TC / 0 TD: TC-052941..TC-052944 ([BR sheet](<jeanie_direct_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 4 TC / 0 TD: TC-052050..TC-052053 ([BR sheet](<maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 4 TC / 0 TD: TC-051838..TC-051841 ([BR sheet](<nyce_pinless_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_pinless_debit` - 4 TC / 0 TD: TC-052878..TC-052881 ([BR sheet](<optis_omaha_cycle_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 4 TC / 0 TD: TC-051396..TC-051399 ([BR sheet](<pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 4 TC / 0 TD: TC-052655..TC-052658 ([BR sheet](<shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 4 TC / 0 TD: TC-051545..TC-051548 ([BR sheet](<star_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_direct_pinless_debit` - 4 TC / 0 TD: TC-052401..TC-052404 ([BR sheet](<wells_fargo_direct_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_pinless_debit` - 4 TC / 0 TD: TC-052212..TC-052215 ([BR sheet](<wells_fargo_paypoint_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - The declared transaction type is not one that 10.3.2 (p.106) supports for PINless POS Debit card processing: Purchase, Merchandise Return/Refund and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=106>)

</td>
<td align="left" valign="top">

**BR `a_toda_hora_banco_popular_pinless_debit`**<br>**Worked example - TC-051937** (BR5_TS1_TC23) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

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

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-051937.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-051937.json>))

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
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "9999990927270849",
      "CardDiscretionaryBlockData": "300810151084852",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "519371",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "033",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

---

## Defect 2: EMV Chip Data Length must equal the byte length of EMV Chip Data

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

**7 of 17 BRs; 393 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 393 · `needs_client_input` 393 · `requires_review` 351<br>• `accel_pinless_debit` - 55 TC / 59 TD: TC-051618..TC-051638, TC-051640..TC-051661, TC-051663..TC-051664, TC-051739..TC-051740, TC-051742..TC-051743, TC-051755..TC-051758, TC-051760..TC-051761 ([BR sheet](<accel_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 55 TC / 59 TD: TC-052438..TC-052458, TC-052460..TC-052481, TC-052483..TC-052484, TC-052559..TC-052560, TC-052562..TC-052563, TC-052575..TC-052578, TC-052580..TC-052581 ([BR sheet](<interlink_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 57 TC / 61 TD: **TC-051974**..TC-051995, TC-051997..TC-052019, TC-052021..TC-052022, TC-052100..TC-052101, TC-052103..TC-052104, TC-052116..TC-052119, TC-052121..TC-052122 ([BR sheet](<maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 57 TC / 61 TD: TC-051762..TC-051782, TC-051784..TC-051806, TC-051808..TC-051810, TC-051888..TC-051889, TC-051891..TC-051892, TC-051904..TC-051907, TC-051909..TC-051910 ([BR sheet](<nyce_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 57 TC / 61 TD: TC-051320..TC-051340, TC-051342..TC-051364, TC-051366..TC-051368, TC-051446..TC-051447, TC-051449..TC-051450, TC-051462..TC-051465, TC-051467..TC-051468 ([BR sheet](<pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 55 TC / 59 TD: TC-052582..TC-052602, TC-052604..TC-052625, TC-052627..TC-052628, TC-052703..TC-052704, TC-052706..TC-052707, TC-052719..TC-052722, TC-052724..TC-052725 ([BR sheet](<shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 57 TC / 61 TD: TC-051469..TC-051489, TC-051491..TC-051513, TC-051515..TC-051517, TC-051595..TC-051596, TC-051598..TC-051599, TC-051611..TC-051614, TC-051616..TC-051617 ([BR sheet](<star_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=478>)

</td>
<td align="left" valign="top">

**BR `maestro_direct_pinless_debit`**<br>**Worked example - TC-051974** (BR6_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051974.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/maestro_direct_pinless_debit/test_data/TD-TC-051974.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999994617267719",
      "CardDiscretionaryBlockData": "300920121058765",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "519741",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",  // ❌ ACTUAL "248" → ✅ EXPECTED: 124  [D-EMV-003]
      "EMVChipData": "01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260858B39998776503029F2701809F3303E0F0C89F34035E03029F3501229F3602F0F69F3704400444579F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `248` ❌<br>• **Expected** = 124 ✅<br>• **Corrected value** = `124`<br>• **Note**: EMV Chip Data has 248 hex characters = 124 bytes<br><br>**Check by hand:** [TD-TC-051974.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/maestro_direct_pinless_debit/test_data/TD-TC-051974.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

---

## Defect 3: EMV Chip Data must include tag 9F06 (AID) or tag 84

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

**7 of 17 BRs; 393 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 393 · `needs_client_input` 393 · `requires_review` 351<br>• `accel_pinless_debit` - 55 TC / 59 TD: TC-051618..TC-051638, TC-051640..TC-051661, TC-051663..TC-051664, TC-051739..TC-051740, TC-051742..TC-051743, TC-051755..TC-051758, TC-051760..TC-051761 ([BR sheet](<accel_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 55 TC / 59 TD: TC-052438..TC-052458, TC-052460..TC-052481, TC-052483..TC-052484, TC-052559..TC-052560, TC-052562..TC-052563, TC-052575..TC-052578, TC-052580..TC-052581 ([BR sheet](<interlink_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 57 TC / 61 TD: **TC-051974**..TC-051995, TC-051997..TC-052019, TC-052021..TC-052022, TC-052100..TC-052101, TC-052103..TC-052104, TC-052116..TC-052119, TC-052121..TC-052122 ([BR sheet](<maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 57 TC / 61 TD: TC-051762..TC-051782, TC-051784..TC-051806, TC-051808..TC-051810, TC-051888..TC-051889, TC-051891..TC-051892, TC-051904..TC-051907, TC-051909..TC-051910 ([BR sheet](<nyce_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 57 TC / 61 TD: TC-051320..TC-051340, TC-051342..TC-051364, TC-051366..TC-051368, TC-051446..TC-051447, TC-051449..TC-051450, TC-051462..TC-051465, TC-051467..TC-051468 ([BR sheet](<pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 55 TC / 59 TD: TC-052582..TC-052602, TC-052604..TC-052625, TC-052627..TC-052628, TC-052703..TC-052704, TC-052706..TC-052707, TC-052719..TC-052722, TC-052724..TC-052725 ([BR sheet](<shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 57 TC / 61 TD: TC-051469..TC-051489, TC-051491..TC-051513, TC-051515..TC-051517, TC-051595..TC-051596, TC-051598..TC-051599, TC-051611..TC-051614, TC-051616..TC-051617 ([BR sheet](<star_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-008` · High

</td>
<td align="left" valign="top">

**The TLV items in EMV Chip Data include the Application Identifier (tag 9F06) or the Dedicated File Name (tag 84).**<br><br>**Why this is a defect:** 2026-5 states that, for the EMV transaction to be processed properly, the AID TLV (tag 9F06) or the Dedicated File Name (tag 84) must be included in EMV Chip Data.<br><br>**Effect:** Without an application identifier the host cannot process the EMV transaction properly, so the intended chip flow is not exercised.<br><br>**Fix:** Add a 9F06 or 84 TLV item for the card application to EMV Chip Data and update the lengths.<br><br>**Review:** ❌ confirmed - The PINless EMV request's EMV Chip Data has neither tag 9F06 nor tag 84; Element 190 (p.478) requires one of them for the EMV transaction to be processed properly, and 10.3.1 (p.106) makes POS PINless EMV transactions eligible only with the US Common Debit AID.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Note: For the EMV transaction to be processed properly, the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included in Data Element No. 190 (EMV Chip Data)." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=478>)

</td>
<td align="left" valign="top">

**BR `maestro_direct_pinless_debit`**<br>**Worked example - TC-051974** (BR6_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051974.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/maestro_direct_pinless_debit/test_data/TD-TC-051974.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999994617267719",
      "CardDiscretionaryBlockData": "300920121058765",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "519741",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260858B39998776503029F2701809F3303E0F0C89F34035E03029F3501229F3602F0F69F3704400444579F41030128509F530152",  // ❌ ACTUAL "01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260858B39998776503029F2701809F3303E0F0C89F34035E03029F3501229F3602F0F69F3704400444579F41030128509F530152" → ✅ EXPECTED: tag 9F06 or 84 present  [D-EMV-008]
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipData**<br>• **Actual** = `01225F2A02084082025800950580000480009A032601189C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260858B39998776503029F2701809F3303E0F0C89F34035E03029F3501229F3602F0F69F3704400444579F41030128509F530152` ❌<br>• **Expected** = tag 9F06 or 84 present ✅<br>• **Note**: tags present: 5F2A,82,95,9A,9C,9F02,9F03,9F10,9F1A,9F1E,9F26,9F27,9F33,9F34,9F35,9F36,9F37,9F41,9F53<br><br>**Check by hand:** [TD-TC-051974.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/maestro_direct_pinless_debit/test_data/TD-TC-051974.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipData` → [PDF p.478](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=478>)

</td>
</tr>
</tbody>
</table>

---

## Defect 4: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**17 of 17 BRs; 51 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 51 · `needs_client_input` 51 · `requires_review` 51<br>• `a_toda_hora_banco_popular_pinless_debit` - 2 TC / 2 TD: TC-051917, TC-051947 ([BR sheet](<a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>))<br>• `a_toda_hora_global_pinless_debit` - 1 TC / 1 TD: TC-052762 ([BR sheet](<a_toda_hora_global_pinless_debit/Defect_Report.md>))<br>• `accel_pinless_debit` - 5 TC / 5 TD: **TC-051624**, TC-051648, TC-051671, TC-051701, TC-051723 ([BR sheet](<accel_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_direct_pinless_debit` - 2 TC / 2 TD: TC-052255, TC-052285 ([BR sheet](<bank_of_america_direct_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_pinless_debit` - 2 TC / 2 TD: TC-052129, TC-052159 ([BR sheet](<bank_of_america_paypoint_pinless_debit/Defect_Report.md>))<br>• `connectpay_pinless_debit` - 1 TC / 1 TD: TC-052318 ([BR sheet](<connectpay_pinless_debit/Defect_Report.md>))<br>• `credit_union_24_fid_pinless_debit` - 2 TC / 2 TD: TC-052795, TC-052825 ([BR sheet](<credit_union_24_fid_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 5 TC / 5 TD: TC-052444, TC-052468, TC-052491, TC-052521, TC-052543 ([BR sheet](<interlink_pinless_debit/Defect_Report.md>))<br>• `jeanie_direct_pinless_debit` - 2 TC / 2 TD: TC-052921, TC-052951 ([BR sheet](<jeanie_direct_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 5 TC / 5 TD: TC-051980, TC-052005, TC-052029, TC-052060, TC-052083 ([BR sheet](<maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 4 TC / 4 TD: TC-051768, TC-051817, TC-051848, TC-051871 ([BR sheet](<nyce_pinless_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_pinless_debit` - 2 TC / 2 TD: TC-052858, TC-052888 ([BR sheet](<optis_omaha_cycle_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 5 TC / 5 TD: TC-051326, TC-051351, TC-051375, TC-051406, TC-051429 ([BR sheet](<pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 5 TC / 5 TD: TC-052588, TC-052612, TC-052635, TC-052665, TC-052687 ([BR sheet](<shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 4 TC / 4 TD: TC-051475, TC-051524, TC-051555, TC-051578 ([BR sheet](<star_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_direct_pinless_debit` - 2 TC / 2 TD: TC-052381, TC-052411 ([BR sheet](<wells_fargo_direct_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_pinless_debit` - 2 TC / 2 TD: TC-052192, TC-052222 ([BR sheet](<wells_fargo_paypoint_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=583>)

</td>
<td align="left" valign="top">

**BR `accel_pinless_debit`**<br>**Worked example - TC-051624** (BR3_TS1_TC10) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051624.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051624.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999997000675794",
      "CardDiscretionaryBlockData": "270920142040616",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516241",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "063",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        },
        {
          "VariableInformationIndicator": "039",
          "VariableInformationLength": "008",
          "VariableInformation": "84283256"  // ❌ ACTUAL "84283256" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601099C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260852E3DF4283A879D39F2701809F3303E0F0C89F34035E03029F3501229F3602F0819F370452AA2A439F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `84283256` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '84283256' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-051624.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051624.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.582](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

---

## Defect 5: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**17 of 17 BRs; 55 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 55 · `needs_client_input` 14 · `requires_review` 55<br>• `a_toda_hora_banco_popular_pinless_debit` - 2 TC / 2 TD: TC-051934, TC-051961 ([BR sheet](<a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>))<br>• `a_toda_hora_global_pinless_debit` - 2 TC / 2 TD: TC-052749, TC-052776 ([BR sheet](<a_toda_hora_global_pinless_debit/Defect_Report.md>))<br>• `accel_pinless_debit` - 5 TC / 5 TD: **TC-051640**, TC-051663, TC-051688, TC-051715, TC-051737 ([BR sheet](<accel_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_direct_pinless_debit` - 2 TC / 2 TD: TC-052272, TC-052299 ([BR sheet](<bank_of_america_direct_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_pinless_debit` - 2 TC / 2 TD: TC-052146, TC-052173 ([BR sheet](<bank_of_america_paypoint_pinless_debit/Defect_Report.md>))<br>• `connectpay_pinless_debit` - 2 TC / 2 TD: TC-052335, TC-052362 ([BR sheet](<connectpay_pinless_debit/Defect_Report.md>))<br>• `credit_union_24_fid_pinless_debit` - 2 TC / 2 TD: TC-052812, TC-052839 ([BR sheet](<credit_union_24_fid_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 5 TC / 5 TD: TC-052460, TC-052483, TC-052508, TC-052535, TC-052557 ([BR sheet](<interlink_pinless_debit/Defect_Report.md>))<br>• `jeanie_direct_pinless_debit` - 2 TC / 2 TD: TC-052938, TC-052965 ([BR sheet](<jeanie_direct_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 5 TC / 5 TD: TC-051997, TC-052021, TC-052047, TC-052075, TC-052098 ([BR sheet](<maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 5 TC / 5 TD: TC-051784, TC-051808, TC-051834, TC-051862, TC-051885 ([BR sheet](<nyce_pinless_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_pinless_debit` - 2 TC / 2 TD: TC-052875, TC-052902 ([BR sheet](<optis_omaha_cycle_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 5 TC / 5 TD: TC-051342, TC-051366, TC-051392, TC-051420, TC-051443 ([BR sheet](<pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 5 TC / 5 TD: TC-052604, TC-052627, TC-052652, TC-052679, TC-052701 ([BR sheet](<shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 5 TC / 5 TD: TC-051491, TC-051515, TC-051541, TC-051569, TC-051592 ([BR sheet](<star_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_direct_pinless_debit` - 2 TC / 2 TD: TC-052398, TC-052425 ([BR sheet](<wells_fargo_direct_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_pinless_debit` - 2 TC / 2 TD: TC-052209, TC-052236 ([BR sheet](<wells_fargo_paypoint_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)

</td>
<td align="left" valign="top">

**BR `accel_pinless_debit`**<br>**Worked example - TC-051640** (BR3_TS1_TC25) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051640.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051640.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999997000675794",
      "CardDiscretionaryBlockData": "270920142040616",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516401",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "096",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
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
      "EMVChipData": "01225F2A02084082025800950580000480009A032601279C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D2D8DDA8DE74BA6D9F2701809F3303E0F0C89F34035E03029F3501229F3602C9429F370403CFA0599F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-051640.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051640.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.567](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

---

## Defect 6: Step message label does not match the transaction actually sent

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

**17 of 17 BRs; 17 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 17 · `requires_review` 17<br>• `a_toda_hora_banco_popular_pinless_debit` - 1 TC / 0 TD: **TC-051966** ([BR sheet](<a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>))<br>• `a_toda_hora_global_pinless_debit` - 1 TC / 0 TD: TC-052781 ([BR sheet](<a_toda_hora_global_pinless_debit/Defect_Report.md>))<br>• `accel_pinless_debit` - 1 TC / 0 TD: TC-051748 ([BR sheet](<accel_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_direct_pinless_debit` - 1 TC / 0 TD: TC-052304 ([BR sheet](<bank_of_america_direct_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_pinless_debit` - 1 TC / 0 TD: TC-052178 ([BR sheet](<bank_of_america_paypoint_pinless_debit/Defect_Report.md>))<br>• `connectpay_pinless_debit` - 1 TC / 0 TD: TC-052367 ([BR sheet](<connectpay_pinless_debit/Defect_Report.md>))<br>• `credit_union_24_fid_pinless_debit` - 1 TC / 0 TD: TC-052844 ([BR sheet](<credit_union_24_fid_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 1 TC / 0 TD: TC-052568 ([BR sheet](<interlink_pinless_debit/Defect_Report.md>))<br>• `jeanie_direct_pinless_debit` - 1 TC / 0 TD: TC-052970 ([BR sheet](<jeanie_direct_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 1 TC / 0 TD: TC-052109 ([BR sheet](<maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 1 TC / 0 TD: TC-051897 ([BR sheet](<nyce_pinless_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_pinless_debit` - 1 TC / 0 TD: TC-052907 ([BR sheet](<optis_omaha_cycle_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 1 TC / 0 TD: TC-051455 ([BR sheet](<pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 1 TC / 0 TD: TC-052712 ([BR sheet](<shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 1 TC / 0 TD: TC-051604 ([BR sheet](<star_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_direct_pinless_debit` - 1 TC / 0 TD: TC-052430 ([BR sheet](<wells_fargo_direct_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_pinless_debit` - 1 TC / 0 TD: TC-052241 ([BR sheet](<wells_fargo_paypoint_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=545>)

</td>
<td align="left" valign="top">

**BR `a_toda_hora_banco_popular_pinless_debit`**<br>**Worked example - TC-051966** (BR5_TS3_TC4) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / MAGSTRIPE; step 1 return (Transaction Type 7, entry mode 90) → Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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
  "requires_prior_outcome": "approved",
  "prior_outcome_basis": {
    "rule_id": "E5-APPROVAL-NUMBER-ON-REVERSALS",
    "page": 368,
    "quote": "Required on reversals for matching information to the original purchase.",
    "why": "needs Approval Number from the earlier response"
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

<br>**Step 1 - return - Financial Transaction Request** ([TD-TC-051966.step1.return.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-051966.step1.return.json>))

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
        "TransactionType": "7",
        "CardType": "011"
      },
      "AccountNumber": "9999990460129675",
      "CardDiscretionaryBlockData": "320410106265335",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "519661",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "033",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    }
  }
}
```

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-051966.step2.void-return.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/a_toda_hora_banco_popular_pinless_debit/test_data/TD-TC-051966.step2.void-return.json>))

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
        "TransactionType": "U",
        "CardType": "011"
      },
      "AccountNumber": "9999990460129675",
      "CardDiscretionaryBlockData": "320410106265335",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "519661",
      "ApprovalNumber": "LH2VLW",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

---

## Defect 7: Time-out reversal does not carry the terminal local date and time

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

**17 of 17 BRs; 275 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 275 · `needs_client_input` 111 · `requires_review` 275<br>• `a_toda_hora_banco_popular_pinless_debit` - 10 TC / 14 TD: TC-051925..TC-051926, TC-051928..TC-051930, TC-051952..TC-051953, TC-051955..TC-051957 ([BR sheet](<a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>))<br>• `a_toda_hora_global_pinless_debit` - 10 TC / 14 TD: TC-052740..TC-052741, TC-052743..TC-052745, TC-052767..TC-052768, TC-052770..TC-052772 ([BR sheet](<a_toda_hora_global_pinless_debit/Defect_Report.md>))<br>• `accel_pinless_debit` - 25 TC / 35 TD: **TC-051631**..TC-051632, TC-051634..TC-051636, TC-051654..TC-051655, TC-051657..TC-051659, TC-051679..TC-051680, TC-051682..TC-051684, TC-051706..TC-051707, TC-051709..TC-051711, TC-051728..TC-051729, TC-051731..TC-051733 ([BR sheet](<accel_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_direct_pinless_debit` - 10 TC / 14 TD: TC-052263..TC-052264, TC-052266..TC-052268, TC-052290..TC-052291, TC-052293..TC-052295 ([BR sheet](<bank_of_america_direct_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_pinless_debit` - 10 TC / 14 TD: TC-052137..TC-052138, TC-052140..TC-052142, TC-052164..TC-052165, TC-052167..TC-052169 ([BR sheet](<bank_of_america_paypoint_pinless_debit/Defect_Report.md>))<br>• `connectpay_pinless_debit` - 10 TC / 14 TD: TC-052326..TC-052327, TC-052329..TC-052331, TC-052353..TC-052354, TC-052356..TC-052358 ([BR sheet](<connectpay_pinless_debit/Defect_Report.md>))<br>• `credit_union_24_fid_pinless_debit` - 10 TC / 14 TD: TC-052803..TC-052804, TC-052806..TC-052808, TC-052830..TC-052831, TC-052833..TC-052835 ([BR sheet](<credit_union_24_fid_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 25 TC / 35 TD: TC-052451..TC-052452, TC-052454..TC-052456, TC-052474..TC-052475, TC-052477..TC-052479, TC-052499..TC-052500, TC-052502..TC-052504, TC-052526..TC-052527, TC-052529..TC-052531, TC-052548..TC-052549, TC-052551..TC-052553 ([BR sheet](<interlink_pinless_debit/Defect_Report.md>))<br>• `jeanie_direct_pinless_debit` - 10 TC / 14 TD: TC-052929..TC-052930, TC-052932..TC-052934, TC-052956..TC-052957, TC-052959..TC-052961 ([BR sheet](<jeanie_direct_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 25 TC / 35 TD: TC-051988..TC-051989, TC-051991..TC-051993, TC-052012..TC-052013, TC-052015..TC-052017, TC-052038..TC-052039, TC-052041..TC-052043, TC-052066..TC-052067, TC-052069..TC-052071, TC-052089..TC-052090, TC-052092..TC-052094 ([BR sheet](<maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 25 TC / 35 TD: TC-051775..TC-051776, TC-051778..TC-051780, TC-051799..TC-051800, TC-051802..TC-051804, TC-051825..TC-051826, TC-051828..TC-051830, TC-051853..TC-051854, TC-051856..TC-051858, TC-051876..TC-051877, TC-051879..TC-051881 ([BR sheet](<nyce_pinless_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_pinless_debit` - 10 TC / 14 TD: TC-052866..TC-052867, TC-052869..TC-052871, TC-052893..TC-052894, TC-052896..TC-052898 ([BR sheet](<optis_omaha_cycle_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 25 TC / 35 TD: TC-051333..TC-051334, TC-051336..TC-051338, TC-051357..TC-051358, TC-051360..TC-051362, TC-051383..TC-051384, TC-051386..TC-051388, TC-051411..TC-051412, TC-051414..TC-051416, TC-051434..TC-051435, TC-051437..TC-051439 ([BR sheet](<pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 25 TC / 35 TD: TC-052595..TC-052596, TC-052598..TC-052600, TC-052618..TC-052619, TC-052621..TC-052623, TC-052643..TC-052644, TC-052646..TC-052648, TC-052670..TC-052671, TC-052673..TC-052675, TC-052692..TC-052693, TC-052695..TC-052697 ([BR sheet](<shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 25 TC / 35 TD: TC-051482..TC-051483, TC-051485..TC-051487, TC-051506..TC-051507, TC-051509..TC-051511, TC-051532..TC-051533, TC-051535..TC-051537, TC-051560..TC-051561, TC-051563..TC-051565, TC-051583..TC-051584, TC-051586..TC-051588 ([BR sheet](<star_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_direct_pinless_debit` - 10 TC / 14 TD: TC-052389..TC-052390, TC-052392..TC-052394, TC-052416..TC-052417, TC-052419..TC-052421 ([BR sheet](<wells_fargo_direct_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_pinless_debit` - 10 TC / 14 TD: TC-052200..TC-052201, TC-052203..TC-052205, TC-052227..TC-052228, TC-052230..TC-052232 ([BR sheet](<wells_fargo_paypoint_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-016` · Low

</td>
<td align="left" valign="top">

**A time-out reversal should carry the terminal Local Date and Local Time.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says merchants should also send terminal local date and time for Time-out Reversal transactions.<br><br>**Effect:** The host cannot pass the reversal's local date and time to the card association.<br><br>**Fix:** Populate Local Date and Local Time (MMDDYYHHMM) on the time-out reversal step.<br><br>**Review:** ❌ confirmed - The PINless time-out reversal leaves Local Date and Local Time empty; Element 49 (p.388) says merchants should also send the terminal local date and time for Time out Reversal transactions, as BUYPASS otherwise cannot send it to the associations, and 10.3.2 (p.106) lists the Time-out Reversal as a supported PINless POS Debit transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=388>)

</td>
<td align="left" valign="top">

**BR `accel_pinless_debit`**<br>**Worked example - TC-051631** (BR3_TS1_TC17) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-051631.step1.purchase.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051631.step1.purchase.json>))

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
        "CardType": "011"
      },
      "AccountNumber": "9999994283635777",
      "CardDiscretionaryBlockData": "280420184636131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516311",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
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
          "VariableInformationIndicator": "021",
          "VariableInformationLength": "001",
          "VariableInformation": "1"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0178",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "",
      "EMVChipDataLength": "248",
      "EMVChipData": "01225F2A02084082025800950580000480009A032601059C01009F02060000000015009F03060000000000009F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260859E982199A158A419F2701809F3303E0F0C89F34035E03029F3501229F360234469F37043C55CCBB9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - timeout_reversal - Financial Transaction Request** ([TD-TC-051631.step2.timeout-reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051631.step2.timeout-reversal.json>))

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
      "AccountNumber": "9999994283635777",
      "CardDiscretionaryBlockData": "280420184636131",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "516311",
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

**What is wrong:** Step 2 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the terminal local date and time (MMDDYYHHMM) ✅<br>• **Note**: time-out reversal at step 2<br><br>**Check by hand:** [TD-TC-051631.step2.timeout-reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/17Brs_14_Dec/accel_pinless_debit/test_data/TD-TC-051631.step2.timeout-reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

Generated by atl105-request-validation 0.1.0 · 2026-12-14 14:51 UTC
