# Full-run-11_Dec - voyager_fleet (BR94 BUYPASS ATL105 Voyager Fleet): Defect Sheet - confirmed request-level defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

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

[Full-run-11_Dec/voyager_fleet](<../../../Full-run-11_Dec/voyager_fleet>) - BR `voyager_fleet` (BR94 BUYPASS ATL105 Voyager Fleet, build `full-atl105-5a42950022`), validated only from this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

288 TCs (255 positive / 33 negative; 145 multi-step) · 489 test data files · 154 scenarios · 1 BR

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 288; **status_reasons:** `pending_sme` 288 · `needs_client_input` 288 · `requires_review` 278 (of 288 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 288 of these test cases (status_reasons: `pending_sme` 288 · `needs_client_input` 288 · `requires_review` 278).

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

Rules on 100%: 489/489 test data files and 288/288 test cases evaluated by 142 rules; AI review: 44/44 failure patterns reviewed

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**23 defects** (18 test data · 5 test design · 0 BR / scenario) in 288 test cases and 489 test data files; High 13 · Medium 8 · Low 2. The `D-` numbers are the same in the consolidated sheet, where a defect found in several BRs is listed once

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
<tr><td>1</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>278</td><td>437</td></tr>
<tr><td>2</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>73</td><td>117</td></tr>
<tr><td>3</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>97</td><td>101</td></tr>
<tr><td>4</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>71</td><td>78</td></tr>
<tr><td>5</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>42</td><td>42</td></tr>
<tr><td>6</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>7</td><td>7</td></tr>
<tr><td>7</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>7</td><td>7</td></tr>
<tr><td>8</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>9</td><td><code>D-MSG-009</code> Loyalty Card Data Segment is sent without its Segment Type 108</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>10</td><td><code>D-PRS-007</code> Loyalty Program ID missing from the Loyalty Card Data Segment</td><td>Test data defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>11</td><td><code>D-LIF-013</code> Follow-up references an original transaction of the wrong type</td><td>Test design defect</td><td>High</td><td>14</td><td>0</td></tr>
<tr><td>12</td><td><code>D-PRG-004</code> EMV request sent for a transaction type not supported for EMV</td><td>Test design defect</td><td>High</td><td>3</td><td>3</td></tr>
<tr><td>13</td><td><code>D-DSN-005</code> Negative test does not actually break the constraint it targets</td><td>Test design defect</td><td>High</td><td>1</td><td>1</td></tr>
<tr><td>14</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>278</td><td>430</td></tr>
<tr><td>15</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>222</td><td>251</td></tr>
<tr><td>16</td><td><code>D-EMV-011</code> EMV Additional Information must use indicator 001 with EMVYES or EMVNOT</td><td>Test data defect</td><td>Medium</td><td>97</td><td>101</td></tr>
<tr><td>17</td><td><code>D-EMV-010</code> EMV Card Sequence Number must match tag 5F34, or be three spaces</td><td>Test data defect</td><td>Medium</td><td>96</td><td>100</td></tr>
<tr><td>18</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>19</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>20</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>7</td><td>7</td></tr>
<tr><td>21</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>1</td><td>1</td></tr>
<tr><td>22</td><td><code>D-CIT-001</code> ATL105 quote not found on the cited 2026-5 page</td><td>Test design defect</td><td>Low</td><td>278</td><td>0</td></tr>
<tr><td>23</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>1</td><td>0</td></tr>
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

**278 test cases · 437 test data files** (255 positive / 23 negative)<br>**DEV status of these test cases:** `pending_sme` 278 · `needs_client_input` 278 · `requires_review` 278<br>**Example:** **TC-025009**<br>**Test case IDs:** TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059..TC-025060, TC-025063..TC-025072, TC-025074..TC-025083, TC-025085..TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174..TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240..TC-025241, TC-025243..TC-025246, TC-025248..TC-025249, TC-025254..TC-025257, TC-025260..TC-025268, TC-025270..TC-025272, TC-025274..TC-025275, TC-025277..TC-025280, TC-025282..TC-025283, TC-025288..TC-025291, TC-025294..TC-025301, TC-025303..TC-025305, TC-025307..TC-025308, TC-025310..TC-025313, TC-025315..TC-025316, TC-025321..TC-025324, TC-025327..TC-025335, TC-025337..TC-025339, TC-025341..TC-025346, TC-025348..TC-025353, TC-025355..TC-025358, TC-025360..TC-025379, TC-025388<br>

<details><summary>All 278 test cases (ID - name)</summary>

• **TC-025009** (BR94_TS1_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-025012 (BR94_TS1_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025013 (BR94_TS1_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025014 (BR94_TS1_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025015 (BR94_TS1_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025016 (BR94_TS1_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025017 (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025018 (BR94_TS1_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025019 (BR94_TS1_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025020 (BR94_TS1_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025023 (BR94_TS2_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-025025 (BR94_TS2_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025026 (BR94_TS2_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025027 (BR94_TS2_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025028 (BR94_TS2_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025029 (BR94_TS2_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025031 (BR94_TS2_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025032 (BR94_TS2_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025033 (BR94_TS2_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025036 (BR94_TS3_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-025039 (BR94_TS3_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-025040 (BR94_TS3_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-025041 (BR94_TS3_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025042 (BR94_TS3_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025043 (BR94_TS3_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025044 (BR94_TS3_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025045 (BR94_TS3_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025046 (BR94_TS3_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025048 (BR94_TS4_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025050 (BR94_TS4_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025051 (BR94_TS4_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025052 (BR94_TS4_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025053 (BR94_TS4_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025054 (BR94_TS4_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025055 (BR94_TS4_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025056 (BR94_TS4_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025057 (BR94_TS4_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025059 (BR94_TS4_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025060 (BR94_TS5_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025063 (BR94_TS5_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025064 (BR94_TS5_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025065 (BR94_TS5_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025066 (BR94_TS5_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025067 (BR94_TS5_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025068 (BR94_TS5_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025069 (BR94_TS5_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025070 (BR94_TS5_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025071 (BR94_TS5_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025072 (BR94_TS6_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025074 (BR94_TS6_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025075 (BR94_TS6_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025076 (BR94_TS6_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025077 (BR94_TS6_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025078 (BR94_TS6_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025079 (BR94_TS6_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025080 (BR94_TS6_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025081 (BR94_TS6_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025082 (BR94_TS6_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025083 (BR94_TS7_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025085 (BR94_TS7_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025086 (BR94_TS7_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025087 (BR94_TS7_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025088 (BR94_TS7_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025089 (BR94_TS7_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025090 (BR94_TS7_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025091 (BR94_TS7_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025092 (BR94_TS7_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025093 (BR94_TS7_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025094 (BR94_TS8_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-025096 (BR94_TS8_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-025097 (BR94_TS8_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025098 (BR94_TS8_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025099 (BR94_TS8_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Customer Name → approved<br>• TC-025101 (BR94_TS8_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025102 (BR94_TS8_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Cardholder Language → approved<br>• TC-025107 (BR94_TS8_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-025108 (BR94_TS8_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025109 (BR94_TS8_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025110 (BR94_TS8_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = online_pin → approved<br>• TC-025111 (BR94_TS8_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (final-amount transaction with the table sent) → issuer_decides<br>• TC-025112 (BR94_TS8_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025116 (BR94_TS8_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-025117 (BR94_TS8_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-025118 (BR94_TS8_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025119 (BR94_TS8_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025120 (BR94_TS8_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025121 (BR94_TS8_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025122 (BR94_TS8_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025123 (BR94_TS8_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025124 (BR94_TS8_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025125 (BR94_TS8_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025126 (BR94_TS8_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025127 (BR94_TS8_TC26) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025129 (BR94_TS8_TC27) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025131 (BR94_TS8_TC28) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025133 (BR94_TS8_TC29) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025134 (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025135 (BR94_TS8_TC31) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-025136 (BR94_TS8_TC32) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME<br>• TC-025137 (BR94_TS8_TC33) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-025138 (BR94_TS8_TC34) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-025139 (BR94_TS9_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-025141 (BR94_TS9_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-025142 (BR94_TS9_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025143 (BR94_TS9_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025144 (BR94_TS9_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Customer Name → approved<br>• TC-025146 (BR94_TS9_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025147 (BR94_TS9_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Cardholder Language → approved<br>• TC-025152 (BR94_TS9_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025153 (BR94_TS9_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025154 (BR94_TS9_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = online_pin → approved<br>• TC-025155 (BR94_TS9_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025159 (BR94_TS9_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025160 (BR94_TS9_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025161 (BR94_TS9_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025162 (BR94_TS9_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025163 (BR94_TS9_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025164 (BR94_TS9_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025165 (BR94_TS9_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025166 (BR94_TS9_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025167 (BR94_TS9_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025168 (BR94_TS9_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025170 (BR94_TS9_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025172 (BR94_TS9_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025174 (BR94_TS9_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025175 (BR94_TS10_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-025177 (BR94_TS10_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-025178 (BR94_TS10_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025179 (BR94_TS10_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025180 (BR94_TS10_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-025182 (BR94_TS10_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-025183 (BR94_TS10_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-025188 (BR94_TS10_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-025189 (BR94_TS10_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-025190 (BR94_TS10_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-025191 (BR94_TS10_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved<br>• TC-025194 (BR94_TS10_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-025195 (BR94_TS10_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025196 (BR94_TS10_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025197 (BR94_TS10_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-025198 (BR94_TS10_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-025199 (BR94_TS10_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025200 (BR94_TS10_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025201 (BR94_TS10_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025203 (BR94_TS10_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025205 (BR94_TS10_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025207 (BR94_TS10_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-025208 (BR94_TS11_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025210 (BR94_TS11_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025211 (BR94_TS11_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025212 (BR94_TS11_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025213 (BR94_TS11_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025215 (BR94_TS11_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025216 (BR94_TS11_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025221 (BR94_TS11_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025222 (BR94_TS11_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025223 (BR94_TS11_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025224 (BR94_TS11_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025227 (BR94_TS11_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025228 (BR94_TS11_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025229 (BR94_TS11_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025230 (BR94_TS11_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025231 (BR94_TS11_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025232 (BR94_TS11_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025233 (BR94_TS11_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025234 (BR94_TS11_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025236 (BR94_TS11_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025237 (BR94_TS11_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025238 (BR94_TS11_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025240 (BR94_TS11_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025241 (BR94_TS12_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025243 (BR94_TS12_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025244 (BR94_TS12_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025245 (BR94_TS12_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025246 (BR94_TS12_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025248 (BR94_TS12_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025249 (BR94_TS12_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025254 (BR94_TS12_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025255 (BR94_TS12_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025256 (BR94_TS12_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025257 (BR94_TS12_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025260 (BR94_TS12_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-025261 (BR94_TS12_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025262 (BR94_TS12_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025263 (BR94_TS12_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025264 (BR94_TS12_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025265 (BR94_TS12_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025266 (BR94_TS12_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025267 (BR94_TS12_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025268 (BR94_TS12_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025270 (BR94_TS12_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025271 (BR94_TS12_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025272 (BR94_TS12_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025274 (BR94_TS12_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025275 (BR94_TS13_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025277 (BR94_TS13_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025278 (BR94_TS13_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025279 (BR94_TS13_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025280 (BR94_TS13_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025282 (BR94_TS13_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025283 (BR94_TS13_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025288 (BR94_TS13_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025289 (BR94_TS13_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025290 (BR94_TS13_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025291 (BR94_TS13_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025294 (BR94_TS13_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025295 (BR94_TS13_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025296 (BR94_TS13_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025297 (BR94_TS13_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025298 (BR94_TS13_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025299 (BR94_TS13_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025300 (BR94_TS13_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025301 (BR94_TS13_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025303 (BR94_TS13_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025304 (BR94_TS13_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025305 (BR94_TS13_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025307 (BR94_TS13_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025308 (BR94_TS14_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025310 (BR94_TS14_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025311 (BR94_TS14_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025312 (BR94_TS14_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025313 (BR94_TS14_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025315 (BR94_TS14_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025316 (BR94_TS14_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025321 (BR94_TS14_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025322 (BR94_TS14_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025323 (BR94_TS14_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025324 (BR94_TS14_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025327 (BR94_TS14_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-025328 (BR94_TS14_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025329 (BR94_TS14_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025330 (BR94_TS14_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025331 (BR94_TS14_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025332 (BR94_TS14_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025333 (BR94_TS14_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025334 (BR94_TS14_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025335 (BR94_TS14_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025337 (BR94_TS14_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025338 (BR94_TS14_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025339 (BR94_TS14_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025341 (BR94_TS14_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025342 (BR94_TS15_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-025343 (BR94_TS15_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025344 (BR94_TS15_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025345 (BR94_TS15_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025346 (BR94_TS15_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025348 (BR94_TS15_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-025349 (BR94_TS16_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-025350 (BR94_TS16_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025351 (BR94_TS16_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025352 (BR94_TS16_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025353 (BR94_TS16_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025355 (BR94_TS17_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-025356 (BR94_TS17_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025357 (BR94_TS17_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025358 (BR94_TS17_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025360 (BR94_TS18_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025361 (BR94_TS18_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025362 (BR94_TS18_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025363 (BR94_TS18_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025364 (BR94_TS18_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025365 (BR94_TS19_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025366 (BR94_TS19_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025367 (BR94_TS19_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025368 (BR94_TS19_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025369 (BR94_TS19_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025370 (BR94_TS20_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025371 (BR94_TS20_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025372 (BR94_TS20_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025373 (BR94_TS20_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025374 (BR94_TS20_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025375 (BR94_TS21_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025376 (BR94_TS21_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025377 (BR94_TS21_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025378 (BR94_TS21_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025379 (BR94_TS21_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025388 (BR94_TS1_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count; same generator pattern in every program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-025009** (BR94_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "801689319221133780421296",
      "CardDiscretionaryBlockData": "082266676442999608547718961340489870511124626928309",
      "EncryptedPINBlockData": "ED255128A015D677A5A6BC1E29342F1CC2CB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250091",
      "ApprovalNumber": "RB51C5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4407918630",
      "JobNumber": "5085317237",
      "DriverIdentificationNumber": "0076647387",
      "FleetEmployeeNumber": "0630813595",
      "License": "3820823143",
      "JobID": "074207575785",
      "Department": "276313572971",
      "CustomerData": "290611596410",
      "UserID": "103444230976",
      "VehicleID": "14196971",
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
      "EMVAdditionalInformation": "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `165` ❌<br>• **Expected** = 183 ✅<br>• **Corrected value** = `183`<br>• **Note**: fields+separators=183; field data only=166<br><br>**Check by hand:** [TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 437 occurrences of D-MSG-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>2</td><td>TC-025123 (step 2), TC-025164 (step 2)</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>90</td><td>TC-025009, TC-025012, TC-025013, TC-025014, TC-025014 (step 3), TC-025015, TC-025016, TC-025017, TC-025018, TC-025019, TC-025020, TC-025023, TC-025025, TC-025026, TC-025027, TC-025027 (step 3), TC-025028, TC-025029, TC-025030, TC-025031, TC-025032, TC-025033, TC-025094, TC-025096, TC-025097, TC-025098, TC-025099, TC-025101, TC-025102, TC-025107, TC-025108, TC-025109, TC-025110, TC-025111, TC-025112, TC-025116, TC-025117, TC-025118, TC-025119, TC-025120, TC-025121, TC-025122, TC-025123, TC-025124, TC-025125, TC-025126, TC-025127, TC-025129, TC-025131, TC-025133, TC-025134, TC-025135, TC-025137, TC-025138, TC-025139, TC-025141, TC-025142, TC-025143, TC-025144, TC-025146, TC-025147, TC-025152, TC-025153, TC-025154, TC-025155, TC-025159, TC-025160, TC-025161, TC-025162, TC-025163, TC-025164, TC-025165, TC-025166, TC-025167, TC-025168, TC-025170, TC-025172, TC-025174, TC-025342, TC-025343, TC-025344, TC-025345, TC-025346, TC-025348, TC-025349, TC-025350, TC-025351, TC-025352, TC-025353, TC-025388</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>111</code></td><td>129</td><td>2</td><td>TC-025266 (step 2), TC-025299 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>118</code></td><td>136</td><td>119</td><td>TC-025060, TC-025063, TC-025063 (step 2), TC-025064, TC-025064 (step 2), TC-025065, TC-025065 (step 2), TC-025065 (step 3), TC-025066, TC-025066 (step 2), TC-025067, TC-025067 (step 2), TC-025067 (step 3), TC-025067 (step 4), TC-025068, TC-025068 (step 2), TC-025069, TC-025069 (step 2), TC-025070, TC-025071, TC-025072, TC-025074, TC-025074 (step 2), TC-025075, TC-025075 (step 2), TC-025076, TC-025076 (step 2), TC-025076 (step 3), TC-025077, TC-025077 (step 2), TC-025078, TC-025078 (step 2), TC-025078 (step 3), TC-025078 (step 4), TC-025079, TC-025079 (step 2), TC-025080, TC-025080 (step 2), TC-025081, TC-025082, TC-025241, TC-025243, TC-025244, TC-025245, TC-025246, TC-025248, TC-025249, TC-025254, TC-025255, TC-025256, TC-025257, TC-025260, TC-025261, TC-025261 (step 2), TC-025262, TC-025262 (step 2), TC-025262 (step 3), TC-025263, TC-025263 (step 2), TC-025263 (step 3), TC-025264, TC-025264 (step 2), TC-025265, TC-025265 (step 2), TC-025266, TC-025267, TC-025267 (step 2), TC-025268, TC-025270, TC-025270 (step 2), TC-025271, TC-025272, TC-025274, TC-025275, TC-025277, TC-025278, TC-025279, TC-025280, TC-025282, TC-025283, TC-025288, TC-025289, TC-025290, TC-025291, TC-025294, TC-025294 (step 2), TC-025295, TC-025295 (step 2), TC-025295 (step 3), TC-025296, TC-025296 (step 2), TC-025296 (step 3), TC-025297, TC-025297 (step 2), TC-025298, TC-025298 (step 2), TC-025299, TC-025300, TC-025300 (step 2), TC-025301, TC-025303, TC-025303 (step 2), TC-025304, TC-025305, TC-025307, TC-025365, TC-025366, TC-025366 (step 2), TC-025367, TC-025367 (step 2), TC-025368, TC-025369, TC-025370, TC-025371, TC-025371 (step 2), TC-025372, TC-025372 (step 2), TC-025373, TC-025374</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>158</code></td><td>176</td><td>3</td><td>TC-025199 (step 2), TC-025232 (step 2), TC-025333 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/SegmentLength</code></td><td><code>165</code></td><td>183</td><td>221</td><td>TC-025012 (step 2), TC-025013 (step 2), TC-025014 (step 2), TC-025015 (step 2), TC-025016 (step 2), TC-025016 (step 3), TC-025016 (step 4), TC-025017 (step 2), TC-025018 (step 2), TC-025025 (step 2), TC-025026 (step 2), TC-025027 (step 2), TC-025028 (step 2), TC-025029 (step 2), TC-025029 (step 3), TC-025029 (step 4), TC-025030 (step 2), TC-025031 (step 2), TC-025036, TC-025039, TC-025039 (step 2), TC-025040, TC-025040 (step 2), TC-025041, TC-025041 (step 2), TC-025041 (step 3), TC-025042, TC-025042 (step 2), TC-025043, TC-025043 (step 2), TC-025043 (step 3), TC-025043 (step 4), TC-025044, TC-025044 (step 2), TC-025045, TC-025045 (step 2), TC-025046, TC-025048, TC-025050, TC-025050 (step 2), TC-025051, TC-025051 (step 2), TC-025052, TC-025052 (step 2), TC-025052 (step 3), TC-025053, TC-025053 (step 2), TC-025054, TC-025054 (step 2), TC-025054 (step 3), TC-025054 (step 4), TC-025055, TC-025055 (step 2), TC-025056, TC-025056 (step 2), TC-025057, TC-025059, TC-025083, TC-025085, TC-025085 (step 2), TC-025086, TC-025086 (step 2), TC-025087, TC-025087 (step 2), TC-025087 (step 3), TC-025088, TC-025088 (step 2), TC-025089, TC-025089 (step 2), TC-025089 (step 3), TC-025089 (step 4), TC-025090, TC-025090 (step 2), TC-025091, TC-025091 (step 2), TC-025092, TC-025093, TC-025118 (step 2), TC-025119 (step 2), TC-025119 (step 3), TC-025120 (step 2), TC-025120 (step 3), TC-025121 (step 2), TC-025122 (step 2), TC-025124 (step 2), TC-025125 (step 2), TC-025126 (step 2), TC-025129 (step 2), TC-025136, TC-025159 (step 2), TC-025160 (step 2), TC-025160 (step 3), TC-025161 (step 2), TC-025161 (step 3), TC-025162 (step 2), TC-025163 (step 2), TC-025165 (step 2), TC-025166 (step 2), TC-025167 (step 2), TC-025170 (step 2), TC-025175, TC-025177, TC-025178, TC-025179, TC-025180, TC-025182, TC-025183, TC-025188, TC-025189, TC-025190, TC-025191, TC-025194, TC-025194 (step 2), TC-025195, TC-025195 (step 2), TC-025195 (step 3), TC-025196, TC-025196 (step 2), TC-025196 (step 3), TC-025197, TC-025197 (step 2), TC-025198, TC-025198 (step 2), TC-025199, TC-025200, TC-025200 (step 2), TC-025201, TC-025203, TC-025203 (step 2), TC-025205, TC-025207, TC-025208, TC-025210, TC-025211, TC-025212, TC-025213, TC-025215, TC-025216, TC-025221, TC-025222, TC-025223, TC-025224, TC-025227, TC-025227 (step 2), TC-025228, TC-025228 (step 2), TC-025228 (step 3), TC-025229, TC-025229 (step 2), TC-025229 (step 3), TC-025230, TC-025230 (step 2), TC-025231, TC-025231 (step 2), TC-025232, TC-025233, TC-025233 (step 2), TC-025234, TC-025236, TC-025236 (step 2), TC-025237, TC-025238, TC-025240, TC-025308, TC-025310, TC-025311, TC-025312, TC-025313, TC-025315, TC-025316, TC-025321, TC-025322, TC-025323, TC-025324, TC-025327, TC-025328, TC-025328 (step 2), TC-025329, TC-025329 (step 2), TC-025329 (step 3), TC-025330, TC-025330 (step 2), TC-025330 (step 3), TC-025331, TC-025331 (step 2), TC-025332, TC-025332 (step 2), TC-025333, TC-025334, TC-025334 (step 2), TC-025335, TC-025337, TC-025337 (step 2), TC-025338, TC-025339, TC-025341, TC-025343 (step 2), TC-025344 (step 2), TC-025348 (step 2), TC-025350 (step 2), TC-025351 (step 2), TC-025355, TC-025356, TC-025356 (step 2), TC-025357, TC-025357 (step 2), TC-025358, TC-025360, TC-025361, TC-025361 (step 2), TC-025362, TC-025362 (step 2), TC-025363, TC-025364, TC-025375, TC-025376, TC-025376 (step 2), TC-025377, TC-025377 (step 2), TC-025378, TC-025379</td></tr></tbody></table>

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

**73 test cases · 117 test data files** (68 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 73 · `needs_client_input` 73 · `requires_review` 73<br>**Example:** **TC-025048**<br>**Test case IDs:** TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059, TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240, TC-025355..TC-025358, TC-025360..TC-025364<br>

<details><summary>All 73 test cases (ID - name)</summary>

• TC-025036 (BR94_TS3_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-025039 (BR94_TS3_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-025040 (BR94_TS3_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-025041 (BR94_TS3_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025042 (BR94_TS3_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025043 (BR94_TS3_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025044 (BR94_TS3_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025045 (BR94_TS3_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025046 (BR94_TS3_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• **TC-025048** (BR94_TS4_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025050 (BR94_TS4_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025051 (BR94_TS4_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025052 (BR94_TS4_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025053 (BR94_TS4_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025054 (BR94_TS4_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025055 (BR94_TS4_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025056 (BR94_TS4_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025057 (BR94_TS4_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025059 (BR94_TS4_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025175 (BR94_TS10_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-025177 (BR94_TS10_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-025178 (BR94_TS10_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025179 (BR94_TS10_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025180 (BR94_TS10_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-025182 (BR94_TS10_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-025183 (BR94_TS10_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-025188 (BR94_TS10_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-025189 (BR94_TS10_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-025190 (BR94_TS10_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-025191 (BR94_TS10_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved<br>• TC-025194 (BR94_TS10_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-025195 (BR94_TS10_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025196 (BR94_TS10_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025197 (BR94_TS10_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-025198 (BR94_TS10_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-025199 (BR94_TS10_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025200 (BR94_TS10_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025201 (BR94_TS10_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025203 (BR94_TS10_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025205 (BR94_TS10_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025207 (BR94_TS10_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-025208 (BR94_TS11_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025210 (BR94_TS11_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025211 (BR94_TS11_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025212 (BR94_TS11_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025213 (BR94_TS11_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025215 (BR94_TS11_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025216 (BR94_TS11_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025221 (BR94_TS11_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025222 (BR94_TS11_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025223 (BR94_TS11_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025224 (BR94_TS11_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025227 (BR94_TS11_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025228 (BR94_TS11_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025229 (BR94_TS11_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025230 (BR94_TS11_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025231 (BR94_TS11_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025232 (BR94_TS11_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025233 (BR94_TS11_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025234 (BR94_TS11_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025236 (BR94_TS11_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025237 (BR94_TS11_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025238 (BR94_TS11_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025240 (BR94_TS11_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025355 (BR94_TS17_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-025356 (BR94_TS17_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025357 (BR94_TS17_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025358 (BR94_TS17_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025360 (BR94_TS18_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025361 (BR94_TS18_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025362 (BR94_TS18_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025363 (BR94_TS18_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025364 (BR94_TS18_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=638>)

</td>
<td align="left" valign="top">

**Worked example - TC-025048** (BR94_TS4_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-025048.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025048.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "198420836076997065613347",
      "CardDiscretionaryBlockData": "046104172690981232077826381620096677564598537584983",  // ❌ ACTUAL "046104172690981232077826381620096677564598537584983" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "2E11B35D4852A5A30838BE7E5AFD7F5FC6EA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250481",
      "ApprovalNumber": "2WW1Q7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7996767835",
      "JobNumber": "5313438733",
      "DriverIdentificationNumber": "1310156162",
      "FleetEmployeeNumber": "5490567959",
      "License": "1272959667",
      "JobID": "701798326747",
      "Department": "286049609430",
      "CustomerData": "079315259866",
      "UserID": "884169853511",
      "VehicleID": "14192189",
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

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `046104172690981232077826381620096677564598537584983` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-025048.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025048.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 117 occurrences of D-FLD-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>006480555034482169792051971986100473654546488951752</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025044, TC-025044 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>023441582450262029056537778375043957543051602373777</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025191</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>046104172690981232077826381620096677564598537584983</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025048, TC-025059</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>062849407286418457907172918381692290771010085537489</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>12</td><td>TC-025175, TC-025177, TC-025178, TC-025179, TC-025180, TC-025182, TC-025183, TC-025188, TC-025189, TC-025190, TC-025205, TC-025207</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>070581033149641509434444705273054533412060638011076</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025227, TC-025227 (step 2)</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>074105215316001869553359670960928370733133385693705</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025042, TC-025042 (step 2)</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>080047042570023382503973658615336612609569696760075</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-025228, TC-025228 (step 2), TC-025228 (step 3)</td></tr><tr><td>8</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>087019861356519321459136464766171190432736312169619</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025231, TC-025231 (step 2)</td></tr><tr><td>9</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>113755939122047394394927290959406229354205268828376</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025236, TC-025236 (step 2)</td></tr><tr><td>10</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>115701157364293166453773322462878187192487988686976</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025224</td></tr><tr><td>11</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>128323625193709076071186395815439034916465967338662</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025203, TC-025203 (step 2)</td></tr><tr><td>12</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>137553405367552508274206308890428013181484809355505</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025232 (step 2)</td></tr><tr><td>13</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>178980992794863593235053814776503090868972225628550</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025200, TC-025200 (step 2)</td></tr><tr><td>14</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>207034027068817353101673327296871948798615292379077</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025361, TC-025361 (step 2)</td></tr><tr><td>15</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>218662840575866675804752923292533532574160844242772</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025199 (step 2)</td></tr><tr><td>16</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>221269145009521498197155800007899377325423457860648</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025360, TC-025364</td></tr><tr><td>17</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>223846541664509906987194760708084732424717550741916</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025045, TC-025045 (step 2)</td></tr><tr><td>18</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>229863051820884853834972033576673480458485155989296</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025232</td></tr><tr><td>19</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>232548477788072862258068459752449573153623923983873</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-025196, TC-025196 (step 2), TC-025196 (step 3)</td></tr><tr><td>20</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>260427265862621100464637901486319024782528027507985</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-025195, TC-025195 (step 2), TC-025195 (step 3)</td></tr><tr><td>21</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>284015560561099574982534207963846909129891116463129</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>13</td><td>TC-025208, TC-025210, TC-025211, TC-025212, TC-025213, TC-025215, TC-025216, TC-025221, TC-025222, TC-025223, TC-025237, TC-025238, TC-025240</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>308210799270850460910568410262735866949752170057840</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025199</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>378666510605112683419975588031684724725054789621117</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025056, TC-025056 (step 2)</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>382361561954103194781102319402173562848437429265769</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025036</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>386341545486805722479684530189271205951578398435518</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-025052, TC-025052 (step 2), TC-025052 (step 3)</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>424644366942648813773364850992352689153275759767784</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025197, TC-025197 (step 2)</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>451417593888633700323637087986300754722422561350285</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-025041, TC-025041 (step 2), TC-025041 (step 3)</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>507122641638870500123936986933679790806882517059691</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025050, TC-025050 (step 2)</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>509820371461112683152457085425501509120606362988185</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025051, TC-025051 (step 2)</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>520277953068015027724810066262696654770332662976595</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-025043, TC-025043 (step 2), TC-025043 (step 3), TC-025043 (step 4)</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>568638458705658428712657464766926770866561194366319</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025046</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>576097745468038507948727976733580810064883171157265</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025358</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>579525146712781166032353978359316010036754177052839</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025355</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>604911970951156937384882629182514963099462687057201</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025198, TC-025198 (step 2)</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>626654278265047607149916194250833482060100644608400</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025233, TC-025233 (step 2)</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>628002396720232834905800911420711158374786076038657</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025040, TC-025040 (step 2)</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>628247906801166608098179831697740029493342380882210</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025362, TC-025362 (step 2)</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>650713955743205142899995783647267663188585673519799</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025234</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>718837616958352163291544964381076022630667367583154</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>4</td><td>TC-025054, TC-025054 (step 2), TC-025054 (step 3), TC-025054 (step 4)</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>723877907397622272898738474592191107623629321792321</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025039, TC-025039 (step 2)</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>741746663667274303869179435351965928784963740606515</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025363</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>774071244615338778569238158192740087056713831193709</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025356, TC-025356 (step 2)</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>793963503972810288039683112123409916282555580931442</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025201</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>822503463236266443616564252423333428297169410058332</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025194, TC-025194 (step 2)</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>827756111985825780216391706236573698175694425734718</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025357, TC-025357 (step 2)</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>832836698404409878419814845194039408113257612002434</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>1</td><td>TC-025057</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>857774970227237571717269368549266646773069023751226</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>3</td><td>TC-025229, TC-025229 (step 2), TC-025229 (step 3)</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>890056421618921018298711106707165634529964361734193</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025055, TC-025055 (step 2)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>967022774574883806124633042888375736073071147271350</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025053, TC-025053 (step 2)</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData</code></td><td><code>981104202114382151679102658387528348399763965335596</code></td><td>Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)</td><td>2</td><td>TC-025230, TC-025230 (step 2)</td></tr></tbody></table>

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

**97 test cases · 101 test data files** (82 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 97 · `needs_client_input` 97 · `requires_review` 87<br>**Example:** **TC-025009**<br>**Test case IDs:** TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025135, TC-025137..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174, TC-025342..TC-025346, TC-025348..TC-025353, TC-025380..TC-025387, TC-025389..TC-025390<br>

<details><summary>All 97 test cases (ID - name)</summary>

• **TC-025009** (BR94_TS1_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-025012 (BR94_TS1_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025013 (BR94_TS1_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025014 (BR94_TS1_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025015 (BR94_TS1_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025016 (BR94_TS1_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025017 (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025018 (BR94_TS1_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025019 (BR94_TS1_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025020 (BR94_TS1_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025023 (BR94_TS2_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-025025 (BR94_TS2_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025026 (BR94_TS2_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025027 (BR94_TS2_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025028 (BR94_TS2_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025029 (BR94_TS2_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025031 (BR94_TS2_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025032 (BR94_TS2_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025033 (BR94_TS2_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025094 (BR94_TS8_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-025096 (BR94_TS8_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-025097 (BR94_TS8_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025098 (BR94_TS8_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025099 (BR94_TS8_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Customer Name → approved<br>• TC-025101 (BR94_TS8_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025102 (BR94_TS8_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Cardholder Language → approved<br>• TC-025107 (BR94_TS8_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-025108 (BR94_TS8_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025109 (BR94_TS8_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025110 (BR94_TS8_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = online_pin → approved<br>• TC-025111 (BR94_TS8_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (final-amount transaction with the table sent) → issuer_decides<br>• TC-025112 (BR94_TS8_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025116 (BR94_TS8_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-025117 (BR94_TS8_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-025118 (BR94_TS8_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025119 (BR94_TS8_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025120 (BR94_TS8_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025121 (BR94_TS8_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025122 (BR94_TS8_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025123 (BR94_TS8_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025124 (BR94_TS8_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025125 (BR94_TS8_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025126 (BR94_TS8_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025127 (BR94_TS8_TC26) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025129 (BR94_TS8_TC27) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025131 (BR94_TS8_TC28) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025133 (BR94_TS8_TC29) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025134 (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025135 (BR94_TS8_TC31) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-025137 (BR94_TS8_TC33) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-025138 (BR94_TS8_TC34) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-025139 (BR94_TS9_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-025141 (BR94_TS9_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-025142 (BR94_TS9_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025143 (BR94_TS9_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025144 (BR94_TS9_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Customer Name → approved<br>• TC-025146 (BR94_TS9_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025147 (BR94_TS9_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Cardholder Language → approved<br>• TC-025152 (BR94_TS9_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025153 (BR94_TS9_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025154 (BR94_TS9_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = online_pin → approved<br>• TC-025155 (BR94_TS9_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025159 (BR94_TS9_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025160 (BR94_TS9_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025161 (BR94_TS9_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025162 (BR94_TS9_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025163 (BR94_TS9_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025164 (BR94_TS9_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025165 (BR94_TS9_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025166 (BR94_TS9_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025167 (BR94_TS9_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025168 (BR94_TS9_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025170 (BR94_TS9_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025172 (BR94_TS9_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025174 (BR94_TS9_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025342 (BR94_TS15_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-025343 (BR94_TS15_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025344 (BR94_TS15_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025345 (BR94_TS15_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025346 (BR94_TS15_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025348 (BR94_TS15_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-025349 (BR94_TS16_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-025350 (BR94_TS16_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025351 (BR94_TS16_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025352 (BR94_TS16_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025353 (BR94_TS16_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025380 (BR94_TS9_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Product Code contains a character outside its character type (N) → declined<br>• TC-025381 (BR94_TS8_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only Product Code one byte over its documented maximum length (3) → declined<br>• TC-025382 (BR94_TS15_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined<br>• TC-025383 (BR94_TS93_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-025384 (BR94_TS92_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-025385 (BR94_TS106_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined<br>• TC-025386 (BR94_TS15_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-025387 (BR94_TS2_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-025389 (BR94_TS15_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined<br>• TC-025390 (BR94_TS92_TC2) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=478>)

</td>
<td align="left" valign="top">

**Worked example - TC-025009** (BR94_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "801689319221133780421296",
      "CardDiscretionaryBlockData": "082266676442999608547718961340489870511124626928309",
      "EncryptedPINBlockData": "ED255128A015D677A5A6BC1E29342F1CC2CB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250091",
      "ApprovalNumber": "RB51C5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4407918630",
      "JobNumber": "5085317237",
      "DriverIdentificationNumber": "0076647387",
      "FleetEmployeeNumber": "0630813595",
      "License": "3820823143",
      "JobID": "074207575785",
      "Department": "276313572971",
      "CustomerData": "290611596410",
      "UserID": "103444230976",
      "VehicleID": "14196971",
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
      "EMVAdditionalInformation": "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `266` ❌<br>• **Expected** = 133 ✅<br>• **Corrected value** = `133`<br>• **Note**: EMV Chip Data has 266 hex characters = 133 bytes<br><br>**Check by hand:** [TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 101 occurrences of D-EMV-003 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength</code></td><td><code>266</code></td><td>133</td><td>101</td><td>TC-025009, TC-025012, TC-025013, TC-025014, TC-025014 (step 3), TC-025015, TC-025016, TC-025017, TC-025018, TC-025019, TC-025020, TC-025023, TC-025025, TC-025026, TC-025027, TC-025027 (step 3), TC-025028, TC-025029, TC-025030, TC-025031, TC-025032, TC-025033, TC-025094, TC-025096, TC-025097, TC-025098, TC-025099, TC-025101, TC-025102, TC-025107, TC-025108, TC-025109, TC-025110, TC-025111, TC-025112, TC-025116, TC-025117, TC-025118, TC-025119, TC-025120, TC-025121, TC-025122, TC-025123, TC-025123 (step 2), TC-025124, TC-025125, TC-025126, TC-025127, TC-025129, TC-025131, TC-025133, TC-025134, TC-025135, TC-025137, TC-025138, TC-025139, TC-025141, TC-025142, TC-025143, TC-025144, TC-025146, TC-025147, TC-025152, TC-025153, TC-025154, TC-025155, TC-025159, TC-025160, TC-025161, TC-025162, TC-025163, TC-025164, TC-025164 (step 2), TC-025165, TC-025166, TC-025167, TC-025168, TC-025170, TC-025172, TC-025174, TC-025342, TC-025343, TC-025344, TC-025345, TC-025346, TC-025348, TC-025349, TC-025350, TC-025351, TC-025352, TC-025353, TC-025380, TC-025381, TC-025382, TC-025383, TC-025384, TC-025385, TC-025386, TC-025387, TC-025389, TC-025390</td></tr></tbody></table>

</details>

---

## Defect 4: Approval Number sent on an original purchase request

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

**71 test cases · 78 test data files** (66 positive / 5 negative)<br>**DEV status of these test cases:** `pending_sme` 71 · `needs_client_input` 71 · `requires_review` 71<br>**Example:** **TC-025009**<br>**Test case IDs:** TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059..TC-025060, TC-025063..TC-025072, TC-025074..TC-025083, TC-025085..TC-025093, TC-025134, TC-025388<br>

<details><summary>All 71 test cases (ID - name)</summary>

• **TC-025009** (BR94_TS1_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-025012 (BR94_TS1_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025013 (BR94_TS1_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025014 (BR94_TS1_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025015 (BR94_TS1_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025016 (BR94_TS1_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025017 (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025018 (BR94_TS1_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025019 (BR94_TS1_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025020 (BR94_TS1_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025023 (BR94_TS2_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-025025 (BR94_TS2_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025026 (BR94_TS2_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025027 (BR94_TS2_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025028 (BR94_TS2_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025029 (BR94_TS2_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025031 (BR94_TS2_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025032 (BR94_TS2_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025033 (BR94_TS2_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025036 (BR94_TS3_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-025039 (BR94_TS3_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-025040 (BR94_TS3_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-025041 (BR94_TS3_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025042 (BR94_TS3_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025043 (BR94_TS3_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025044 (BR94_TS3_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025045 (BR94_TS3_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025046 (BR94_TS3_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025048 (BR94_TS4_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025050 (BR94_TS4_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025051 (BR94_TS4_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025052 (BR94_TS4_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025053 (BR94_TS4_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025054 (BR94_TS4_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025055 (BR94_TS4_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025056 (BR94_TS4_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025057 (BR94_TS4_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025059 (BR94_TS4_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025060 (BR94_TS5_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025063 (BR94_TS5_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025064 (BR94_TS5_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025065 (BR94_TS5_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025066 (BR94_TS5_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025067 (BR94_TS5_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025068 (BR94_TS5_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025069 (BR94_TS5_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025070 (BR94_TS5_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025071 (BR94_TS5_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025072 (BR94_TS6_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025074 (BR94_TS6_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025075 (BR94_TS6_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025076 (BR94_TS6_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025077 (BR94_TS6_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025078 (BR94_TS6_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025079 (BR94_TS6_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025080 (BR94_TS6_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025081 (BR94_TS6_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025082 (BR94_TS6_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025083 (BR94_TS7_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025085 (BR94_TS7_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025086 (BR94_TS7_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025087 (BR94_TS7_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025088 (BR94_TS7_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025089 (BR94_TS7_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025090 (BR94_TS7_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025091 (BR94_TS7_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025092 (BR94_TS7_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025093 (BR94_TS7_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025134 (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025388 (BR94_TS1_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) the Purchase Request is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-025009** (BR94_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "801689319221133780421296",
      "CardDiscretionaryBlockData": "082266676442999608547718961340489870511124626928309",
      "EncryptedPINBlockData": "ED255128A015D677A5A6BC1E29342F1CC2CB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250091",
      "ApprovalNumber": "RB51C5",  // ❌ ACTUAL "RB51C5" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4407918630",
      "JobNumber": "5085317237",
      "DriverIdentificationNumber": "0076647387",
      "FleetEmployeeNumber": "0630813595",
      "License": "3820823143",
      "JobID": "074207575785",
      "Department": "276313572971",
      "CustomerData": "290611596410",
      "UserID": "103444230976",
      "VehicleID": "14196971",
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
      "EMVAdditionalInformation": "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `RB51C5` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 78 occurrences of D-PRS-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>1HVUI8</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025031</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>25TL0F</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025029</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>28FLE0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025030</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6A1W19</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025013</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>8EIFGO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025019</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>910ESI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025134</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AM3AR9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025014</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DDIRQU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025032</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>FB4O5P</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025018</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GD9MXI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025016</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GPOR6O</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025017</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>OLNB41</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025028</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PKJEOG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025026</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RB51C5</code></td><td>(not populated on an original Purchase request)</td><td>3</td><td>TC-025009, TC-025020, TC-025388</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RYM21A</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025012</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SMA9TH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025014 (step 3)</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>T3GAEC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025025</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UADUNN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025027</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>V4QBO1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025015</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>W7MZYX</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-025023, TC-025033</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YCQMWN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025027 (step 3)</td></tr><tr><td>22</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2NC4V5</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025088</td></tr><tr><td>23</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2S9B7V</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025050</td></tr><tr><td>24</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2SCTUC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025044</td></tr><tr><td>25</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>2WW1Q7</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-025048, TC-025059</td></tr><tr><td>26</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>31ARX1</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025074</td></tr><tr><td>27</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>40KE27</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025051</td></tr><tr><td>28</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>4VFQMD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025036</td></tr><tr><td>29</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>56MNMT</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025079</td></tr><tr><td>30</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5JEUV0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025054</td></tr><tr><td>31</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>5KD9IF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025086</td></tr><tr><td>32</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>6HAPTH</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025087 (step 3)</td></tr><tr><td>33</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>9ENCFT</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-025083, TC-025093</td></tr><tr><td>34</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>AEOT0I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025042</td></tr><tr><td>35</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>BZP6ZP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025067</td></tr><tr><td>36</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CJ38XF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025039</td></tr><tr><td>37</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>CR9736</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025090</td></tr><tr><td>38</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DCDCA2</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025091</td></tr><tr><td>39</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DMP0MC</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025078</td></tr><tr><td>40</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DNA0KE</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025085</td></tr><tr><td>41</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DS9LTQ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025043</td></tr><tr><td>42</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>DYVXHA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025075</td></tr><tr><td>43</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>E7U957</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025041</td></tr><tr><td>44</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EH2KCO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025070</td></tr><tr><td>45</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ELRE56</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025081</td></tr><tr><td>46</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>EYB3MR</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025069</td></tr><tr><td>47</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>F48J0R</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025089</td></tr><tr><td>48</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GGLXHP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025041 (step 3)</td></tr><tr><td>49</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>GNFH5I</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025053</td></tr><tr><td>50</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>J6YDK6</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025077</td></tr><tr><td>51</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>JPZKM0</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025064</td></tr><tr><td>52</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>K3DUUP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025045</td></tr><tr><td>53</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>KW3DVU</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025076</td></tr><tr><td>54</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LA8BXI</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025052</td></tr><tr><td>55</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LH49MO</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025066</td></tr><tr><td>56</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>LR90RJ</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025057</td></tr><tr><td>57</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>N4FFZP</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025068</td></tr><tr><td>58</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P2V1VD</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025087</td></tr><tr><td>59</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>P8AAVF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025055</td></tr><tr><td>60</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>PF6HWA</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025063</td></tr><tr><td>61</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>R4BD2M</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025065</td></tr><tr><td>62</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>RJPE4C</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025092</td></tr><tr><td>63</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>SP8REF</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025056</td></tr><tr><td>64</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>TZO7GW</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025046</td></tr><tr><td>65</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>UUK1IG</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025080</td></tr><tr><td>66</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>VGPSG1</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-025072, TC-025082</td></tr><tr><td>67</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>WN9N42</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025040</td></tr><tr><td>68</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>X1425S</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025076 (step 3)</td></tr><tr><td>69</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>Y2QZXO</code></td><td>(not populated on an original Purchase request)</td><td>2</td><td>TC-025060, TC-025071</td></tr><tr><td>70</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>YDUQL9</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025065 (step 3)</td></tr><tr><td>71</td><td><code>/Financial Transaction Request/Standard Message Data Segment/ApprovalNumber</code></td><td><code>ZXIWCN</code></td><td>(not populated on an original Purchase request)</td><td>1</td><td>TC-025052 (step 3)</td></tr></tbody></table>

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

**42 test cases · 42 test data files** (42 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 42 · `needs_client_input` 42 · `requires_review` 42<br>**Example:** **TC-025017**<br>**Test case IDs:** TC-025017..TC-025019, TC-025030..TC-025032, TC-025044..TC-025046, TC-025055..TC-025057, TC-025068..TC-025070, TC-025079..TC-025081, TC-025090..TC-025092, TC-025126..TC-025127, TC-025167..TC-025168, TC-025200..TC-025201, TC-025233..TC-025234, TC-025267..TC-025268, TC-025300..TC-025301, TC-025334..TC-025335, TC-025345, TC-025352, TC-025358, TC-025363, TC-025368, TC-025373, TC-025378<br>

<details><summary>All 42 test cases (ID - name)</summary>

• **TC-025017** (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025018 (BR94_TS1_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025019 (BR94_TS1_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025031 (BR94_TS2_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025032 (BR94_TS2_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025044 (BR94_TS3_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025045 (BR94_TS3_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025046 (BR94_TS3_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025055 (BR94_TS4_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025056 (BR94_TS4_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025057 (BR94_TS4_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025068 (BR94_TS5_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025069 (BR94_TS5_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025070 (BR94_TS5_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025079 (BR94_TS6_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025080 (BR94_TS6_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025081 (BR94_TS6_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025090 (BR94_TS7_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025091 (BR94_TS7_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025092 (BR94_TS7_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025126 (BR94_TS8_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025127 (BR94_TS8_TC26) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025167 (BR94_TS9_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025168 (BR94_TS9_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025200 (BR94_TS10_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025201 (BR94_TS10_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025233 (BR94_TS11_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025234 (BR94_TS11_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025267 (BR94_TS12_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025268 (BR94_TS12_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025300 (BR94_TS13_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025301 (BR94_TS13_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025334 (BR94_TS14_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025335 (BR94_TS14_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025345 (BR94_TS15_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025352 (BR94_TS16_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025358 (BR94_TS17_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025363 (BR94_TS18_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025368 (BR94_TS19_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025373 (BR94_TS20_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025378 (BR94_TS21_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=235>)

</td>
<td align="left" valign="top">

**Worked example - TC-025017** (BR94_TS1_TC8) · Positive · running_total<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025017.step1.purchase.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025017.step1.purchase.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "975716471535507148528433",
      "CardDiscretionaryBlockData": "454451623629521751920770057849152234090306422504379",
      "EncryptedPINBlockData": "5C0D119FD11CA8FA32426F2806A18A8BBCF0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250171",
      "ApprovalNumber": "GPOR6O",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1292761078",
      "JobNumber": "6713604288",
      "DriverIdentificationNumber": "4115063906",
      "FleetEmployeeNumber": "2018535342",
      "License": "1620507117",
      "JobID": "302785669190",
      "Department": "638625667285",
      "CustomerData": "856166060036",
      "UserID": "528104126248",
      "VehicleID": "08226849",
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
      "EMVAdditionalInformation": "WP15OQU3SHSNMJTGKCCEARCZ30C8V5NA9FHWDYJSTFXQ4HGS7EPSAR3U0E3QNQ6O1TUA92TPA90JXX8D9EIQU1GWSAUD9LYDKLTN8YZURPF2QF0USCUWQ3T77Z1ZPHS8EGA4DMW4R4O1UNC8J6514NLJ9A289B0QJY56QXIV45E2SK1IOZDFMGCWNQ2DPEGMRUSX4FZM0CWL79BV1KU25QLTCYNOCWKVOT1YCSDZBV9MA0OJBVO0DGRDCYQ2H1CZ7O2D367W2NI7BV3L7Z719UKMUL66KG6UIWNB7VSFXY6Q6HJJZGSW21S1FJRN91PI5K6K8IPNNBJSD8EPOSXWSE5CC6992IVY6XAH9CBNJDLNLJGD83ZRJ2HG3UXJRZHT316N8QCM4NODFX8E53ZMTMXDH0JY3IENQOTTYHHVQHY8BP15FBEIPH61P8JG9UFT62SVF0PWEHBORKV7NKWU84RFZF59MN4G6GAKS5RCD78QKL40UVLATTQGJBE1TEHIIQRJBRCDV4FWNQ7NSN2N7DCFNMRB2SLLE7Y51ZUZVPGN9K9SONCZM80Y86DMP3332VG3KPRY4D6RLJ3O1EOM8X3GB6N2K24QSI9GCBL3Q21ITB8GNF04IQ2FEU84UKRPL1YWY429I7EWZRC1ZI2AWE79ABX0UOB9S9BLBI8CPAJUQCQB1FVLNM0A75CRHO4F67MP9Q5XF45IET2DJ9TYRLIMCXTSDQ04H32TCNT255D27RW4GG1WJJGMCEL1UN3EQKYSTW1UTUB285NOI1JGSUP57XGNXKLRUJEJFFNHNT4AWTZ71W2KP7WY5JWJBPI0C5LP0F989K6IYHEY9ZJDCURP8LBSSMSY9WLDNGSPIOUPNZANEM2E0HNRQLY9CSA18YFGIUIUK3T3DHBSK7BVFODSLKMY0C6OUKD2VGF4E55DXS8NTQEL0C7HB7GZADEOYP1667E6M7TW2UERNO85WG9N"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-025017.step2.reversal.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025017.step2.reversal.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "975716471535507148528433",
      "CardDiscretionaryBlockData": "454451623629521751920770057849152234090306422504379",
      "EncryptedPINBlockData": "F55D89DE11C1BD26777BAC2694E11DFB8C17",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250171",
      "ApprovalNumber": "9NN922",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "8297383592",
      "JobNumber": "2516294017",
      "DriverIdentificationNumber": "4000990109",
      "FleetEmployeeNumber": "7174279512",
      "License": "8254553201",
      "JobID": "549641235337",
      "Department": "747552192705",
      "CustomerData": "648199845454",
      "UserID": "526664051574",
      "VehicleID": "88577622",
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

<br>**Step 3 - totals - Totals Request** ([TD-TC-025017.step3.totals.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025017.step3.totals.json>))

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
      "HardwareVersion": "K1PR7SQA",
      "SoftwareVersion": "WY25DZ8I",
      "FirmwareVersion": "EKDFM45W",
      "SequenceNumber": "250172",
      "CurrencyCode": "840",
      "GrandTotal": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-025017.step3.totals.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025017.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 42 occurrences of D-TOT-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Totals Request/Totals Data Segment/Password</code></td><td><code>(empty)</code></td><td>merchant password: up to 6 digits, right-aligned with spaces to 6</td><td>42</td><td>TC-025017 (step 3), TC-025018 (step 3), TC-025019 (step 2), TC-025030 (step 3), TC-025031 (step 3), TC-025032 (step 2), TC-025044 (step 3), TC-025045 (step 3), TC-025046 (step 2), TC-025055 (step 3), TC-025056 (step 3), TC-025057 (step 2), TC-025068 (step 3), TC-025069 (step 3), TC-025070 (step 2), TC-025079 (step 3), TC-025080 (step 3), TC-025081 (step 2), TC-025090 (step 3), TC-025091 (step 3), TC-025092 (step 2), TC-025126 (step 3), TC-025127 (step 2), TC-025167 (step 3), TC-025168 (step 2), TC-025200 (step 3), TC-025201 (step 2), TC-025233 (step 3), TC-025234 (step 2), TC-025267 (step 3), TC-025268 (step 2), TC-025300 (step 3), TC-025301 (step 2), TC-025334 (step 3), TC-025335 (step 2), TC-025345 (step 2), TC-025352 (step 2), TC-025358 (step 2), TC-025363 (step 2), TC-025368 (step 2), TC-025373 (step 2), TC-025378 (step 2)</td></tr></tbody></table>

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-025123**<br>**Test case IDs:** TC-025123, TC-025164, TC-025199, TC-025232, TC-025266, TC-025299, TC-025333<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-025123** (BR94_TS8_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025164 (BR94_TS9_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025199 (BR94_TS10_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025232 (BR94_TS11_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025266 (BR94_TS12_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025299 (BR94_TS13_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025333 (BR94_TS14_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=543>)

</td>
<td align="left" valign="top">

**Worked example - TC-025123** (BR94_TS8_TC22) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request; step 2 split_tender (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-025123.step1.auth-only.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025123.step1.auth-only.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "846902878207557731817012",
      "CardDiscretionaryBlockData": "058968653397685620563359139271974509980159396053989",
      "EncryptedPINBlockData": "98009CCFEC357C67512F05682084EB0C52A6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "251231",
      "ApprovalNumber": "UHZFLM",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5843239728",
      "JobNumber": "3083930224",
      "DriverIdentificationNumber": "3972794312",
      "FleetEmployeeNumber": "5509847825",
      "License": "1194409635",
      "JobID": "714841721848",
      "Department": "822924115121",
      "CustomerData": "880767881044",
      "UserID": "347767929579",
      "VehicleID": "37999704",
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
      "EMVAdditionalInformation": "IY4XH56IQOXVNCVQ6JQ8KA31G79GUSROJV1GIYV3S9R23AQ8P78R148KMFAJJD5HWWI8TYABJ89FH3U6CRSW2XZO450SFWS0DDV2NHCNXCBYQCC1X7T2R863CG947YDYDJN8OV4PS1Y3JLQVIVS2VXQ4YW1G4J7CH9CHTPL50I3LKOPUNQQ76SXYOWRWTMYUDCUOOHSCZME5ZWOUG5FR7A6OK4AW6RDSL8JJSPRMTHKWLADFG00VV4GHLDF7VB297B1AHFAFGKWIR1N2MUO5PPZ3RV8TPVAUNV0MR1P3OJ9P481M4ZT7WK1822R87ZEYJ79USCQI4W5YZVEP54KBTHUNDRC4IDJJZKHVQSJ63NYAF7LZC428CIWYEU9F6NSW26SKFYE6KL1KH5BNVIBXX1FA8PRQBJ052K5QXLJH1QKVQUGV5FZ1YBA602GMRK3V801QH9EZ2L4F0WJJAY1CXMSWDBUR335KRD25EMNGAWUD3PB3MH8NYJZAL8MICC4KAUYA5G3539RDQ8U12KTZDPV02ZOUA421SR82R584X5DWHVP6BMXUNAXINR2DIQM7CG2GHEMVQNOZC97CXTJ9AZ9BNPCWM94UC3DI6SDMPQO73WXOMJ4HYQOP905JDYCE19B5SUN2QQJ84LAI70W31DMAJGSOAI5LB1QSXSBRESF3SFNBI4QPHBF2VDLRYYKFYGLDE7MQ2JAQ50FL8X6670KNIITUCKVQ95VYA54WEVWBQM2IOI1UQTSLA1I4CDWPUCSLRYMAZZ5RRQP1F45DLRXSBRRGDCNUQ8G5DEC7U3RMMAX3JV1ZR6447M7Y69348KCBCI4PTDHKQM6B0XP3VUI0B8BFM8QLU4XZC2GT8MCNJ7KXS2BOBHKDJH63RVNHW4LNOWL068IRXBHBJB8CSWPIY2L9GD5ZVLCSMZSOWP522SE405QE6JSMHTE0TOWLZ242KQ4GA8GOH88RN4MPHTNL"
    }
  }
}
```

<br>**Step 2 - split_tender - EMV Financial Transaction Request** ([TD-TC-025123.step2.split-tender.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025123.step2.split-tender.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "158",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "060"
      },
      "AccountNumber": "858793301406350749148438",
      "CardDiscretionaryBlockData": "779492255346239223469015792684370620544029861874540",
      "EncryptedPINBlockData": "D5925A82112D20E7DEE78E912D05A8C8918D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "251232",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2885899876",
      "JobNumber": "1637569890",
      "DriverIdentificationNumber": "3725102712",
      "FleetEmployeeNumber": "9687800583",
      "License": "8567891349",
      "JobID": "202173991810",
      "Department": "770081019850",
      "CustomerData": "397799681858",
      "UserID": "421459380013",
      "VehicleID": "68144441",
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
      "EMVAdditionalInformation": "VV7IH03PL4LGMQQEV2IGH7MBTJVU2BIOMWERZF4GBZ49TVYI8RC0YVIJK8XC4P72PC430HKZXP9JE6DRVNFXTCH6LWAPWXGDN76NHGRP7M0MJDSZRZ1SBCXZRF256TD06R8CHKD4GWVUOJD8NUY70I6WU2FHWFKTHU2M6WGXO1KVRHVEBG38CQ73G9G5OTG76P0EQTQBD0KRVFLYIUC2EV610GWKUEJCJKWWQ7F7LB7TA4B6A06CEMNUIFA8B4HG6SXRZXI7PN05DUZM738YSVX0T80K3R278U0NLFEJBDVZ7DJ44J2E5MVZYVJT1CC2W022RGCXUDR0SIS5ZSSIOFAYD3XX1JN575QPBFKHSHARW3N3BSAJRPV4TDCQDL9WJVZ50OXRY9ESW27J2D2UYM7FUN2E9MYO0WI26D3PI71SVE0BI46W6JOD351GOHHTWJQC6O6XLQOWOBV0UYVG5NNVHR1FJKQ4XDL7KHYDG2BR65ZHCE28MEGSM6LK2YIE6E3CZH0RZ8G8UFYYEKHX1UJ4S6QXC1HP6HA1IPH99TCRZKW92YATYFYVIUXY9KA33ZHYLLUFJJOXKG1L76JQX0KKFZY11NP8IIOFCQGQTWIO97EKXUQ9F5LEEE7MZ21KUH825N61LG4T6H4QQZGY4LY0B1GDCJ2MU97YUNTNYW4H72XH4SR6RPHBKY9C4G77AWGSM6QT2Y4NT6R9Q52X8YYQ2QS35N7WGC604BBSHQMRYAQEOSY9DBIC1WLJKA2MMHLJOPKISTEP5LQS0NPBZ6KIM9OWS8FECVL5BBMLZ2AUNSS40RW4BP93S491NFE622JT6AZQ28ESYBUS7E1P5PJA90ZU0277Q1HPGHE9TBTG254MUTO8OIFIRFGDHKXMEG45BEID9DOO5UEBGVLYP5HXQGUFSTXUU1DNZ4P8ECCY0F1WYZ8SOQCZIVPE14KV5YD303NOJVBT5XOJOBCFUPNE"
    }
  }
}
```

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-025123.step2.split-tender.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025123.step2.split-tender.json>) → `/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-PRD-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>2</td><td>TC-025123 (step 2), TC-025164 (step 2)</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>750</code></td><td>753</td><td>5</td><td>TC-025199 (step 2), TC-025232 (step 2), TC-025266 (step 2), TC-025299 (step 2), TC-025333 (step 2)</td></tr></tbody></table>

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-025133**<br>**Test case IDs:** TC-025133, TC-025174, TC-025207, TC-025240, TC-025274, TC-025307, TC-025341<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-025133** (BR94_TS8_TC29) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025174 (BR94_TS9_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025207 (BR94_TS10_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-025240 (BR94_TS11_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025274 (BR94_TS12_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025307 (BR94_TS13_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025341 (BR94_TS14_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=246>)

</td>
<td align="left" valign="top">

**Worked example - TC-025133** (BR94_TS8_TC29) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-025133.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025133.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "747422857411662396464029",
      "CardDiscretionaryBlockData": "145755172025608931681337051160693382836916357908774",
      "EncryptedPINBlockData": "CE3EC868B791D7A0D61A1F1995E0CA19E90C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "251331",
      "ApprovalNumber": "910ESI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2136157715",
      "JobNumber": "0605638695",
      "DriverIdentificationNumber": "0314226664",
      "FleetEmployeeNumber": "5504699764",
      "License": "7056484782",
      "JobID": "929946629220",
      "Department": "694229721138",
      "CustomerData": "817277172711",
      "UserID": "928018998830",
      "VehicleID": "58541628",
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
          "VariableInformation": "8496"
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
      "EMVAdditionalInformation": "LO1Z5PPBHAO0B402FF8XB5HW628LTYQSLQX3GYGCBTW1GNKVC2R32ZXZ7E2LIYOIP0F09RUBIVXRGINHEPHU1ZS7GT26JGOUDE7TVDOR961ZLJPA7U5TA3Q6R6541X0RBX66RIRMYD9MTQUITPD356VZ583YM345157QKNZD25V7XK2T6D5OKI28N6OQPVFJ0YUI9NTK2I1064LC0OGDBIS2Z5RATJD3J20OE2XBNPHXUSGEZZHHIZBJRYVJEOEXTT7MUT48RPHRVVPPV85D9OJBUVJA4OBSMIPHFL9PP4ZRP0XOFQZQJBQTO3ZSZBG97WY1ZNV8B98CVOLWNK304ZM1DEGF7FCYK0JVXY2RY57TMKR69E2WD1T100BY5KLCEQUTVMHIVIYSO02NFGR1PJX0RP1WFK1XAF6T6WY5TNHROWSWFKVTB7W73Z035GUE2MOQVKYAL4ZHYSGJS6JPSYCH1P7PUX2YHCT5PGGKL9DG72EXTXR6NP9XUALTF3FI28SGAD0BLBHSL2MA2JSBKW36A0Q254NTAATFDXAT44CFJDLG2UYU5RTR7FSGKU829WFW77KR7A9F9RCE1VKNP5POJC13CPWD5L4PGQZ402CS5DZJDQ6TLLUYF9HTZ4AVB1GUDRALL9QAFH1YTEWENWFIJFVN7Z7HT3M7W4XQAM7I1S5U15AGYAKOFIBXK7CP3RHROHU14PJZK7J4EVMZ753VYCTDRYIBYXZMF1SGABEOZYBVP71T7OBPD6KZJ99MBURB6ABN8RA137N2MVGOFFO73BG3UXA39W96C7ZZG6UDHJPV2DZS8WFGOVD9K83ESJUBBNGKMSAMCWVV1EE2VKTIC8E4VR0Z6CA5A596U6A2LFBV0NXPMSAT58UD9DP5R1FYNNRHLBAGQF1Z4K0QGOYKFZ9V9M8UG6NKOTISC9PAME0F1P1371JP2YUDOIN01DFUV2FTAP315R76Y2130SYX"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-025133.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025133.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength` → [PDF p.425](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>2</td><td>TC-025133, TC-025174</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformationLength</code></td><td><code>002</code></td><td>004</td><td>5</td><td>TC-025207, TC-025240, TC-025274, TC-025307, TC-025341</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-025327**<br>**Test case IDs:** TC-025327<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-025327** (BR94_TS14_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
<td align="left" valign="top">

**Worked example - TC-025327** (BR94_TS14_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-025327.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025327.json>))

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
        "TransactionType": "3",
        "CardType": "060"
      },
      "AccountNumber": "518162154547736013336123",
      "CardDiscretionaryBlockData": "049259510019875095704301383243576477351602707185616",
      "EncryptedPINBlockData": "1B6A056F06EF69E8F99571092281B05AD05E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "253271",
      "ApprovalNumber": "DA0X35",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1088700360",
      "JobNumber": "2851841043",
      "DriverIdentificationNumber": "6618570694",
      "FleetEmployeeNumber": "2495125350",
      "License": "8486363441",
      "JobID": "664289978258",
      "Department": "896863169727",
      "CustomerData": "907845919677",
      "UserID": "753960659281",
      "VehicleID": "69634730",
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
      "TokenPANSuffix": "6223",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-025327.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025327.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-008 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>123</td><td>1</td><td>TC-025327</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-025390**<br>**Test case IDs:** TC-025390<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-025390** (BR94_TS92_TC2) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-009` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 108 is the required Segment Type with the fixed value 108.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 108 for the Loyalty Card Data Segment; an empty value does not identify the segment.<br><br>**Effect:** The loyalty data cannot be located, and a negative test that targets another loyalty field fails for this unintended reason instead.<br><br>**Fix:** Set Segment Type to 108; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - The Loyalty Card Data Segment is sent with an empty Segment Type; p.238 defines the fixed value 108 (the declared target of these negative tests is Payment Tender Type).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.238 (12-21)**, 12.7 Loyalty Card Data Segment: "This section describes Data Segment No. 108, Loyalty Card Data Segment." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.238 (12-21)**, 12.7 Loyalty Card Data Segment: "Fixed value:  108" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)

</td>
<td align="left" valign="top">

**Worked example - TC-025390** (BR94_TS92_TC2) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-025390.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025390.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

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
        "CardType": "060"
      },
      "AccountNumber": "836310867880501643720989",
      "CardDiscretionaryBlockData": "361341918113722903206733713423401670741034862481959",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "253901",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2238171334",
      "JobNumber": "4277793426",
      "DriverIdentificationNumber": "2683134296",
      "FleetEmployeeNumber": "1657780199",
      "License": "5870135301",
      "JobID": "779049614953",
      "Department": "631186260190",
      "CustomerData": "412092264173",
      "UserID": "633252532674",
      "VehicleID": "29170890",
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
      "LoyaltyTrack2Data": "09168458372156376724371131058053303197",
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
      "EMVAdditionalInformation": "YUJQADMWD8IK2SD8HRYJXZCTDUP6W7LNSOIGHJIYTAHPHML53KFCA4M06LPN3MU5PEOEXGL6GD8NIDDSQBSZPYFJVVBA5ZJLSYYZSNPDK5BSMIGZYKW5EFOWE6UJM3BUQFS5OJKMCK28FFS7HN3BUUNNYDGPACBVLVY9455H83UMB27XU95CV0VSRO6T4DPJ1EW0ITDSX7B7ED2PCJXQG3RCSRA7F3I1PB23DY8G8F6T0KZJPBR0R3MTCANDOSCXCY09GOKW3N73QJL1GCE9PF3JNG01ADHUSTH4Z9LJKFZVBOI0S5B0BTFDVBFHTGMUOBWZ2ZAEOUNDKHFZOCBZJ507BIJLIPW499D4IBPWPKRWIRK8A3O2269IG378EAKN9JD9J8T6SEBWKCG5ISG4ZWYNVM3VQXDT9I94ROLCCBIU507PFOLDE148LWYLOGQRTBUA0IXPPXE4X7ELNQANATDCZB0EDJCOK60J5PVUFU1680UIFPX0HG6KD5F7O8EHK46APPMC4TGXENJ4TVC7Y6P6KAXAEG7J76E2FB7J3BE0M4J4OP1OAVCXCTE3WURNJNHQOPPNL620BHAHOFLFU6ZH9KLNBXJMS512A73AUES7TG3B3NJWE97IV0GPDT916GFTT1X2E1VA1S8Q5CQTZCGZEDDAFGAK8GEDMK7BL9EK1AQAF15NBIN7P5TV3GE3H8YMHBHYC76NAD1Q2EJOIKHMHCSH4NVTIH52AO8GMLXHRG29L619ZVWY52DHY2FAEHOQG18EFURE47RNLCZNVREUNDO9QQCVGX75AML2P10JMOPLO9I37NDAAHUZDE9UAJNOLDFM6F5AFZXR73BINT161NC0K8CRSMQT8EVX0Y0W54D7YHU9AXI4AT0ZF3297VAKDR77NFJLXRSWNTWS9V7OQQFJCD1ADQIS7UG6P1O59BLTMVV21ZJFP11NTAJQGQ766CXC84FH1IFBC83TEFDT"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 108 ✅<br>• **Corrected value** = `108`<br>• **Note**: Loyalty Card Data Segment (Data Segment No. 108)<br><br>**Check by hand:** [TD-TC-025390.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025390.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType` → [PDF p.238](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=238>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-MSG-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType</code></td><td><code>(empty)</code></td><td>108</td><td>1</td><td>TC-025390</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-025390**<br>**Test case IDs:** TC-025390<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-025390** (BR94_TS92_TC2) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-007` · High

</td>
<td align="left" valign="top">

**Every Loyalty Card Data Segment carries the loyalty card's program ID (up to 6 digits).**<br><br>**Why this is a defect:** 2026-5 marks Loyalty Program ID as required on all loyalty card transactions.<br><br>**Effect:** The host cannot identify the loyalty program; a negative test targeting another field fails for this unintended reason.<br><br>**Fix:** Send the loyalty program ID; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - Loyalty Program ID is empty although Element 138 is required on all loyalty card transactions (p.446); the declared target of these negative tests is Payment Tender Type.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.446 (13-106)**, 13.2 Element 138 Loyalty Program ID: "Identifies the loyalty card’s program ID." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.446 (13-106)**, 13.2 Element 138 Loyalty Program ID: "Required on all loyalty card transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)

</td>
<td align="left" valign="top">

**Worked example - TC-025390** (BR94_TS92_TC2) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-025390.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025390.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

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
        "CardType": "060"
      },
      "AccountNumber": "836310867880501643720989",
      "CardDiscretionaryBlockData": "361341918113722903206733713423401670741034862481959",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "253901",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2238171334",
      "JobNumber": "4277793426",
      "DriverIdentificationNumber": "2683134296",
      "FleetEmployeeNumber": "1657780199",
      "License": "5870135301",
      "JobID": "779049614953",
      "Department": "631186260190",
      "CustomerData": "412092264173",
      "UserID": "633252532674",
      "VehicleID": "29170890",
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
      "LoyaltyTrack2Data": "09168458372156376724371131058053303197",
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
      "EMVAdditionalInformation": "YUJQADMWD8IK2SD8HRYJXZCTDUP6W7LNSOIGHJIYTAHPHML53KFCA4M06LPN3MU5PEOEXGL6GD8NIDDSQBSZPYFJVVBA5ZJLSYYZSNPDK5BSMIGZYKW5EFOWE6UJM3BUQFS5OJKMCK28FFS7HN3BUUNNYDGPACBVLVY9455H83UMB27XU95CV0VSRO6T4DPJ1EW0ITDSX7B7ED2PCJXQG3RCSRA7F3I1PB23DY8G8F6T0KZJPBR0R3MTCANDOSCXCY09GOKW3N73QJL1GCE9PF3JNG01ADHUSTH4Z9LJKFZVBOI0S5B0BTFDVBFHTGMUOBWZ2ZAEOUNDKHFZOCBZJ507BIJLIPW499D4IBPWPKRWIRK8A3O2269IG378EAKN9JD9J8T6SEBWKCG5ISG4ZWYNVM3VQXDT9I94ROLCCBIU507PFOLDE148LWYLOGQRTBUA0IXPPXE4X7ELNQANATDCZB0EDJCOK60J5PVUFU1680UIFPX0HG6KD5F7O8EHK46APPMC4TGXENJ4TVC7Y6P6KAXAEG7J76E2FB7J3BE0M4J4OP1OAVCXCTE3WURNJNHQOPPNL620BHAHOFLFU6ZH9KLNBXJMS512A73AUES7TG3B3NJWE97IV0GPDT916GFTT1X2E1VA1S8Q5CQTZCGZEDDAFGAK8GEDMK7BL9EK1AQAF15NBIN7P5TV3GE3H8YMHBHYC76NAD1Q2EJOIKHMHCSH4NVTIH52AO8GMLXHRG29L619ZVWY52DHY2FAEHOQG18EFURE47RNLCZNVREUNDO9QQCVGX75AML2P10JMOPLO9I37NDAAHUZDE9UAJNOLDFM6F5AFZXR73BINT161NC0K8CRSMQT8EVX0Y0W54D7YHU9AXI4AT0ZF3297VAKDR77NFJLXRSWNTWS9V7OQQFJCD1ADQIS7UG6P1O59BLTMVV21ZJFP11NTAJQGQ766CXC84FH1IFBC83TEFDT"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → LoyaltyProgramID**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the loyalty card's program ID (up to 6 digits; required) ✅<br>• **Note**: Loyalty Card Data Segment field 3<br><br>**Check by hand:** [TD-TC-025390.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025390.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/LoyaltyProgramID` → [PDF p.446](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=446>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-007 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Loyalty Card Data Segment/LoyaltyProgramID</code></td><td><code>(empty)</code></td><td>the loyalty card's program ID (up to 6 digits; required)</td><td>1</td><td>TC-025390</td></tr></tbody></table>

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

**14 test cases · 0 test data files** (14 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 14 · `needs_client_input` 14 · `requires_review` 14<br>**Example:** **TC-025343**<br>**Test case IDs:** TC-025343..TC-025344, TC-025350..TC-025351, TC-025356..TC-025357, TC-025361..TC-025362, TC-025366..TC-025367, TC-025371..TC-025372, TC-025376..TC-025377<br>

<details><summary>All 14 test cases (ID - name)</summary>

• **TC-025343** (BR94_TS15_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025344 (BR94_TS15_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025350 (BR94_TS16_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025351 (BR94_TS16_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025356 (BR94_TS17_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025357 (BR94_TS17_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025361 (BR94_TS18_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025362 (BR94_TS18_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025366 (BR94_TS19_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025367 (BR94_TS19_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025371 (BR94_TS20_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025372 (BR94_TS20_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025376 (BR94_TS21_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025377 (BR94_TS21_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=409>)

</td>
<td align="left" valign="top">

**Worked example - TC-025343** (BR94_TS15_TC5) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-025343.step1.return.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025343.step1.return.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "562579892205517793986866",
      "CardDiscretionaryBlockData": "315809195844608723668711196806712904374255390676849",
      "EncryptedPINBlockData": "6642FC5A8900A4B987BAFCC6FDBD129D94C3",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "253431",
      "ApprovalNumber": "YRSJWJ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7071408212",
      "JobNumber": "0241399837",
      "DriverIdentificationNumber": "4146437241",
      "FleetEmployeeNumber": "6928947374",
      "License": "8492972570",
      "JobID": "766716972241",
      "Department": "737091301576",
      "CustomerData": "901489490223",
      "UserID": "527457827771",
      "VehicleID": "19049376",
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
      "EMVAdditionalInformation": "Y5NCTZANNINC07V9SACM4F2MEOXBSW9K3VOVY37LDCQJBLBX85ZJG4ATTFURWG2NWW28FXATS68I5BBUO5XVWFN6XXRLBX8HL6FG6COMD0PBXZXDOLKBZIAM3AGAYM0QLXQVNJ1OW6DXNTC9XO3FUST13WULIMNSE5K59AUPO2A5G6DDMVWL209SJQ07E6FXDYUJUHAVYA8ZKXW1FER54GZX0PO56YMMIGKO6T2MLUYUXZWMAXMO6I9V3448ERGQES2Z8OB7S4VU4667OYGO9KHU446D68TLUL8NFU92Q2RXMJXJGT1X5T01LREECSOF4KUSWVFXXYXYUVYGDESE6XDUXE5VK4DORRZJ1BSBT1Y22DNU9Q8IEOF09KWQX2HOW2MBZQ8AL0UL007RDYDV4QOV7HVLHVWK1IWUFDBG5QOA6V1VOW6QIH88B5KN4KOBHSO9NYH6B8GEP7IO28X9ZW4FHJ9VLXSRBF2RVCZ7WT40915Q28L6DJSKYMN7RXKDK0XG5QH9W3SUMKAN2M2C8BB1IDIV81TSTECHGVZ4S9QWK2KVX28H81AKSW3V6TSPC2ZHKIRVFE1UNJCR6W4UHEU09F9FTIVB8JFASOCACIJ2OM11BSA097HVB2I7W17IDWVDAUB7J2CKCNU7OTMZZJNB3HKRMNDP3KTSFJS4PR4S8DGVKUB187Z3V2513U87ZMFZGJOV7DAJZ8QT1MOC3UL8ILZCEILXROUR8BH4OSSRTXGG7BFJCNXJ4OYSI7XS0RGLJMKAWGT58CSO4MSZZOZ5FPOS9JUD9Y39BW7U5WPSDL8D9JNA5K6X7G4E6C5ACQ99E0Q0ZWD1QG3IKATZV17IRUXDMZ5EY3PS3G8MPM1DOCXJ7YY1JKN6IPDW3MNELK34AGSW05MIWTV5Q9M41LJDSXCBDVOTFJPEH6ND95RCJRVDKJF0DU6SP9329A3YNOFXP7DRLEBLD0ZIRUR1NL2Z"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-025343.step2.reversal.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025343.step2.reversal.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "562579892205517793986866",
      "CardDiscretionaryBlockData": "315809195844608723668711196806712904374255390676849",
      "EncryptedPINBlockData": "E533141D478ABB69A03BFC0F4287DB0BB956",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "253431",
      "ApprovalNumber": "J7CQ7P",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "7032072428",
      "JobNumber": "4768359495",
      "DriverIdentificationNumber": "5687079965",
      "FleetEmployeeNumber": "0917729037",
      "License": "0522757636",
      "JobID": "572352488400",
      "Department": "947157892464",
      "CustomerData": "322631727357",
      "UserID": "681397366964",
      "VehicleID": "77498674",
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

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/voyager_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 14 occurrences of D-LIF-013 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/code</code></td><td><code>reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)</code></td><td>reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion</td><td>14</td><td>TC-025343 (step 2), TC-025344 (step 2), TC-025350 (step 2), TC-025351 (step 2), TC-025356 (step 2), TC-025357 (step 2), TC-025361 (step 2), TC-025362 (step 2), TC-025366 (step 2), TC-025367 (step 2), TC-025371 (step 2), TC-025372 (step 2), TC-025376 (step 2), TC-025377 (step 2)</td></tr></tbody></table>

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

**3 test cases · 3 test data files** (3 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 3 · `needs_client_input` 3 · `requires_review` 3<br>**Example:** **TC-025134**<br>**Test case IDs:** TC-025134..TC-025135, TC-025138<br>

<details><summary>All 3 test cases (ID - name)</summary>

• **TC-025134** (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025135 (BR94_TS8_TC31) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-025138 (BR94_TS8_TC34) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-004` · High

</td>
<td align="left" valign="top">

**An EMV Financial Transaction Request may carry only transaction types supported for EMV: Purchase/Capture, Authorization Only, Merchandise Return, Purchase Reversal, Balance Inquiry, Cancellation and Time-out Reversal.**<br><br>**Why this is a defect:** ATL105 2026-5 section 10.14.2.4 lists the transactions supported for EMV card processing; mail/phone transactions, void of merchandise return and account verification are not listed.<br><br>**Effect:** The host does not support the EMV request for that transaction type.<br><br>**Fix:** Send the step as a Financial Transaction Request without EMV data, or use a transaction type supported for EMV.<br><br>**Review:** ❌ confirmed - A mail/phone or account-verification transaction type is sent as an EMV chip-read request, which section 10.14 does not list as an EMV point-of-sale transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.161 (10-82)**, 10.14.2.4 Supported Transaction Types: "The following point-of-sale transactions are supported for EMV card processing: • Purchase • Purchase/Capture • Authorization Only • Merchandise Return • Purchase Reversal • Balance Inquiry • Cancellation • Time-out Reversal (TOR)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=161>)

</td>
<td align="left" valign="top">

**Worked example - TC-025134** (BR94_TS8_TC30) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 moto_purchase (Transaction Type 6, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - moto_purchase - EMV Financial Transaction Request** ([TD-TC-025134.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025134.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "387340541784327239829465",
      "CardDiscretionaryBlockData": "146330475662380376858955893424487774246794970870693",
      "EncryptedPINBlockData": "E74F49D70211CABACC9E32255177AFF8B85E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "251341",
      "ApprovalNumber": "910ESI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5353747813",
      "JobNumber": "6252098510",
      "DriverIdentificationNumber": "8434620748",
      "FleetEmployeeNumber": "3736049930",
      "License": "6436196946",
      "JobID": "089581480735",
      "Department": "711298086155",
      "CustomerData": "102239595430",
      "UserID": "857762977505",
      "VehicleID": "34839969",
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
      "EMVAdditionalInformation": "LO1Z5PPBHAO0B402FF8XB5HW628LTYQSLQX3GYGCBTW1GNKVC2R32ZXZ7E2LIYOIP0F09RUBIVXRGINHEPHU1ZS7GT26JGOUDE7TVDOR961ZLJPA7U5TA3Q6R6541X0RBX66RIRMYD9MTQUITPD356VZ583YM345157QKNZD25V7XK2T6D5OKI28N6OQPVFJ0YUI9NTK2I1064LC0OGDBIS2Z5RATJD3J20OE2XBNPHXUSGEZZHHIZBJRYVJEOEXTT7MUT48RPHRVVPPV85D9OJBUVJA4OBSMIPHFL9PP4ZRP0XOFQZQJBQTO3ZSZBG97WY1ZNV8B98CVOLWNK304ZM1DEGF7FCYK0JVXY2RY57TMKR69E2WD1T100BY5KLCEQUTVMHIVIYSO02NFGR1PJX0RP1WFK1XAF6T6WY5TNHROWSWFKVTB7W73Z035GUE2MOQVKYAL4ZHYSGJS6JPSYCH1P7PUX2YHCT5PGGKL9DG72EXTXR6NP9XUALTF3FI28SGAD0BLBHSL2MA2JSBKW36A0Q254NTAATFDXAT44CFJDLG2UYU5RTR7FSGKU829WFW77KR7A9F9RCE1VKNP5POJC13CPWD5L4PGQZ402CS5DZJDQ6TLLUYF9HTZ4AVB1GUDRALL9QAFH1YTEWENWFIJFVN7Z7HT3M7W4XQAM7I1S5U15AGYAKOFIBXK7CP3RHROHU14PJZK7J4EVMZ753VYCTDRYIBYXZMF1SGABEOZYBVP71T7OBPD6KZJ99MBURB6ABN8RA137N2MVGOFFO73BG3UXA39W96C7ZZG6UDHJPV2DZS8WFGOVD9K83ESJUBBNGKMSAMCWVV1EE2VKTIC8E4VR0Z6CA5A596U6A2LFBV0NXPMSAT58UD9DP5R1FYNNRHLBAGQF1Z4K0QGOYKFZ9V9M8UG6NKOTISC9PAME0F1P1371JP2YUDOIN01DFUV2FTAP315R76Y2130SYX"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → TransactionType**<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z) ✅<br>• **Note**: EMV Financial Transaction Request at step 1: 6 (Mail/Phone Purchase)<br><br>**Check by hand:** [TD-TC-025134.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025134.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType` → [PDF p.161](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=161>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 3 occurrences of D-PRG-004 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>6</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-025134</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>A</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-025138</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType</code></td><td><code>B</code></td><td>a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)</td><td>1</td><td>TC-025135</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>**Example:** **TC-025385**<br>**Test case IDs:** TC-025385<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-025385** (BR94_TS106_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-005` · High

</td>
<td align="left" valign="top">

**The value a negative test sends for its declared target must really break the declared 2026-5 constraint (length, empty, character type, missing field or missing segment).**<br><br>**Why this is a defect:** 2026-5 Chapter 13 fixes each element's character type and maximum length; a negative test only tests that limit if the sent value is outside it.<br><br>**Effect:** The negative test sends a valid request and cannot prove the host rejects the targeted violation.<br><br>**Fix:** Change the target value in the test data so it breaks the declared 2026-5 limit, or correct the declared violation.<br><br>**Review:** ❌ confirmed - The negative test's declared target is not present in the test data, so the test does not contain its own negative condition.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.361 (13-21)**, 13.2 element information legend: "Maximum data length in bytes" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=361>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "When a field is not populated, still send the Field Separator." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=223>)

</td>
<td align="left" valign="top">

**Worked example - TC-025385** (BR94_TS106_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-025385.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025385.json>)) 🎯 negative target: Tax by Product Data Segment/ProductCode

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
        "CardType": "060"
      },
      "AccountNumber": "475857437996871508201803",
      "CardDiscretionaryBlockData": "965346146613403128425849844027375219092244252703301",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "253851",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5663842395",
      "JobNumber": "8506496440",
      "DriverIdentificationNumber": "6775553081",
      "FleetEmployeeNumber": "7183238841",
      "License": "4901118394",
      "JobID": "648555069751",
      "Department": "672093960522",
      "CustomerData": "070823590287",
      "UserID": "706699767848",
      "VehicleID": "73315249",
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
      "EMVAdditionalInformation": "516HBUVBXZ6EJ2OBD1YIX6PPIE4E8DV6GH38VDUV7C7DRSEVBK1MB7O8D7V2FWTB9U1DQE52TIEHN5SG42JZVKLADZRQSPTKNDQZFXDY0H0A1Z9ZDM4NCRAM1SS83PDQK3E9N5VLUF7RA6XRDZA2E9PFD4WVVONYJSROEKLWX86T00QLTVO3MXR3HFAE9IYLCKEFSCBCVZG8VTWZ74BSHQYDFGHVNKEW4N9UZTWFMRZYF7XLZCLQ6EQ1DC09VQCXQYMTH9LB13OKTC7PF6AWGD1WDK1K0BKRIJ4ZT5GRPNVU1FON9NGI50NFMUMHEJKA97E2BBKM6QVDYUUM4QCHCXZQ2X0TLB816GFCE2B9RG2P1J9UDK4MKCMBT3FLXXH3YNXMKYHXY2FZ4FO7QKZBN41E95RNC6JVP96MEZAVU4WXPHDMGO0QQR9ZWKARFXJ7G4WVV2J4RR5QN0YFGU5NHF5FIYPWA6YFKB71HBT2H0YUDCZ7IDV82XC67T5J43IOBD4EGBVP7W5BBXB7RP0G6GFJ95UC2B99I1FBHQKTYF134NXVDCXH3J1GIKSE299PBDJEXFEJB0KAAW3ZUTXAP47TN8RJ6EVQ7RD83OK44Z49LDA1KA2FAIH5HGMRJY7S966OHFV6JKRU8B1QJ6XDVNOV13HT2GPQ5XUBKM7TAS17QQXTF4XYE45GQNFRVB5L4HIPORYLJKYTRMDBI7HW32J9F8BQBURMZ39G910PL9U1YB8RRUDNQX9ZY9STA48EPQONKDFC4F39MPXL3Z5MSVIL51RJMGMT0EAKYNAWI2273TUNGRFCQZ728OV26KALSVW1GI9Y3AD3W1JF8JHMEWBTCGC5ZPTG1RAA3C0A6D54BE56XVK2V6FNFD2D73QW96O8WRZQC4O3OPEE6M0RZIFJ2LW9LTI9ECMCUCZHNN2R23X2D3SJLYF4M2K1XC6GM39MHBIUSY3IF59O4AIMEJCA"
    }
  }
}
```

**What is wrong:** Step 1 ** → **<br>• **Actual** = `(absent)` ❌<br>• **Expected** = present and "" ✅<br>• **Note**: Product Code: declared deliberate_violation_empty is not present in the test data<br><br>**Check by hand:** [TD-TC-025385.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025385.json>) → `/EMV Financial Transaction Request/Tax by Product Data Segment` → [PDF p.361](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=361>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-005 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Tax by Product Data Segment</code></td><td><code>(absent)</code></td><td>present and ""</td><td>1</td><td>TC-025385</td></tr></tbody></table>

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

**278 test cases · 430 test data files** (255 positive / 23 negative)<br>**DEV status of these test cases:** `pending_sme` 278 · `needs_client_input` 278 · `requires_review` 278<br>**Example:** **TC-025009**<br>**Test case IDs:** TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059..TC-025060, TC-025063..TC-025072, TC-025074..TC-025083, TC-025085..TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174..TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240..TC-025241, TC-025243..TC-025246, TC-025248..TC-025249, TC-025254..TC-025257, TC-025260..TC-025268, TC-025270..TC-025272, TC-025274..TC-025275, TC-025277..TC-025280, TC-025282..TC-025283, TC-025288..TC-025291, TC-025294..TC-025301, TC-025303..TC-025305, TC-025307..TC-025308, TC-025310..TC-025313, TC-025315..TC-025316, TC-025321..TC-025324, TC-025327..TC-025335, TC-025337..TC-025339, TC-025341..TC-025346, TC-025348..TC-025353, TC-025355..TC-025358, TC-025360..TC-025379, TC-025388<br>

<details><summary>All 278 test cases (ID - name)</summary>

• **TC-025009** (BR94_TS1_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-025012 (BR94_TS1_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025013 (BR94_TS1_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025014 (BR94_TS1_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025015 (BR94_TS1_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025016 (BR94_TS1_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025017 (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025018 (BR94_TS1_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025019 (BR94_TS1_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025020 (BR94_TS1_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025023 (BR94_TS2_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-025025 (BR94_TS2_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025026 (BR94_TS2_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025027 (BR94_TS2_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025028 (BR94_TS2_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025029 (BR94_TS2_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025031 (BR94_TS2_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025032 (BR94_TS2_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025033 (BR94_TS2_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025036 (BR94_TS3_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-025039 (BR94_TS3_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-025040 (BR94_TS3_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-025041 (BR94_TS3_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025042 (BR94_TS3_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025043 (BR94_TS3_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025044 (BR94_TS3_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025045 (BR94_TS3_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025046 (BR94_TS3_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025048 (BR94_TS4_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025050 (BR94_TS4_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025051 (BR94_TS4_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025052 (BR94_TS4_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025053 (BR94_TS4_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025054 (BR94_TS4_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025055 (BR94_TS4_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025056 (BR94_TS4_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025057 (BR94_TS4_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025059 (BR94_TS4_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025060 (BR94_TS5_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025063 (BR94_TS5_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025064 (BR94_TS5_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025065 (BR94_TS5_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025066 (BR94_TS5_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025067 (BR94_TS5_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025068 (BR94_TS5_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025069 (BR94_TS5_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025070 (BR94_TS5_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025071 (BR94_TS5_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025072 (BR94_TS6_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025074 (BR94_TS6_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025075 (BR94_TS6_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025076 (BR94_TS6_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025077 (BR94_TS6_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025078 (BR94_TS6_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025079 (BR94_TS6_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025080 (BR94_TS6_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025081 (BR94_TS6_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025082 (BR94_TS6_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025083 (BR94_TS7_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025085 (BR94_TS7_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025086 (BR94_TS7_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025087 (BR94_TS7_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025088 (BR94_TS7_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025089 (BR94_TS7_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025090 (BR94_TS7_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025091 (BR94_TS7_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025092 (BR94_TS7_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025093 (BR94_TS7_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025094 (BR94_TS8_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-025096 (BR94_TS8_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-025097 (BR94_TS8_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025098 (BR94_TS8_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025099 (BR94_TS8_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Customer Name → approved<br>• TC-025101 (BR94_TS8_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025102 (BR94_TS8_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Cardholder Language → approved<br>• TC-025107 (BR94_TS8_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-025108 (BR94_TS8_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025109 (BR94_TS8_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025110 (BR94_TS8_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = online_pin → approved<br>• TC-025111 (BR94_TS8_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (final-amount transaction with the table sent) → issuer_decides<br>• TC-025112 (BR94_TS8_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025116 (BR94_TS8_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-025117 (BR94_TS8_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-025118 (BR94_TS8_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025119 (BR94_TS8_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025120 (BR94_TS8_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025121 (BR94_TS8_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025122 (BR94_TS8_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025123 (BR94_TS8_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025124 (BR94_TS8_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025125 (BR94_TS8_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025126 (BR94_TS8_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025127 (BR94_TS8_TC26) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025129 (BR94_TS8_TC27) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025131 (BR94_TS8_TC28) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025133 (BR94_TS8_TC29) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025134 (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025135 (BR94_TS8_TC31) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-025136 (BR94_TS8_TC32) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME<br>• TC-025137 (BR94_TS8_TC33) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-025138 (BR94_TS8_TC34) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-025139 (BR94_TS9_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-025141 (BR94_TS9_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-025142 (BR94_TS9_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025143 (BR94_TS9_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025144 (BR94_TS9_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Customer Name → approved<br>• TC-025146 (BR94_TS9_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025147 (BR94_TS9_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Cardholder Language → approved<br>• TC-025152 (BR94_TS9_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025153 (BR94_TS9_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025154 (BR94_TS9_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = online_pin → approved<br>• TC-025155 (BR94_TS9_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025159 (BR94_TS9_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025160 (BR94_TS9_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025161 (BR94_TS9_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025162 (BR94_TS9_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025163 (BR94_TS9_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025164 (BR94_TS9_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025165 (BR94_TS9_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025166 (BR94_TS9_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025167 (BR94_TS9_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025168 (BR94_TS9_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025170 (BR94_TS9_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025172 (BR94_TS9_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025174 (BR94_TS9_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025175 (BR94_TS10_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-025177 (BR94_TS10_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-025178 (BR94_TS10_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025179 (BR94_TS10_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025180 (BR94_TS10_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-025182 (BR94_TS10_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-025183 (BR94_TS10_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-025188 (BR94_TS10_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-025189 (BR94_TS10_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-025190 (BR94_TS10_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-025191 (BR94_TS10_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved<br>• TC-025194 (BR94_TS10_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-025195 (BR94_TS10_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025196 (BR94_TS10_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025197 (BR94_TS10_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-025198 (BR94_TS10_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-025199 (BR94_TS10_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025200 (BR94_TS10_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025201 (BR94_TS10_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025203 (BR94_TS10_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025205 (BR94_TS10_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025207 (BR94_TS10_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-025208 (BR94_TS11_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025210 (BR94_TS11_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025211 (BR94_TS11_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025212 (BR94_TS11_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025213 (BR94_TS11_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025215 (BR94_TS11_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025216 (BR94_TS11_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025221 (BR94_TS11_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025222 (BR94_TS11_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025223 (BR94_TS11_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025224 (BR94_TS11_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025227 (BR94_TS11_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025228 (BR94_TS11_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025229 (BR94_TS11_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025230 (BR94_TS11_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025231 (BR94_TS11_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025232 (BR94_TS11_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025233 (BR94_TS11_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025234 (BR94_TS11_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025236 (BR94_TS11_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025237 (BR94_TS11_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025238 (BR94_TS11_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025240 (BR94_TS11_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025241 (BR94_TS12_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025243 (BR94_TS12_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025244 (BR94_TS12_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025245 (BR94_TS12_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025246 (BR94_TS12_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025248 (BR94_TS12_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025249 (BR94_TS12_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025254 (BR94_TS12_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025255 (BR94_TS12_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025256 (BR94_TS12_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025257 (BR94_TS12_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025260 (BR94_TS12_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-025261 (BR94_TS12_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025262 (BR94_TS12_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025263 (BR94_TS12_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025264 (BR94_TS12_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025265 (BR94_TS12_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025266 (BR94_TS12_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025267 (BR94_TS12_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025268 (BR94_TS12_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025270 (BR94_TS12_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025271 (BR94_TS12_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025272 (BR94_TS12_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025274 (BR94_TS12_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025275 (BR94_TS13_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025277 (BR94_TS13_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025278 (BR94_TS13_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025279 (BR94_TS13_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025280 (BR94_TS13_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025282 (BR94_TS13_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025283 (BR94_TS13_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025288 (BR94_TS13_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025289 (BR94_TS13_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025290 (BR94_TS13_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025291 (BR94_TS13_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025294 (BR94_TS13_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025295 (BR94_TS13_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025296 (BR94_TS13_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025297 (BR94_TS13_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025298 (BR94_TS13_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025299 (BR94_TS13_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025300 (BR94_TS13_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025301 (BR94_TS13_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025303 (BR94_TS13_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025304 (BR94_TS13_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025305 (BR94_TS13_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025307 (BR94_TS13_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025308 (BR94_TS14_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025310 (BR94_TS14_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025311 (BR94_TS14_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025312 (BR94_TS14_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025313 (BR94_TS14_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025315 (BR94_TS14_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025316 (BR94_TS14_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025321 (BR94_TS14_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025322 (BR94_TS14_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025323 (BR94_TS14_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025324 (BR94_TS14_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025327 (BR94_TS14_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-025328 (BR94_TS14_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025329 (BR94_TS14_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025330 (BR94_TS14_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025331 (BR94_TS14_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025332 (BR94_TS14_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025333 (BR94_TS14_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025334 (BR94_TS14_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025335 (BR94_TS14_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025337 (BR94_TS14_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025338 (BR94_TS14_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025339 (BR94_TS14_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025341 (BR94_TS14_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025342 (BR94_TS15_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-025343 (BR94_TS15_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025344 (BR94_TS15_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025345 (BR94_TS15_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025346 (BR94_TS15_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025348 (BR94_TS15_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-025349 (BR94_TS16_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-025350 (BR94_TS16_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025351 (BR94_TS16_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025352 (BR94_TS16_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025353 (BR94_TS16_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025355 (BR94_TS17_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-025356 (BR94_TS17_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025357 (BR94_TS17_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025358 (BR94_TS17_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025360 (BR94_TS18_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025361 (BR94_TS18_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025362 (BR94_TS18_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025363 (BR94_TS18_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025364 (BR94_TS18_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025365 (BR94_TS19_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025366 (BR94_TS19_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025367 (BR94_TS19_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025368 (BR94_TS19_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025369 (BR94_TS19_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025370 (BR94_TS20_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025371 (BR94_TS20_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025372 (BR94_TS20_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025373 (BR94_TS20_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025374 (BR94_TS20_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025375 (BR94_TS21_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025376 (BR94_TS21_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025377 (BR94_TS21_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025378 (BR94_TS21_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025379 (BR94_TS21_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025388 (BR94_TS1_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=523>)

</td>
<td align="left" valign="top">

**Worked example - TC-025009** (BR94_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "801689319221133780421296",
      "CardDiscretionaryBlockData": "082266676442999608547718961340489870511124626928309",
      "EncryptedPINBlockData": "ED255128A015D677A5A6BC1E29342F1CC2CB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250091",
      "ApprovalNumber": "RB51C5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4407918630",
      "JobNumber": "5085317237",
      "DriverIdentificationNumber": "0076647387",
      "FleetEmployeeNumber": "0630813595",
      "License": "3820823143",
      "JobID": "074207575785",
      "Department": "276313572971",
      "CustomerData": "290611596410",
      "UserID": "103444230976",
      "VehicleID": "14196971",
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
      "EMVAdditionalInformation": "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1"
    }
  }
}
```

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>) → `/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 430 occurrences of D-PRD-009 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>90</td><td>TC-025009, TC-025012, TC-025013, TC-025014, TC-025014 (step 3), TC-025015, TC-025016, TC-025017, TC-025018, TC-025019, TC-025020, TC-025023, TC-025025, TC-025026, TC-025027, TC-025027 (step 3), TC-025028, TC-025029, TC-025030, TC-025031, TC-025032, TC-025033, TC-025094, TC-025096, TC-025097, TC-025098, TC-025099, TC-025101, TC-025102, TC-025107, TC-025108, TC-025109, TC-025110, TC-025111, TC-025112, TC-025116, TC-025117, TC-025118, TC-025119, TC-025120, TC-025121, TC-025122, TC-025123, TC-025124, TC-025125, TC-025126, TC-025127, TC-025129, TC-025131, TC-025133, TC-025134, TC-025135, TC-025137, TC-025138, TC-025139, TC-025141, TC-025142, TC-025143, TC-025144, TC-025146, TC-025147, TC-025152, TC-025153, TC-025154, TC-025155, TC-025159, TC-025160, TC-025161, TC-025162, TC-025163, TC-025164, TC-025165, TC-025166, TC-025167, TC-025168, TC-025170, TC-025172, TC-025174, TC-025342, TC-025343, TC-025344, TC-025345, TC-025346, TC-025348, TC-025349, TC-025350, TC-025351, TC-025352, TC-025353, TC-025388</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1503</code></td><td>1</td><td>322</td><td>TC-025012 (step 2), TC-025013 (step 2), TC-025014 (step 2), TC-025015 (step 2), TC-025016 (step 2), TC-025016 (step 3), TC-025016 (step 4), TC-025017 (step 2), TC-025018 (step 2), TC-025025 (step 2), TC-025026 (step 2), TC-025027 (step 2), TC-025028 (step 2), TC-025029 (step 2), TC-025029 (step 3), TC-025029 (step 4), TC-025030 (step 2), TC-025031 (step 2), TC-025036, TC-025039, TC-025039 (step 2), TC-025040, TC-025040 (step 2), TC-025041, TC-025041 (step 2), TC-025041 (step 3), TC-025042, TC-025042 (step 2), TC-025043, TC-025043 (step 2), TC-025043 (step 3), TC-025043 (step 4), TC-025044, TC-025044 (step 2), TC-025045, TC-025045 (step 2), TC-025046, TC-025048, TC-025050, TC-025050 (step 2), TC-025051, TC-025051 (step 2), TC-025052, TC-025052 (step 2), TC-025052 (step 3), TC-025053, TC-025053 (step 2), TC-025054, TC-025054 (step 2), TC-025054 (step 3), TC-025054 (step 4), TC-025055, TC-025055 (step 2), TC-025056, TC-025056 (step 2), TC-025057, TC-025059, TC-025060, TC-025063, TC-025063 (step 2), TC-025064, TC-025064 (step 2), TC-025065, TC-025065 (step 2), TC-025065 (step 3), TC-025066, TC-025066 (step 2), TC-025067, TC-025067 (step 2), TC-025067 (step 3), TC-025067 (step 4), TC-025068, TC-025068 (step 2), TC-025069, TC-025069 (step 2), TC-025070, TC-025071, TC-025072, TC-025074, TC-025074 (step 2), TC-025075, TC-025075 (step 2), TC-025076, TC-025076 (step 2), TC-025076 (step 3), TC-025077, TC-025077 (step 2), TC-025078, TC-025078 (step 2), TC-025078 (step 3), TC-025078 (step 4), TC-025079, TC-025079 (step 2), TC-025080, TC-025080 (step 2), TC-025081, TC-025082, TC-025083, TC-025085, TC-025085 (step 2), TC-025086, TC-025086 (step 2), TC-025087, TC-025087 (step 2), TC-025087 (step 3), TC-025088, TC-025088 (step 2), TC-025089, TC-025089 (step 2), TC-025089 (step 3), TC-025089 (step 4), TC-025090, TC-025090 (step 2), TC-025091, TC-025091 (step 2), TC-025092, TC-025093, TC-025118 (step 2), TC-025119 (step 2), TC-025119 (step 3), TC-025120 (step 2), TC-025120 (step 3), TC-025126 (step 2), TC-025129 (step 2), TC-025136, TC-025159 (step 2), TC-025160 (step 2), TC-025160 (step 3), TC-025161 (step 2), TC-025161 (step 3), TC-025167 (step 2), TC-025170 (step 2), TC-025175, TC-025177, TC-025178, TC-025179, TC-025180, TC-025182, TC-025183, TC-025188, TC-025189, TC-025190, TC-025191, TC-025194, TC-025194 (step 2), TC-025195, TC-025195 (step 2), TC-025195 (step 3), TC-025196, TC-025196 (step 2), TC-025196 (step 3), TC-025197, TC-025198, TC-025199, TC-025200, TC-025200 (step 2), TC-025201, TC-025203, TC-025203 (step 2), TC-025205, TC-025207, TC-025208, TC-025210, TC-025211, TC-025212, TC-025213, TC-025215, TC-025216, TC-025221, TC-025222, TC-025223, TC-025224, TC-025227, TC-025227 (step 2), TC-025228, TC-025228 (step 2), TC-025228 (step 3), TC-025229, TC-025229 (step 2), TC-025229 (step 3), TC-025230, TC-025231, TC-025232, TC-025233, TC-025233 (step 2), TC-025234, TC-025236, TC-025236 (step 2), TC-025237, TC-025238, TC-025240, TC-025241, TC-025243, TC-025244, TC-025245, TC-025246, TC-025248, TC-025249, TC-025254, TC-025255, TC-025256, TC-025257, TC-025260, TC-025261, TC-025261 (step 2), TC-025262, TC-025262 (step 2), TC-025262 (step 3), TC-025263, TC-025263 (step 2), TC-025263 (step 3), TC-025264, TC-025265, TC-025266, TC-025267, TC-025267 (step 2), TC-025268, TC-025270, TC-025270 (step 2), TC-025271, TC-025272, TC-025274, TC-025275, TC-025277, TC-025278, TC-025279, TC-025280, TC-025282, TC-025283, TC-025288, TC-025289, TC-025290, TC-025291, TC-025294, TC-025294 (step 2), TC-025295, TC-025295 (step 2), TC-025295 (step 3), TC-025296, TC-025296 (step 2), TC-025296 (step 3), TC-025297, TC-025298, TC-025299, TC-025300, TC-025300 (step 2), TC-025301, TC-025303, TC-025303 (step 2), TC-025304, TC-025305, TC-025307, TC-025308, TC-025310, TC-025311, TC-025312, TC-025313, TC-025315, TC-025316, TC-025321, TC-025322, TC-025323, TC-025324, TC-025327, TC-025328, TC-025328 (step 2), TC-025329, TC-025329 (step 2), TC-025329 (step 3), TC-025330, TC-025330 (step 2), TC-025330 (step 3), TC-025331, TC-025332, TC-025333, TC-025334, TC-025334 (step 2), TC-025335, TC-025337, TC-025337 (step 2), TC-025338, TC-025339, TC-025341, TC-025343 (step 2), TC-025344 (step 2), TC-025348 (step 2), TC-025350 (step 2), TC-025351 (step 2), TC-025355, TC-025356, TC-025356 (step 2), TC-025357, TC-025357 (step 2), TC-025358, TC-025360, TC-025361, TC-025361 (step 2), TC-025362, TC-025362 (step 2), TC-025363, TC-025364, TC-025365, TC-025366, TC-025366 (step 2), TC-025367, TC-025367 (step 2), TC-025368, TC-025369, TC-025370, TC-025371, TC-025371 (step 2), TC-025372, TC-025372 (step 2), TC-025373, TC-025374, TC-025375, TC-025376, TC-025376 (step 2), TC-025377, TC-025377 (step 2), TC-025378, TC-025379</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>1803</code></td><td>1</td><td>9</td><td>TC-025121 (step 2), TC-025124 (step 2), TC-025162 (step 2), TC-025165 (step 2), TC-025197 (step 2), TC-025230 (step 2), TC-025264 (step 2), TC-025297 (step 2), TC-025331 (step 2)</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Product Code Data Segment/ProductAmount</code></td><td><code>753</code></td><td>1</td><td>9</td><td>TC-025122 (step 2), TC-025125 (step 2), TC-025163 (step 2), TC-025166 (step 2), TC-025198 (step 2), TC-025231 (step 2), TC-025265 (step 2), TC-025298 (step 2), TC-025332 (step 2)</td></tr></tbody></table>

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

**222 test cases · 251 test data files** (204 positive / 18 negative)<br>**DEV status of these test cases:** `pending_sme` 222 · `needs_client_input` 222 · `requires_review` 222<br>**Example:** **TC-025094**<br>**Test case IDs:** TC-025012, TC-025017, TC-025025, TC-025030, TC-025039, TC-025044, TC-025050, TC-025055, TC-025063, TC-025068, TC-025074, TC-025079, TC-025085, TC-025090, TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174..TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240..TC-025241, TC-025243..TC-025246, TC-025248..TC-025249, TC-025254..TC-025257, TC-025260..TC-025268, TC-025270..TC-025272, TC-025274..TC-025275, TC-025277..TC-025280, TC-025282..TC-025283, TC-025288..TC-025291, TC-025294..TC-025301, TC-025303..TC-025305, TC-025307..TC-025308, TC-025310..TC-025313, TC-025315..TC-025316, TC-025321..TC-025324, TC-025327..TC-025335, TC-025337..TC-025339, TC-025341..TC-025346, TC-025348..TC-025353, TC-025355..TC-025358, TC-025360..TC-025379<br>

<details><summary>All 222 test cases (ID - name)</summary>

• TC-025012 (BR94_TS1_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025017 (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025025 (BR94_TS2_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025039 (BR94_TS3_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-025044 (BR94_TS3_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025050 (BR94_TS4_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025055 (BR94_TS4_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025063 (BR94_TS5_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025068 (BR94_TS5_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025074 (BR94_TS6_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025079 (BR94_TS6_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025085 (BR94_TS7_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025090 (BR94_TS7_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• **TC-025094** (BR94_TS8_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-025096 (BR94_TS8_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-025097 (BR94_TS8_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025098 (BR94_TS8_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025099 (BR94_TS8_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Customer Name → approved<br>• TC-025101 (BR94_TS8_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025102 (BR94_TS8_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Cardholder Language → approved<br>• TC-025107 (BR94_TS8_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-025108 (BR94_TS8_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025109 (BR94_TS8_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025110 (BR94_TS8_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = online_pin → approved<br>• TC-025111 (BR94_TS8_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (final-amount transaction with the table sent) → issuer_decides<br>• TC-025112 (BR94_TS8_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025116 (BR94_TS8_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-025117 (BR94_TS8_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-025118 (BR94_TS8_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025119 (BR94_TS8_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025120 (BR94_TS8_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025121 (BR94_TS8_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025122 (BR94_TS8_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025123 (BR94_TS8_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025124 (BR94_TS8_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025125 (BR94_TS8_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025126 (BR94_TS8_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025127 (BR94_TS8_TC26) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025129 (BR94_TS8_TC27) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025131 (BR94_TS8_TC28) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025133 (BR94_TS8_TC29) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025134 (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025135 (BR94_TS8_TC31) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-025136 (BR94_TS8_TC32) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME<br>• TC-025137 (BR94_TS8_TC33) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-025138 (BR94_TS8_TC34) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-025139 (BR94_TS9_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-025141 (BR94_TS9_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-025142 (BR94_TS9_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025143 (BR94_TS9_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025144 (BR94_TS9_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Customer Name → approved<br>• TC-025146 (BR94_TS9_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025147 (BR94_TS9_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Cardholder Language → approved<br>• TC-025152 (BR94_TS9_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025153 (BR94_TS9_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025154 (BR94_TS9_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = online_pin → approved<br>• TC-025155 (BR94_TS9_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025159 (BR94_TS9_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025160 (BR94_TS9_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025161 (BR94_TS9_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025162 (BR94_TS9_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025163 (BR94_TS9_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025164 (BR94_TS9_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025165 (BR94_TS9_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025166 (BR94_TS9_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025167 (BR94_TS9_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025168 (BR94_TS9_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025170 (BR94_TS9_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025172 (BR94_TS9_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025174 (BR94_TS9_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025175 (BR94_TS10_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-025177 (BR94_TS10_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-025178 (BR94_TS10_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025179 (BR94_TS10_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025180 (BR94_TS10_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-025182 (BR94_TS10_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-025183 (BR94_TS10_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-025188 (BR94_TS10_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-025189 (BR94_TS10_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-025190 (BR94_TS10_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-025191 (BR94_TS10_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved<br>• TC-025194 (BR94_TS10_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-025195 (BR94_TS10_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025196 (BR94_TS10_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025197 (BR94_TS10_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-025198 (BR94_TS10_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-025199 (BR94_TS10_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025200 (BR94_TS10_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025201 (BR94_TS10_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025203 (BR94_TS10_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025205 (BR94_TS10_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025207 (BR94_TS10_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-025208 (BR94_TS11_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025210 (BR94_TS11_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025211 (BR94_TS11_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025212 (BR94_TS11_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025213 (BR94_TS11_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025215 (BR94_TS11_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025216 (BR94_TS11_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025221 (BR94_TS11_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025222 (BR94_TS11_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025223 (BR94_TS11_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025224 (BR94_TS11_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025227 (BR94_TS11_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025228 (BR94_TS11_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025229 (BR94_TS11_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025230 (BR94_TS11_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025231 (BR94_TS11_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025232 (BR94_TS11_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025233 (BR94_TS11_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025234 (BR94_TS11_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025236 (BR94_TS11_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025237 (BR94_TS11_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025238 (BR94_TS11_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025240 (BR94_TS11_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025241 (BR94_TS12_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025243 (BR94_TS12_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025244 (BR94_TS12_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025245 (BR94_TS12_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025246 (BR94_TS12_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025248 (BR94_TS12_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025249 (BR94_TS12_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025254 (BR94_TS12_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025255 (BR94_TS12_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025256 (BR94_TS12_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025257 (BR94_TS12_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025260 (BR94_TS12_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-025261 (BR94_TS12_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025262 (BR94_TS12_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025263 (BR94_TS12_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025264 (BR94_TS12_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025265 (BR94_TS12_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025266 (BR94_TS12_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025267 (BR94_TS12_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025268 (BR94_TS12_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025270 (BR94_TS12_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025271 (BR94_TS12_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025272 (BR94_TS12_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025274 (BR94_TS12_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025275 (BR94_TS13_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025277 (BR94_TS13_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025278 (BR94_TS13_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025279 (BR94_TS13_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025280 (BR94_TS13_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025282 (BR94_TS13_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025283 (BR94_TS13_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025288 (BR94_TS13_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025289 (BR94_TS13_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025290 (BR94_TS13_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025291 (BR94_TS13_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025294 (BR94_TS13_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025295 (BR94_TS13_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025296 (BR94_TS13_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025297 (BR94_TS13_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025298 (BR94_TS13_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025299 (BR94_TS13_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025300 (BR94_TS13_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025301 (BR94_TS13_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025303 (BR94_TS13_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025304 (BR94_TS13_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025305 (BR94_TS13_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025307 (BR94_TS13_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025308 (BR94_TS14_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025310 (BR94_TS14_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025311 (BR94_TS14_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025312 (BR94_TS14_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025313 (BR94_TS14_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025315 (BR94_TS14_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025316 (BR94_TS14_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025321 (BR94_TS14_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025322 (BR94_TS14_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025323 (BR94_TS14_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025324 (BR94_TS14_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025327 (BR94_TS14_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-025328 (BR94_TS14_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025329 (BR94_TS14_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025330 (BR94_TS14_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025331 (BR94_TS14_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025332 (BR94_TS14_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025333 (BR94_TS14_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025334 (BR94_TS14_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025335 (BR94_TS14_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025337 (BR94_TS14_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025338 (BR94_TS14_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025339 (BR94_TS14_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025341 (BR94_TS14_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025342 (BR94_TS15_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-025343 (BR94_TS15_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025344 (BR94_TS15_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025345 (BR94_TS15_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025346 (BR94_TS15_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025348 (BR94_TS15_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-025349 (BR94_TS16_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-025350 (BR94_TS16_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025351 (BR94_TS16_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025352 (BR94_TS16_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025353 (BR94_TS16_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025355 (BR94_TS17_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-025356 (BR94_TS17_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025357 (BR94_TS17_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025358 (BR94_TS17_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025360 (BR94_TS18_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025361 (BR94_TS18_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025362 (BR94_TS18_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025363 (BR94_TS18_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025364 (BR94_TS18_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025365 (BR94_TS19_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025366 (BR94_TS19_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025367 (BR94_TS19_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025368 (BR94_TS19_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025369 (BR94_TS19_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025370 (BR94_TS20_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025371 (BR94_TS20_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025372 (BR94_TS20_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025373 (BR94_TS20_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025374 (BR94_TS20_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025375 (BR94_TS21_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025376 (BR94_TS21_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025377 (BR94_TS21_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025378 (BR94_TS21_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025379 (BR94_TS21_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388); no program section of 2026-5 adds other uses.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
<td align="left" valign="top">

**Worked example - TC-025094** (BR94_TS8_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-025094.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025094.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "747422857411662396464029",
      "CardDiscretionaryBlockData": "145755172025608931681337051160693382836916357908774",
      "EncryptedPINBlockData": "CE3EC868B791D7A0D61A1F1995E0CA19E90C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250941",
      "ApprovalNumber": "910ESI",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2136157715",
      "JobNumber": "0605638695",
      "DriverIdentificationNumber": "0314226664",
      "FleetEmployeeNumber": "5504699764",
      "License": "7056484782",
      "JobID": "929946629220",
      "Department": "694229721138",
      "CustomerData": "817277172711",
      "UserID": "928018998830",
      "VehicleID": "58541628",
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
      "EMVAdditionalInformation": "LO1Z5PPBHAO0B402FF8XB5HW628LTYQSLQX3GYGCBTW1GNKVC2R32ZXZ7E2LIYOIP0F09RUBIVXRGINHEPHU1ZS7GT26JGOUDE7TVDOR961ZLJPA7U5TA3Q6R6541X0RBX66RIRMYD9MTQUITPD356VZ583YM345157QKNZD25V7XK2T6D5OKI28N6OQPVFJ0YUI9NTK2I1064LC0OGDBIS2Z5RATJD3J20OE2XBNPHXUSGEZZHHIZBJRYVJEOEXTT7MUT48RPHRVVPPV85D9OJBUVJA4OBSMIPHFL9PP4ZRP0XOFQZQJBQTO3ZSZBG97WY1ZNV8B98CVOLWNK304ZM1DEGF7FCYK0JVXY2RY57TMKR69E2WD1T100BY5KLCEQUTVMHIVIYSO02NFGR1PJX0RP1WFK1XAF6T6WY5TNHROWSWFKVTB7W73Z035GUE2MOQVKYAL4ZHYSGJS6JPSYCH1P7PUX2YHCT5PGGKL9DG72EXTXR6NP9XUALTF3FI28SGAD0BLBHSL2MA2JSBKW36A0Q254NTAATFDXAT44CFJDLG2UYU5RTR7FSGKU829WFW77KR7A9F9RCE1VKNP5POJC13CPWD5L4PGQZ402CS5DZJDQ6TLLUYF9HTZ4AVB1GUDRALL9QAFH1YTEWENWFIJFVN7Z7HT3M7W4XQAM7I1S5U15AGYAKOFIBXK7CP3RHROHU14PJZK7J4EVMZ753VYCTDRYIBYXZMF1SGABEOZYBVP71T7OBPD6KZJ99MBURB6ABN8RA137N2MVGOFFO73BG3UXA39W96C7ZZG6UDHJPV2DZS8WFGOVD9K83ESJUBBNGKMSAMCWVV1EE2VKTIC8E4VR0Z6CA5A596U6A2LFBV0NXPMSAT58UD9DP5R1FYNNRHLBAGQF1Z4K0QGOYKFZ9V9M8UG6NKOTISC9PAME0F1P1371JP2YUDOIN01DFUV2FTAP315R76Y2130SYX"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-025094.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025094.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 251 occurrences of D-LIF-015 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>69</td><td>TC-025094, TC-025096, TC-025097, TC-025098, TC-025099, TC-025101, TC-025102, TC-025107, TC-025108, TC-025109, TC-025110, TC-025111, TC-025112, TC-025116, TC-025117, TC-025118, TC-025119, TC-025120, TC-025121, TC-025122, TC-025123, TC-025123 (step 2), TC-025124, TC-025125, TC-025126, TC-025127, TC-025129, TC-025131, TC-025133, TC-025134, TC-025135, TC-025137, TC-025138, TC-025139, TC-025141, TC-025142, TC-025143, TC-025144, TC-025146, TC-025147, TC-025152, TC-025153, TC-025154, TC-025155, TC-025159, TC-025160, TC-025161, TC-025162, TC-025163, TC-025164, TC-025164 (step 2), TC-025165, TC-025166, TC-025167, TC-025168, TC-025170, TC-025172, TC-025174, TC-025342, TC-025343, TC-025344, TC-025345, TC-025346, TC-025348, TC-025349, TC-025350, TC-025351, TC-025352, TC-025353</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime</code></td><td><code>0615251430</code></td><td>empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals</td><td>182</td><td>TC-025012 (step 2), TC-025017 (step 2), TC-025025 (step 2), TC-025030 (step 2), TC-025039 (step 2), TC-025044 (step 2), TC-025050 (step 2), TC-025055 (step 2), TC-025063 (step 2), TC-025068 (step 2), TC-025074 (step 2), TC-025079 (step 2), TC-025085 (step 2), TC-025090 (step 2), TC-025119 (step 3), TC-025136, TC-025160 (step 3), TC-025175, TC-025177, TC-025178, TC-025179, TC-025180, TC-025182, TC-025183, TC-025188, TC-025189, TC-025190, TC-025191, TC-025194, TC-025195, TC-025195 (step 3), TC-025196, TC-025197, TC-025198, TC-025199, TC-025199 (step 2), TC-025200, TC-025201, TC-025203, TC-025205, TC-025207, TC-025208, TC-025210, TC-025211, TC-025212, TC-025213, TC-025215, TC-025216, TC-025221, TC-025222, TC-025223, TC-025224, TC-025227, TC-025228, TC-025228 (step 3), TC-025229, TC-025230, TC-025231, TC-025232, TC-025232 (step 2), TC-025233, TC-025234, TC-025236, TC-025237, TC-025238, TC-025240, TC-025241, TC-025243, TC-025244, TC-025245, TC-025246, TC-025248, TC-025249, TC-025254, TC-025255, TC-025256, TC-025257, TC-025260, TC-025261, TC-025262, TC-025262 (step 3), TC-025263, TC-025264, TC-025265, TC-025266, TC-025266 (step 2), TC-025267, TC-025268, TC-025270, TC-025271, TC-025272, TC-025274, TC-025275, TC-025277, TC-025278, TC-025279, TC-025280, TC-025282, TC-025283, TC-025288, TC-025289, TC-025290, TC-025291, TC-025294, TC-025295, TC-025295 (step 3), TC-025296, TC-025297, TC-025298, TC-025299, TC-025299 (step 2), TC-025300, TC-025301, TC-025303, TC-025304, TC-025305, TC-025307, TC-025308, TC-025310, TC-025311, TC-025312, TC-025313, TC-025315, TC-025316, TC-025321, TC-025322, TC-025323, TC-025324, TC-025327, TC-025328, TC-025329, TC-025329 (step 3), TC-025330, TC-025331, TC-025332, TC-025333, TC-025333 (step 2), TC-025334, TC-025335, TC-025337, TC-025338, TC-025339, TC-025341, TC-025343 (step 2), TC-025344 (step 2), TC-025348 (step 2), TC-025350 (step 2), TC-025351 (step 2), TC-025355, TC-025356, TC-025356 (step 2), TC-025357, TC-025357 (step 2), TC-025358, TC-025360, TC-025361, TC-025361 (step 2), TC-025362, TC-025362 (step 2), TC-025363, TC-025364, TC-025365, TC-025366, TC-025366 (step 2), TC-025367, TC-025367 (step 2), TC-025368, TC-025369, TC-025370, TC-025371, TC-025371 (step 2), TC-025372, TC-025372 (step 2), TC-025373, TC-025374, TC-025375, TC-025376, TC-025376 (step 2), TC-025377, TC-025377 (step 2), TC-025378, TC-025379</td></tr></tbody></table>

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

**97 test cases · 101 test data files** (82 positive / 15 negative)<br>**DEV status of these test cases:** `pending_sme` 97 · `needs_client_input` 97 · `requires_review` 87<br>**Example:** **TC-025009**<br>**Test case IDs:** TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025135, TC-025137..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174, TC-025342..TC-025346, TC-025348..TC-025353, TC-025380..TC-025387, TC-025389..TC-025390<br>

<details><summary>All 97 test cases (ID - name)</summary>

• **TC-025009** (BR94_TS1_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-025012 (BR94_TS1_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025013 (BR94_TS1_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025014 (BR94_TS1_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025015 (BR94_TS1_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025016 (BR94_TS1_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025017 (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025018 (BR94_TS1_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025019 (BR94_TS1_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025020 (BR94_TS1_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025023 (BR94_TS2_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-025025 (BR94_TS2_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025026 (BR94_TS2_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025027 (BR94_TS2_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025028 (BR94_TS2_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025029 (BR94_TS2_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025031 (BR94_TS2_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025032 (BR94_TS2_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025033 (BR94_TS2_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025094 (BR94_TS8_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-025096 (BR94_TS8_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-025097 (BR94_TS8_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025098 (BR94_TS8_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025099 (BR94_TS8_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Customer Name → approved<br>• TC-025101 (BR94_TS8_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025102 (BR94_TS8_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Cardholder Language → approved<br>• TC-025107 (BR94_TS8_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-025108 (BR94_TS8_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025109 (BR94_TS8_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025110 (BR94_TS8_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = online_pin → approved<br>• TC-025111 (BR94_TS8_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (final-amount transaction with the table sent) → issuer_decides<br>• TC-025112 (BR94_TS8_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025116 (BR94_TS8_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-025117 (BR94_TS8_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-025118 (BR94_TS8_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025119 (BR94_TS8_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025120 (BR94_TS8_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025121 (BR94_TS8_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025122 (BR94_TS8_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025123 (BR94_TS8_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025124 (BR94_TS8_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025125 (BR94_TS8_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025126 (BR94_TS8_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025127 (BR94_TS8_TC26) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025129 (BR94_TS8_TC27) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025131 (BR94_TS8_TC28) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025133 (BR94_TS8_TC29) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025134 (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025135 (BR94_TS8_TC31) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-025137 (BR94_TS8_TC33) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-025138 (BR94_TS8_TC34) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-025139 (BR94_TS9_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-025141 (BR94_TS9_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-025142 (BR94_TS9_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025143 (BR94_TS9_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025144 (BR94_TS9_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Customer Name → approved<br>• TC-025146 (BR94_TS9_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025147 (BR94_TS9_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Cardholder Language → approved<br>• TC-025152 (BR94_TS9_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025153 (BR94_TS9_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025154 (BR94_TS9_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = online_pin → approved<br>• TC-025155 (BR94_TS9_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025159 (BR94_TS9_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025160 (BR94_TS9_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025161 (BR94_TS9_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025162 (BR94_TS9_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025163 (BR94_TS9_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025164 (BR94_TS9_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025165 (BR94_TS9_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025166 (BR94_TS9_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025167 (BR94_TS9_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025168 (BR94_TS9_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025170 (BR94_TS9_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025172 (BR94_TS9_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025174 (BR94_TS9_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025342 (BR94_TS15_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-025343 (BR94_TS15_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025344 (BR94_TS15_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025345 (BR94_TS15_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025346 (BR94_TS15_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025348 (BR94_TS15_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-025349 (BR94_TS16_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-025350 (BR94_TS16_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025351 (BR94_TS16_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025352 (BR94_TS16_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025353 (BR94_TS16_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025380 (BR94_TS9_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Product Code contains a character outside its character type (N) → declined<br>• TC-025381 (BR94_TS8_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only Product Code one byte over its documented maximum length (3) → declined<br>• TC-025382 (BR94_TS15_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined<br>• TC-025383 (BR94_TS93_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-025384 (BR94_TS92_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-025385 (BR94_TS106_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined<br>• TC-025386 (BR94_TS15_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined<br>• TC-025387 (BR94_TS2_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-025389 (BR94_TS15_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined<br>• TC-025390 (BR94_TS92_TC2) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-011` · Medium

</td>
<td align="left" valign="top">

**Segment 130 carries the EMV Additional Information Section; each repetition has Indicator 001 (EMV table data) and then Information EMVYES or EMVNOT.**<br><br>**Why this is a defect:** 2026-5 marks the indicator, length and information fields as required, lists 001 (EMV table data) as the indicator value, and lists EMVYES and EMVNOT as the EMV table data values sent in a request.<br><br>**Effect:** A missing section, an unknown indicator or an unknown table value cannot be interpreted by the host, so the device's EMV table-data capability is not exercised.<br><br>**Fix:** Send Indicator 001 with EMVYES (device can receive EMV table data) or EMVNOT (it cannot).<br><br>**Review:** ❌ confirmed - With EMV Additional Information Indicator 001 (EMV table data, p.479) the request value must be EMVYES or EMVNOT (Appendix T, p.701, maximum length 6); the DEV sent a 984-character synthesized string (format_synthesis, marked EMV_PROFILE_MISSING), which is not a request value in any program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.271 (12-54)**, 12.20 EMV Request Data Segment: "7 191 EMV Additional Information Indicator 3 R Identifies the type of EMV additional information being transmitted." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.479 (13-139)**, 13.2 Element 191 EMV Additional Information Indicator: "Valid Codes/Values: Code Description 001 EMV table data" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=479>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.701 (T-1)**, Appendix T EMV Additional Information Data Layouts: "EMVYES This code indicates that the device is able to receive EMV Table Data. It is only sent in an EMV Transaction request. EMVNOT This code indicates that the device is unable to receive EMV Table Data. It is only sent in an EMV Transaction request." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=701>)

</td>
<td align="left" valign="top">

**Worked example - TC-025009** (BR94_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "801689319221133780421296",
      "CardDiscretionaryBlockData": "082266676442999608547718961340489870511124626928309",
      "EncryptedPINBlockData": "ED255128A015D677A5A6BC1E29342F1CC2CB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250091",
      "ApprovalNumber": "RB51C5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4407918630",
      "JobNumber": "5085317237",
      "DriverIdentificationNumber": "0076647387",
      "FleetEmployeeNumber": "0630813595",
      "License": "3820823143",
      "JobID": "074207575785",
      "Department": "276313572971",
      "CustomerData": "290611596410",
      "UserID": "103444230976",
      "VehicleID": "14196971",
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
      "EMVAdditionalInformation": "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1"  // ❌ ACTUAL "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1" → ✅ EXPECTED: EMVYES or EMVNOT  [D-EMV-011]
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVAdditionalInformation**<br>• **Actual** = `0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1` ❌<br>• **Expected** = EMVYES or EMVNOT ✅<br><br>**Check by hand:** [TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation` → [PDF p.271](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=271>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 101 occurrences of D-EMV-011 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>05TX2CQK80GWO2ON7F3VUY9L0DBZ4VOPJGWO866RABBOG1SY9HIQ04M3TAE4IRVJGPW46BF1Y1X2AH6OPCHB0BG524C0DB0VQ7TVMP8KBMT7RDCXCZ13H7DWHWHWPNOP8F2KH5CC7T3IMQI5VENK3BWG0ZCMKFIE2HKPWH6P0FONV4LVVM08FNVJBBRALG9T2DDLNUDE7UJFEZDBMCJQK71GS5ZUMINHOF46NP8XN4JMXEE8C8P1559PWKP1FQCBPEZTMSWH214Z3GR6EKABY38CWFLO9EC9ZB5AHDE2442LCNUZLCVCEZWHO1UKZN2DK8L9Y1X80A3652P7DP43B7A26E7G1FRLGBZKEK6WR26RBXKLWKK4FB6HTRW5O6QCCIUUZODI3415RD5A749ZPF5PB083G7T402YC6QD0YZV8XBW3NUF8QXTNXIKLXHBHLBHK3B7QZDJWMTA2XNZ69VPINKA1MWJVBNYZNLM2GGUYKDA1Q1Q2VQXZ72ASJYYM4B285ADL2ACM1AXVWEIS3DDVKGPP3J6S5TUZC6RI8LD8YWLGCO70C2SJ3KKCF3FO31SMO33SV2GB14X3HAX19W7E7ICBRW2HGGBCNC35VR5NOGQ116FUC5VK9X03POVXVKQYCD8X1WL3PB0MHW6XG9I2OVBR36E75OV46RQJ7LKSL080SB8BY2KBMA5PIF6W19F9PJJ25QV5G8EL44IA7EF8DKDHK40RHT6D1ARHM1QGR1MHP8D5AAF514D7GP499XI2L8PR8H7G2YEF9QY63V8EHZWE68MN84L2BNAQDBPU99IU37LZ6Y05816KVN8JK5PXPASYP0MENJ5U3Q6Z5JPBYXPGH272O4UV4AOPOWR74PJOJ3K5WG3UILROPK9U0H07069JXJMK29AR35XI01XHC81DX4YX9SC99YM3PK0AC0TQONUI8SV2IML2ZM7KCTE6YEM621OWN6KG0MABIYE1</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025170</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1</code></td><td>EMVYES or EMVNOT</td><td>2</td><td>TC-025009, TC-025020</td></tr><tr><td>3</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>1WVHXTDB1O8QBZK9M2LCBAX118OCQHIUJYESPB7E80JHGGX6GB61W81XPVAROQTSJVPYPMUSTU23AM0V0SD89E3VLCMVL6L5HW4UGOWIUJFE7BGPBG3NME919TEYKX2PD0IOS1ODEZRMN7ODMDS9OE2S0QMBGXB07IB99U9LJ93QJB0MLPSCIV5785NWXGLGF8E06NQ4LYQRSHK50NFT4MVCI9S30HVDEF6W2W8ZZ570NU209UZ04OFLGXSLF0DN479KOD49F63L30DNBA54D4VIZQPO710LIEH4TPA6SLS2N143PA9ZPOC0L0NZM1IQ78R3ML4O4IIVS7PTFB0UNXOQQ4YLJTLKGR5GKLOGUV0SSWDQOGDXI09YBS3IU4WG9JR3ER3REL8HT0II4NOP2EHID12N4SXA7YVQLX1QKRX9UZI2H4D4YODN5UJXPDW1AJ94ADE1DMY6539LQ4BW1SLGFSARQ5JYPOQGFLD5M04J7P16N8FJF0G0HRD73AMD20C62BV88RIA8Q4UYGXIAIVTBXIK7Q0A6SYORKDMDG95YVW9F3P1566N18NOCO9FSTDTAWJ58DSPZTVS0JDA15Q5RVNBCL6C8YCMXOWR3EQO04MIRO739L2J2DJMLO5IK8MBSARPZ2ZCOHDTRYZCDNRX4CPK93L3265JZJJL0DC2TLO06WYN9H66YXY02NY8TNE8A69K206IW88RXY6ZKSQW6X0Q93SNLNRIP3BQDNGAF6YVMBBDNAOPXETRE6PDZS73SHLUIXS1WXQITDWCXX5WHXW6V6ARPD9A7AQ4QQWJXAILNUZ6K4HPJ3JN95NJQ6JL3SBDYSVB0J49FVRBGHJ91KD9SOX08WHJF41VCZQXKFBHO5SZ9GAMH12TO6ZYD1UPSM3VN25CHERHV5VL68T9SD3AVUAI8WBSRRNO4ETC0ZJRLZHAUXYLHJA80MKYKR1UUI5CAHEZ9WRLEELOPQFS</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025012</td></tr><tr><td>4</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>28NO1TG4KO9VRADK66MCTN3LMXFK5QO9MK68GB652MZAN8NUVXLMY5U2ONUFOCLGNDQZOIMP4V2GW5CTLF044A20K5G0PHMQX6JO7J0431IQT8Q3IUSOM9G8IVMFU6LQ15N92G9G7HTE1P3LJRAWBE0PLAGS1JIPJGZPCPFUDTODO6AGBOTCDESCUVKKPDJRTDNYGNM31SFOP93L3D6P65MPU0QZ98U432YSEDY7JP1WAGX29UA2QHHGDAATJ070WZD8NLDMQU8KTL5JDB8TNUDX6GY6Z198Y3EJHDUDTEQOVHEB2ICHRI35QR1RP2NUL5LA5AUBBML3RW8F5K8DLL1E57RX8GAGLB15NRT435WNAWN3YMCPTDPPOB0X6WCY7LGE2B6XJPXNPXSCM9A7Z9G0H40WVSBA52D4WC47JBZHMK5VPYEMCG0561T2MSWT6REE19YMFN52EFICWBWG4WW531QMJAPW3IDXBTYI63XW91IWWVV453FY737LV5XXKYQON28D7Z99IPA13B01ND5JZ6Y9BRMZAE5PJP0DUQDVBS71WX9WVMPCY5WO0FVJR1M1007KTWXKYARBM9DK0UE26N87H3UJF8V8CD97F8FPUXEKYWV76OT35OZKTYV3IY5UEN7B9JESC9O8SHIS3PYZXG0JGO2B5TNQKH46VZA6KG84WIEHNZ9TRQZWC7PSQ3ROFHMMJMYIQ22OS3B52YKT9HDXKK0UHVTSARI0X272IU2XQ48T1V7Y148JOAEAMXPDKFN1Q2AGZYBVH2YIFF6CIJLKG5XUX9JGVCK6BFULCAJ753PD4PKOLSKM58NOW43X199RICZPKPQDFI7QZLNS6V9A2UVHDOE2XHLOCDGG7CE0RXSE678G8G4QRDGOZTFNGXL7VGGOWNM4OZQ5G7ZAFA833BR3EKOTPBNQLUPZQOYGV8IRILRJNADC7V8N9R5UFDFZW4OA7A98XZLB1USP</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025161</td></tr><tr><td>5</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>2JJL91SC02OFVM46WCQPORJ8XE6SYM4LIKIXLIL5HJBFY21UPKDG1899L7H9BOLN3V1PRVW1BCDYD0A6VMYW9V85B4BQHS8S56NIROZP14OQ6I2ABMX6YEHRPU1NT8PFBXAXSED3PAZEPIUPZLXV21XLJW1M884L7MRUFN5VWO0WWFBLRSCR01EI9UETETQPM5DOLO8AA20LR6PF3NCFNMUZ0780Y66C4TW22FNC5HQ18CGHQMXHEJN3O8L6UWAAZ7JK95I455CHMJM0AVUN1K3Y30AHX03QV2C39PDIYKLQFA1YF1AQZ2REHEQ51NL4OODO981H874U1AKIJ65ZLMAJ2TC90ZQI5X13QVM3AN71UXZIRE78KJTF2BNKT06I4E16T46IA7AJEW11C1K7B4ME4A1CWT5J8LMCM0LNJDTHN30S3MZFA7PX9TUS0TVZRR01ACCZ9WI97HMD18VWAHIUG6DBHL0JLC5H5MW1ZK9ZW1SLH1Q87SEO7OSZ9ZNYK0HVG4GXXGG1WD67YHJQ6UIKAFRDWHBKAFQE37P9WQSP9XVA0O5Z16D8FJJ2KACQ4820XMJKJ5EWAX9DJ4UV43QHC62F5KOGR7FIC3L4DD17FPL07JHHHZ95EDG35W17GFZBXO0WP9P3W7JQNOUXALGPR1GXGAGIXUDOGA40OE1S4BISDVL8UGIOCKFGKNOVOG636JOJ8771WY0FMDVVDMTBWIGDVU7OB5VXXJHXJ63XFYVQUND5T0G9YQTP0XIIHHJ22267IKMJXY1PQSNDEYDA42BW11EL5FW3ROADML6MFIFLBOZND94DVMA6HZ6BNK9IEU4Y5QG77KT6UYABNY6WA6GGBUEXHOPTHOR1WQ85OKXCRTBM5NWOSPY3JI5EJHE2R6KS1CNE7JYEWZ47YHATLQ8DM7O28F1O3STSPBF9WLYVA2796MOYGN1UUVVZN1RD48VS754V4XW5XE37LGTJ</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025027 (step 3)</td></tr><tr><td>6</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>3897X8G59ADVMZWVKTCEM7FCL9VF41HIY7ZDAK5NRXKLSO1IX7MMEWEH1105KY8P2SHZYG1N54YDSAATF7COMJEHEIMSLTLAKVML4HHLSL5R4NS61EYGQLYYY3M3DIF5JLIYSCE2J61FO6T8VRKAQWIE40TA72HLJBDMYFHY7K2GD86XPFVWGWU8EJ20LQR1E582911QTB6QUOYWNMIJVVQGNWRMNGASI3CXPXPR2HK873EPAGEH53TYH3OSTPQYX4VQ3PJLOUOFGS5ZQCFTRI9W5A4Q76DSJ1SPUSOPKUJR8UB35QZSIOW4B3VWG8DWFMKWRRGT7OC8ZMFL01P4KDAZSGYWGAH2UA4T8V61MBW5BM3TD406027KM823FODTJJIQ76UBAAMEOFAEIIFBV6SFJBOA0CPC66EJG0D7L798KSCZPA5J7GTBU7S7JHN3ISW3SB3D6703J6SDK3S2NUQAHNNYKDCPC7K355IZ7XT5LZU84NPAS47ASD17MFBKHJ16BL3JEWQ86SLZHH6BUCV1CLLRTHEMACBPDA9MCEU5SKVVU3KTEEHNB8R8FUUGBCQ6E70N71BSZTMHVAQS9ZJCMU0WYHQCJQ75KBW90ZE5QP2VTT61N06YAKBG396GDQGLVD9C68F327NYNIYLQ0JT2EKPTOXSD104NEQ9SC8URVDIH8XFBSQ40493DS7VBPWXW0GEC1L7R7D2V0L2GJ6XNACCXB5P139558QRJX0ZD0YDWNNEXNYBZO19WCLBA1HRVB6XOTAUBJC343UMQ2IRNOOSR588UE4C7L3FRGQWZYO8BKW9S9F9VG29V4INU6Q5STXCAPZBZFLQC61EE0UZCBLVC487R1F0IF6WT1REX6C1EAT8090KXDV60SB8BWDYQW04A2MSQVFJJ9TNVRO2M7Q6R7YAIBX6L90KLN92736BL67MM78V5QDRZ9XPOVJPEDMPKEDIA2GVIBRPOBSZ</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025118</td></tr><tr><td>7</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>3Z3SPMHJ0PCDGETRSC17L5OAVMNFXKBEAILPY1LC7Z8JJ9AHZN8WLIDD7HURZEY5ADWP33EO86BFQ1A4AWAVP3FQGGWVNP612L2J219JNJQ17F5W4I9DXOGNWX7L0PKJQU0GPDMUVVZRGB1SN0R8IHFRA75WND03KS9KXN7STB5XC1ZJLMMTTSA5OES03IQ1GJS7T3YCEJCJ84K4P9TR8EBHPOYIPZGHYKERP8MJUCK5N20R65MLII23KKWMRRSBEHPKKPKLNV7DS0KKR0SF1DFOVR551JZHB9AYFL0J9DCPE1VGK6PV9J80ULZXGWAP4FRG4R1G5WUMYQI25FNYG7IPJKXUHEF9XTXEMBD4FFJPCACSQRJYF1Z6I4L7MICRBE309PTVL0HZWZZWNOH1PNOH9MSI9USIW6NZ1C2SCSOUCCPJTHHP7BC7J3MZERBY4TU0NN7PANQMPHWS91FKI67BQLQBW8LLJGPBKY03356CFT8QFC73S82YXDMG7UTYBQVPB3FN9YX8IRUN8LZ52X46LJIH7VP63APPJC9RRPIH507QFN1879EAV2FDB0MU2VA0XIAI68CXTIQKA3FFM9UVUX3U3QOWJQOKODOA09OCN3M7REGDDEAV2K2ZEWMMQKOKMMFBO4UNOPC0OI9GB0FZX5Z75R6HFTUT7LM7MP0T1RRT9USGUT5UVPIYSB53FXOO6DA4PRIV9LG4UHICKMM7BDCZMPK1QNR20DTLZIRGTHZPGR0VV2G5HOKCBEAMU4MQKY539RJOW9BOI5UV49RZ0TB5YYC6YMOGFIIM8DFYSBMPH67TYXAYZVNORQ3PPO0DBNYJI6QHLA0CI3V4DV0BY2Y1IC4N5RUVM5Y21IET6NNXDZ9XA66JCOH003UYM7IZ1NAREHDVSK774Q1TBPMYB34W3VCUJRBPV6WUNTT4C02YUZCEJJWKF25SRB5B0RJBOQIJAJM7NZJZ7MITJO0W</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025125</td></tr><tr><td>8</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>4O0SV9TB3QT4EVNLQB7HQXUMAIG8U9522PUO2STO4OX4RJY6GF3SRVRSOZ54BUDAMDKBRTA2F7LK9F6AURBX43GZFBLPQAHK54KC7M90IL56IZQA9N8XCJDSB1GZLIUZ96NORL135DUSW8IMDCX1D3EXL3T3E2DKXINQUJV4FXFHNAB7FJVW5P1PT22WW0D355ZUF5KZTN4IOIXDWOC1I7LP62BLA6OTRL0CUVYZX74RH76GNOIPEOXVARYHVX9B3JPRFNKEFBNSSUMHENO8A21Z32JUA92U1BJCIVLPNTBGDV5HJV3UO575KNAYCUPV5066RHHUDGIFWTSWH5J3H2SKU7ZINDN74SH9FN5HC60QKZHG4541NTPXGSKR817GM0SGHHBD5TD9CJYV0ZWD31EGXN4R4TW4X0XZTMC1KPSZGFWSR84DZARUHOAEQEY6O69P28ILNVDSVOTQV4F66ANSDP56CDGUS6AGXH0ZXNL48F9A6I4D6F7CAAGY6ALGP0F0A4RWJ5ZI6U4HZCP2O7A1L0OKROZPAEFC02WVU5YLFSHBJW1T97MVACYLZWVGJ3N94HCXXR8G7R7A7B38IKPWDXEGKZX9QTGGXQJWY0SNVF0QZ7132U3OHKWURCP4R9NMGXCKFSYWKL8OXVPROPN6ANCSWQAWP19IVNU99AZPYMZS553RNF7CNYA13W78FUBBOH4U2J9YZ3K44TRJ91J0DQMEQENRBA5HJDYX3DHP182XT91R7R3K56R8676Y1FFR2BR5ZPUPGKWLLKBJWXUCSV7AKUSEF4U2H9RK7WG5T18PAVCO6B86Z76XCT6T3X8H84JT1H15G07CNMZU3SSC6YQGQW4YYALYCW23119RW7NC3DHNXZCH0IZ8AYZC9AIBV699UDNJZ3JZQRRJHWAO47XKWF9KOVF7BGBSB9XRJBB9YC1NZODJZNRBGNCC6C5WAVTOXFKPZ9SB7H5EANBH</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025159</td></tr><tr><td>9</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>516HBUVBXZ6EJ2OBD1YIX6PPIE4E8DV6GH38VDUV7C7DRSEVBK1MB7O8D7V2FWTB9U1DQE52TIEHN5SG42JZVKLADZRQSPTKNDQZFXDY0H0A1Z9ZDM4NCRAM1SS83PDQK3E9N5VLUF7RA6XRDZA2E9PFD4WVVONYJSROEKLWX86T00QLTVO3MXR3HFAE9IYLCKEFSCBCVZG8VTWZ74BSHQYDFGHVNKEW4N9UZTWFMRZYF7XLZCLQ6EQ1DC09VQCXQYMTH9LB13OKTC7PF6AWGD1WDK1K0BKRIJ4ZT5GRPNVU1FON9NGI50NFMUMHEJKA97E2BBKM6QVDYUUM4QCHCXZQ2X0TLB816GFCE2B9RG2P1J9UDK4MKCMBT3FLXXH3YNXMKYHXY2FZ4FO7QKZBN41E95RNC6JVP96MEZAVU4WXPHDMGO0QQR9ZWKARFXJ7G4WVV2J4RR5QN0YFGU5NHF5FIYPWA6YFKB71HBT2H0YUDCZ7IDV82XC67T5J43IOBD4EGBVP7W5BBXB7RP0G6GFJ95UC2B99I1FBHQKTYF134NXVDCXH3J1GIKSE299PBDJEXFEJB0KAAW3ZUTXAP47TN8RJ6EVQ7RD83OK44Z49LDA1KA2FAIH5HGMRJY7S966OHFV6JKRU8B1QJ6XDVNOV13HT2GPQ5XUBKM7TAS17QQXTF4XYE45GQNFRVB5L4HIPORYLJKYTRMDBI7HW32J9F8BQBURMZ39G910PL9U1YB8RRUDNQX9ZY9STA48EPQONKDFC4F39MPXL3Z5MSVIL51RJMGMT0EAKYNAWI2273TUNGRFCQZ728OV26KALSVW1GI9Y3AD3W1JF8JHMEWBTCGC5ZPTG1RAA3C0A6D54BE56XVK2V6FNFD2D73QW96O8WRZQC4O3OPEE6M0RZIFJ2LW9LTI9ECMCUCZHNN2R23X2D3SJLYF4M2K1XC6GM39MHBIUSY3IF59O4AIMEJCA</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025385</td></tr><tr><td>10</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>77CLQQD24DAOSJ4QOZAZ97MH4AYAAPW9I2DX6YYY5BDU8YJSLTCKJLJZOX7NOPDEQVOD2F7QYGK4B9EPZKO6Y5YBKJG517ULQVHHUSQNC027A98TWHIP85TBLX3ZX6AHQ197OMTZIO08EBB21VH1VEFRQ9AWPAF80HZ69RDDKADATE1CXVICFW9DXZP0ZH8ZNVBVGYFIA1737SGOGD1D341QK1ZI4VB2CS51VSZ2VOF7X6NXVMRVD3MEQTUSVS5BA9YESBM357FSN09T6YT4XTVH4IO8UQ8I1BK0DIUMJ7CP4GTWP0550SK6U7PI7QFPX7H8UMRHWARGLY8J89F32FRKHOGBU0QVAW8P1LE4TY1BYYD4001URT7RIBA87HGHCU4ACYTEEHNRG2K6CWX8LOMJ9T0NTN2S8PK5NWR2U1FR1Q5ACK1VN17DLOQTITFUNF0ZRITLQL8N6SD0GG3YV2NW6WQMX5OURQKUX5HJK2LPC6XSFQKU07JY8ZUVE32YI6B2O7Z0GXXDFL7QCB5NX3UNAEORP27IRF5TWF69OI7K7UWX16F1GPBGLWF06ZJPRL62H1AU6IG0SG0C7O8GKIMVO35B75WDZTKHY8Z1RW7SGSPRIFEQ6LZAZGXBAQKU7O7BY31TWHYMX28HB4JCD14P4M8V4ZU4A6REIHSYIUJYVNYX0M02B3GD8TOCOD8ARNY5CJTAFRAGXL6MTTYH65P5CBGQKGYKSHZNJIAK81I08VDTO85AE3U0Q03P95Y5O8TCSN14NG6AH26VAKPY0DI5PTYW2LCK0XHMRHDVK5KLFXI0MVTFGTO7VLOD7TYK49ZYCGBDSDHT4GX9GLJ9C715TKDP9EMJIGYX5EZR5O6P356SZ3PMR50ZDG5HSNLZEWH3QLQ1Q3C5BE6GFTZLA9Q8Q9B3PSX8H6U38D4S0DWEX1ESBA9RAXG3L5ZJHHE20TKVMC8AU56NARGYNOMMJMAP</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025164 (step 2)</td></tr><tr><td>11</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>7ITS26625LK4XKF2NLVPGTMI2QX96R43AOG2Y23VIROW21SAZQIU5IRT9WQ2FCWV6P8P0YD5MKMB651ETAPYWVJH6D00EA9KPFU482AIVE5TP5EXUD04U1297EJADWFTCQY5FXVVAWRPSCNN6EAUW4S9P9SZUCGM84KEJTEF1HD9Q1QC19EFC63FF92W2MCX1ECFK5JLIKXOY8XUBMWZ5Q86MZ4LOKFL9Q9QVHBCR4CCJ548KVAHZC2WUPBMZ1T7CKCAGKXXP2T3G7SC9DXPR9PFJ4BJZ4LDADHLJLL912T7A0X8IND5T7QG5H1B28K1KUFB3MI3SEIRJPMAN6D2WS6JWYCK7FM5EFBB968UDAZMDKAB7OEM6LKN2QQSX2BPVOMBAF3TP7HEZPGXWZJNC4LHBSGRV3RYH97LF7RGGS643JDYLGPMGX51CRHFVOUGS1HIACWWF06HCUKPLAQ0YVCH1D3EX1YFZ1S0MKBOY9MI1YIUTXCXAA0HFF1MRMH6GON1S134KUM84CY7JLW4LA64NK7SVIEVVK6P61KPH8LUCANQYANEZCX28ZCM9J6GBF8UOSHUCQXLGD1PQMJ1J5JP0AER2NP5PRHEGPC4C93EN99EKKS4RV6XJUW5DAPU4G1AHTE6P7UBSPB1URURVVNIJ4UQ958MN4VCHAGKRKP51SD8GZYTUK4DND0DJI36BQEBS6D5XZIMX8U8NCB5EB2FG64HYVGBZATQ00C0PA3LH1G2ARQP1G40ZM81OZ3XS2YZO7MMQ7H6ZQXU6B8TWBSUXQYLRRZQ59QLV1HNIUT82O9ER34URABMOABFMDYTN17LZVRJBM95EKSQYR0KD8CBX3I5JAWT9E39YQ6Q7XEY0WRH2R2PEPINA5C086PT2EVF9QURNHEEK96UFREGKBCJKDD8WOTASK425UEXYLFXD26J8V5OQGRORLK8IZDAZD8ZI08CLKF688YNJM9VZVBX</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025015</td></tr><tr><td>12</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>APTYUU38EB9R3HHM7UCKQNNATYX5KYLNYVF4AUIVHDKI8CDTQA7W4KMO3AXEXHMTXWHZ65DU713R3VQDA71CKQN1GJG6OIVB8MDV8GFCE19H7X7GA3DIDZOMYLDY10RE1FWX5KERLIXE4SZYX936GWUHF0VIXIWJTKNW5RVQ0SBSLZCU2ED60TVTIAIK6YAKL2WQ0L0N27490I520J3S1U7P8I5RSW5S3TY88V5V4LV4JBUDNHKRRLYD901LRSXNV891YWQ2VMGYDU650Z0S4CHMW47GR8I0W90MYDSQMB1YOI7QL9867IXR1QRR9ASDE3616WDYIM6KQEBET38BPA7DPZX7PT5PI72AK8SSAYZ1DPB6J4OKIDEVWUBIIFLXB99Q143Y8SF5FGILCHK1IWYN7JY4D2T72T82ABVY8FKGO34TWHVS2L2UHOSCYFIZV7QR7XEDXY3ITDEBWM4DPPQ7PITIMTJA0TXP46JPCIIUX4U0C3CBJB5J54P3F3YPPXNREFBGRWP54Y28VLUF115SSE9N7T18IF2SCD8L0SPXIOC06CUMARJU5RBNUXEOMJ5M87FLZ8O94OTERGK0NZPO6UZFJ8EZQO14YZ5768D00A82WIJY6AERV4IA110THR5R25JMPW33OYE1I3RB73IGREG24WSKIYP62J8AM0L1QRF2CPE933H6HR6MXK114E4DBXXD1FSSTAHKWHGB806ZBWJ6LQOMJ8NZG2CBQ3FGAX9LAGDDY8RKDAQ7VV99V7KJZ26VW8BGQQDDR7CUZRN3T6G2GRZDFPQJJYXSEXLC515C3LVE1RARH51GABNH4E71Q865ZKUMS61W245CV5X5C1ZI1QTDM5D7ASIP66CYXJBQX7DCFU4V16S9C8U9EOTV20T0F31NZ4IWAKI9WPHYRKL5EOC9XNY2MXTZ2G92A99A00J12XEB3CNOO3722OIL36OCHESR0BSQKG39ZE4L</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025348</td></tr><tr><td>13</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>AZPLCDCD4Y6DWRDT1Z7M1VDZ3FC187WUBKU4D8N9BA3D0B7DSMYU9YIP4FPJAEV40XE5XVPI7170PY0RY72ET9632I6XYJGIYDCBMQWC6XRRMHY5OYJ4ZQ2Q8A9C679TU81YPPN7PYF7Q2DP0HPO9UQD2VSRNT8WGDOZ7R1JUA3YFR8U9HSMQRB1INBKF3H18M12JBAXZ7EX15ZL723I2P8XKKIYFMUYEDJF30LH2V5KRU0175SZPGSIACJKH2ZQZW4FOUYXM5Q7T2AR1TSRC68TV8BS2XKT8H7I0FSZT8DA61QA3WRDWJSZW465OTURGLFPXJYBY9C0CG69BQAZKZI1DWHYP0BBY0838C53WHJAUB35NTCN858JOL3KCOHZ281X46CH64ZRGCRUP9W819FEI2KBQQN11D2YIHWVRSXM8H7QBGDYVZT5IAEQCTIKNT7PM7MQJ237N0NL91AKR5ER4J9S8VVK14FSOIQTQEM6NAN2QOP16M5QDK1GCX4BD1V0EOCI9ISQUGYTPW1ZBCCBCRLFTOV5CIIHY619MAEVCY2BSQM3T3ZEE1NN1KD6S75GHE2PHVHWT95BZ85UDEAZX3J7U39EBT0W9GRKDE00W5NJC5V3CSBWC0GXD8WMWRDVDFPDNUYRIQ1OMKC31VFV684EM4C5XS4FEG6AXRS18PCAJRIWEPITGEYYJPKJ2P3Q9WHO5ADDCRO31FTPH1DDXFM37DHS9TBI007ACXEH7MUFZCP8SPZCDF2BCWC5LUOZYWDPQMU5DL6ABQ26KSGXC2DUVXKVNDT17QHONL0YSE42NRDILX5CN2KVS7XDDAQNUMAOE0UAKOBSUK8IEEDXA9C0XH4ZDDLCOOCD216GR729LFWNS6K070I1M2MWYW6Z5WAMQW9NJOPBD1T6Y39ZC0H2GHXTOHB3XBQ8EXUM030GXM7CM165T3FN3KPFVPDHI8P34KDO2FCQ9JCE91UW</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025030</td></tr><tr><td>14</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BVYXF301MNKKI06RM3YPBTWAO7EXYAD2P9OB7ZNEBMUL1WYHXMEMXRP2VWWLOEGR6CUKFCX6ZXX0RYWKKRAK4HGC9FIJ7904SLCXBNV088VA9N37CUKIS2IAI67HUHSHCB1WAVLL7HCKYMNEUJQ57EV8S8JDOA1FX01X2RC5SBIV180VMLLEBMXC4H6LV2NXI65O22J2T0ABGH21VCG650MZ0KSZU9N9BUQG0TZW5D83C5B4WI2L57X4JMTJI0Z26OIFOQPO4B7BJ6S6NCVGQLNU5CCF8X2T0FJRE6VXKZBME878V4X4LW93Q59472LASQSH2WO8FTX8TY21XVMYDE100VE78NJ3YB9ABG95LJRYT5A2Q1EZC2AY778X4SCHLIMEOH3BSRHMVW1MK9PDCOGWGLW7NCHDNEXWOUDCJVQHVB05XNQAWSL8XUC97Q3WDESHVZ7BV31RGRRAAMKF87YX414UGN48SALJIRI9VC50KOGG8ESJ8PUHFLJXLGPR1JY84DQC1XJS5PHFWU4YUGL1BXVOPLKEYMK56EPT6VV9DAK1L9WV1HX8VK71E2Z6XRRFZTFJXSJL2Y1SKCL8650TFTBM87EATH4HCGKEF9ISRB5XO1MN11H1OSOL9NN2PZET2PDQN0NOTDJECM81GO20AMB67GOTQ9ZGPIPBP1Y7I8Q7T0UVMWMDZCIJC5CI0BDCEDNB3VXVE1SMVYJ9D1GI5457TH03DXA9EXQIRDWOJLRJ6YB2FJW0OVE0HGXNNMZDU97Y5I1YS3MJHDDNL1M9DTYQIMCB67JKXFKM0IGWPVCDUX88QICK3CP44YL1BU4XCXGKY44NHG431RDRE1GACO89LIT9JHWD90E5BPJ9EQVNHQUI8BI05O4V4OKVI5QMAIUDX3EVCX8XWT4OCIZTHQDVB6ZM3F8SR24607C4E8M1M0C3RFNCRDRU8CIYXUNCNF1MXZJEQBDNLDFRHG6G</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025352</td></tr><tr><td>15</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>BZZ4RKC3LMHMX96LZGP4CJ12L5BOYZM4OAFHHVUFOEZBEXVKVU7OVK5WTBW1S41SYBTZNILH5I1J368WYKZQKOOQX0OGHOZIN63LF741KN0MCBD05FYYNKAITB5LPR2JHZ7Q3FCSI7KZIHCR336UFB48WCWAF2L67BR3ULDT5Y00T97XNV1YQ6Z23BJY9IAIWCUDJWY21RT5S209G1KTYO1XS3Z9E417V291W0RKY238G8STYIU8CJLVSPOS6TPMIOSHY5H88GWKYXE4A88UU67VIGFWJ61UC0QQX4AO8OQ7GHQFS8M89V58PPO40EOMTDWM4KTTUB7GX4R8EIEF9PZ413W1PGB1453V2OZXD3BZBRLVYO1ADHC0ONZR4IFC22BTK9Q93K216ST2CH74ZK9C2XT5OITK1592C2XNS771INNSNJM54QYETKFLB106BIW9MRM8I7RP8MKZJ0N0LUX32UNCW72TJG78ZJLD6HVU4YZA9T2R65S9KYKWNATFMFZE3NRWWP8CZNCWYBPJ68DH0YXSEZXTX1ZKNAL3EKQ7TWAMEIS3JLJ4NMDBBSTVGOLS2TPQRBDASPG9W6I9ETDE2KJA9OF858FR22JU40CTYI8ZH5PBGXFXK1BXDTR66JIYB1ZZ9NJ988US8Q3E9Q5E2MKW6JSZKWNCNDEP0CHQW8LKP2RHF1K010Q8BX13K5O9DO0AD6O3WEKAPASXJBHCLMYNB3JYB28YMNTLC8SI3EQOU7J4ZP7DEWKLL1GUAQ5V8TNC016OAT41LS281TXEUCOO7IO4QKY9JSRZBL4XYHI1OLDVAM2SOOOA71D9ISHG4UDF16QBKU5QEI6PLBYAQAIYVYAVDMEMHBM0ZSFM7YB2Z96G95BRSERM3D9CJF93PHEBPUBFI02Z10FLAOQP8D068Y6ARFO8618AQWKFX2T2Z7XG5BH8KGO8M8E71593G45R69T8YWBXQEDTHUEG</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025019</td></tr><tr><td>16</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>D2342PPL5VQ03PR128CFZCGEOE46DCKA6KQ9CSSOZINC80WI3WMULL47PDQSIECAV0EVIT5JSKZ5UBWS3ES4R2CLIGCJFIU256WEEWWO4ZEVZS848ZPAJDB4BHVM3QERBEB2CK5UWUW3G1OGKW091N38LVFO3ZHHAB3CTX9ET4NWH9A17Y58LCU8CR3A4D3TF1ANKEYOB6CA7R5ZLFHOG95GYHIZOGIDT2BHDD3APLW4LSQV4CXXRUICW9FVJA1B4DX7MZUK5DARLCWJXC6H3B639HD0DMB05836W1EQXOEQ1KV2IHU0Y0GLBDCFRAZH5NUJKIM7Y1JL3JXE7143EDYJBM6OOCEFKGPRQQQ5R1FWW6T9H3A1AY3CRA9ZT1WTVT6A0RT0R3V7YLDMY6NTBM7BP35I0NMZ6N4UTFCXOX2COIM5BJ7FQ3IVXEGXVYBPLD5VJO8MP25IHJR2ZD25AWCTCDB03I1OWQ2NSOFHCESZJCERCX6ZZ9K7QF8SV2DTPDTSXSOATSNQ9VLS1TY9AWC5MO01UA8ACZKJGR9ID21PKXDN9DSJBQTE4DNLE5O6MJ320EK5JRXA7MZ9CUWDFQBHDR86HZFPSL4CLDOQ1CY5K7ZGTRCZB56CDS3WLETZG72TYKC1S872BZ2SLYGF1MQF1R8WO0N0FUT2GBJHDRAAVCABC3SHWPVZJHD9BF8UYX1HQXCAE7Q15W15JX88RXDLRTRIJQWIAVBL8RSGK0QHREYQIJSBB3K5LBVXV7ZGQZZBJZ83D2QKGV0ZTFN43WPJET5720DQ9G5D87T00VEIQ312PUNHYM3S9MCKA99IKL2E3ECU0Z95F6DXNXFCW1G8FWEJQUA5X6D7R0B8WAGUUUXMIRCSUJRIEO6SOXMXJFUCOWPHX9GP9U6BNP86Q9GBUH50LEISM7P01I7SQ25UP4NJ7VF6MWARQM1Z13P1E8ZOIZSXB52UBKE5SONA3BA0</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025165</td></tr><tr><td>17</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>DHD78FVSB4R2OWFKPLSV7YIL16UZ6E0OEA57OBHYU4HJICNDAEJ1Z95CAEG3XZHEGFD4DVDDYJKWIZLNUO2D380WUY7BX6Q91CV15Z90TI09YH2B474NNMLHRKM8XEF7NSDLYGI8BXACQ7U9AOJFMVOKM54DUJW1689X00YJFZYFNEL7XQANQVRKO9ZF0ADQYIKVKDD88LGOA4REA482FZ1OWLUU9DQXLKV6W2H2Q4MK2HC2ZL1QLWO82DBXZZEFA5Q3H5SGDX4CA8GOLEUJBR8LE2WJ7R3QJ3H8HURK4NJK71LE40HORF7C4SBQ8MBXCJCKTGI0RD9GGORIG7DCLQUA7PG6CWH2IYOMQSCG1LKMYULKL6VK59LAVTMLVPB0GOHZSKMI5WCIC4FG62AQ32CRCL19BDRBMK4UTMYPF79FTB3Z8CITXLCUXI3OJILJT1ZLF9E09MOBFWW2IRJKC82NHBKREAJ4SKG8BP7KGFJQYSBU562WG08UKS61L777JHMW4EG079TU8KXV1TT0VPFPATEPX0L6O6ZVWL137AA75H5RLF9U6FHIQOWJ2DPNARDAT2WSN2GBGUAUUWN7VJJXULHMLCOAF2AWA2GQ8EU5CMMVCODF0L0VAWUQ4T72TXZC1FUVQBGG292HC07B3A2L0VVARTVM9WYXDCD7AMHSD5PSO57VJMEJG8A2AMD4L8UQARSLG28ANI5LFLO1HRQNUQDLAQMTVBJ4EM90ERIN88ECEQLDDRSWWR9FQDYD2Y4FLEUQE5KQEFPCA1S0M6IOJ4VO4VV7OXVG08ZBAL3S69S6BJJHGK4F67DD8VBPMSHSKF929G76SN55DPOFUNKTICJ18FGQH51X3EX7EX6CN4Q7N6TZ8MV2236VRB3PQN36BEZOF8RLS46DY61ZK4LOW12XKYCXB3W6QFN9TG2E8QARWGRIDAPUJS44REX45GX6ZFU8DYNCDSD4900RXRXU</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025383</td></tr><tr><td>18</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>DR5Z5JRLHS3JXOYF40BHPJYX4BA9GICUK35YGVVID38F2L3R2UAX6OJPN52FZ1CV8R66OKORUUOWJZU4YG37JA0DOB2QZAUBKUBN5BQVB2ZQQSHLB26C4H8LL458X0DOGCIMGXT0KESL19HUBALSYLIUY4AKPNIK1655CWLHJDNEVKBELMLREV4NH8ND7J23ETI05RDPMTS6DID0WTKQJ6A16JI1A2LXHLFRCK8BC2V1WA2K8E3FAY5B8USY853M7PZMF4G3RU2HRFRG6AAGTGQNRTUZVJYAFJALA097JA7Q55SS8WJ16B61BGSQQCQDXJTWNVVLF1TF5QOOHP36F1FRH21DKZAFAZWY1MHX0IGZ3849G7X0LVRH8OBQT7BVSBBZHP3ZAU2SMELIDDSIN9CQHAQ1JBXD6T497UOOC5S4TEDJAJWGJT8QSGDK9PJIB4Y26U99HIHOQ8YBWGC18PAUEGMIS8X0P4OHY4PWWY1CBJXLGXWJHDPA8K1M8EL1ZOQVZQ7DSX3KYMD83HEZ6QF45H1R4A06PUNRIWV7KABE0R788LZ6ZLPM1N0JBY8LSEJD3DKF4OEXXREQQWBYZJ6SOVB5Z6UDY3MDIQDYKO90F9X6U5712YOGJH22VRMF5L5B0N0PQ8O69OK5FYOXIRQW1HX4DEO7HC9ZGYIXNLS45LNY4M18UD468937TH8O20YLFO4DEWFS0I99WBGV2FTIGC63AS9R1PNGHO8ITDGMN6Y48O4X81ZEABC9RPXB9TP5L4ZTD89FJ46L1T6CPVQEIQVBCR3WMKLV9QDCNG5CC3PENEGYSP0GWBPEJ7BP1G7Q6VMJJ1LIHDBMY6ARER7XK3KC7WSA26LGJ4M9AP5PM54O5F0MSKNIN0AD19YW1GN07PZYIDFPQBDYRAH73T7H9QYNHTDW1GYAC5TB46RKPK9PUAKNBOMEM8NUY5VQX79OZ4DZB0SRRDE28SVIR0UI</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025029</td></tr><tr><td>19</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>DV8ZFJH6V2YTE2G2H408X9W8F06JNO16I06JJM5DHS3OLYSHUQ7CS57FUK58DO57DNYIDS3RHAOVIK07E3OLDPXH34H0ITF6ZYOI47KY1LBSRHFZKL5Y24LXXLG5WFMFWF9GY8E4P5ZL4PDN8KPWEAZIVR43FJTQ2M53CIV9CBG4X23AEHI5OB2LPL7J2HED9OBTK90HQFGOKUGYQVU2VJ4JL5K84Z0S2EWPDSTWJKS0PUMRO84OF7KRIM6XBXHCHNTIYPWK9T1BDC7N7L8A9F5VMPAO4RVBQUEKZZ3KQ0UK136WLZR5RLV6D60QXO3EH8EKXTGF8EX7EQT0VRBCOTF9LTQYOJUMOZY3X80PKGUFHKJE41XQOX82C5P7PXP1I2X406YAXU3103SB4ZUUY2QSZ8OJNKUXFMIO8RY5I79FBRDURKJLQTUKA8TDJ92PPQ11Z1IYM73SP55G3H6EL8O5CZRQ2GWZBKFAK1UK8HKVEANQX22UWO8HKEO88QJOOIDAAXY5GTLL1HHPNA87E430MSJ8VW65NRQ3L5I3QINU41VVS2AJCUB3ZDPYGW8N9W008DM2NZHVRCN5JKJGLCUI7KRC7RY2R9ESVD19CHZANZT5CSVSESMYSPWDD3ZXHW95BVRNA2L72KBL5HXNKWWO0AZEE5S9N5A0JRCTMDWB0T38SUUZTHPRCNN9B8I2AELB9ALGJ9BB0BBFPEQA2G813NJBVTDWTL43I1FYV3TB4XGESHF4WF2LSSOYY1DDM72E1FL6698KNKSK4WQBHCTH92B6I16NLK7JEJOQG2BM2AZ87883A01K73DOHE4DJG2B7G0RAIEC46L0VVA16XEMW2I0V98ECEARRWRVCHSL28HQ8JHNMDLUP2J4392U5OKSHOA0RWFA2P3THMJ5J708DY4U37LMWR5WJOG1HA0UV6ETRYCT6SRNF8X5PEKV5A3H9WDHB57EY4BG1SL2REAW</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025119</td></tr><tr><td>20</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>EQNSFPG5GVOMX84WCZ0LI6BX3HQFQ16XRC2E5U1Q2ZNXVA3HEJB0ZSX6OGGJ0ZHHR1XY463ABHU1LWJ871WFTGUQ9GOR69T55IK2NRBBBR8MX923ZL5MILBFMZ40FJFKIB8GP70ABXN6YDICZX6R0KYA204X49SSZJW3D7BLTLAZC0MEINANG4O09IQ0A1PZYXT3MA104ULKLEJDPCK3S85XNZL5LTSOHCB6BWL9NWTT95OPAD0ZBI7QKTUJI94M6ZFPM7OYQRSDGWCSKY86CYBZENW2LGZ155UTIQT3PBCAUKG59GP4KITLDWDH6MCDO6RHJAH9A2GESC0LYBRYOMX6UITSDHNJMCL3N9A9UULM1ZQZSJECFFFZS8F1ZGB36ATAL2B3LWH3D1XTJLUD7GX87LGFGA03HFLYSMW1JIBH4GQWP942APPBG3XWMXB9N36HG5D2GPA3QNTGCF6PHPHT5PQ6TYS32JXHLBL448GZVK67XYOEZ4CO4XFWVSPPCJQY39S7HX37QC085QZ9H35KIN8YVIPT6RQ8AX9JSIPZ465DTJRLJMFZNGUDZAU964SXCENM878XJX267KUNA3M6TTZVT7XEU10K9DM2ARAT64HNT9I68445K17C9HXS19FFWI0X2OSSB382E2UWDI8N6QWIQDC5MV2U4S0NY1TDC9NSNS625AKEKNEAT1VIUK4FDROLTWSNK4A6F5C6UM47TW54F3MMEDE4X2ZD69BWYW5I0INS520TK4YW2ALPH2KZDZ1IJXULBXTFIJCKM81LQ7QLUUUXPFJFCE59JCRJYU4APN0WNVEBY42SQZ2VZXMN5JPUZGM9HOXU4RHBSAS3IHN900BQIDFD56KVX0H1OY51SERYAJ7TXQDYC850W6VQJXCGN0R6ZU7GL3X9I9LRX12SB1EOBIUCEGHN7JCABEN8FBTVXIDMZQLN6URAF944JIEE5BP5L3PXFWY8IO4G</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025344</td></tr><tr><td>21</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>HKHF07U693NDPWN84ECZQ9DZ0XFT58S19ORKD6YG0ZVUGDEGVYZCI31K2VT5QW8TKSZ6K0QUB6ASO809R3OYD3ZA83378CR3ADUF6YK9WTRI5DML5ADXOXKG6A15HCQUW35QPNWAYJIWRU5YKARCDV854D2WFIM8CYS7I9ONCVTAMTDML9ADMWD128V3XAI4JJF5VQPN33STXGAC1L67JT1UPAQFIA9VFW9YXDTDJAERK36GMC1GJQSO6T4LT0JN5P9APW1U14MXN2ELGFBCQNFCWK6HZ62FDILRP3YPDV5DIQ19LW5JN4VMBD559VABGDY85TY8RTDXZHSDCQ4HA6H0PHD3913V1I12L9VLE33V3FD992GCBW5F80DZH84HKNUDNVRT4PHJ2GCD9XFWT05R8YWJTGEXQMILVDHWFZX2BHVEESVPYQP49GRBOAXILB9DZ60A3GLCW14P4L5MA14TZD2GWJAJHFDPBRBGIOTL4AGHNPWR96XM0VBPKZ6QHHKI9JKUPA8L8IU84N8PZD76II9SKIEKY5O6Q6KY2AJAAIBJ14N7QPVT9NZCV6G8GQYEY8A9LM79G4M3YQKWLCC58PCLWFHMCN3SGXSQ2KS6HXOYDZFAY9D9F5Z421XVBTB32CBOFO3F26KPLUK8I7JASO6J5GC1H7DP2R20Q2D51ONGJ4ENT7186VZOUPJ3NDBKW31YXYW2F56LFPCNW4F018S3PXA4N7YYPKDREB8MKPPQSVWJG6KA31J564IDAVTLQFKYJ3Q7WSKJ440JB61E29EJ5MBVZAD0AVN1LBBJV8FULYPB3FJFM42AKW8EBD7YTOQJQSR5D2RYBDTDWUUG0I2ZE65L26DRQ21JCIB4OBTNZZQ5VO0CJJ5VIOC6LISWEJ5290XEOY2GEFA3MHASH6VJUVDAN9ZIYH6KZXBXXLKKQ1YYLU9LZ1M8T7FBT3PXM4HTP1397KANSJ4LE28C</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025031</td></tr><tr><td>22</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>HXVU62CFT5QYIB00CL8MFJ3AMYSRF04HYOOLGJPQEN54XSKLUJ3QW7A7EGQUG37BU3UVFSI20JH9B4SP2UZ77IEUC0J36K6DGL27K7D2XUDZW97TKIANJYCPFM7MGC40IEVZLYXSKPZO4LLHX2NTXGKMAVONTQUPTBAMD6PTQ56SWMO4T4SKL5T0I39FXREW0P2ZHQ4S5LWAE96PTJUGQTDF6GC9IVHU5AY9549LOP2A3DILP62NCPRJ8C2IMCFIYBOOCPPV8XWVGYLSKDU5BFCAOFVCU0YMOC6O1H58WI9ZD9N6PPNZDFBN71ECRWDXTCK8NVECYHPSU1VNKGPK8HQBWSAK7KEZ2NYFVYVL2A403LVDRSJUKBQI4MFR8Q378GPHVC2YY58NSW3UMSNLLZVXU0573YEK0NHWPNC8AL1FMQJ9MMSH5G4RFKHJ8W1XBH4KCH2UA0MNJRF8WZ3DAUGTKGYED7ZBIGZLPEIW0Z4NPIXRA42W9AD45KM06DLM425GE32ZPS8IJNTGH56PPCYOCWQXIO6VIKFP5HH165AWARMO04QKS2CKBVFP8B9A2P6IZZXYAKDDSWP282S0PZVZEDFH8ZQ61XU7O94N4C95JQCSSS1MOX2CB8J3ZW47B1OCM4WBMN4TRN2H9Q3RZ3RJFWHITBEIMJSIZZVNH563PO0XP9EVDWCHM1ZNAGPLEAKYS7FV1CGZQN1IHZ0Q9BRZDWL3WD13BLLJA0KLRI1MVKSH6K9C5XVCR6LBVG7BEFCH9UCGDW4J3CGCUR08JYIE7VE7WAJPFDB8QTVQ7W3TDP1RTUYI1ZV7ROMW52WCUJFJPZ90DGXGJERT27Q38B79JSYYVEOJIYL2Y27L95KRLO22NODABAWW9QDBU0EYNO5X0C5YAVFCL7XEWG5POSF4LBS5FBEATYTTLEV02AHCFYJGO1YP8T5N4PHS5FVM9TVZLE3I4SOFO3O01WOA5M9U</code></td><td>EMVYES or EMVNOT</td><td>2</td><td>TC-025349, TC-025353</td></tr><tr><td>23</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>I1IK7C2MPNTIDFGA7ZTC1UTB75XJZRTWADTLU8VZ71AE1AUJ6P8GV6TDLG5EPAPLMOZIKLQ1O6TQK6F7V0PXEW4TIK4KKW9LSGVBOTMWNLP6WD81F7ZVBLTZYM6AC2WQNATH4DOP5D3SAJ2IQLI7896OXZ48ATB2WDBIYD0C2EH2DALUE6IIPAOBE78MFH07WYLY9BMTY3QTDZ5VZFCHA6K9XK2LGCRP5ZEDXOFILY1NAETFZFW92FMBQLZG2U03EVWQLCPO3N3S6HBLESD2YAB44PLVO2QFHNW22DIUIM99FI4O5IFBT9E6UY89BNUSYMXHRL2HJAYTH9XQGAWT5CFSP55LWRMKYLWLGLQFFGF7R2QL4Y46QZSNPTDAI2WWRJ4WYTXI4KD0M4Q4K01UZHAB95DG1VWN0ZVP2W1FR08HA1H79IC0DQUBVJCWJ5FWSLP1HDH2WI3U2YXBDBK8A3ROS4XWOJ9OO48P6Q4U9PH1EKWTLG4SYYMFZVZ8H4PF2CIZXB4IPCVF5Q09CBC4BS4U4HGDS7T911NHZQTG4MPRPEEWP8AKQ2ZJ6WAMZSZSB9E4N995951PMTTXIGLE6ZHEKIICK29Y6V0WKSRNMZOY78A9KPPVWEHE8FZH9HE68LQGT46U54VWFI4MDU9QDIWTE2YUC15KXCO72H96CAN3Q58BKRFQH7WN3PKTJVD1W4HPHKJFB7WYEDQIAL23AVPSAJKCUKQ26TCXSHDSFWUAKZIX4N4F5EW0G1RA4VAU6M4W48P935HC0BFXNLI0FK6TNEXW27D95VL2OYVQMYMBSUCUMYK6XCPC7LVXTBR5XYMDJMIAPCE33J3N6WCG1Z824C85FY2P3MJ0YEQ4E7E2KTMV8FOVJOKEAF5G0ECU536FWF7STT7HK7GVY8P8GNY3WJHPLICXLH6IIA9V9XHXBLQ6HH6PPVVT2MXJVX4S58F9YKY8XC97NZNNUL29UNK7</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025014</td></tr><tr><td>24</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>IVSL8KJIUBQW90ILLRTT8U3HJODHX9J0COPW0WAXQAYCVA5TB5WMUORF0VCYKPWBNJD5J2HW1VNN6EULMF0MDQOU5C0CVE5PT6ZW7MPTAT5ZMN5KDNBL6SBLTZ1CHAVO93IOF9M8M7MDLSE9DYXF53ACUWV8XAE7IYSYLP0AJ4XPWOAP0GYKHYNZ83IT401ZABEIWOH0YB7UNJ7X5TCT2N6F7657GXPDIRHTZ5UOY3HQOM4DAEFCW4CBYDM6ZI043JCUS64YA7JUCEAIV2ZLSGAWVKRZRNPBD5BRDHIE6KB22ERAMRQYAC42UO3Y8VFYF8YKVC3UO4L1Z3Y9YMLMJTDDP75PHJMXTR1INLA54NO1SROGBN9MBL095SG6RHDZMWKGMBSI9ZPWMJPDZVYPFFX7KQU6XHEBUVBWYZIWVU1OG5CPY42QQOZWOFFTNMBOD7BVK43U6IEP2YI545G2OQXA1EC3YRW7J0WFU2KCEOKSN92A17DSR4YP56ATF3NQFBVQTLJQ834XADUUW7J7J4TVJAQWX4N9LW2T1NQCLDGQXO9VPWCZ1WTX3ANZIEL5ANCKII5AYLFXUSS0GVHBSCKF59SUJQ634VU8O23RM88P0NSNIGDN1EAWFG5IX9F66XH4P2DY36MSEVTIBK9DCCB34FAI9XJHPP6I48ASBEJNR4LQJFGUI8N8QEUB79IY3US62S3WE0X0AG02Q01AXRTAHPF0NZ62CO26Y2IC1NEA90Z143X0DQX4BLT9JELKCE87NERVW9HTXANMFH2M51F5TMIIYA1I8S9QWAV4J3H9DI8W8HA9SY1FR4QAGPDP4EY9A23XJVX2J4QNV692IA6TAOLA3FCAE68JBSOBWT16B67MG0OC1HNYU2KNO5MNZ2NOQ5QUYI4LWKPMKB65VC13JM2O47D5RFNF28URKDDUGGDRQGZCCMO4UVO6RSNE5MD4C6KMEV16BP0YHCLQNNM8</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025122</td></tr><tr><td>25</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>IY4XH56IQOXVNCVQ6JQ8KA31G79GUSROJV1GIYV3S9R23AQ8P78R148KMFAJJD5HWWI8TYABJ89FH3U6CRSW2XZO450SFWS0DDV2NHCNXCBYQCC1X7T2R863CG947YDYDJN8OV4PS1Y3JLQVIVS2VXQ4YW1G4J7CH9CHTPL50I3LKOPUNQQ76SXYOWRWTMYUDCUOOHSCZME5ZWOUG5FR7A6OK4AW6RDSL8JJSPRMTHKWLADFG00VV4GHLDF7VB297B1AHFAFGKWIR1N2MUO5PPZ3RV8TPVAUNV0MR1P3OJ9P481M4ZT7WK1822R87ZEYJ79USCQI4W5YZVEP54KBTHUNDRC4IDJJZKHVQSJ63NYAF7LZC428CIWYEU9F6NSW26SKFYE6KL1KH5BNVIBXX1FA8PRQBJ052K5QXLJH1QKVQUGV5FZ1YBA602GMRK3V801QH9EZ2L4F0WJJAY1CXMSWDBUR335KRD25EMNGAWUD3PB3MH8NYJZAL8MICC4KAUYA5G3539RDQ8U12KTZDPV02ZOUA421SR82R584X5DWHVP6BMXUNAXINR2DIQM7CG2GHEMVQNOZC97CXTJ9AZ9BNPCWM94UC3DI6SDMPQO73WXOMJ4HYQOP905JDYCE19B5SUN2QQJ84LAI70W31DMAJGSOAI5LB1QSXSBRESF3SFNBI4QPHBF2VDLRYYKFYGLDE7MQ2JAQ50FL8X6670KNIITUCKVQ95VYA54WEVWBQM2IOI1UQTSLA1I4CDWPUCSLRYMAZZ5RRQP1F45DLRXSBRRGDCNUQ8G5DEC7U3RMMAX3JV1ZR6447M7Y69348KCBCI4PTDHKQM6B0XP3VUI0B8BFM8QLU4XZC2GT8MCNJ7KXS2BOBHKDJH63RVNHW4LNOWL068IRXBHBJB8CSWPIY2L9GD5ZVLCSMZSOWP522SE405QE6JSMHTE0TOWLZ242KQ4GA8GOH88RN4MPHTNL</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025123</td></tr><tr><td>26</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>JNCTVEHFIL49TYIMCY0IPPJOSNLI9F6CYCSU88XKPARRM5G5M8WPBPLWATC81D2V2NHA6UKFRKZQKK90JD82TZZAZUGA0KLY9EKK36CK9K917LMQ81D1DMVJ135XG2WS1UXZGMSUOU3VRW4FTS7CRJDCLT7XWSQCXKLITAGVHBZ3GGYAKYSNQ7A6ZOWMQQQATIB2NZL212SO66FHJS7NX0Z1HPQDQJD5JS69AM1GE1CX0QU16G7Z5OW9UP7237S3VBXFHD0T1GDOAUOUKE128OVAQ51DQ8Y0V2E06WUJR2ZRT4BDA8EHDI7K01U6V235VZL7ZKXF6A4F1JJQETA5SAS5Q1MNU0KQYAPA0ULQ8QMOHVI2Z12IXDW5LBT80C8ID8TDD9R5FFEWT57FEASC901G4MDJXJ88ZUPR56CXSLLZHWJLD428VXWVJ4E4MN80G3HLGNYCYUVWFB7Z95EY9HFJR850SBB0L7J10XA4U5Y7X2ZC9VGG7C807VZ5XHN1RJP5XKNGMD3BEK3UKDSZ0LIUSXQB78WL83SFS2R1NRV9I7AHA8SX6VQ4KTXRP09BEAESCYL91UQSIOAFFAUZ13M5IQV0L02NG9A2XFUJMOFK959KI1L7U0UP63X5DB7WXCQRWERVDFX3TYJEVXNVGTTBKLVOCAVO08PTH48LCORYRWAXQPE9TKEUEFZXWPBHROUA0M8AY11ZJSU1CJ3BH4FBL6IKY2UQPL0B5WA52MMHWZQL5GG9LJAFRVL8P2T6EU5C056JDQZP6VNA2X4DSZDDS6MJQDZ0FEXWEBB56YLF5CSI2UZ3MNXHRAO402G1V5XGI7BJYLEXB7MSXCBHM6JF4TQKT8N6WOGQQ2P83B85X2OCA2W1YP1X8HGXAJTTX10TJOZ9Q2ABXGCPWP1DCXOOOJV8MWY4G8YHEDC0RAL9X09KQKOW10U5RED9G4QEZOP6X7GIVADKA0H40NTS0EM6</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025163</td></tr><tr><td>27</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>K1WD00U15SUBWZFASYGIZL3ZMKE2U317ZPDRPWOLRNAY9L1DRS5YQFD76VCX9ABN9ITYRGONON5ANUIW8AEBZFWBBQURWAFMQ01YESLVBG6IMJ0N90FVJND93BPEOEFELZQQSR8PO7S7BZV7KZ1ZNOQXQV0BN6O7SH64IBXOFN9D7PF623E95HZEB2CL31NVSE06JGS60JYE02MKM416HYK9T58NTDCB2V3WKXYTAHDUE83I1MXZC5Z1T8JZ2A92P56CR7JYNBBV18NI1V22MLMIY46DE3I8VWNKS4SJTGJLQLDSPW8UQAC4BYNTH3YZZR37IL6ARZELLPIKCBWIYFZJL1Q2LWTZWUQ9CK5RV1XEREW7O858NLJDYJ585ECXHFLP6NNT334GFUSOOY2AHPJKCZ91AU7SPNK1FI8U7TW19DY2YR6GUPP3T3UYI4L7WLVBF2L68UMNIPI72BL97GBHRUK1HXIWQY7XYWT2YV5PH2QEMLDVITQ9SPVP3YHRT72RLLDQAXJNAOVXBI8WQNBXFA2IGPXB2GLCAND9GS4VL54KH6D7MPKT9U6OYJ1WO5EVHDJGJMCPWTAH0Y7JD63F35A8DIVF8YQY5NTFAFY32B8EWIGHR8U61AT1FQ7REGLQF10TYFM74GYMVNCDPWBUFNC35B92CRBJAQSVYBXLM2KVPIXVVS81D6QT5TDW3XQ6LZ2A9PQ01UAWKOXLXRPA5L7QAPSJS04H0P042CEMYACBAWCFL9AQKHDDYKVQOJN6B9ZCOGQBXN3AWV9ZFDJC1L2EIP7GROVXIYVNIB7RA666JDIXPASEF2XNF4Y343OLWTTUUTXFDDSZPWFH0VD0P7AW3FQ4H8K6JKDPISOGNB72CRT3RUWJBZCIJY0H0C86BQZALBGV0YXQMIHXYV4CINS7Y4P9P65D6ZJPLILQP07Q8S1FGJI25BKZIYZ43CLHDA5VBH18LWICNESD349C</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025127</td></tr><tr><td>28</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>KWITI987SIOQZN4QMCP85JI0MARPLNM1P1304N2YX2XMOT2KXUVJC3DTHSU9DZX3ZDL4A5P67184BLWFNDCZV5A7V1HS3E1M3YX4BTL92K6C1I3Z5886I91UIYURCUIK48HDDHUA190VSQPLU2A72UBY28ABG5OGI5RVY71JIWK70MTVDMU9GJ6EJYR8N6QFPUOVESC6NJVZ5E8O7L82D488E57ZK3CHY6A5YSC4KNVG0V64G1T0B1DQDMKHCAONJSKKLFT36SU8OZ8LC4N1VQ4WPXAK19ZESNTED37CGI2N8V2TA9ZQOV8AUMDQN2EMWUCP2V79FLOX5WRCOCRHTYWFSBJ43ZNX5A5D3VHCVZ3EBAHAQOIH73T446CVHXNHP39ZO5N1MW9NVKLFCFAY1XQ3BBHZKPXZ1EE0CWT5PA1NE9IQFHLIQVAOUTO9AEKHIQ0GWOLYT39W4QLOB2PRFZ57RAS7VB9N488UZKMZ2KFUT07WKFHCRIASRF5IQCYJ8VQ8SG3EQ25ARAQTFHVAJGJ8AYY0ER8FNDP5KDOWNFD1DMS7BZD8EZXUTFX7QUAXIIDWSB5WAKR9WTHRODKX4S2DY3QKA4M23P0KAVITBRIZ7GD4D8O3QSRTX5FHL4GQODOAMXBSN9V60FNRFMKQUZ1NRXRWU8CKPTL7J9CWLAUBYIK533UU2ZNWIMV1U3I3U2VE96AMO99UZIKIT15PZ8UZVI4NBQGR7WAKTZ8PEHACCXI9XOO4R79P1MYH2CEBXWNX93IDBYAM7DHA7DAV0VQMMSEV0XO3BD0DFRF4FI0TD9ISC0J00Y7J1ADSMADKXW4AB1YCR36DCP1ZSTMLK8UDW56D0J6PQGS44RGOALA419PWREYXQ4B5UMQ5PH22YEVWAR8Y1OJO27Q1RNOOQAT49HNCUTQ4E3MC6BCY8AJ8EE4WZT7H7R7DN9LHVOHCJVXDUP7H3XNA93SB33305KNI</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025025</td></tr><tr><td>29</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>LG48EKHVBHLBWZO0XPMGQHG9NC1706JBIFWPAAINK0F7MG0BA5ANRUDTY1Y8CEPBE8326YJLNC04DDRS1HAFT5D2AYZZ9FK2R7PXJ5H14NAX1T2IN8D86AJ5492R08QEO0P5T0VSBLHPZ45VBOA44TJ0A9TVJMA1H5HZD9FRAGU4DZADQTH9DQABWNB6O2O0HQBDMELY57J7IU05U4CS38FT8SH66FOKKQG0DW013GH3CZNHQ6N9CMOFJM69CPWLVYU226STBRCPCU5N9OGEHAILOBLTGB4DIFQGZK2CAROYDULBW99DE1CDLSITW00A4UKPHL71Y1HCATDGYL694J8JWFPG9ILQVC2CPDE0ML6RUN74ZVIOOSP3BTGBB3RSTCS1X4QO7YHXY03ET0MSA36MCRPN1AI32E9B2UOG5MQVDCTAWVRRWJTZNGK03Q53FFAW0XFSYAKF88P11878AK54JT5X7T4MC2KR2WUCAPTJ1M21LCHWJ2P3B9GD5002LM6YAHO0BNYLFFXMKP4DSJF19XE1DNR8XR4RKBCQ11JW743V3RO7JGPDIHSUFV45FJFZ87OIJTNYKMH5ZRMKJEUGS95L8N5JTBPZMDUCIFA9K8GX4BUYHX2I1D279BKWFE23I1ELZRF3BL8UK0CG9N913W26GSHN0CKFJA8QTCHLI60F4TWPAJ7QW0VME56YCHCS8F1I5ZHSUZ1LBN066RANVYL5BCLPDFV4LUGID3TSBNH5GE0BY9VCUPPXCSU2ONCJ7N5UJMWSPY0HHXCQ56HHXKEX65IZATW1JJA3FTT8TY5ARV09GMF4KY8DJHT2IV3ZTMCKROG216O8Q6D9CF10KXX4O0P3NHI620HUTRI4BFUCPDYJ06H63N4O8OAZ1X52CB663UHCOVUTIRB1YLWECOE7NPE9HQKTYIJCD63M65OPYX49HW2HL37XPTURN49HLH3DL59I0D6XHTJOHZ5L</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025016</td></tr><tr><td>30</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>LO1Z5PPBHAO0B402FF8XB5HW628LTYQSLQX3GYGCBTW1GNKVC2R32ZXZ7E2LIYOIP0F09RUBIVXRGINHEPHU1ZS7GT26JGOUDE7TVDOR961ZLJPA7U5TA3Q6R6541X0RBX66RIRMYD9MTQUITPD356VZ583YM345157QKNZD25V7XK2T6D5OKI28N6OQPVFJ0YUI9NTK2I1064LC0OGDBIS2Z5RATJD3J20OE2XBNPHXUSGEZZHHIZBJRYVJEOEXTT7MUT48RPHRVVPPV85D9OJBUVJA4OBSMIPHFL9PP4ZRP0XOFQZQJBQTO3ZSZBG97WY1ZNV8B98CVOLWNK304ZM1DEGF7FCYK0JVXY2RY57TMKR69E2WD1T100BY5KLCEQUTVMHIVIYSO02NFGR1PJX0RP1WFK1XAF6T6WY5TNHROWSWFKVTB7W73Z035GUE2MOQVKYAL4ZHYSGJS6JPSYCH1P7PUX2YHCT5PGGKL9DG72EXTXR6NP9XUALTF3FI28SGAD0BLBHSL2MA2JSBKW36A0Q254NTAATFDXAT44CFJDLG2UYU5RTR7FSGKU829WFW77KR7A9F9RCE1VKNP5POJC13CPWD5L4PGQZ402CS5DZJDQ6TLLUYF9HTZ4AVB1GUDRALL9QAFH1YTEWENWFIJFVN7Z7HT3M7W4XQAM7I1S5U15AGYAKOFIBXK7CP3RHROHU14PJZK7J4EVMZ753VYCTDRYIBYXZMF1SGABEOZYBVP71T7OBPD6KZJ99MBURB6ABN8RA137N2MVGOFFO73BG3UXA39W96C7ZZG6UDHJPV2DZS8WFGOVD9K83ESJUBBNGKMSAMCWVV1EE2VKTIC8E4VR0Z6CA5A596U6A2LFBV0NXPMSAT58UD9DP5R1FYNNRHLBAGQF1Z4K0QGOYKFZ9V9M8UG6NKOTISC9PAME0F1P1371JP2YUDOIN01DFUV2FTAP315R76Y2130SYX</code></td><td>EMVYES or EMVNOT</td><td>22</td><td>TC-025094, TC-025096, TC-025097, TC-025098, TC-025099, TC-025101, TC-025102, TC-025107, TC-025108, TC-025109, TC-025110, TC-025111, TC-025112, TC-025116, TC-025117, TC-025131, TC-025133, TC-025134, TC-025135, TC-025137, TC-025138, TC-025381</td></tr><tr><td>31</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>LVC6N78RLTFX85U0TBQT9PR8ZTQU5GZ960071SW7ZYI8D6H5EASHWQPQBQSXX6CITA3T8QVARDQV8HHDPDT86FPQSHW9MSD6FM05EU2XYFEII1FC6EYCZY4SXRIBLPZSNV0DTQWYGD7M2QU3LK36H27MD0JY1MADNE18E0FTLNANEWMXO3V4MBFXKDGGRTZZH2KITBC4HVUSJDSB4A5JEDZO37SJY6CDURKY3G0SJMHPPPRBJ7H2J2EUF68O7VHXL3XQMP31CR6BXMWXBII7UT5OHYFENXDSJK98B2CDKVEAFG8M6Y389RV00TDPGIK8O461KQTADRNR14MTHKHRDATBKT6SFSOO1D7F2OSP5GWK01LBDCE7GLVT0LDWPMQ4HEYJJK3URP0B6U6ONLI1MVW9XQQ9TXBAZE1FANXZLQAPS20LBLSA2W0DVX9YK4DLPMJ7ISX84V5YGHA9AS9CJ7HJCUJ58TEPRN7G6TDQBU0FGQKJKEMMLNB1AD3LBAP8XR6GSQWKNXTV3IEF3HR553PG6I0P0ZMXPQ6WCXG679WDARK0Y2NZZFVKIBC1VEZXEO483484J90JSFL3QPWHBW60ETBFBOAG42WPYMKOBXHDX44NLUP774YGCP6N5TBDE68G7A9HWHSRBVIPFS1GSOZJBYCQXFRQIBT400R1C2O1H5HBM2XFAFKYRCUAHBACGDF1QBNBQDS9D5DTSC1FXXCSJHSYENMV3MI27BNHHU117Y32LUPDG3RQSF4AD4MP3U96X32X8X0U2VVZOTPMFALVP9L3OJ3S7D462WXNB15EQ467L79S0BVXEKJVJI8R1BRQBQI1VUXQCPMZHMNJ1YZ0BBZTU3FC3XUL1OT9DCIJ43T9S31ZSHJV001E38TLJAKXCEKAHTJFQ7WBAITVCMLC0UK6ZU8ITE7810ET00DPNPAB16KPCB7GSSDESB8GBWI6R02OJ3IGBFJGZFA03DC7</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025121</td></tr><tr><td>32</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>M17IYRY3PT1U1IDEYEXG54W1UOGN7H98SDXI0VFS7BA020SX7GJ9DZKOGCW11GJ2O8LJFUWDR364309JG6UHAEDQPQI15B688EUKS0LLFZ9772DOK4HDFWJQ17Z378O4DKEFG9VEJP9TODC816FG61XMUNL41Y66KJOFT0MNZMGJRSAYHY1BPLP6AUBXD0C63RXES9AKAT3WY0FEZZBZZW8L147223Z9N49CXDYT7QT5EALUHWLFCJ00DJCUDK1AOM463ABQGBUXMYFJ1G0NQ8VP5JXI1BKQKAK3IADGG99G6SQ3481MBDSOSDOTTC75Z0TL78AYZPARECVDQD2K6NK0VMQ5VT806UIG0PCH2VATA793LQX3M5DQGQAX8ZDU4NVKHWUR2VAKHW7Y0GZ0RJBBQQ3CHYTY8PLI0AX76HMPE1N5LGXI83BEABIYQYF13NKXVCYSEHGGZAOIVDQIIE0WZOVD3BXOU17EDRUQ2A0BREXNQ2AF5FL0X7LXAW5JCVVXFYVROMGEBCYKKGWYSU0CL2HJJEZFR0V15MUO9415BMGGXEO8QBX4F2PBMAGEKLUUA23LOG95Q363CCI299QTLOBN2TY2YD4MJDEU3E79NOWL2AV5L6BOBDDSR5MDX0R8502PLWKI78LE76FQ7B2GYNPD2C5GTJ68X7QD1J0O0F6HRQCL93U3R0R6KLDT5CBERUB84MMIWSUAZ34BIWU7L4AKC0KVSXPHLJX9RADCTW70DT44T04ORTRD1DIEHY4ICV49M7WB695ASUP22EH6SHT1YNRF5D41T9KXDF6AWK4ZAAU15DLQC1N921SDK79SD5GCX3SGSZLVK1XOF5IBCX2NYDJWWUBHN7O2WXNBKQJY0R1Y4NZ9PXVWWKH40AW0J4LT6NR38WYID23WS278Q1AN160WVFQNS4FWUR5X7I6LADUOYZKE4LC5KWK24WRB43GL68IB90WKCO5CBORC</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025350</td></tr><tr><td>33</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>NE0TVFJXMW4ZVZRVO6RKS6ARD5EVIW3VUFA4B6UHA2W0GLAR0WUOL1D8LJXX9WI1EJCG05BREXP1JXHQJKXW6DB3OLETAI7X49G22RV472GTLTLJEDTA0WU9L7BW30RDQVRKC5VCZ2SNQNWFTAT738PT0DUJTBURWX2KCVQWTDCWWFML4FPXB58S23BRFQBVHARVPVHANTPT6DVAM5374YG5GWEWUNRMAZE92DJNK6G89NHVPB3JZ9BBY5N137CYKLT2GRJMK1MLC2XLE395ISSMC2N5WCT50H4ANB4LGBTTD93EDA9V027CXIJGFHASIVX97X0O3FUHWHIURHH8SFEY1QM7XJI6JSZ8UAY31DMW9MY3C7R0S0RVFAEEX7T9LD9V1RO8EFA32E1UHUWOKPIRN6G9N6KSO0MB0C26HJU8NTDMFP2WMDDLDL0GG227540RQ6ABN5G83BVFTK7QHN1RBIGRIHW2LLQR98LCOXC6JZWS63HKK0BFHNQMTNZ1B4XGYRCYRUXEMGZH4HRLL0PCHFXZAPWIIM6Y4BSAJ6LRW4PGDEPTGNA2252PAWZBA5FXBJSBROZ6WIE9U4IJAAQU032HJ9TSOF0867QVOPS24TIGECKMNVHECDFXWLCW17JYT9LA5ENWG4L9W2BRNC8RR2HIES136QEZ5K46LUZ54XHH97VBM6BQV824UEN15XS2RPOWZNOE80L9C02NKF11TOPY8ARC4HKJ534CDYDWZYQ80KZ4VJNB7YIJPCRHF6E4OQ1JOYFKMDGBTTYUAPSZAVP6G4GAB0H31K5LB1B0LYUA5MVK5K7OHN0T68OFK1P9KUP8UQWI10XRJFADP6LQWWCS19SOGKWXX1JRMIMDEYK5HY1N070M61NG4PFDUQGDODXD307PCC58HGWS86E62HT5LEOT5LGUOV96A0ALAVB9TW00RLM5CVMG5NEQ7H0IJVR6JV92ZVLYXYQI479Z</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025351</td></tr><tr><td>34</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>NUH43DZISMEF87BJSCG24LWM0V1O7EARRM4S9EOGBX2Z78V20AVBVN1IL75IFAIAAJBO7N8FTOE7FUH32RAH0RMO8FI9C6S8MLRXE7QRQPKUEJ0JWT0ZMC6Y9QGEWABQGN896X49TKTYLEVB9WU0YDHN4K4I6JODOV0FODNIXNNUIGL878394UTIK08E2JI5ZJMLBYZGZLEBG5TUPB045CBHPTK6H2IRWIB4LPYP040XC511U6JXHPF8L27YQ4LWHBUXNLVBOPZASQS0LB4WTKYOCPWW7U4A0G5SBE3BGXKSFN8CIO0KC9R3QCC3KF1ADZREBW6XHQ8DC4FEHVLCIALZXYZGFLIBYQJAX9JSA3MRVDZZH31THY8A3GGLVC9VDX4GSQM1ROVTQ86PGBW51PE1SRBHL8JJ1EK295W9O662N6B0CL5QM3U93TN45ITD3JC41EXJHXY1JBAOHBE7NBOSYU3L3DUQ26CI5D6X8ITJA555IMAW3DCWJJPXM47KS65ADXM8O9I5ETATINX1ERQ5KO2X52RGB8C5ZDICXXY0LOK06ARG9WQXKFUF0KQND3QD4VPKQKBSMCORYIFL2FUNCONGXPOYYROBB8LZPN3WRLZSJMSVPG9IN49KWKKJX8KIJ3EPWTZYSU3VC44ASXJWFJ5LZA38Q6NU25OAMPTZT6E4PHYK9QCQFIFMXKGKL5WQY6Y143YJ3RNYTAWEPA5NJUYNBGSU4LEHOXLQ8Q4IL7GNMF8GVTX3BGFUSO5I731CLCZ9MDYP9ZUHFKUTRMYT5XPO73ST1D5I8IY1N4U5KZ190UBSYVCJLB7B63QNXDLUJ4S6626ESOXKXBB878T9YKO9QA6X140YCZNYB99OWMFKZWKWJ3HSEZIDM7OA8PXOAZAW4SYNQ9NVOMKQCF9TVGFZ6NQSDJUYY6SOB2TY8Y9WA649YVY2C0MPKNEI5DJJ2UTYOVAC3485S9V35AMF</code></td><td>EMVYES or EMVNOT</td><td>3</td><td>TC-025023, TC-025033, TC-025387</td></tr><tr><td>35</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>NZL7HD7YES5TXA4LTG24DFV8JD56WFX98HOA4LTP9XMWXR6R4FTBIUL306DTBJNXUO89CF3ENKGJ3SQWQ3JPF58X8H56N0ZFD2RIEO2DG0APVP0C3K4G3DIOS3IGC6S7TWDPMO3F0F4RAIS9LBRZ28JCL4SNLNVN6SFJ9L47BFCDN6GCQCT3SSU7B8PL7IAAB232KOBWB1KOF7TKMUQWPRC9VQZQ2D5FT0Q13UN2UTT23FE3TBKO5YBRHMG0SWGOM2MG8TYB4TRVDO0CTJ0X1UHOPWWSH5DO3616KOZLHXBYKLS60OVDNRO3PEMKDSL70OV6DNAWCS9S51BO3ZAXCXJ9LCUBXBSRGHN4UCAGDNKVG46RUNBDWZRF2YW0A0X8S6RSEE6V4VVNCA3QAAB8GVGTKHANRG1SM5159ZYEOJJTGD1FXBD926RDU7XWGJ91MSV30MGL30JH23LBQDP47TK8MLIHIVKEIHSHU4IFCMERB8RYN6MUTT7I5NJDE2PN7KKVUDDIGAXESGOXH1QGXGCT8FUW03G4T7M7F70B57Y13EB9T8J1WFAE88IN2L1S869NGN46UAK14JIHFK6GAB0NGF2BM1TNC1XKBDD8PSLQ465UBAYT1VI8U8CI66OPHZI77U9A8H3BAQOUHPAQ0AX8G3CVLXHG91C3MIO0K1UBM20Y947UCOKP6T3T89D9XEWLN2N6B049JCID6XAZJ2INEEEA9THFHL92MUGMFJ5OKAMWKSH1SLGFUOLZS0GP6DXBRB63QWFCUJLABH4JPV7YD7ME39B45TCYJ78MKQKNYI4RZB1T112RIYTX0MYU2VPZ87H5J7DVL2SHQCF1D7DI8IUXD2R49R6UWO730N6JDVN852MP5KVOGKDP07NUL721QH7Y0MDTR7XPMF5FBTT7C913HCWR9NTP1DPRLHRPOAS26M48SBVOCYUGZTSX9DR7NZY6S8ATLQM8OECB7S79</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025160</td></tr><tr><td>36</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>O8YTAFVCYO2F2921XSRCEH00IWGYKHXWSN8PADNT5RWY4JY3MRO3ATJJFLIGEE5TN9AD8TVT197UZ696V6OFTID992HP2LP5M4T85ZX26JTCKCYW1WA6M7JVNSEQN57AFQKYZXHCARBZIGYMGNTBCU04WTOFI4MIPG6FWJJUUWNB6Z49JZW1GJW3EQ4MFJDAY4ZYSR3YNTXU8U4UAN118GT01WKP29VAJQCTUQIN0XGNQ89L4KEXBK1037L7TVB28H2QRQY3CGI99RAQ7AVKCAIQB963TCW7Y4D8AH7NI1BG1IP2PFLGIBCDAKHYH51CGTS5Z1RUU0Z5GK7MF1J940SQ5G8LCTJR5BIK0U1XVY5JO0EWB83AJ6DZNIX7RXPWXI3JA2EWEKRTHWDRDDQM9ARG90V7MARWU5JPU68T0657BYLOQ2KD1AWJE8XNBGH29RCA9EQRSO5JCEVN78FWN7ZQSCZEDTYFJ68ZDYFMUI3IKHXS1VB84DMDOYVAYKESP5PL9DLBPITCR8UIKLF4N4I57Z1WIYR3NCU9BBX1DLHJBA1653LPGMPP71PJO2CEVTZKF8PTEJLX24790EPAFO3YKQJMU0N1N0IF0A7DOY096ITAEEVEG9YZVHCOQEEBGH2DENYBSUAZR7XGXULMVPSYLRSZ82MKFRGXQ7CR7QI8GFBZ48ZLI20QO1QIK69NPG5RCN9X4RXWVHP5V2D4JDM5CAPUKGIHXK2NVQBZSONBQ5EM72KCM4L54UDKLS6AF0UA6GMFT1WXQ7O7GROEMBLJD8RLU8U25QSLYID7GGPA0GWVBB70XRSW3DRKV2NWBW6TJ1P299E6BA3QJGCNVJM0HN4HBLBIOLFL5C3CY8D2BEWF50BTJ7FQRR3C7GFJKEYQ419S8L2S7I42GKJK0SNAAOPY9O2Z5XL2PZ3U9FQLH9S5ST1CCRRBOAB4E8K0ALHT3ME3FXK00JCJNOG7XRKR</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025028</td></tr><tr><td>37</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>PC9TCTMBK8C0VJULG2FVET8TTZ1FHFDY465BNB8UZUDHTUPP9QA0R4HV4NRSNR0WARFDHC0M69WJNH5XTU1XL1WI5QGJKK2HIENTVDXGJSBA01C2LT4DG286I8ETFLNOZLWH9638H32F62H4IW8ZJW78ZFJNJ0VVVHEKKEXKJ2KYTZ539TCN0GXI1671ZDYKFD4RX02BDASWH1OJ56XBHWIIUN3UDVHWDP7FST29KNE6KR1IKTAOFVNM11MAKWUUK3F459SSHKJE764AHM1DLIQDF9JHD7TXNDAFAY6H5CNKLAZ0ZBJN8Q3TNGJCFW56ZBCID1OHVIC0MWRNVTOVG0AOPZPX53L5PD2UKETE966JJNRBAJFHLW1AP5DBRX12X1WUY98XBHP7TC3GTSC126YZA0M9WNCC6H5BPH8ZUYGHC4527I2CRW4LJ488WVEHZSM2KKVDUCDTGQD586DN7VCH8GDDJCVFOUVHX9X0DN9HDGD70M4JAMGKU1KP9X159IUFT9M321EQAYABJNBO1ZB4ODV9MJO9OPZ8B42REUW47W6EXKCEA1ODN8GEIY06RG0WXO648VUUY2D4HZDB72HWKX22D219278SZ2LECW6X9FTCZBAZBDJK06NMHAQ0WESGQ5WFULG0L00IZ9QLZS2CIM43OYC1PFFZWTVW3B44DKME6IB0S7B60TRWP1PVOZVIG5E5HMPAY7OFUN7DFIGH8HHB6S7MP4D9ZW8USMNC1I8RVYNCFKVNDB2UNRID6NXARBM8YP3QXYX6LR69LOMESHCQLRQTEW3MB7YBBSB5UT279RZDPL6DOUGW68V1THJNP3HJ5TY032B15O5RM765YIQ2WM9VXWWH0KKPH6LSJWJ6TUQG0W6RXH793K30Q6TGKHF45DXSGOHKLAAL33Y33LK9YOCCSB5WRMHX9NX3NULTGISPCC2M7MN6XGE4VJ4DAR6WSQ1KL4WWXH0DEXR2</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025345</td></tr><tr><td>38</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>Q0VJVGZD2RU6N1TF1XTJ72B4SA08RNZ5K6OAAYTCWA6YVDW0AD3MTRARXQIQ619RWB1QAYD7ESGHBSK2RAYANEU1O9FEXSBI5RN7BA8VCD443DZE9NH6D5320A3OAMQ8YXIPBPW9EA1MSRK8QZDQRIVLXW1BH9YNBB6R58RB0FXU790NQH78LZ4OEIUN1TMR1GBX47LHQHDI25U1RTNLOU1AWQQARDS9NQ6W5M7ZFVX0VQWBLMFBWIYIL6EE8SG4TN5RTHC7YXH2H03HGXCN5NM5VOOC39PVKUCP1WHXL1Y6FS6YBX8JCOK8DSYQ0LX1XZY9KU98D4P328ILGLUDHO6ZEXDZD4NFHKLYZG6M0JS6W8MILIYAFLA44ZB0FF31OI564IN9EBSWCNRCBVH0GYFR2S204VPIY3KI1KQAOIPTOP66UYDDZ6YU9DCSDPCKSJMJH8TSR97TEB40ADB5VWBT47OHR0J1NEK8QCL9PL3C7T87CQQ0EAIYKVHTERCXNYUAICHHOAEKNK3KJKPUKCI2ROZ9ITPJFYXE3YWZRPSKBKAOEIXTNQ6BYV3Y2AVO7B7N35521D9GZC8IGGM1MQBKXH0LNLINOLL6V9IBMX8FJEUOT5IBXSP0ZD2N9CE7SEDB00QRD2394YAX97DQFA93Z9JOAVW4XZEC0COZWFTGLLQT4I3BGM39LLJSCRCGUJLESBSGB4V5IEMEQDCZK7AMJT1TXDDJVEC8X2X050NT309XX7USY1FMSAGQ3N8L3DIUHZ9U4CYT657LDPMXNG7ZLEB9D3UQS5VTRRD6ATTJXNG79U2EW59XK64VQXAUWQLIVNAWLWEZJ8T9HU4SPTBI7DFW5UBMX8PR9UXTBCBQER1QN41VZ5MBI9I22XVLPFU0ER6CP79DIZD9BE67BD4RSPXA4B01NYU69S4UM80GOI1QWCTKWBHN6C7TWD2J0BYL3Z1EHWBJHS608580RPZA</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025168</td></tr><tr><td>39</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>R6KFQX4IXKLZZLZY8DCABD3Y35JUTR6W31Q1K37100TAVSLOYBQHGX5LECN3K1KKCGPR1ARLF0R4MJ0GU202N8C8GPZCFA52W1WP33PK00IG1BBX9NFIZVGL8MK5O2C9CYYCQYCXTDC5JPNJBMZVUZL050BCW22A4ES0P704OXM6X4J6WVYNHHXYYSZCBXFYPZQJ1UB96CI4KWXYV0DYQAFX4KZVCBM7MB5QKMPP7F4PBD736T7AH48PZTM4LKR84ARV2YQPI2W8JFBYCOKP45N0H1FXGVIAENP21B8S5RUW0PSWR7OIW1JAE1QZ02HSY7AMHL6J2Q921AADRQQN2BNVF1E1HENJ9QUSAESV0IXNLFQEDAY55XXVLQLXVLG122E2G0LNGMSXSNQTABWGPW11KTXG9AHLQ947ISH6FPCNX9TZJDMA0BQ0XOR8O9LWBPOJPYW7NYKTODYTX7IKHRV7EZWBW3G9YNL7PWOM0IKA1Q7P4JZJ7VFXV9LNJ6OMKAJ652T67QP6KPEFAX9EGPHNYNU2DMSY3L23KEZQS8FS852VC6WAEQD79FD32STZKHDXHC6AGCXS4S8CVM9JA0P4UCFV5KB241P76J3UAHG92SOP14T9Y31R08S1U2KUWOUUECR2AM9GH3JGAUBCCGZK4WNKR6CY1UAYQOA3CEAWNCYN2L4PNZS1X4EVFIZKDOCCO62TMUGWA7YE7G7GXASWB38AE9APK9C9QO1YGE3BZ1MVV69RLEK7XXYR6XFWKEAJHF16S2MDCKMNBVYE4JVKFFQH2LLJFCBOXLPVJWKRWPPA9Y8X7CP743YHAVZH7FFLYC219FX0OFY6TZMNQWAE0NRH7BXUYOJ8YYEDZ8PNBUU3TEXVTARC8GWD5837RMJJQ2L53R2ZLJ2CTOSNFS2JAPUP8404CON03L3SWEH5LK39WJH800BUZWM4Y4DNCP77PH8YZEC1RC7ACMC4W4PB</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025162</td></tr><tr><td>40</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>SB8ATDCJ0TF0B6OHHUWSOOFENJO2HAGKVNM8T9I0MG2BCYK8KDCYOM2IIOXF0BIBHVTU6JQDMS0OS26ZW2IGUCXV854ZIRVCVDHQSLQYPUA6YNFWP9ROQD6GY480UPYRGLCEL03XF5QBU4YJBML556EN6KAQKIQQUPVAZD6AJ0J7EQOHI9C5FRCUI5K0TSD6S0JRAJAUUWQ6VIADJFAVQMPL7W9UXJAQ6ANNPOF7O39883WMM9B9D78XU54RKDEFMPE8DSDC1TANIOYWS2UYV7VMAYE4PFTW5NFUND6B2QTTYSLPR4F09CC5P277VN4P7LVE7S593YXYL3VFYQ43LI1S1KXT4NZMNDLDF3GMZSN660I2AR5VLHV5JFZLVBEIY62AWXW9YDQBTGJXOALTKLC4ZYVE13Z0TNZW1NOQG0Z2DH5DRSBU3XM39FCYTA4WZ527UGO5KMVH2KBL302V5PLM92K3FA06YBGJS6IOMDG0TOPLG3TCGGX0V7UA6CHZ5KTONICT4KZX27NOBIHQWXWI1FKZEKHP1R7ARF7VUEOBDIEI2BAZPXQE1DFZ2LC2IZCY8CBEMGWKH22UU4JEBM50BDLVXYND731EYW91GFEY7YQJ2XT5M6R0E4GS7KABH1Z8OLZCOCW8FABAN14K4E1XVG62NBKLNDG9VFRC3OVVTJX8LTCATJ1DN4U9L3A3WERQ9B8BPAVNZPRWIEMU2HVJ5OE1MKEFUZZO1P4IDTVXFI8Z9Y9WJPLFKEQV2VNJUXCPC9PHHAQRRUWASV2D6Z93UPGZTTI6SQ7FJMKDA8DVA9IGE2MOPHGCDP1NJLCEA0TQQN494QVJHCXV1W6JFDI9LAWRKB4HDWGX2G0CWK6SKLDAOLCO7UX437LSSGKRRUBP0PZODWYNS6LXRVNHQMIF9RRL1ZAG4NRFTK7M63AJ9EKPVRTWK8GWSO3LIPLHO66VTD5PVBCR0KWC4AVEC109</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025167</td></tr><tr><td>41</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>SH2QYOLZD8JBGQJ9S16J4JHP0D11GMPBMCTG5NZJ0FDE4SRAP1IW2L5PHE94VC4QYCWD1JITUT4I25X6HNIAMUL76PXUKZPNNH41B9RFFG1FGA0CU5DN19Q6LSGUFF3TMXT8HFERUXRDVUHAKP81PSKB0Y7K9O2PT50NPR615V6U2DX9AKOXIP75810S0JG2H933HMF4QLJVQBD2C6GHFD6JMXA0ZIH53NX1UHWKFSL0OD3M98I4P926YK1FDQLZY7ERAZS1PPTJVJSDR0NEGG913M08IFGPN31U0VC4ACPY1K5ZI8YAZ6PBNVX173KXF2QCPR03RTSGJ0O5YDHFUJ983PLA4DMIGKV9VYF751PK7EAJ8A7ZHJKBNF3GTJYGIS0YB9U77DAHNBKWLKW7Y2Y13T4PKBS14GW4V2CMGU030Z7QI36J08ZB6EFC9RGGNH4NNAWTZVOQ26V0A8465CSNO1C6BKGK2MAW1MP6CIZ0VOPA25FROY7D6RD4RXMX9S0QCUX722Q1PZXYL1QYO9Y2A1LXP5PVSFDILWV3HZZEU90IK4VRN3WG43WCBDP4X6LMFN5VFS5FQ0PK0ZKHM3FK6XMCJSC064ANY9EQO8BL72RTQKK3H3VOSST7QEM43SB446WM8J23UDSNZVLQ13PTAN5X2GETHKHKJ58QEAP8ZH9E57NFF23ICZCPY9FM2KM0RAS733R0GDKX0I86M5KKLXH3KPE2B9SK8GTL7J2IQJ9JXSZGFIEEMY8275O19XFA34D8BF5L95VY0R019IYSM5OS4CW27KK2HLG0EMH42289H09RS41IIJQ30QPMC6ASNXNSZ61EYLHV42CMVZASKRURED9NBVSHHW2FW4W5F7BC0HVPMD0BJ9W30ULE02J0PYDS71JAC3F41081P1TBU92ZFREYVFFLKRORVFOUIUSP3MW8DNBFN6IFK6C0HVN2QZTBP2DUGXJ1TNO3G0JZ</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025124</td></tr><tr><td>42</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>SLYRHHTWH9VQDGHY6GJZICP8NJDHMHDQOZHTUON60MO3PRPBR7XG1SIJBXGI4CV6C360MGIVHJE05BLB9AYG48T354XV6UPDJBJ0M85I24XOBEMKLS3B0M3PJYG3OCHBSCNRHBPTFSFSWC0TJT5EE31BASHCP5RUWJXPGCR2GWQCSATPDYMBIC672GYV8B3ISL0W9XKAIEFB5SRX4CARZHR42PCN808QVS3ECM0FKXQHYNMWD46CTKIWJ0FRH5P39DWHR094UWLFAKEVHNYLUDN5XMIYR53HHQXXLVIVEZI42PYJRL3TW4WQVXV22Z09WJYM4VJUPA8GIQ3R6GRAO2DE6EV7GSRR2HBBQ7IYZ5S09M3YLX747MXWAU0Q0GRD5CP0199LTDDXC7X6IOF35QPNU6YCZAV0172I0CWHKE44RESME4933QV0FFCJ4SPLN0T5MU3XY3NZDEA0F89LE4VJT2A7TEQD19G060FRB7JX7H0HI5KH0IHDGUM4ARYXAGY3BFU8EUT2MKOM6OULQ70E2KG26ZMUI75PO49D5EWJ4C9X5Q7L3DD9XZIC37QV4J6AE8ATI0DDHEMFHUQWIAU6GDPF3WSX07XZI9M0J0VNFSW3K5J9QDYDYCEWHAMY5GB2IL282BY058SXWXWYJSFXQTAI3F4ZJEMY4EEFR0PD4JOVYF0AHBO5HFHRE3II9G9E5ZKQTYE99SIRD5YLSQE8JXPYK5LWU70AYPKXM32Q84534ZXQAI2A7SR0VXBINKJ8E15DCPUXBCW2P4BVFYH2A87GYOAPL92JSYBD1AF07DWXMR34044PC7BDSXLFTKD86B92WQ36RN3HEKI1TF38B76PU9M2EI2UWUCG9XBGDQ6HFDKOAIOL9W0BNLHBPZCFKPRHBM5D2988OCBQLX6T9UOURGAG9L0C2X46OMRVFX6HQX162QC9PPQHNS123Q6NROYUXA80HIROT66TGGV3</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025013</td></tr><tr><td>43</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>SSCKXF53059XOIIVBLHLSINATIZJW2P93NC5A48WPI3RS16P0D6HT25L3G43EC9XJ3VOXH431F11RCG9H3UVDAIUGGWKV5C340IA9UX8BB0LSO94Z3087ZKP54OIJ5B6ZKYPNUVL9MDTYN87WL6E1QWIHKERITJQM54CBPF4EM5VO4EVHQNHFBEO1JR32AJDV1Q100DXH2DJ20UH0VQHXKLYX2I4P4UHMPQE6QDVBCS0WLB89NXHINEXX7I8TT25E781K2BMPPHX60HBXAA36HHC810ITL5X3UQZ1IX3ASPJ2BEK83Z01D3KZ9OHYX7MCEWNQHWSD6NYM7UEC6D75M8BLYHP1AVVEZBFTI4Q3FYBLA0OJZHJHMTYA0R0L2ZOP8LUUQFQJ96RL954D48NW78XECQCI97O5D7TIVJ54JNDA4YPW4VUGK8ENBVW17F7AYI7S58FUQMP9VQAVDF6YMTSNFICCH9085T5166A1G3F6CM6H0XGVE80A4DPLZISEWM4US035C48A2HEPZ364J8L62WMPC7TJPI9NP3HKE8FUYAXCZ3Y9M6BDS9NTGZGV4OM5LTZTJ8TNAIW0H56VMZZUTEZ8ADIGD6JYRQHIK6K3BNSK4LT8349ESF8DVLFHOFCPXONO81XSXV7JY10INEKUHB5SU0GMJSQ30WYUZESXBCNOAZ8MH146GPC37TS7QZ8HCEAZV45M9W5P5EDVCWKUW0B8DMCDJ5AQ8P1WOC6B7B985OP9D7ZXITZMIXDXJ6LXM96ZWRO86MERT8LSWJ1MVKA4F0W9IXGVAHLR3FWB7B5FO9NAMBJ0PXD80S9U9SH2AGET8IDZ0I88KR85DZ9HEHTNZDTVEFT05R56KH6VI5EPOCNWJD99NR9OHBK34XOSZH5XSBTFDNPD3ZTNL3DMEAVBK3DMO7CEIZFNH4KEVJAR0UNQ5MOTBU1Y6B2L714N7IVI64O5M4NL60GHV2Z</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025026</td></tr><tr><td>44</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>T80SJFSG0YOH580T3RUCETN9DW59LGIU2ZQIJYWCKAIB349Q0YYQIY2H8FCK36VBRXQ6CRAHUD6YIFD2FH31G3LAQC7CF6AKUSR80ZBRTMUID6ZBZY12I6NIV3RLLWAMYSKE2XHSX6ZQQP0YHN7BF2AD7G63BFM22GQVE7QUUCQXNADWYPVKR12O4AEH99RQAIYERPB6G8EIMJG3CWPX6EGFORDYVCWQ1I2VT8M6DB9W3E61315AGCW3UDMMHU2QBM548RSTR9VCQQV7YX4UF61UCT2OGIMALCN0XW0NVK3EC5DJD8ID70CIDI0ISCLUXCY2YFP0DU10BTTS1WOOJ6D85KZRWM8EP18Q3A5B8PCIC2FES869VQ8HL194BDN1BSEG000F6S4NR1JFAJCMMCD32OGBWMUE7KL55PKN6TO0Z4953TWAG7KY6GIZWCXTAW4E5LRQ3INHT6MLDZUAP65CLLU0XLG82PV91VO5EZ8HQAG3Z3YQHETMAYC1ZBYMT6D1MU7I9YH14JWMK0LLJ87LTWRZN3RBJIXBIH4F5YPBG1X5KKU9Z9YHLJSQNK6RJDIP9ZSOJ92IANLUIJP85THHFVFI5CPX9IA0GWP0PJQ795AD79M67UR4EO0CAF07T4PEQEEZNHHSD66VG2Y958V1G8JFRK8Z52XFSXZYLROMES2Y3E76LDQ6XPGQQY8VCOS4CNEC98LUCWH2V19EQK47JROWVC83TNHTNJQKC3MUO1GZXNBXHVDD3PK7H10VMXDJAE4EBRUOO9WHG42PBWFTXII94L2RNZJ0JQZAG42ZZ2V5U9567XCJQWBMBW829JFLEA0YPIWA2K3E3O8VFH7PY6NJOW8H4X2393F927YUH6YGYGUEX1BJOVR0VJIMQSN787850DEJIEU2FMME53BPFGKWM5KVL9I72GGCDOUKZDBWKZY3M6OH1E2Y44JMSADDJNVR61TFRBQSD4YY54DB</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025126</td></tr><tr><td>45</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>TDMW57QYV7M0JWOM7CBF9SKG3FAYHRX9P0K17SCF2PCB757WN1KHBKBTGBKQX8E47LRDN01VZKT5NTCQUFPB4ZA38QGPCWCN95WRMHUA4YAK0HJWJEHA6YS24DRJI8SZ9K3CUA1777D77B95DYFYU8FUK3NV4D1YQWWJ8ZMG7YEQP6GVRS7WOEB6RI6X4RN3BYQGSJQSLM3VPB3MA46XCFEI09DHW8BED1JNOUQI5XF1LF2Z5A3R1D1F16JTEX2X04DEMEIYA5LEZSZULNW33V2RFJUP6QERBREDMYIRS0VEAE5G9KGIEXFF73PPUDL9SV5L5KQ85Y1C3HH2SHB2C20FCPQSL8XF6TP56KJCISS6JMETKDDTDEOHKRSKRAAKP7UXC8H5M9S6V3554A5UGSY9Y4P2K56QDUONQ1GCVAS57BC55CNQSPQC7DS5RPMA6J2KYJYX37N8ECQZF7QJN689VHDZPQWSNFPDM39YQ0ICJHKHX21RL06PL9ILJ3QJBYRFKJ0K0RIOKBCDA21T40B0RLCQG92JMNF9X54TMAWXMOFIE7MOEZMDAQYIAH0SPBKEBP3A740ESR5TBNW68NP368DPP64EBHERZQD0Y3K7W0H5BTFZ4AJMRWNCMJOIQ3KK35BTJNP9YEIJDKNXLWKT5RJ0W8CCJ1JFR02RZN5BJVR5ES65O29G4GPOIMSBDBU58YJWKIPQIHCBO49DN8QO0X4HQXFSO93G4NVBFZB57LYGUGQX59M4KP9PXEP95N3GMUIDOAMFR6TWM2RC6MN5HUGKUUF177Y9DTR7LRDBMSN9CNY8T50KBF6Z23ZMW7OP1MHE17J62ORR9LPNA1K1GWBSJVPNI9O0IHN6TY1P0HU33DT5E25KOPFOHT42J9MSGKKX0YJKVIVG4LAPI91PCQRACUUU5ZV2KD5R232GQV2RNJK76IEBJ7BZ7CX0STRYPGDCECK5KTDZ5ZESUN7Y</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025032</td></tr><tr><td>46</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>UET59BF7D3QQRU2VMGQFX9E20PO9E3IDJGTB283WBBOJMP6MR5LMDDLUA7CUZEZDH8FDY09030HHLBLBL5SYUTV3T100NGQL3LDEF0I9BKBIGR7CMM6Q9U96N16KSKWQRJIMJ1XY93RY2GT86MAPKL60VZFY9DE0QXCCEVY2J1KBJAWV7QOXY7KJXOXA0TZCC0TO1HDHMFQDZNVZH9N5NMK5G5GLEMGXE6Y6I7AUHT5XS8FMMXZ3I9AR78RQCBJE78SJYKXRBQ7SR5Y7OG9XHLCV141HA3JKYR2K261T7MYUHSLPKAZHZRPT3OSLINFD7ZS0ZV4SQOTYEQOJTQ0QH5KEUMH5G87C9ZWBB9ZJCXYFYANBBL95PDR2ZVJR6W1J9JABWBHRD0HU4VOY4B23KT98JJUA6F5V5CQIEJJ2KF4KPJLCVIFH0PPUJVFN2SO362AE9SZTNMSC5YAD671RGL03TLMSIHJE86OSEQEVVBJ9S8G8UWBPN9254DMML73MJTQVVZMPOFOX7U08BFPTXNQPMUQOWVCXF2U59H939DSX82VUXPY30NO2BH74UW83X3UYEFAEGSLUVDHS2ZM1L5SB899TJYYXVPV6NOE8BVC0KRTP2OGPIB22EHVI2MOP9CILDX009JUYREXOBZMAG8GDI5B2SR0SCCA2F47CDSPV8GML68C8GPZPS2UW62D65GPH4QSJRIS21LLYXO0R9OYDIQPNJU16CSQQ1CVI3S1X5UFMZCOPAHS74Z5WB7Q93FBKTUK8AOF2HD9E9HUFLZBGPKW2PRQKVC6ANEC3ZXFYIO0K4BX13XSRWMJA4022XY8SIO69BQP6414SLKXYGLVUG27RUPEU02B1ILUIDCZ3YSQ1503BHKW3AEUSHW39M4WF4W8RBAZT68II77YDDR6EIHOK0HPK5WS3W9NVI4JDK6I3BVY0CCNIS4RZALO2X56PVH3L4GCBKO4JF9ZI72BF</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025166</td></tr><tr><td>47</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>VV7IH03PL4LGMQQEV2IGH7MBTJVU2BIOMWERZF4GBZ49TVYI8RC0YVIJK8XC4P72PC430HKZXP9JE6DRVNFXTCH6LWAPWXGDN76NHGRP7M0MJDSZRZ1SBCXZRF256TD06R8CHKD4GWVUOJD8NUY70I6WU2FHWFKTHU2M6WGXO1KVRHVEBG38CQ73G9G5OTG76P0EQTQBD0KRVFLYIUC2EV610GWKUEJCJKWWQ7F7LB7TA4B6A06CEMNUIFA8B4HG6SXRZXI7PN05DUZM738YSVX0T80K3R278U0NLFEJBDVZ7DJ44J2E5MVZYVJT1CC2W022RGCXUDR0SIS5ZSSIOFAYD3XX1JN575QPBFKHSHARW3N3BSAJRPV4TDCQDL9WJVZ50OXRY9ESW27J2D2UYM7FUN2E9MYO0WI26D3PI71SVE0BI46W6JOD351GOHHTWJQC6O6XLQOWOBV0UYVG5NNVHR1FJKQ4XDL7KHYDG2BR65ZHCE28MEGSM6LK2YIE6E3CZH0RZ8G8UFYYEKHX1UJ4S6QXC1HP6HA1IPH99TCRZKW92YATYFYVIUXY9KA33ZHYLLUFJJOXKG1L76JQX0KKFZY11NP8IIOFCQGQTWIO97EKXUQ9F5LEEE7MZ21KUH825N61LG4T6H4QQZGY4LY0B1GDCJ2MU97YUNTNYW4H72XH4SR6RPHBKY9C4G77AWGSM6QT2Y4NT6R9Q52X8YYQ2QS35N7WGC604BBSHQMRYAQEOSY9DBIC1WLJKA2MMHLJOPKISTEP5LQS0NPBZ6KIM9OWS8FECVL5BBMLZ2AUNSS40RW4BP93S491NFE622JT6AZQ28ESYBUS7E1P5PJA90ZU0277Q1HPGHE9TBTG254MUTO8OIFIRFGDHKXMEG45BEID9DOO5UEBGVLYP5HXQGUFSTXUU1DNZ4P8ECCY0F1WYZ8SOQCZIVPE14KV5YD303NOJVBT5XOJOBCFUPNE</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025123 (step 2)</td></tr><tr><td>48</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>VWW6MUG63BRWXDBFTI6R1JHV288R27KVQS615HGK3LOCQAG1TDWS023ECK31XWGA40UMIIOY6JG98R3H3UFTAERYMBUB1JTSDYLE0QFTTV58B4WL3NIYM9RRWXESP48L6D9YXSOEAC580E3LESPNYZM6CJWOHWM1SKKCV91ZHJEBBIY441FFJW3SYQGBNCWQ6HSP19BV3JOF27ROY1TLDBXFXAAIY50VA5DXBWTYN8ZRNRQA5B1QU5BILL3086DOHDM4XFS2K9N34PAZKE57D0KPB7T9WB3YG759EJ677VTBYCR8ZJ9ZKY5MY6VR5X4RSZ1LJNLIAVCBMOK3GAZ4VF6M0AETUZBRBJ9TZWUHL8560807A20PS52LX84KQ44HZJVZ1RB2UK536QM6ZQU3NROTWP654YBKSKZM2N7M0SX7IR0SCQED0NF54B8PJWF9TLL84910G6WQZK7OXPW7KONRB5BFMUTH4N8QR33CMRJ1Z0A924GNY4KJ3RVV8JCRZUGL0S30J17FX8AJ2OAR41WBT8B41H2QCPHVFD07ZFJTTPG3V6944Q66N26RPCGWM7VAZ7DL93BZ1BHFT9LVEKIED9JKFW9KE0GIHQNB1305WBT63O5PSTJU5XDIZ4X4ZSJJ8HKDL9FDLHHRZNQ5I9QNU060E57XTIDZ8C8BRP4H93FHACT48MG1RWJPR884O7YZY4DBOVOA0NIYTEWLFV96S3IZUQ1YJPI4V3EEAC9VQX6LY50W5CPUOKC8ZSWX1NFRG14GWSDTM0ZOZFDW2BWDWIW9HJOCWV4QB0COBAE8GSVTG9ZM2ZSVI9FKY4P6RD75O43N2AFHBTZAA948WSNUW1WSIPACQ7OB73FP9GJBYXF1VUDCB7MYRLDMADGPTHU5GRU7I1LP73QWY4BAHLLDJSZFECZZQ8UZPF3XG4I1CQ82EBD3FPDZK7M9JO152MSA1JR4ZO98UB2RGCUR9MS4</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025120</td></tr><tr><td>49</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>W4BGDQDQKQV2PLW7Y416EA7CD353WSNTZCEFCGH3FMN6QEWRZ1SE86866S94F1I1FTP6AHFQDODEHR4MXH8AP5WS7XQKEKEP1PMDW5EN7GAVRD1IS3R5FHY2RTPUS4BE5SQVSE7AJJKPOHJXXGFTURLD6X01FV372SOCZ8X91ZJBFAYGTBK4B3WXZYEWNN63EMEEIAIFVDLSGQZ2NN6VENQKUKEP0C9F780J05TR29XUWT4NVXTR7IQ0BY1IBHAAIZ1MY9W2T5WBCJ9QSZBBUQW99PATNNLWAYZICM0MPUCWS3SGVQYRNUUR59MA2IIP56GXMIT354COON5LA6LYC34CBZUJO9C98Z69R2HKJT2H5GOC4CPV39SURWAFIBZ2R04W5UUYO7B3SEA06V4REPSFIA9DN4HY6II443RBTN1HWY29BMP48ZJIFYO8FPK7BV8OYJJYDV3JJM6GP72TOLHEB82P8FDITLAOQWY874Y46KV41P9UVINSEHOMRIWC7GPANCBH64D7NRH71ZCI9JSDRAJHHVABH3HRKLC3ZP6C2GZ51UV3GQKXL8PREGCATZGAANHGPBFHK4I61IGTT0OYYNEGCMB9VBBNMQB0GNLU5059P5N2UUSA37XJ3308M27ALPGIOQV9OLAARE888C5EIFF1HWY2NOANA1WG553XZGR8ZU3VABIGZDVDCO3OLEVEZ3NEO31KW0NLLYZ4FX6P1U4052AYECCTDDMERL9KPS8YUPTZU1NZCM33WVFEA76VWJ3N76OMWXE5SUBCH666RV3LLD7ZB1EKBUHDEJ06OICXDDR4OKODWZBVXSDG4YF6AD5PY74L55F58T8VYM2WSDCLVV12V1AXPSUS7K63I575VSJUXAD6ECHUWZJLG2SUBVB8J1RX1098BGAUEBNF4NQM0L6VGOBP4HXW6Y96MGKVTF04NZFEXL9SCWD65Y8MZS3O2QM7J3GOVZU510P3</code></td><td>EMVYES or EMVNOT</td><td>14</td><td>TC-025139, TC-025141, TC-025142, TC-025143, TC-025144, TC-025146, TC-025147, TC-025152, TC-025153, TC-025154, TC-025155, TC-025172, TC-025174, TC-025380</td></tr><tr><td>50</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>WNWB3KHFFEC8YHC9SMMN2Q3S1W389KA3U8LLN6HCZ7WYZ6765OKXVM8W7ATHUOT8RGUH5WIZSTTMO34NJOZMQR755O56D5F1IFHHEJOJF544HEJU0I76BMO369BJ72SROP4QKJI5HD6A1AHVVZV2DQZBB76EGH3SINYBSF7K3EZL4LYZEZWOJV62JEXDUJZGQFYDOX20IRTYPAQ58PY5AVRM3AYYK5BX9319Q1SYYIIBO4NT5YOA7R5DQGR15P86NZLXFBYULE5R82OTBCM34C6L3398D7Z3SVWP7VJT8MDUNNOS5IOZH0AJJQJFDZFI7SUVCB9ABEBS5ZHC58R5GRFV96T92BQGUWC9AZLI5RMJEOTYTQGIY148ABQKP67DVG4CJMJ9LRXO443JU9851ULABW2U993BISTGDG60RZI5Q6I6XSS0LKN5NS745CX59TBTMW0PF8NBPMVP2ORSHTJVJQK3VPODXSPQPQILQ2V4HTYQSAPC5FHM6CBRC94E8A4BK1T4H6U88NHME0RPK1UW86DRG8V1MX67RO3D791YB1ICJM2KDNNNJ6YBHCI8GI1K0LES0X318N6WOOQ9S3CTFKI3UL9KU1YMG2T35K73W617RTGG3FOF73JX0AYQMFHJL8RN4318GGGGH2JI9XQX1HJTV3JF3XQIPJ5N4GDYSCJOVYOW94Q6MEJTFZUEIEN6EKG64EBAETIB5CVN65VBIT563Z4A4SZGJHDDR46SAB8AZELOY488G7S047SA1DH9WQLE6TH0XBO7ZZ99UB26TUDELSNEESM4HUEDVES94G0PAVURLSCRN4WMA75O0HQNJCR7JTWBUSKVFLOMK7PW9XL55QN5I88AZ6GB7TH7383BE2PHDTU654CGSJYNQZKJFZ3OYZLSEI5QFW0HU5VPJ104HTQG9QD9729AW6V9SWC5ZXTA9FOI0379IBD2WCY5GEZU7FKMH1WRSUOOQ3V2</code></td><td>EMVYES or EMVNOT</td><td>5</td><td>TC-025342, TC-025346, TC-025382, TC-025386, TC-025389</td></tr><tr><td>51</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>WP15OQU3SHSNMJTGKCCEARCZ30C8V5NA9FHWDYJSTFXQ4HGS7EPSAR3U0E3QNQ6O1TUA92TPA90JXX8D9EIQU1GWSAUD9LYDKLTN8YZURPF2QF0USCUWQ3T77Z1ZPHS8EGA4DMW4R4O1UNC8J6514NLJ9A289B0QJY56QXIV45E2SK1IOZDFMGCWNQ2DPEGMRUSX4FZM0CWL79BV1KU25QLTCYNOCWKVOT1YCSDZBV9MA0OJBVO0DGRDCYQ2H1CZ7O2D367W2NI7BV3L7Z719UKMUL66KG6UIWNB7VSFXY6Q6HJJZGSW21S1FJRN91PI5K6K8IPNNBJSD8EPOSXWSE5CC6992IVY6XAH9CBNJDLNLJGD83ZRJ2HG3UXJRZHT316N8QCM4NODFX8E53ZMTMXDH0JY3IENQOTTYHHVQHY8BP15FBEIPH61P8JG9UFT62SVF0PWEHBORKV7NKWU84RFZF59MN4G6GAKS5RCD78QKL40UVLATTQGJBE1TEHIIQRJBRCDV4FWNQ7NSN2N7DCFNMRB2SLLE7Y51ZUZVPGN9K9SONCZM80Y86DMP3332VG3KPRY4D6RLJ3O1EOM8X3GB6N2K24QSI9GCBL3Q21ITB8GNF04IQ2FEU84UKRPL1YWY429I7EWZRC1ZI2AWE79ABX0UOB9S9BLBI8CPAJUQCQB1FVLNM0A75CRHO4F67MP9Q5XF45IET2DJ9TYRLIMCXTSDQ04H32TCNT255D27RW4GG1WJJGMCEL1UN3EQKYSTW1UTUB285NOI1JGSUP57XGNXKLRUJEJFFNHNT4AWTZ71W2KP7WY5JWJBPI0C5LP0F989K6IYHEY9ZJDCURP8LBSSMSY9WLDNGSPIOUPNZANEM2E0HNRQLY9CSA18YFGIUIUK3T3DHBSK7BVFODSLKMY0C6OUKD2VGF4E55DXS8NTQEL0C7HB7GZADEOYP1667E6M7TW2UERNO85WG9N</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025017</td></tr><tr><td>52</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>X4JK56BBIM049AQFDZD1DC9RY2K67IB62CRP7KWM4RCO19AJOHQ7D5AEYXWRX216MNLCLMVKAHU90GX1X6DD4SDTV9KOV29PGBTV32J2B47F1HFW4C1I9UE01KXKOX9JBWETQ8WVGUF9SH5RGVH3LFA3HJK1RZS442OYRI7T4RZ5EEWO8FB9IBXR0FRS0T6389R2L8ALC8YSA1DOAG9R76BS67K2MFJWHBKF2EV64ASAYV4BK8BZCKX86N9AVSFLY9NO18H25H58IPAYB1E9DQ8YJ2NE03TXK4TV19YX6Q88BCN8598NWMC9A98KVAN79DKS1D47BFZFCV2OLQYU0RNCCDIMRWYIL7A4OWVNJ3U0YV6S0K3TFOND49ZXQ4FFSNVCNOPMOPECZMWMMQ7CLI2YBUCA209IGPM9JBRC415TKGDSYQIG26KC363FUAPLFQUTF8S8WSVEL2O9PWZ4V3JAHEXTXHKD0F9UDCROTU6P6JOZ9JJPXK10L2AJ26EL4UV723EW3V1J73UUK36K11D2056UOIB9T9HJ9S67NOSVU25ZDT0N4IQW599047IIIHQDG2R96NE2DLLMQ3H9HNR8VMTTDVF14ZU4SQ9W8I964KOT4DBXTJ3N6OBGILFQYCU84YE4DZVWDVNDO6XKW1ELGROM42MR1CZNYK7Y8BUX8VGJPOC9R6IYJTGBWD72LPQTGQGHQFY4X4SQBYLYUDYCIN9BDOKSQ3XHWQS6Y4QWWDLDKVWEKT2F533MIZCIUHQ3TV6YKOUER5MF4XQ5UAPTEHNE7NN51Z2HYTBT3UX2P38TSY36FZ3KBKDRVLSBEBYM4MPGYJ5LGLJ354V0TEWPL4P00R7WVS1KLU8QCQNN374PMK2A5NV1E0H9COSBKRUWRBH3K993U1B9QBF7K1E0PU0HKADRD0UJLGIKB9D1GCHWHFPM88QZRE6BB85GQRUY9RNRYVMTCWIJMHLYPWS2</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025164</td></tr><tr><td>53</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>XAX94P80E3CFO46Q88C4JKQZ6VW1Q05PU0GWOEKF6T5APVB832UP93MQB3RDBAKP1I9C60I4L2IAMXGDQ1ECZ9HMFUVOK7GQSOVQ9989F2HFP89XP03O2A1Z67FXMH6P22GCE07V9RWRQ89DXZZZPLKN4VP1652ZEGN2QEQ89C0TG3AM0JTG7TEJ6A450XOAUYEUZ87CZKYHNU6JY5DI5GW4RA3TAPZ48I5Y4G9DRGLBDWKC08BAU4GRYI4X7YCK4SK8MLZNFGGJZVDTY6GLQKT3553YBKRWDV3AIHR7K8IBPFP4OX8VI1D4NLWRFKILOW5KJJGQWBUFC7MGXCVEAC9WE1LN6MS1FGE3931T3U12VI3K8R65AS0A1HSA3BPNB3VELBJZUWZDM3SCI8ZB0V1GD9HMRFM33KJ8SU2OOP9HLIDWHVN49JXQYCL1STLNJ4FWZE1KDMT11K53KLGZ4PXYJXNWHTANR6KNI21T8XN2G7XE9ZEP68IZ9XUCIEITBXTNBVPJH6KIO0CES8VQ1LA7CD6FK9YL9SFHRQFK1AJSJQDDCYG1ILIHXRKKJMEWD15VK664F5UVVI6XYEE706YVSCA33BCSWZQFZMY11C6FQT9Z5Q5CMWQ88Z6BSLVLW6E4RPDHDCR1LL5N4BP3H5PRWXT45O06S603YS5D4KXCBBGI7BZS1UDXVQDSPUB52JMA23Y2CR4CLR1KVBDOK8C3Q40TPU6GRV0P3T3P4LQTX87L4D19UJ3ZW27B133C2DTR1GZXDDVVBWKSUHKUKIQORBG7HVCD4G0092SS1NKEW377UC99RU21US4165GHXKBIPGRT48SA4LKK91RRWTPCLLEM24FFT3I6B9NHUU534H43USMRCTAFNU8ZID8L4H7ABVDJI2KZO8VU8XO16CLVNHOUP7LENTNCB91PPP24D5YD1PU3ETRLEA9PAXY22MJLCLRWUAXBFCTNBC2BU835</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025129</td></tr><tr><td>54</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>Y5NCTZANNINC07V9SACM4F2MEOXBSW9K3VOVY37LDCQJBLBX85ZJG4ATTFURWG2NWW28FXATS68I5BBUO5XVWFN6XXRLBX8HL6FG6COMD0PBXZXDOLKBZIAM3AGAYM0QLXQVNJ1OW6DXNTC9XO3FUST13WULIMNSE5K59AUPO2A5G6DDMVWL209SJQ07E6FXDYUJUHAVYA8ZKXW1FER54GZX0PO56YMMIGKO6T2MLUYUXZWMAXMO6I9V3448ERGQES2Z8OB7S4VU4667OYGO9KHU446D68TLUL8NFU92Q2RXMJXJGT1X5T01LREECSOF4KUSWVFXXYXYUVYGDESE6XDUXE5VK4DORRZJ1BSBT1Y22DNU9Q8IEOF09KWQX2HOW2MBZQ8AL0UL007RDYDV4QOV7HVLHVWK1IWUFDBG5QOA6V1VOW6QIH88B5KN4KOBHSO9NYH6B8GEP7IO28X9ZW4FHJ9VLXSRBF2RVCZ7WT40915Q28L6DJSKYMN7RXKDK0XG5QH9W3SUMKAN2M2C8BB1IDIV81TSTECHGVZ4S9QWK2KVX28H81AKSW3V6TSPC2ZHKIRVFE1UNJCR6W4UHEU09F9FTIVB8JFASOCACIJ2OM11BSA097HVB2I7W17IDWVDAUB7J2CKCNU7OTMZZJNB3HKRMNDP3KTSFJS4PR4S8DGVKUB187Z3V2513U87ZMFZGJOV7DAJZ8QT1MOC3UL8ILZCEILXROUR8BH4OSSRTXGG7BFJCNXJ4OYSI7XS0RGLJMKAWGT58CSO4MSZZOZ5FPOS9JUD9Y39BW7U5WPSDL8D9JNA5K6X7G4E6C5ACQ99E0Q0ZWD1QG3IKATZV17IRUXDMZ5EY3PS3G8MPM1DOCXJ7YY1JKN6IPDW3MNELK34AGSW05MIWTV5Q9M41LJDSXCBDVOTFJPEH6ND95RCJRVDKJF0DU6SP9329A3YNOFXP7DRLEBLD0ZIRUR1NL2Z</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025343</td></tr><tr><td>55</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>YUJQADMWD8IK2SD8HRYJXZCTDUP6W7LNSOIGHJIYTAHPHML53KFCA4M06LPN3MU5PEOEXGL6GD8NIDDSQBSZPYFJVVBA5ZJLSYYZSNPDK5BSMIGZYKW5EFOWE6UJM3BUQFS5OJKMCK28FFS7HN3BUUNNYDGPACBVLVY9455H83UMB27XU95CV0VSRO6T4DPJ1EW0ITDSX7B7ED2PCJXQG3RCSRA7F3I1PB23DY8G8F6T0KZJPBR0R3MTCANDOSCXCY09GOKW3N73QJL1GCE9PF3JNG01ADHUSTH4Z9LJKFZVBOI0S5B0BTFDVBFHTGMUOBWZ2ZAEOUNDKHFZOCBZJ507BIJLIPW499D4IBPWPKRWIRK8A3O2269IG378EAKN9JD9J8T6SEBWKCG5ISG4ZWYNVM3VQXDT9I94ROLCCBIU507PFOLDE148LWYLOGQRTBUA0IXPPXE4X7ELNQANATDCZB0EDJCOK60J5PVUFU1680UIFPX0HG6KD5F7O8EHK46APPMC4TGXENJ4TVC7Y6P6KAXAEG7J76E2FB7J3BE0M4J4OP1OAVCXCTE3WURNJNHQOPPNL620BHAHOFLFU6ZH9KLNBXJMS512A73AUES7TG3B3NJWE97IV0GPDT916GFTT1X2E1VA1S8Q5CQTZCGZEDDAFGAK8GEDMK7BL9EK1AQAF15NBIN7P5TV3GE3H8YMHBHYC76NAD1Q2EJOIKHMHCSH4NVTIH52AO8GMLXHRG29L619ZVWY52DHY2FAEHOQG18EFURE47RNLCZNVREUNDO9QQCVGX75AML2P10JMOPLO9I37NDAAHUZDE9UAJNOLDFM6F5AFZXR73BINT161NC0K8CRSMQT8EVX0Y0W54D7YHU9AXI4AT0ZF3297VAKDR77NFJLXRSWNTWS9V7OQQFJCD1ADQIS7UG6P1O59BLTMVV21ZJFP11NTAJQGQ766CXC84FH1IFBC83TEFDT</code></td><td>EMVYES or EMVNOT</td><td>2</td><td>TC-025384, TC-025390</td></tr><tr><td>56</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>Z4BQI7JUPLEWB5HLC0UO62N8O65FDSPGI3NSMLUBQLHKZPTMX1M7UBNJK72RZB839JPAWWTN8EMXHQ5XV9PAF195TS9MG877LF1F2MTZA0I6P3USS1LWXLIPJFBY9A4UYDMG67Z1AH78RAY6H3NU9Z423W1MZ63RA6E74DVZL6LKT2THKMA4RHENLDTOMR9MXJ9FVESKJRSTNGV8X5MS8N9FX3I146L4QRQ58V8S3X2OG6LJNK6OXH9AC706NY0PYIHDMI0X0FRARJEMDJEKXTCCSJ1887F5U3GRQR1BK0GZ4Y8NNMW3DOULHCSIF28UANG3X2A19R8DCEJTTCPJU5DV10K40J175IYHBG034ZMNMG323X49K5LLKDCK2F5PS42O49OVB9790MGLB4O952QD74GLELCX9PEAHUNI863JQ303RQZF3AGK2OTITZTQEXGJ2ZR6JQFHKBMRC4B39A6HMRT2NLGQK2KSM6924D9OH0UC9QQ14PZVECPAKXA8TWVIZG4W6GEKNAOIQ7THRHG95EDFV6F1MMDYXJCU5ILDZIEY171UUUV2XZ3SH3D0JAAMW2BFR7BPJLOE3GHNYWOMZG9D56F72IZPNDVT8GUPN2ZN0ZB8IS7IBIESLC47G42CQ4GMSZZ7FVEWO3E4T0K7UD1AOKJB53RJ5F145TI5J4VL3UWMD3QDMVFI2GC2YBGVFUQFR068OHANQRSESSTB7CEWXGEK4CY1LN3RQNOQN7NGL1UZ6P4E9XRMILV8Z0GJISK568QX7SDN1Z3RJV50BATFLFB9TXHRKUASDVRA8RZJUA7ONL5ECPABCJFTK482D4THX70P7WD7WQIHYTJV6820UC6V3OLESRXLEBUHJNQW3LIT94TXX6PZZVPOALJHT42TG6AZUQHVGMAK6GDYB9PHXIR6B5PXXTW5IA35HU6UKA1D81K1QDGE0FN58HBY7GO9U7OZL7GHRWZ8Y7JF</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025018</td></tr><tr><td>57</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>ZRBW7RPKTHHONUSC8PQBX7SVI75VWVV9RKW4F6LDX915YU6RK4PWRRIVW30XPKTYWVRZZX7K9ZO0F5XYF2OFRX4AGCPNMCL3YKT6UX6FYGI0Y7SYFNI7P9RH01HIBQJ5CXK5K10S92WULCP46CGU82NAXPW8H8LOC6HE1ZNJRJFUKS6HSV91BQDK35YXBHDEF5O757HBLX35BTF5GAJICZN1OSYFNQRXBBQN1K9PPG4F2VCRNKJAFBPY11MBNPLI15AHZJYTBWFH2CO8L8BZLQKUSEPRRDUNDPHRUNDVZNLXSQ7S1VY4N7QMXJL4JC11IQI7HUKAGCLA1WAUR40RQ26RG9ES79I2KWC91PAR11XJQDCHZFYUZHDWWA2SNCQWZK5V0N4V9DC3AVZSBARRNA6F3KG5M90MHA2O5M2O2F7ANKT0NEY0F0ORGI9Q5J0E6GZXBG5NZW0BEEEFC9EA6W9LWB59K55KTVTIWCP6WQ01CSBDAJI4YN7ZVA0ALKW2SZ1Q01IF4QPIRI5F53Y75SXQ4Y7TYJTF3FCNK327IPJC5ENVQGSD77QB7ZD6QVO5Z7KE9SKDAID8IEVLI6525GFNAA3ESO0K83BU7B7DJGAYXPYP8DLVUGBAVXE55O52OQBEXLHML4AMGLXC9S3XM6SU4X996O0BLOJ9C2RXFRLE2VULBCLUH0QV0AUE0AC2XHL9EVQXLHBSKCU2TL34Q3DXP2XCNEA1A6PU02ZLED5X7RL9WHUGCMA5OMQ545C02DO2YDMTKPOFTK7I1PFERUPESM81P2FV2O2KJ801SC95N3028E27L2JSIAOR8O6SB8BOBBBIQPDLE9DAXL6O85DV7W2Q28XOA22OYI3GHEUUBYBXQO7Y1IUU5YWUBXIDB4KEULWGJWKDYIZZ4WKFS52J4TZV1KH8P7763KDFL7Z9X22NJYU9CFK5QICNMAUP0MN62SIC0835X2HB6TZJYALS</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025014 (step 3)</td></tr><tr><td>58</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation</code></td><td><code>ZUAX8MB08PU3T6J84HEPC96NI30ETCDJG56WSNN0RAIFH300UWF5FELZYCVSFZ17B83BAFW35X93CFXOAJT6KC092G9NSJHXAY8UK0N5FYZPYW4FSGWCT8R40LRRH0PWSX2VDYSW978SCY8J0NNAXYDKJYNAW2LWLHV4PR0N34TYN0XTWF1P4VH5XTP0QL22IAGFD20LM5IYUZMXSYRSZEN4BLYSFJ4GWAGDR88A4410WSZJ6ZTOA7TM2T5DL0AFVWIJQ4S5CQXZ0RGO0EE72ONSUXHH1IFSH0E0RA6LQY2C5QJYJPLFDR684RLO15Y7LELGET8S840BVJVI9E44KZMDS3KV1LAQ30S04VX461NTEGDCBGGLTARZ56BV48SHN0V7I4V1IKX27GIGIQ4M4G2511SXZTYXQIOXVVLWVC3DY6OP41745Y6ULIM5M6A677KH5GOGO4TE5MPBFH04J6HLALVPM1E7LW4EXE5P41G9LGSXCION5Q9VXHLM70AAFEOJO5CIC28MAO05PK6PPMT7VJBEA9KNK75G1DBPMOHI6R0AZ4GKPXBWAF4JWQDWKW0L7R0JZOWDN6YA4SZ6YL7HI3FRT23BZAX0LQJWLVU4C3P08QHC3SEI6A2AOV483DQ93NHSN8ZA23C3G8F0PGE1XJFZMYRIP57GF1BCI7JJZ85CIOHZ5M7796Z0GXRTD5U1LIJC6S6XZX5NO1NKBQ8NJZ4ZPXCS07HKIOPFQP2JAASPRXEPHDXAKP1LYWRZC5YAI8IFW9NC0A5NC2VEYW5ODT33MVQN939M0OJNNAU3H21H3D7B3NXZ8KGZMFFRCT1ZKGE2UUXZZPGZXS1MAK7L1P2H5JUV6USXS37SZA6NO1U2G51REYZAE6GW3FPJBOMA62EZZGFR8IO8QAAVIP1O8Q80N9I457RDH4W6XIQWKPDGOFYYLNQNQ8HKFBQK8WZLHQYVK3PPHG5HG8RCANUC</code></td><td>EMVYES or EMVNOT</td><td>1</td><td>TC-025027</td></tr></tbody></table>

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

**96 test cases · 100 test data files** (82 positive / 14 negative)<br>**DEV status of these test cases:** `pending_sme` 96 · `needs_client_input` 96 · `requires_review` 87<br>**Example:** **TC-025009**<br>**Test case IDs:** TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025135, TC-025137..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174, TC-025342..TC-025346, TC-025348..TC-025353, TC-025380..TC-025385, TC-025387, TC-025389..TC-025390<br>

<details><summary>All 96 test cases (ID - name)</summary>

• **TC-025009** (BR94_TS1_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-025012 (BR94_TS1_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025013 (BR94_TS1_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025014 (BR94_TS1_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025015 (BR94_TS1_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025016 (BR94_TS1_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025017 (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025018 (BR94_TS1_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025019 (BR94_TS1_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025020 (BR94_TS1_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025023 (BR94_TS2_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-025025 (BR94_TS2_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025026 (BR94_TS2_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025027 (BR94_TS2_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025028 (BR94_TS2_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025029 (BR94_TS2_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025031 (BR94_TS2_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025032 (BR94_TS2_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025033 (BR94_TS2_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025094 (BR94_TS8_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-025096 (BR94_TS8_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-025097 (BR94_TS8_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025098 (BR94_TS8_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025099 (BR94_TS8_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Customer Name → approved<br>• TC-025101 (BR94_TS8_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025102 (BR94_TS8_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Cardholder Language → approved<br>• TC-025107 (BR94_TS8_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-025108 (BR94_TS8_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025109 (BR94_TS8_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025110 (BR94_TS8_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = online_pin → approved<br>• TC-025111 (BR94_TS8_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (final-amount transaction with the table sent) → issuer_decides<br>• TC-025112 (BR94_TS8_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025116 (BR94_TS8_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-025117 (BR94_TS8_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-025118 (BR94_TS8_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025119 (BR94_TS8_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025120 (BR94_TS8_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025121 (BR94_TS8_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025122 (BR94_TS8_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025123 (BR94_TS8_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025124 (BR94_TS8_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025125 (BR94_TS8_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025126 (BR94_TS8_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025127 (BR94_TS8_TC26) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025129 (BR94_TS8_TC27) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025131 (BR94_TS8_TC28) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025133 (BR94_TS8_TC29) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025134 (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025135 (BR94_TS8_TC31) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-025137 (BR94_TS8_TC33) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-025138 (BR94_TS8_TC34) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-025139 (BR94_TS9_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-025141 (BR94_TS9_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-025142 (BR94_TS9_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025143 (BR94_TS9_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025144 (BR94_TS9_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Customer Name → approved<br>• TC-025146 (BR94_TS9_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025147 (BR94_TS9_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Cardholder Language → approved<br>• TC-025152 (BR94_TS9_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025153 (BR94_TS9_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025154 (BR94_TS9_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = online_pin → approved<br>• TC-025155 (BR94_TS9_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025159 (BR94_TS9_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025160 (BR94_TS9_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025161 (BR94_TS9_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025162 (BR94_TS9_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025163 (BR94_TS9_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025164 (BR94_TS9_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025165 (BR94_TS9_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025166 (BR94_TS9_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025167 (BR94_TS9_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025168 (BR94_TS9_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025170 (BR94_TS9_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025172 (BR94_TS9_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025174 (BR94_TS9_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025342 (BR94_TS15_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-025343 (BR94_TS15_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025344 (BR94_TS15_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025345 (BR94_TS15_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025346 (BR94_TS15_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025348 (BR94_TS15_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-025349 (BR94_TS16_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-025350 (BR94_TS16_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025351 (BR94_TS16_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025352 (BR94_TS16_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025353 (BR94_TS16_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025380 (BR94_TS9_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Product Code contains a character outside its character type (N) → declined<br>• TC-025381 (BR94_TS8_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only Product Code one byte over its documented maximum length (3) → declined<br>• TC-025382 (BR94_TS15_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined<br>• TC-025383 (BR94_TS93_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Driver/Identification Number contains a character outside its character type (N) → declined<br>• TC-025384 (BR94_TS92_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Driver/Identification Number one byte over its documented maximum length (10) → declined<br>• TC-025385 (BR94_TS106_TC1) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined<br>• TC-025387 (BR94_TS2_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined<br>• TC-025389 (BR94_TS15_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined<br>• TC-025390 (BR94_TS92_TC2) - BUYPASS ATL105 Voyager Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-010` · Medium

</td>
<td align="left" valign="top">

**If EMV Chip Data contains tag 5F34, EMV Card Sequence Number equals its value as three digits; if tag 5F34 is absent, EMV Card Sequence Number is three spaces.**<br><br>**Why this is a defect:** 2026-5 says the field carries the card sequence number supplied by the EMV chip card, is required when the card includes it in the EMV data, and is sent as three spaces when tag 5F34 is not provided.<br><br>**Effect:** A card sequence number that disagrees with the chip data describes a different card, so the request is internally inconsistent.<br><br>**Fix:** Copy the tag 5F34 value into EMV Card Sequence Number as three digits, or send three spaces when the chip data has no tag 5F34.<br><br>**Review:** ❌ confirmed - EMV Card Sequence Number is populated although tag 5F34 is absent from the chip data; Element 188 (p.477) requires spaces when 5F34 is not provided.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "Identifies the card sequence number supplied by the EMV chip card." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "For transactions containing ICC Data, the Card Sequence Number is required when the card product includes the Card Sequence Number in the EMV data." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "Note: If EMV Tag 5F34 is not provided by the card, send three spaces" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
<td align="left" valign="top">

**Worked example - TC-025009** (BR94_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "801689319221133780421296",
      "CardDiscretionaryBlockData": "082266676442999608547718961340489870511124626928309",
      "EncryptedPINBlockData": "ED255128A015D677A5A6BC1E29342F1CC2CB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250091",
      "ApprovalNumber": "RB51C5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4407918630",
      "JobNumber": "5085317237",
      "DriverIdentificationNumber": "0076647387",
      "FleetEmployeeNumber": "0630813595",
      "License": "3820823143",
      "JobID": "074207575785",
      "Department": "276313572971",
      "CustomerData": "290611596410",
      "UserID": "103444230976",
      "VehicleID": "14196971",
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
      "EMVAdditionalInformation": "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVCardSequenceNumber**<br>• **Actual** = `025` ❌<br>• **Expected** =     ✅<br>• **Corrected value** = `   `<br>• **Note**: tag 5F34 not in EMV Chip Data<br><br>**Check by hand:** [TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVCardSequenceNumber` → [PDF p.477](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 100 occurrences of D-EMV-010 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/EMV Request Data Segment/EMVCardSequenceNumber</code></td><td><code>025</code></td><td>   </td><td>100</td><td>TC-025009, TC-025012, TC-025013, TC-025014, TC-025014 (step 3), TC-025015, TC-025016, TC-025017, TC-025018, TC-025019, TC-025020, TC-025023, TC-025025, TC-025026, TC-025027, TC-025027 (step 3), TC-025028, TC-025029, TC-025030, TC-025031, TC-025032, TC-025033, TC-025094, TC-025096, TC-025097, TC-025098, TC-025099, TC-025101, TC-025102, TC-025107, TC-025108, TC-025109, TC-025110, TC-025111, TC-025112, TC-025116, TC-025117, TC-025118, TC-025119, TC-025120, TC-025121, TC-025122, TC-025123, TC-025123 (step 2), TC-025124, TC-025125, TC-025126, TC-025127, TC-025129, TC-025131, TC-025133, TC-025134, TC-025135, TC-025137, TC-025138, TC-025139, TC-025141, TC-025142, TC-025143, TC-025144, TC-025146, TC-025147, TC-025152, TC-025153, TC-025154, TC-025155, TC-025159, TC-025160, TC-025161, TC-025162, TC-025163, TC-025164, TC-025164 (step 2), TC-025165, TC-025166, TC-025167, TC-025168, TC-025170, TC-025172, TC-025174, TC-025342, TC-025343, TC-025344, TC-025345, TC-025346, TC-025348, TC-025349, TC-025350, TC-025351, TC-025352, TC-025353, TC-025380, TC-025381, TC-025382, TC-025383, TC-025384, TC-025385, TC-025387, TC-025389, TC-025390</td></tr></tbody></table>

</details>

---

## Defect 18: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-025101**<br>**Test case IDs:** TC-025101, TC-025146, TC-025182, TC-025215, TC-025248, TC-025282, TC-025315<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-025101** (BR94_TS8_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025146 (BR94_TS9_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025182 (BR94_TS10_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-025215 (BR94_TS11_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025248 (BR94_TS12_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025282 (BR94_TS13_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025315 (BR94_TS14_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=583>)

</td>
<td align="left" valign="top">

**Worked example - TC-025101** (BR94_TS8_TC7) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-025101.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025101.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "747422857411662396464029",
      "CardDiscretionaryBlockData": "145755172025608931681337051160693382836916357908774",
      "EncryptedPINBlockData": "CE3EC868B791D7A0D61A1F1995E0CA19E90C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "251011",
      "ApprovalNumber": "910ESI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2136157715",
      "JobNumber": "0605638695",
      "DriverIdentificationNumber": "0314226664",
      "FleetEmployeeNumber": "5504699764",
      "License": "7056484782",
      "JobID": "929946629220",
      "Department": "694229721138",
      "CustomerData": "817277172711",
      "UserID": "928018998830",
      "VehicleID": "58541628",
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
          "VariableInformation": "62719432"  // ❌ ACTUAL "62719432" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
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
      "EMVAdditionalInformation": "LO1Z5PPBHAO0B402FF8XB5HW628LTYQSLQX3GYGCBTW1GNKVC2R32ZXZ7E2LIYOIP0F09RUBIVXRGINHEPHU1ZS7GT26JGOUDE7TVDOR961ZLJPA7U5TA3Q6R6541X0RBX66RIRMYD9MTQUITPD356VZ583YM345157QKNZD25V7XK2T6D5OKI28N6OQPVFJ0YUI9NTK2I1064LC0OGDBIS2Z5RATJD3J20OE2XBNPHXUSGEZZHHIZBJRYVJEOEXTT7MUT48RPHRVVPPV85D9OJBUVJA4OBSMIPHFL9PP4ZRP0XOFQZQJBQTO3ZSZBG97WY1ZNV8B98CVOLWNK304ZM1DEGF7FCYK0JVXY2RY57TMKR69E2WD1T100BY5KLCEQUTVMHIVIYSO02NFGR1PJX0RP1WFK1XAF6T6WY5TNHROWSWFKVTB7W73Z035GUE2MOQVKYAL4ZHYSGJS6JPSYCH1P7PUX2YHCT5PGGKL9DG72EXTXR6NP9XUALTF3FI28SGAD0BLBHSL2MA2JSBKW36A0Q254NTAATFDXAT44CFJDLG2UYU5RTR7FSGKU829WFW77KR7A9F9RCE1VKNP5POJC13CPWD5L4PGQZ402CS5DZJDQ6TLLUYF9HTZ4AVB1GUDRALL9QAFH1YTEWENWFIJFVN7Z7HT3M7W4XQAM7I1S5U15AGYAKOFIBXK7CP3RHROHU14PJZK7J4EVMZ753VYCTDRYIBYXZMF1SGABEOZYBVP71T7OBPD6KZJ99MBURB6ABN8RA137N2MVGOFFO73BG3UXA39W96C7ZZG6UDHJPV2DZS8WFGOVD9K83ESJUBBNGKMSAMCWVV1EE2VKTIC8E4VR0Z6CA5A596U6A2LFBV0NXPMSAT58UD9DP5R1FYNNRHLBAGQF1Z4K0QGOYKFZ9V9M8UG6NKOTISC9PAME0F1P1371JP2YUDOIN01DFUV2FTAP315R76Y2130SYX"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `62719432` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '62719432' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-025101.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025101.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.582](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-034 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>62719432</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-025101</td></tr><tr><td>2</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>86679603</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-025146</td></tr><tr><td>3</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>38138831</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-025248</td></tr><tr><td>4</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>72669194</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-025315</td></tr><tr><td>5</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>76727895</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-025282</td></tr><tr><td>6</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>77384631</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-025182</td></tr><tr><td>7</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>80138740</code></td><td>valid DDMMCCYY date</td><td>1</td><td>TC-025215</td></tr></tbody></table>

</details>

---

## Defect 19: Universal Unique Identifier (Table 029) sent on a transaction that never received one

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-025131**<br>**Test case IDs:** TC-025131, TC-025172, TC-025205, TC-025238, TC-025272, TC-025305, TC-025339<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-025131** (BR94_TS8_TC28) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025172 (BR94_TS9_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025205 (BR94_TS10_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025238 (BR94_TS11_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025272 (BR94_TS12_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025305 (BR94_TS13_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025339 (BR94_TS14_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
<td align="left" valign="top">

**Worked example - TC-025131** (BR94_TS8_TC28) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-025131.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025131.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "747422857411662396464029",
      "CardDiscretionaryBlockData": "145755172025608931681337051160693382836916357908774",
      "EncryptedPINBlockData": "CE3EC868B791D7A0D61A1F1995E0CA19E90C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "251311",
      "ApprovalNumber": "910ESI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2136157715",
      "JobNumber": "0605638695",
      "DriverIdentificationNumber": "0314226664",
      "FleetEmployeeNumber": "5504699764",
      "License": "7056484782",
      "JobID": "929946629220",
      "Department": "694229721138",
      "CustomerData": "817277172711",
      "UserID": "928018998830",
      "VehicleID": "58541628",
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
      "EMVAdditionalInformation": "LO1Z5PPBHAO0B402FF8XB5HW628LTYQSLQX3GYGCBTW1GNKVC2R32ZXZ7E2LIYOIP0F09RUBIVXRGINHEPHU1ZS7GT26JGOUDE7TVDOR961ZLJPA7U5TA3Q6R6541X0RBX66RIRMYD9MTQUITPD356VZ583YM345157QKNZD25V7XK2T6D5OKI28N6OQPVFJ0YUI9NTK2I1064LC0OGDBIS2Z5RATJD3J20OE2XBNPHXUSGEZZHHIZBJRYVJEOEXTT7MUT48RPHRVVPPV85D9OJBUVJA4OBSMIPHFL9PP4ZRP0XOFQZQJBQTO3ZSZBG97WY1ZNV8B98CVOLWNK304ZM1DEGF7FCYK0JVXY2RY57TMKR69E2WD1T100BY5KLCEQUTVMHIVIYSO02NFGR1PJX0RP1WFK1XAF6T6WY5TNHROWSWFKVTB7W73Z035GUE2MOQVKYAL4ZHYSGJS6JPSYCH1P7PUX2YHCT5PGGKL9DG72EXTXR6NP9XUALTF3FI28SGAD0BLBHSL2MA2JSBKW36A0Q254NTAATFDXAT44CFJDLG2UYU5RTR7FSGKU829WFW77KR7A9F9RCE1VKNP5POJC13CPWD5L4PGQZ402CS5DZJDQ6TLLUYF9HTZ4AVB1GUDRALL9QAFH1YTEWENWFIJFVN7Z7HT3M7W4XQAM7I1S5U15AGYAKOFIBXK7CP3RHROHU14PJZK7J4EVMZ753VYCTDRYIBYXZMF1SGABEOZYBVP71T7OBPD6KZJ99MBURB6ABN8RA137N2MVGOFFO73BG3UXA39W96C7ZZG6UDHJPV2DZS8WFGOVD9K83ESJUBBNGKMSAMCWVV1EE2VKTIC8E4VR0Z6CA5A596U6A2LFBV0NXPMSAT58UD9DP5R1FYNNRHLBAGQF1Z4K0QGOYKFZ9V9M8UG6NKOTISC9PAME0F1P1371JP2YUDOIN01DFUV2FTAP315R76Y2130SYX"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-025131.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025131.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.567](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-054 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>2</td><td>TC-025131, TC-025172</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG</code></td><td>no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)</td><td>5</td><td>TC-025205, TC-025238, TC-025272, TC-025305, TC-025339</td></tr></tbody></table>

</details>

---

## Defect 20: Partial Approval Indicator in Table 009 contradicts Element 121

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

**7 test cases · 7 test data files** (7 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 7 · `needs_client_input` 7 · `requires_review` 7<br>**Example:** **TC-025097**<br>**Test case IDs:** TC-025097, TC-025142, TC-025178, TC-025211, TC-025244, TC-025278, TC-025311<br>

<details><summary>All 7 test cases (ID - name)</summary>

• **TC-025097** (BR94_TS8_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025142 (BR94_TS9_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025178 (BR94_TS10_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025211 (BR94_TS11_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025244 (BR94_TS12_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025278 (BR94_TS13_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025311 (BR94_TS14_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Partial Approval Indicator Information → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=440>)

</td>
<td align="left" valign="top">

**Worked example - TC-025097** (BR94_TS8_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-025097.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025097.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "747422857411662396464029",
      "CardDiscretionaryBlockData": "145755172025608931681337051160693382836916357908774",
      "EncryptedPINBlockData": "CE3EC868B791D7A0D61A1F1995E0CA19E90C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250971",
      "ApprovalNumber": "910ESI",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2136157715",
      "JobNumber": "0605638695",
      "DriverIdentificationNumber": "0314226664",
      "FleetEmployeeNumber": "5504699764",
      "License": "7056484782",
      "JobID": "929946629220",
      "Department": "694229721138",
      "CustomerData": "817277172711",
      "UserID": "928018998830",
      "VehicleID": "58541628",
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
      "EMVAdditionalInformation": "LO1Z5PPBHAO0B402FF8XB5HW628LTYQSLQX3GYGCBTW1GNKVC2R32ZXZ7E2LIYOIP0F09RUBIVXRGINHEPHU1ZS7GT26JGOUDE7TVDOR961ZLJPA7U5TA3Q6R6541X0RBX66RIRMYD9MTQUITPD356VZ583YM345157QKNZD25V7XK2T6D5OKI28N6OQPVFJ0YUI9NTK2I1064LC0OGDBIS2Z5RATJD3J20OE2XBNPHXUSGEZZHHIZBJRYVJEOEXTT7MUT48RPHRVVPPV85D9OJBUVJA4OBSMIPHFL9PP4ZRP0XOFQZQJBQTO3ZSZBG97WY1ZNV8B98CVOLWNK304ZM1DEGF7FCYK0JVXY2RY57TMKR69E2WD1T100BY5KLCEQUTVMHIVIYSO02NFGR1PJX0RP1WFK1XAF6T6WY5TNHROWSWFKVTB7W73Z035GUE2MOQVKYAL4ZHYSGJS6JPSYCH1P7PUX2YHCT5PGGKL9DG72EXTXR6NP9XUALTF3FI28SGAD0BLBHSL2MA2JSBKW36A0Q254NTAATFDXAT44CFJDLG2UYU5RTR7FSGKU829WFW77KR7A9F9RCE1VKNP5POJC13CPWD5L4PGQZ402CS5DZJDQ6TLLUYF9HTZ4AVB1GUDRALL9QAFH1YTEWENWFIJFVN7Z7HT3M7W4XQAM7I1S5U15AGYAKOFIBXK7CP3RHROHU14PJZK7J4EVMZ753VYCTDRYIBYXZMF1SGABEOZYBVP71T7OBPD6KZJ99MBURB6ABN8RA137N2MVGOFFO73BG3UXA39W96C7ZZG6UDHJPV2DZS8WFGOVD9K83ESJUBBNGKMSAMCWVV1EE2VKTIC8E4VR0Z6CA5A596U6A2LFBV0NXPMSAT58UD9DP5R1FYNNRHLBAGQF1Z4K0QGOYKFZ9V9M8UG6NKOTISC9PAME0F1P1371JP2YUDOIN01DFUV2FTAP315R76Y2130SYX"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-025097.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025097.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.557](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 7 occurrences of D-VI-057 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>2</td><td>TC-025097, TC-025142</td></tr><tr><td>2</td><td><code>/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/2/VariableInformation</code></td><td><code>0</code></td><td>1 - the value of Element 121 in Segment 100</td><td>5</td><td>TC-025178, TC-025211, TC-025244, TC-025278, TC-025311</td></tr></tbody></table>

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

**1 test cases · 1 test data files** (1 positive / 0 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-025327**<br>**Test case IDs:** TC-025327<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-025327** (BR94_TS14_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)

</details>

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=483>)

</td>
<td align="left" valign="top">

**Worked example - TC-025327** (BR94_TS14_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MOBILE; step 1 auth_only (Transaction Type 3, entry mode 82) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-025327.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025327.json>))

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
        "TransactionType": "3",
        "CardType": "060"
      },
      "AccountNumber": "518162154547736013336123",
      "CardDiscretionaryBlockData": "049259510019875095704301383243576477351602707185616",
      "EncryptedPINBlockData": "1B6A056F06EF69E8F99571092281B05AD05E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "253271",
      "ApprovalNumber": "DA0X35",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "1088700360",
      "JobNumber": "2851841043",
      "DriverIdentificationNumber": "6618570694",
      "FleetEmployeeNumber": "2495125350",
      "License": "8486363441",
      "JobID": "664289978258",
      "Department": "896863169727",
      "CustomerData": "907845919677",
      "UserID": "753960659281",
      "VehicleID": "69634730",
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
      "TokenPANSuffix": "6223",  // ❌ ACTUAL "6223" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `6223` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-025327.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025327.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-PRS-006 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix</code></td><td><code>6223</code></td><td>(empty) - the authorizer returns the Token PAN Suffix in the response</td><td>1</td><td>TC-025327</td></tr></tbody></table>

</details>

---

## Defect 22: ATL105 quote not found on the cited 2026-5 page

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

**278 test cases · 0 test data files** (255 positive / 23 negative)<br>**DEV status of these test cases:** `pending_sme` 278 · `needs_client_input` 278 · `requires_review` 278<br>**Example:** **TC-025009**<br>**Test case IDs:** TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059..TC-025060, TC-025063..TC-025072, TC-025074..TC-025083, TC-025085..TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174..TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240..TC-025241, TC-025243..TC-025246, TC-025248..TC-025249, TC-025254..TC-025257, TC-025260..TC-025268, TC-025270..TC-025272, TC-025274..TC-025275, TC-025277..TC-025280, TC-025282..TC-025283, TC-025288..TC-025291, TC-025294..TC-025301, TC-025303..TC-025305, TC-025307..TC-025308, TC-025310..TC-025313, TC-025315..TC-025316, TC-025321..TC-025324, TC-025327..TC-025335, TC-025337..TC-025339, TC-025341..TC-025346, TC-025348..TC-025353, TC-025355..TC-025358, TC-025360..TC-025379, TC-025388<br>

<details><summary>All 278 test cases (ID - name)</summary>

• **TC-025009** (BR94_TS1_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)<br>• TC-025012 (BR94_TS1_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025013 (BR94_TS1_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025014 (BR94_TS1_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025015 (BR94_TS1_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025016 (BR94_TS1_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025017 (BR94_TS1_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025018 (BR94_TS1_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025019 (BR94_TS1_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025020 (BR94_TS1_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025023 (BR94_TS2_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm)<br>• TC-025025 (BR94_TS2_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved<br>• TC-025026 (BR94_TS2_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved<br>• TC-025027 (BR94_TS2_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025028 (BR94_TS2_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025029 (BR94_TS2_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025030 (BR94_TS2_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025031 (BR94_TS2_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025032 (BR94_TS2_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025033 (BR94_TS2_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with offline pin → approved (to confirm)<br>• TC-025036 (BR94_TS3_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)<br>• TC-025039 (BR94_TS3_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved<br>• TC-025040 (BR94_TS3_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved<br>• TC-025041 (BR94_TS3_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved<br>• TC-025042 (BR94_TS3_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved<br>• TC-025043 (BR94_TS3_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides<br>• TC-025044 (BR94_TS3_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025045 (BR94_TS3_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved<br>• TC-025046 (BR94_TS3_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025048 (BR94_TS4_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025050 (BR94_TS4_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025051 (BR94_TS4_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025052 (BR94_TS4_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025053 (BR94_TS4_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025054 (BR94_TS4_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025055 (BR94_TS4_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025056 (BR94_TS4_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025057 (BR94_TS4_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025059 (BR94_TS4_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025060 (BR94_TS5_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025063 (BR94_TS5_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025064 (BR94_TS5_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025065 (BR94_TS5_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025066 (BR94_TS5_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025067 (BR94_TS5_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025068 (BR94_TS5_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025069 (BR94_TS5_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025070 (BR94_TS5_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025071 (BR94_TS5_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025072 (BR94_TS6_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025074 (BR94_TS6_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025075 (BR94_TS6_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025076 (BR94_TS6_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025077 (BR94_TS6_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025078 (BR94_TS6_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025079 (BR94_TS6_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025080 (BR94_TS6_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025081 (BR94_TS6_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025082 (BR94_TS6_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025083 (BR94_TS7_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm)<br>• TC-025085 (BR94_TS7_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm)<br>• TC-025086 (BR94_TS7_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm)<br>• TC-025087 (BR94_TS7_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm)<br>• TC-025088 (BR94_TS7_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm)<br>• TC-025089 (BR94_TS7_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm)<br>• TC-025090 (BR94_TS7_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025091 (BR94_TS7_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025092 (BR94_TS7_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025093 (BR94_TS7_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025094 (BR94_TS8_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)<br>• TC-025096 (BR94_TS8_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved<br>• TC-025097 (BR94_TS8_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025098 (BR94_TS8_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025099 (BR94_TS8_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Customer Name → approved<br>• TC-025101 (BR94_TS8_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025102 (BR94_TS8_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Cardholder Language → approved<br>• TC-025107 (BR94_TS8_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm)<br>• TC-025108 (BR94_TS8_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025109 (BR94_TS8_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025110 (BR94_TS8_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with cvm = online_pin → approved<br>• TC-025111 (BR94_TS8_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (final-amount transaction with the table sent) → issuer_decides<br>• TC-025112 (BR94_TS8_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025116 (BR94_TS8_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 with the table sent) → approved<br>• TC-025117 (BR94_TS8_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only (terminal state code 00 without the table) → declined (to confirm)<br>• TC-025118 (BR94_TS8_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025119 (BR94_TS8_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025120 (BR94_TS8_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025121 (BR94_TS8_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025122 (BR94_TS8_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1]<br>• TC-025123 (BR94_TS8_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025124 (BR94_TS8_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025125 (BR94_TS8_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2]<br>• TC-025126 (BR94_TS8_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025127 (BR94_TS8_TC26) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025129 (BR94_TS8_TC27) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025131 (BR94_TS8_TC28) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025133 (BR94_TS8_TC29) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025134 (BR94_TS8_TC30) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME<br>• TC-025135 (BR94_TS8_TC31) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME<br>• TC-025136 (BR94_TS8_TC32) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME<br>• TC-025137 (BR94_TS8_TC33) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME<br>• TC-025138 (BR94_TS8_TC34) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME<br>• TC-025139 (BR94_TS9_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm)<br>• TC-025141 (BR94_TS9_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved<br>• TC-025142 (BR94_TS9_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025143 (BR94_TS9_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025144 (BR94_TS9_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Customer Name → approved<br>• TC-025146 (BR94_TS9_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fraud Enhanced Data → approved<br>• TC-025147 (BR94_TS9_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Cardholder Language → approved<br>• TC-025152 (BR94_TS9_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with avs = true → approved (to confirm)<br>• TC-025153 (BR94_TS9_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = offline_pin → approved<br>• TC-025154 (BR94_TS9_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with cvm = online_pin → approved<br>• TC-025155 (BR94_TS9_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved<br>• TC-025159 (BR94_TS9_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved<br>• TC-025160 (BR94_TS9_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025161 (BR94_TS9_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025162 (BR94_TS9_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025163 (BR94_TS9_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1]<br>• TC-025164 (BR94_TS9_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025165 (BR94_TS9_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025166 (BR94_TS9_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2]<br>• TC-025167 (BR94_TS9_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025168 (BR94_TS9_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025170 (BR94_TS9_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025172 (BR94_TS9_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025174 (BR94_TS9_TC25) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with CVV Information (match), result returned → approved<br>• TC-025175 (BR94_TS10_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm)<br>• TC-025177 (BR94_TS10_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved<br>• TC-025178 (BR94_TS10_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved<br>• TC-025179 (BR94_TS10_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved<br>• TC-025180 (BR94_TS10_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved<br>• TC-025182 (BR94_TS10_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved<br>• TC-025183 (BR94_TS10_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved<br>• TC-025188 (BR94_TS10_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm)<br>• TC-025189 (BR94_TS10_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved<br>• TC-025190 (BR94_TS10_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved<br>• TC-025191 (BR94_TS10_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved<br>• TC-025194 (BR94_TS10_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved<br>• TC-025195 (BR94_TS10_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025196 (BR94_TS10_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)<br>• TC-025197 (BR94_TS10_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm)<br>• TC-025198 (BR94_TS10_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm)<br>• TC-025199 (BR94_TS10_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved<br>• TC-025200 (BR94_TS10_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved<br>• TC-025201 (BR94_TS10_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved<br>• TC-025203 (BR94_TS10_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined<br>• TC-025205 (BR94_TS10_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved<br>• TC-025207 (BR94_TS10_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved<br>• TC-025208 (BR94_TS11_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025210 (BR94_TS11_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025211 (BR94_TS11_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025212 (BR94_TS11_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025213 (BR94_TS11_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025215 (BR94_TS11_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025216 (BR94_TS11_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025221 (BR94_TS11_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025222 (BR94_TS11_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025223 (BR94_TS11_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025224 (BR94_TS11_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025227 (BR94_TS11_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025228 (BR94_TS11_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025229 (BR94_TS11_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025230 (BR94_TS11_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025231 (BR94_TS11_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025232 (BR94_TS11_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025233 (BR94_TS11_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025234 (BR94_TS11_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025236 (BR94_TS11_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025237 (BR94_TS11_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025238 (BR94_TS11_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025240 (BR94_TS11_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025241 (BR94_TS12_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025243 (BR94_TS12_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025244 (BR94_TS12_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025245 (BR94_TS12_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025246 (BR94_TS12_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025248 (BR94_TS12_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025249 (BR94_TS12_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025254 (BR94_TS12_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025255 (BR94_TS12_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025256 (BR94_TS12_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025257 (BR94_TS12_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025260 (BR94_TS12_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm)<br>• TC-025261 (BR94_TS12_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025262 (BR94_TS12_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025263 (BR94_TS12_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025264 (BR94_TS12_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025265 (BR94_TS12_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025266 (BR94_TS12_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025267 (BR94_TS12_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025268 (BR94_TS12_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025270 (BR94_TS12_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025271 (BR94_TS12_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025272 (BR94_TS12_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025274 (BR94_TS12_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025275 (BR94_TS13_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025277 (BR94_TS13_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025278 (BR94_TS13_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025279 (BR94_TS13_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025280 (BR94_TS13_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025282 (BR94_TS13_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025283 (BR94_TS13_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025288 (BR94_TS13_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025289 (BR94_TS13_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025290 (BR94_TS13_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025291 (BR94_TS13_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025294 (BR94_TS13_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025295 (BR94_TS13_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025296 (BR94_TS13_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025297 (BR94_TS13_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025298 (BR94_TS13_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025299 (BR94_TS13_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025300 (BR94_TS13_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025301 (BR94_TS13_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025303 (BR94_TS13_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025304 (BR94_TS13_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025305 (BR94_TS13_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025307 (BR94_TS13_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025308 (BR94_TS14_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm)<br>• TC-025310 (BR94_TS14_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm)<br>• TC-025311 (BR94_TS14_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Partial Approval Indicator Information → approved (support to confirm)<br>• TC-025312 (BR94_TS14_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm)<br>• TC-025313 (BR94_TS14_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm)<br>• TC-025315 (BR94_TS14_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm)<br>• TC-025316 (BR94_TS14_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm)<br>• TC-025321 (BR94_TS14_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm)<br>• TC-025322 (BR94_TS14_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm)<br>• TC-025323 (BR94_TS14_TC10) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm)<br>• TC-025324 (BR94_TS14_TC11) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (support to confirm)<br>• TC-025327 (BR94_TS14_TC12) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm)<br>• TC-025328 (BR94_TS14_TC13) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm)<br>• TC-025329 (BR94_TS14_TC14) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025330 (BR94_TS14_TC15) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm)<br>• TC-025331 (BR94_TS14_TC16) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm)<br>• TC-025332 (BR94_TS14_TC17) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm)<br>• TC-025333 (BR94_TS14_TC18) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm)<br>• TC-025334 (BR94_TS14_TC19) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025335 (BR94_TS14_TC20) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025337 (BR94_TS14_TC21) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm)<br>• TC-025338 (BR94_TS14_TC22) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025339 (BR94_TS14_TC23) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm)<br>• TC-025341 (BR94_TS14_TC24) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm)<br>• TC-025342 (BR94_TS15_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm)<br>• TC-025343 (BR94_TS15_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025344 (BR94_TS15_TC6) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025345 (BR94_TS15_TC7) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025346 (BR94_TS15_TC8) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025348 (BR94_TS15_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)<br>• TC-025349 (BR94_TS16_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm)<br>• TC-025350 (BR94_TS16_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025351 (BR94_TS16_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025352 (BR94_TS16_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025353 (BR94_TS16_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm)<br>• TC-025355 (BR94_TS17_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm)<br>• TC-025356 (BR94_TS17_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved<br>• TC-025357 (BR94_TS17_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved<br>• TC-025358 (BR94_TS17_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved<br>• TC-025360 (BR94_TS18_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025361 (BR94_TS18_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025362 (BR94_TS18_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025363 (BR94_TS18_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025364 (BR94_TS18_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025365 (BR94_TS19_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025366 (BR94_TS19_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025367 (BR94_TS19_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025368 (BR94_TS19_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025369 (BR94_TS19_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025370 (BR94_TS20_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025371 (BR94_TS20_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025372 (BR94_TS20_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025373 (BR94_TS20_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025374 (BR94_TS20_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025375 (BR94_TS21_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm)<br>• TC-025376 (BR94_TS21_TC2) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm)<br>• TC-025377 (BR94_TS21_TC3) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm)<br>• TC-025378 (BR94_TS21_TC4) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm)<br>• TC-025379 (BR94_TS21_TC5) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm)<br>• TC-025388 (BR94_TS1_TC1) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Specification citation)<br>`D-CIT-001` · Low

</td>
<td align="left" valign="top">

**A quote a test case attributes to ATL105 must appear verbatim on the cited 2026-5 page.**<br><br>**Why this is a defect:** Traceability requires every quoted requirement to be the exact 2026-5 text at the cited page.<br><br>**Effect:** Reviewers cannot confirm the requirement behind the test; a wrong page or reworded text may hide a changed requirement.<br><br>**Fix:** Replace the quote with the exact 2026-5 text or correct the cited page.<br><br>**Review:** ❌ confirmed - The test case's ATL105 citation is not found word for word on the cited 2026-5 page.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.341 (13-1)**, 13. Data Element Descriptions: "This chapter describes each data element in the messages described in chapter 11" ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=341>)

</td>
<td align="left" valign="top">

**Worked example - TC-025009** (BR94_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /spec_basis/1):**

```jsonc
{
  "source_id": null,
  "page": 513,
  "quote": "94 Voyager Fleet",  // ❌ ACTUAL "94 Voyager Fleet" → ✅ EXPECTED: verbatim 2026-5 text on p.513  [D-CIT-001]
  "pair": "program-network"
}
```

<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025009.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "801689319221133780421296",
      "CardDiscretionaryBlockData": "082266676442999608547718961340489870511124626928309",
      "EncryptedPINBlockData": "ED255128A015D677A5A6BC1E29342F1CC2CB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250091",
      "ApprovalNumber": "RB51C5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4407918630",
      "JobNumber": "5085317237",
      "DriverIdentificationNumber": "0076647387",
      "FleetEmployeeNumber": "0630813595",
      "License": "3820823143",
      "JobID": "074207575785",
      "Department": "276313572971",
      "CustomerData": "290611596410",
      "UserID": "103444230976",
      "VehicleID": "14196971",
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
      "EMVAdditionalInformation": "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1"
    }
  }
}
```

**What is wrong:** `/spec_basis/1/quote`<br>• **Actual** = `94 Voyager Fleet` ❌<br>• **Expected** = verbatim 2026-5 text on p.513 ✅<br>• **Note**: not found in 2026-5<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/voyager_fleet/test_cases/test_cases.jsonl>) → `/spec_basis/1/quote` → [PDF p.341](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=341>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 278 occurrences of D-CIT-001 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/spec_basis/0/quote</code></td><td><code>94 Voyager Fleet</code></td><td>verbatim 2026-5 text on p.513</td><td>105</td><td>TC-025094, TC-025096, TC-025101, TC-025102, TC-025110, TC-025111, TC-025118, TC-025121, TC-025122, TC-025124, TC-025125, TC-025129, TC-025131, TC-025134, TC-025135, TC-025137, TC-025138, TC-025139, TC-025141, TC-025146, TC-025147, TC-025153, TC-025154, TC-025159, TC-025162, TC-025163, TC-025165, TC-025166, TC-025170, TC-025172, TC-025175, TC-025177, TC-025182, TC-025183, TC-025189, TC-025190, TC-025194, TC-025197, TC-025198, TC-025203, TC-025205, TC-025208, TC-025210, TC-025215, TC-025216, TC-025222, TC-025223, TC-025227, TC-025230, TC-025231, TC-025236, TC-025237, TC-025238, TC-025241, TC-025243, TC-025248, TC-025249, TC-025255, TC-025256, TC-025260, TC-025261, TC-025264, TC-025265, TC-025270, TC-025271, TC-025272, TC-025275, TC-025277, TC-025282, TC-025283, TC-025289, TC-025290, TC-025294, TC-025297, TC-025298, TC-025303, TC-025304, TC-025305, TC-025308, TC-025310, TC-025315, TC-025316, TC-025322, TC-025323, TC-025328, TC-025331, TC-025332, TC-025337, TC-025338, TC-025339, TC-025343, TC-025344, TC-025348, TC-025350, TC-025351, TC-025356, TC-025357, TC-025361, TC-025362, TC-025366, TC-025367, TC-025371, TC-025372, TC-025376, TC-025377</td></tr><tr><td>2</td><td><code>/spec_basis/1/quote</code></td><td><code>94 Voyager Fleet</code></td><td>verbatim 2026-5 text on p.513</td><td>95</td><td>TC-025009, TC-025014, TC-025015, TC-025016, TC-025020, TC-025023, TC-025027, TC-025028, TC-025029, TC-025033, TC-025036, TC-025041, TC-025042, TC-025043, TC-025048, TC-025052, TC-025053, TC-025054, TC-025059, TC-025060, TC-025065, TC-025066, TC-025067, TC-025071, TC-025072, TC-025076, TC-025077, TC-025078, TC-025082, TC-025083, TC-025087, TC-025088, TC-025089, TC-025093, TC-025097, TC-025098, TC-025099, TC-025109, TC-025116, TC-025117, TC-025119, TC-025123, TC-025126, TC-025127, TC-025133, TC-025136, TC-025142, TC-025143, TC-025144, TC-025160, TC-025164, TC-025167, TC-025168, TC-025174, TC-025178, TC-025179, TC-025180, TC-025195, TC-025199, TC-025200, TC-025201, TC-025207, TC-025211, TC-025212, TC-025213, TC-025228, TC-025232, TC-025233, TC-025234, TC-025240, TC-025244, TC-025245, TC-025246, TC-025262, TC-025266, TC-025267, TC-025268, TC-025274, TC-025278, TC-025279, TC-025280, TC-025295, TC-025299, TC-025300, TC-025301, TC-025307, TC-025311, TC-025312, TC-025313, TC-025327, TC-025329, TC-025333, TC-025334, TC-025335, TC-025341</td></tr><tr><td>3</td><td><code>/spec_basis/2/quote</code></td><td><code>94 Voyager Fleet</code></td><td>verbatim 2026-5 text on p.513</td><td>43</td><td>TC-025012, TC-025013, TC-025019, TC-025025, TC-025026, TC-025032, TC-025039, TC-025040, TC-025046, TC-025050, TC-025051, TC-025057, TC-025063, TC-025064, TC-025070, TC-025074, TC-025075, TC-025081, TC-025085, TC-025086, TC-025092, TC-025107, TC-025120, TC-025161, TC-025196, TC-025229, TC-025263, TC-025296, TC-025330, TC-025342, TC-025346, TC-025349, TC-025353, TC-025355, TC-025360, TC-025364, TC-025365, TC-025369, TC-025370, TC-025374, TC-025375, TC-025379, TC-025388</td></tr><tr><td>4</td><td><code>/spec_basis/3/quote</code></td><td><code>94 Voyager Fleet</code></td><td>verbatim 2026-5 text on p.513</td><td>21</td><td>TC-025017, TC-025018, TC-025030, TC-025031, TC-025044, TC-025045, TC-025055, TC-025056, TC-025068, TC-025069, TC-025079, TC-025080, TC-025090, TC-025091, TC-025345, TC-025352, TC-025358, TC-025363, TC-025368, TC-025373, TC-025378</td></tr><tr><td>5</td><td><code>/spec_basis/4/quote</code></td><td><code>94 Voyager Fleet</code></td><td>verbatim 2026-5 text on p.513</td><td>14</td><td>TC-025108, TC-025112, TC-025152, TC-025155, TC-025188, TC-025191, TC-025221, TC-025224, TC-025254, TC-025257, TC-025288, TC-025291, TC-025321, TC-025324</td></tr></tbody></table>

</details>

---

## Defect 23: Step message label does not match the transaction actually sent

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

**1 test cases · 0 test data files** (0 positive / 1 negative)<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1 · `requires_review` 1<br>**Example:** **TC-025348**<br>**Test case IDs:** TC-025348<br>

<details><summary>All 1 test cases (ID - name)</summary>

• **TC-025348** (BR94_TS15_TC9) - BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)

</details>

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
<td align="left" valign="top">

**Worked example - TC-025348** (BR94_TS15_TC9) · Negative · single_rule_broken · negative class business_rule<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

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

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-025348.step1.return.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025348.step1.return.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "115529931405397538779924",
      "CardDiscretionaryBlockData": "580189667623408353696246932029911225223603696389609",
      "EncryptedPINBlockData": "429A62237938A7696D114405C9F81924BF7E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "253481",
      "ApprovalNumber": "5M4OS9",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2300054174",
      "JobNumber": "4003246886",
      "DriverIdentificationNumber": "9787063386",
      "FleetEmployeeNumber": "7207284793",
      "License": "6004897516",
      "JobID": "028988747200",
      "Department": "109839309122",
      "CustomerData": "983112876504",
      "UserID": "409846153619",
      "VehicleID": "20443933",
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
      "EMVAdditionalInformation": "APTYUU38EB9R3HHM7UCKQNNATYX5KYLNYVF4AUIVHDKI8CDTQA7W4KMO3AXEXHMTXWHZ65DU713R3VQDA71CKQN1GJG6OIVB8MDV8GFCE19H7X7GA3DIDZOMYLDY10RE1FWX5KERLIXE4SZYX936GWUHF0VIXIWJTKNW5RVQ0SBSLZCU2ED60TVTIAIK6YAKL2WQ0L0N27490I520J3S1U7P8I5RSW5S3TY88V5V4LV4JBUDNHKRRLYD901LRSXNV891YWQ2VMGYDU650Z0S4CHMW47GR8I0W90MYDSQMB1YOI7QL9867IXR1QRR9ASDE3616WDYIM6KQEBET38BPA7DPZX7PT5PI72AK8SSAYZ1DPB6J4OKIDEVWUBIIFLXB99Q143Y8SF5FGILCHK1IWYN7JY4D2T72T82ABVY8FKGO34TWHVS2L2UHOSCYFIZV7QR7XEDXY3ITDEBWM4DPPQ7PITIMTJA0TXP46JPCIIUX4U0C3CBJB5J54P3F3YPPXNREFBGRWP54Y28VLUF115SSE9N7T18IF2SCD8L0SPXIOC06CUMARJU5RBNUXEOMJ5M87FLZ8O94OTERGK0NZPO6UZFJ8EZQO14YZ5768D00A82WIJY6AERV4IA110THR5R25JMPW33OYE1I3RB73IGREG24WSKIYP62J8AM0L1QRF2CPE933H6HR6MXK114E4DBXXD1FSSTAHKWHGB806ZBWJ6LQOMJ8NZG2CBQ3FGAX9LAGDDY8RKDAQ7VV99V7KJZ26VW8BGQQDDR7CUZRN3T6G2GRZDFPQJJYXSEXLC515C3LVE1RARH51GABNH4E71Q865ZKUMS61W245CV5X5C1ZI1QTDM5D7ASIP66CYXJBQX7DCFU4V16S9C8U9EOTV20T0F31NZ4IWAKI9WPHYRKL5EOC9XNY2MXTZ2G92A99A00J12XEB3CNOO3722OIL36OCHESR0BSQKG39ZE4L"
    }
  }
}
```

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-025348.step2.void-return.json](<../../../Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025348.step2.void-return.json>))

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
        "CardType": "060"
      },
      "AccountNumber": "115529931405397538779924",
      "CardDiscretionaryBlockData": "580189667623408353696246932029911225223603696389609",
      "EncryptedPINBlockData": "D9DEB1CE51E537F81821E7A8FB8CA18D66C2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "253481",
      "ApprovalNumber": "CO31SA",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "0632324560",
      "JobNumber": "7357117904",
      "DriverIdentificationNumber": "2216412308",
      "FleetEmployeeNumber": "7199546948",
      "License": "4974530786",
      "JobID": "056929362342",
      "Department": "148483083734",
      "CustomerData": "172156684426",
      "UserID": "450598382044",
      "VehicleID": "32196494",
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

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<../../../Full-run-11_Dec/voyager_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<../../../specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5 1.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

<details><summary>All 1 occurrences of D-DSN-002 (grouped by field, actual and expected)</summary>

<table><thead><tr><th align="left" valign="top">#</th><th align="left" valign="top">JSON pointer</th><th align="left" valign="top">Actual</th><th align="left" valign="top">Expected</th><th align="left" valign="top">Count</th><th align="left" valign="top">Test cases (step)</th></tr></thead><tbody><tr><td>1</td><td><code>/tx_legs/1/message</code></td><td><code>Purchase Reversal</code></td><td>Void of a Merchandise Return</td><td>1</td><td>TC-025348 (step 2)</td></tr></tbody></table>

</details>

---

## Not defects (recorded, not counted)

• 4 candidate(s) not reported: declared negative-test target (field)<br>• 1 candidate(s) not reported: declared negative-test target (segment)<br>• 7 candidate(s) not reported: stand-in or runtime-linked value judged on format only

Generated by atl105-request-validation 0.1.0 · rule book `EE63F5B207B0` · run `R20261213T011734Z` · 2026-12-13 01:17 UTC
