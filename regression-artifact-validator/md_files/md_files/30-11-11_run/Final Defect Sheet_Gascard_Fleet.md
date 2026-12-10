# Run Set 30-11-2026: Defect Sheet (Gascard Fleet, ATL105 2026-4)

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

Test cases

</td>
<td align="left" valign="top">

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/gascard_fleet/test_cases/test_cases.jsonl>) (378 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/gascard_fleet/test_data>) (619 files)

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

BUYPASS Platform ATL105 Message Format Specifications **2026-4** (rules: ATL105 v2026-5 compendium)

</td>
</tr>
<tr>
<td align="left" valign="top">

Build

</td>
<td align="left" valign="top">

**Main:** `atl105-full-generated-fdef2e5365`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `gascard_fleet:main:20261130-222323-5d35b1` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 376

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Gascard_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md>) · easy-read: [Gascard_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md>)

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`).

**What the row groups mean:**

<table>
<thead>
<tr>
<th align="left" valign="top">Rows</th>
<th align="left" valign="top">Group</th>
<th align="left" valign="top">Who acts</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1-10

</td>
<td align="left" valign="top">

**Test data findings**: confirmed examples and checker-reported issues awaiting review

</td>
<td align="left" valign="top">

Generator team fixes confirmed data defects; reviewer confirms the remaining findings

</td>
</tr>
<tr>
<td align="left" valign="top">

11-13

</td>
<td align="left" valign="top">

**Test design / labelling findings**: test objectives, response expectations or citations

</td>
<td align="left" valign="top">

Generator team fixes confirmed TC issues; SME settles unresolved expectations

</td>
</tr>
<tr>
<td align="left" valign="top">

14-29

</td>
<td align="left" valign="top">

**Open items**: cannot be decided from the available evidence, or waiting for BUYPASS / SME

</td>
<td align="left" valign="top">

SME / client

</td>
</tr>
</tbody>
</table>

**Coverage of the main report:** the current finalized findings and recorded review items are mapped to the sheet rows below.

<table>
<thead>
<tr>
<th align="left" valign="top">Main report section</th>
<th align="left" valign="top">Sheet row(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

§ Main: all 13 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-13

</td>
</tr>
<tr>
<td align="left" valign="top">

Field-level validation limitations

</td>
<td align="left" valign="top">

none reported

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (16 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-29

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (0 results)

</td>
<td align="left" valign="top">

-

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `gascard_fleet@20261130-222323-5d35b1`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

</td>
</tr>
<tr>
<td align="left" valign="top">

Signs used in the examples

</td>
<td align="left" valign="top">

✅ = a stated check was verified, or an intended negative / documented setup is preserved; ❌ = a confirmed defect; ⚠️ = unconfirmed finding or SME/client evidence awaited; ❌→✅ = the recorded finding was rejected. A tick on one check does not certify every field or every TC in the group.

</td>
</tr>
</tbody>
</table>

## Defect table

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

**59 TCs** (Main)<br>TC-044362 → TD-TC-044362.step1.purchase.json, TD-TC-044362.step2.reversal.json<br>TC-044363 → TD-TC-044363.step1.purchase.json, TD-TC-044363.step2.reversal.json<br>TC-044364 → TD-TC-044364.step1.purchase.json, TD-TC-044364.step2.timeout-reversal.json<br>TC-044365 → TD-TC-044365.step1.purchase.json, TD-TC-044365.step2.timeout-reversal.json<br>TC-044371 → TD-TC-044371.step1.purchase.json, TD-TC-044371.step2.reversal.json<br>TC-044372 → TD-TC-044372.step1.purchase.json, TD-TC-044372.step2.timeout-reversal.json<br>TC-044373 → TD-TC-044373.step1.purchase.json, TD-TC-044373.step2.timeout-reversal.json, TD-TC-044373.step3.timeout-reversal.json<br>TC-044374 → TD-TC-044374.step1.purchase.json, TD-TC-044374.step2.timeout-reversal.json<br>TC-044375 → TD-TC-044375.step1.purchase.json, TD-TC-044375.step2.timeout-reversal.json<br>TC-044376 → TD-TC-044376.step1.purchase.json, TD-TC-044376.step2.timeout-reversal.json<br>TC-044377 → TD-TC-044377.step1.purchase.json, TD-TC-044377.step2.timeout-reversal.json, TD-TC-044377.step3.timeout-reversal.json, TD-TC-044377.step4.timeout-reversal.json<br>TC-044378 → TD-TC-044378.step1.purchase.json, TD-TC-044378.step2.reversal.json, TD-TC-044378.step3.totals.json<br>TC-044395 → TD-TC-044395.step1.purchase.json, TD-TC-044395.step2.reversal.json<br>TC-044396 → TD-TC-044396.step1.purchase.json, TD-TC-044396.step2.reversal.json<br>TC-044397 → TD-TC-044397.step1.purchase.json, TD-TC-044397.step2.timeout-reversal.json<br>TC-044398 → TD-TC-044398.step1.purchase.json, TD-TC-044398.step2.timeout-reversal.json<br>TC-044404 → TD-TC-044404.step1.purchase.json, TD-TC-044404.step2.reversal.json<br>TC-044405 → TD-TC-044405.step1.purchase.json, TD-TC-044405.step2.timeout-reversal.json<br>TC-044406 → TD-TC-044406.step1.purchase.json, TD-TC-044406.step2.timeout-reversal.json, TD-TC-044406.step3.timeout-reversal.json<br>TC-044407 → TD-TC-044407.step1.purchase.json, TD-TC-044407.step2.timeout-reversal.json<br>TC-044408 → TD-TC-044408.step1.purchase.json, TD-TC-044408.step2.timeout-reversal.json<br>TC-044409 → TD-TC-044409.step1.purchase.json, TD-TC-044409.step2.timeout-reversal.json<br>TC-044410 → TD-TC-044410.step1.purchase.json, TD-TC-044410.step2.timeout-reversal.json, TD-TC-044410.step3.timeout-reversal.json, TD-TC-044410.step4.timeout-reversal.json<br>TC-044411 → TD-TC-044411.step1.purchase.json, TD-TC-044411.step2.reversal.json, TD-TC-044411.step3.totals.json<br>TC-044428 → TD-TC-044428.step1.purchase.json, TD-TC-044428.step2.reversal.json<br>TC-044429 → TD-TC-044429.step1.purchase.json, TD-TC-044429.step2.reversal.json<br>TC-044430 → TD-TC-044430.step1.purchase.json, TD-TC-044430.step2.timeout-reversal.json<br>TC-044431 → TD-TC-044431.step1.purchase.json, TD-TC-044431.step2.timeout-reversal.json<br>TC-044435 → TD-TC-044435.step1.purchase.json, TD-TC-044435.step2.reversal.json<br>TC-044436 → TD-TC-044436.step1.purchase.json, TD-TC-044436.step2.timeout-reversal.json<br>TC-044437 → TD-TC-044437.step1.purchase.json, TD-TC-044437.step2.timeout-reversal.json, TD-TC-044437.step3.timeout-reversal.json<br>TC-044438 → TD-TC-044438.step1.purchase.json, TD-TC-044438.step2.timeout-reversal.json<br>TC-044439 → TD-TC-044439.step1.purchase.json, TD-TC-044439.step2.timeout-reversal.json<br>TC-044440 → TD-TC-044440.step1.purchase.json, TD-TC-044440.step2.timeout-reversal.json<br>TC-044441 → TD-TC-044441.step1.purchase.json, TD-TC-044441.step2.timeout-reversal.json, TD-TC-044441.step3.timeout-reversal.json, TD-TC-044441.step4.timeout-reversal.json<br>TC-044442 → TD-TC-044442.step1.purchase.json, TD-TC-044442.step2.reversal.json, TD-TC-044442.step3.totals.json<br>TC-044513 → TD-TC-044513.step1.auth-only.json, TD-TC-044513.step2.completion.json, TD-TC-044513.step3.reversal.json<br>TC-044514 → TD-TC-044514.step1.auth-only.json, TD-TC-044514.step2.completion.json, TD-TC-044514.step3.timeout-reversal.json<br>TC-044526 → TD-TC-044526.step1.auth-only.json, TD-TC-044526.step2.completion.json, TD-TC-044526.step3.reversal.json<br>TC-044527 → TD-TC-044527.step1.auth-only.json, TD-TC-044527.step2.completion.json, TD-TC-044527.step3.timeout-reversal.json<br>TC-044539 → TD-TC-044539.step1.auth-only.json, TD-TC-044539.step2.completion.json, TD-TC-044539.step3.reversal.json<br>TC-044540 → TD-TC-044540.step1.auth-only.json, TD-TC-044540.step2.completion.json, TD-TC-044540.step3.timeout-reversal.json<br>TC-044580 → TD-TC-044580.step1.return.json, TD-TC-044580.step2.void-return.json<br>TC-044581 → TD-TC-044581.step1.return.json, TD-TC-044581.step2.void-return.json<br>TC-044582 → TD-TC-044582.step1.return.json, TD-TC-044582.step2.void-return.json<br>TC-044583 → TD-TC-044583.step1.return.json, TD-TC-044583.step2.void-return.json, TD-TC-044583.step3.void-return.json<br>TC-044584 → TD-TC-044584.step1.return.json, TD-TC-044584.step2.void-return.json, TD-TC-044584.step3.totals.json<br>TC-044589 → TD-TC-044589.step1.return.json, TD-TC-044589.step2.void-return.json<br>TC-044590 → TD-TC-044590.step1.return.json, TD-TC-044590.step2.void-return.json<br>TC-044591 → TD-TC-044591.step1.return.json, TD-TC-044591.step2.void-return.json<br>TC-044592 → TD-TC-044592.step1.return.json, TD-TC-044592.step2.void-return.json, TD-TC-044592.step3.void-return.json<br>TC-044593 → TD-TC-044593.step1.return.json, TD-TC-044593.step2.void-return.json, TD-TC-044593.step3.totals.json<br>TC-044598 → TD-TC-044598.step1.return.json, TD-TC-044598.step2.void-return.json<br>TC-044599 → TD-TC-044599.step1.return.json, TD-TC-044599.step2.void-return.json<br>TC-044600 → TD-TC-044600.step1.return.json, TD-TC-044600.step2.void-return.json<br>TC-044601 → TD-TC-044601.step1.return.json, TD-TC-044601.step2.void-return.json, TD-TC-044601.step3.void-return.json<br>TC-044602 → TD-TC-044602.step1.return.json, TD-TC-044602.step2.void-return.json, TD-TC-044602.step3.totals.json<br>TC-044627 → TD-TC-044627.step1.purchase.json, TD-TC-044627.step2.reversal.json, TD-TC-044627.step3.reversal.json<br>TC-044630 → TD-TC-044630.step1.purchase.json, TD-TC-044630.step2.reversal.json, TD-TC-044630.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1128' (November 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2811'; the file repeats '1128', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2811 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044362** (BR79_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-044362.step1.purchase.json`, `TD-TC-044362.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044362.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560924139403853`**<br>• **Card Discretionary Block Data** = **`1128`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`443621`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-044362.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560924139403853`**<br>• **Card Discretionary Block Data** = **`1128`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`XPMFZU`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1128' (November 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2811'; the file repeats '1128', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `1128` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2811` - the expiry as YYMM (the original's MMYY `1128` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2811 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-044362.step2.reversal.json line 15](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044362.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-044491 → TD-TC-044491.step1.auth-only.json, TD-TC-044491.step2.completion.json, TD-TC-044491.step3.totals.json<br>TC-044492 → TD-TC-044492.step1.auth-only.json, TD-TC-044492.step2.totals.json<br>TC-044504 → TD-TC-044504.step1.auth-only.json, TD-TC-044504.step2.completion.json, TD-TC-044504.step3.totals.json<br>TC-044505 → TD-TC-044505.step1.auth-only.json, TD-TC-044505.step2.totals.json<br>TC-044517 → TD-TC-044517.step1.auth-only.json, TD-TC-044517.step2.completion.json, TD-TC-044517.step3.totals.json<br>TC-044518 → TD-TC-044518.step1.auth-only.json, TD-TC-044518.step2.totals.json<br>TC-044530 → TD-TC-044530.step1.auth-only.json, TD-TC-044530.step2.completion.json, TD-TC-044530.step3.totals.json<br>TC-044531 → TD-TC-044531.step1.auth-only.json, TD-TC-044531.step2.totals.json<br>TC-044543 → TD-TC-044543.step1.auth-only.json, TD-TC-044543.step2.completion.json, TD-TC-044543.step3.totals.json<br>TC-044544 → TD-TC-044544.step1.auth-only.json, TD-TC-044544.step2.totals.json<br>TC-044555 → TD-TC-044555.step1.auth-only.json, TD-TC-044555.step2.completion.json, TD-TC-044555.step3.totals.json<br>TC-044556 → TD-TC-044556.step1.auth-only.json, TD-TC-044556.step2.totals.json<br>TC-044566 → TD-TC-044566.step1.return.json, TD-TC-044566.step2.void-return.json, TD-TC-044566.step3.totals.json<br>TC-044575 → TD-TC-044575.step1.return.json, TD-TC-044575.step2.void-return.json, TD-TC-044575.step3.totals.json<br>TC-044584 → TD-TC-044584.step1.return.json, TD-TC-044584.step2.void-return.json, TD-TC-044584.step3.totals.json<br>TC-044593 → TD-TC-044593.step1.return.json, TD-TC-044593.step2.void-return.json, TD-TC-044593.step3.totals.json<br>TC-044602 → TD-TC-044602.step1.return.json, TD-TC-044602.step2.void-return.json, TD-TC-044602.step3.totals.json<br>TC-044610 → TD-TC-044610.step1.return.json, TD-TC-044610.step2.void-return.json, TD-TC-044610.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** AO step excluded; completion purchase +1/+1500: count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Local totals: Purchase +count/+amount" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044491** (BR79_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-044491.step1.auth-only.json`, `TD-TC-044491.step2.completion.json`, `TD-TC-044491.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044491.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5565062881888230`**<br>• **Card Discretionary Block Data** = **`29101015058809234112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`444911`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-044491.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565062881888230`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`444911`**<br>• **Approval Number** = **`XP7C7W`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-044491.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`7SJI8PP1`**<br>• **Software Version** = **`NOXVAWJ4`**<br>• **Firmware Version** = **`XXCOKZMB`**<br>• **Sequence Number** = **`444912`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** AO step excluded; completion purchase +1/+1500: count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-044491.step3.totals.json line 5](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044491.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**115 TCs** (Main)<br>TC-044291 → TD-TC-044291.step1.purchase.json, TD-TC-044291.step2.reversal.json<br>TC-044292 → TD-TC-044292.step1.purchase.json, TD-TC-044292.step2.timeout-reversal.json<br>TC-044293 → TD-TC-044293.step1.purchase.json, TD-TC-044293.step2.timeout-reversal.json<br>TC-044301 → TD-TC-044301.step1.purchase.json, TD-TC-044301.step2.timeout-reversal.json, TD-TC-044301.step3.timeout-reversal.json<br>TC-044302 → TD-TC-044302.step1.purchase.json, TD-TC-044302.step2.timeout-reversal.json<br>TC-044313 → TD-TC-044313.json<br>TC-044315 → TD-TC-044315.json<br>TC-044329 → TD-TC-044329.step1.purchase.json, TD-TC-044329.step2.reversal.json<br>TC-044330 → TD-TC-044330.step1.purchase.json, TD-TC-044330.step2.reversal.json<br>TC-044331 → TD-TC-044331.step1.purchase.json, TD-TC-044331.step2.timeout-reversal.json<br>TC-044332 → TD-TC-044332.step1.purchase.json, TD-TC-044332.step2.timeout-reversal.json<br>TC-044340 → TD-TC-044340.step1.purchase.json, TD-TC-044340.step2.timeout-reversal.json, TD-TC-044340.step3.timeout-reversal.json<br>TC-044341 → TD-TC-044341.step1.purchase.json, TD-TC-044341.step2.timeout-reversal.json<br>TC-044362 → TD-TC-044362.step1.purchase.json, TD-TC-044362.step2.reversal.json<br>TC-044363 → TD-TC-044363.step1.purchase.json, TD-TC-044363.step2.reversal.json<br>TC-044364 → TD-TC-044364.step1.purchase.json, TD-TC-044364.step2.timeout-reversal.json<br>TC-044365 → TD-TC-044365.step1.purchase.json, TD-TC-044365.step2.timeout-reversal.json<br>TC-044373 → TD-TC-044373.step1.purchase.json, TD-TC-044373.step2.timeout-reversal.json, TD-TC-044373.step3.timeout-reversal.json<br>TC-044374 → TD-TC-044374.step1.purchase.json, TD-TC-044374.step2.timeout-reversal.json<br>TC-044395 → TD-TC-044395.step1.purchase.json, TD-TC-044395.step2.reversal.json<br>TC-044396 → TD-TC-044396.step1.purchase.json, TD-TC-044396.step2.reversal.json<br>TC-044397 → TD-TC-044397.step1.purchase.json, TD-TC-044397.step2.timeout-reversal.json<br>TC-044398 → TD-TC-044398.step1.purchase.json, TD-TC-044398.step2.timeout-reversal.json<br>TC-044406 → TD-TC-044406.step1.purchase.json, TD-TC-044406.step2.timeout-reversal.json, TD-TC-044406.step3.timeout-reversal.json<br>TC-044407 → TD-TC-044407.step1.purchase.json, TD-TC-044407.step2.timeout-reversal.json<br>TC-044428 → TD-TC-044428.step1.purchase.json, TD-TC-044428.step2.reversal.json<br>TC-044429 → TD-TC-044429.step1.purchase.json, TD-TC-044429.step2.reversal.json<br>TC-044430 → TD-TC-044430.step1.purchase.json, TD-TC-044430.step2.timeout-reversal.json<br>TC-044431 → TD-TC-044431.step1.purchase.json, TD-TC-044431.step2.timeout-reversal.json<br>TC-044437 → TD-TC-044437.step1.purchase.json, TD-TC-044437.step2.timeout-reversal.json, TD-TC-044437.step3.timeout-reversal.json<br>TC-044438 → TD-TC-044438.step1.purchase.json, TD-TC-044438.step2.timeout-reversal.json<br>TC-044461 → TD-TC-044461.step1.purchase.json, TD-TC-044461.step2.reversal.json<br>TC-044462 → TD-TC-044462.step1.purchase.json, TD-TC-044462.step2.reversal.json<br>TC-044463 → TD-TC-044463.step1.purchase.json, TD-TC-044463.step2.timeout-reversal.json<br>TC-044464 → TD-TC-044464.step1.purchase.json, TD-TC-044464.step2.timeout-reversal.json<br>TC-044472 → TD-TC-044472.step1.purchase.json, TD-TC-044472.step2.timeout-reversal.json, TD-TC-044472.step3.timeout-reversal.json<br>TC-044473 → TD-TC-044473.step1.purchase.json, TD-TC-044473.step2.timeout-reversal.json<br>TC-044484 → TD-TC-044484.step1.auth-only.json, TD-TC-044484.step2.completion.json<br>TC-044485 → TD-TC-044485.step1.auth-only.json, TD-TC-044485.step2.completion.json<br>TC-044494 → TD-TC-044494.step1.auth-only.json, TD-TC-044494.step2.completion.json<br>TC-044495 → TD-TC-044495.json<br>TC-044497 → TD-TC-044497.step1.auth-only.json, TD-TC-044497.step2.completion.json<br>TC-044498 → TD-TC-044498.step1.auth-only.json, TD-TC-044498.step2.completion.json<br>TC-044507 → TD-TC-044507.step1.auth-only.json, TD-TC-044507.step2.completion.json<br>TC-044508 → TD-TC-044508.json<br>TC-044510 → TD-TC-044510.step1.auth-only.json, TD-TC-044510.step2.completion.json<br>TC-044511 → TD-TC-044511.step1.auth-only.json, TD-TC-044511.step2.completion.json<br>TC-044520 → TD-TC-044520.step1.auth-only.json, TD-TC-044520.step2.completion.json<br>TC-044521 → TD-TC-044521.json<br>TC-044523 → TD-TC-044523.step1.auth-only.json, TD-TC-044523.step2.completion.json<br>TC-044524 → TD-TC-044524.step1.auth-only.json, TD-TC-044524.step2.completion.json<br>TC-044533 → TD-TC-044533.step1.auth-only.json, TD-TC-044533.step2.completion.json<br>TC-044534 → TD-TC-044534.json<br>TC-044536 → TD-TC-044536.step1.auth-only.json, TD-TC-044536.step2.completion.json<br>TC-044537 → TD-TC-044537.step1.auth-only.json, TD-TC-044537.step2.completion.json<br>TC-044545 → TD-TC-044545.step1.auth-only.json, TD-TC-044545.step2.completion.json<br>TC-044546 → TD-TC-044546.json<br>TC-044548 → TD-TC-044548.step1.auth-only.json, TD-TC-044548.step2.completion.json<br>TC-044549 → TD-TC-044549.step1.auth-only.json, TD-TC-044549.step2.completion.json<br>TC-044558 → TD-TC-044558.step1.auth-only.json, TD-TC-044558.step2.completion.json<br>TC-044559 → TD-TC-044559.json<br>TC-044562 → TD-TC-044562.step1.return.json, TD-TC-044562.step2.void-return.json<br>TC-044563 → TD-TC-044563.step1.return.json, TD-TC-044563.step2.void-return.json<br>TC-044565 → TD-TC-044565.step1.return.json, TD-TC-044565.step2.void-return.json, TD-TC-044565.step3.void-return.json<br>TC-044569 → TD-TC-044569.json<br>TC-044571 → TD-TC-044571.step1.return.json, TD-TC-044571.step2.void-return.json<br>TC-044572 → TD-TC-044572.step1.return.json, TD-TC-044572.step2.void-return.json<br>TC-044574 → TD-TC-044574.step1.return.json, TD-TC-044574.step2.void-return.json, TD-TC-044574.step3.void-return.json<br>TC-044578 → TD-TC-044578.json<br>TC-044580 → TD-TC-044580.step1.return.json, TD-TC-044580.step2.void-return.json<br>TC-044581 → TD-TC-044581.step1.return.json, TD-TC-044581.step2.void-return.json<br>TC-044583 → TD-TC-044583.step1.return.json, TD-TC-044583.step2.void-return.json, TD-TC-044583.step3.void-return.json<br>TC-044587 → TD-TC-044587.json<br>TC-044589 → TD-TC-044589.step1.return.json, TD-TC-044589.step2.void-return.json<br>TC-044590 → TD-TC-044590.step1.return.json, TD-TC-044590.step2.void-return.json<br>TC-044592 → TD-TC-044592.step1.return.json, TD-TC-044592.step2.void-return.json, TD-TC-044592.step3.void-return.json<br>TC-044596 → TD-TC-044596.json<br>TC-044598 → TD-TC-044598.step1.return.json, TD-TC-044598.step2.void-return.json<br>TC-044599 → TD-TC-044599.step1.return.json, TD-TC-044599.step2.void-return.json<br>TC-044601 → TD-TC-044601.step1.return.json, TD-TC-044601.step2.void-return.json, TD-TC-044601.step3.void-return.json<br>TC-044604 → TD-TC-044604.json<br>TC-044606 → TD-TC-044606.step1.return.json, TD-TC-044606.step2.void-return.json<br>TC-044607 → TD-TC-044607.step1.return.json, TD-TC-044607.step2.void-return.json<br>TC-044609 → TD-TC-044609.step1.return.json, TD-TC-044609.step2.void-return.json, TD-TC-044609.step3.void-return.json<br>TC-044613 → TD-TC-044613.json<br>TC-044621 → TD-TC-044621.step1.purchase.json, TD-TC-044621.step2.reversal.json, TD-TC-044621.step3.reversal.json<br>TC-044622 → TD-TC-044622.json<br>TC-044624 → TD-TC-044624.step1.purchase.json, TD-TC-044624.step2.reversal.json, TD-TC-044624.step3.reversal.json<br>TC-044625 → TD-TC-044625.json<br>TC-044627 → TD-TC-044627.step1.purchase.json, TD-TC-044627.step2.reversal.json, TD-TC-044627.step3.reversal.json<br>TC-044628 → TD-TC-044628.json<br>TC-044630 → TD-TC-044630.step1.purchase.json, TD-TC-044630.step2.reversal.json, TD-TC-044630.step3.reversal.json<br>TC-044631 → TD-TC-044631.json<br>TC-044633 → TD-TC-044633.step1.purchase.json, TD-TC-044633.step2.reversal.json, TD-TC-044633.step3.reversal.json<br>TC-044634 → TD-TC-044634.json<br>TC-044637 → TD-TC-044637.json<br>TC-044640 → TD-TC-044640.json<br>TC-044643 → TD-TC-044643.json<br>TC-044646 → TD-TC-044646.json<br>TC-044649 → TD-TC-044649.json<br>TC-044656 → TD-TC-044656.json<br>TC-044657 → TD-TC-044657.json<br>TC-044658 → TD-TC-044658.json<br>TC-044659 → TD-TC-044659.json<br>TC-044660 → TD-TC-044660.json<br>TC-044661 → TD-TC-044661.json<br>TC-044662 → TD-TC-044662.json<br>TC-044663 → TD-TC-044663.json<br>TC-044664 → TD-TC-044664.json<br>TC-044665 → TD-TC-044665.json<br>TC-044666 → TD-TC-044666.json<br>TC-044667 → TD-TC-044667.json<br>TC-044668 → TD-TC-044668.json<br>TC-044671 → TD-TC-044671.json<br>TC-044672 → TD-TC-044672.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-044290.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044291** (BR79_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-044291.step1.purchase.json`, `TD-TC-044291.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044291.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5567975202259500`**<br>• **Card Discretionary Block Data** = **`30061015877698873912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442911`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-044291.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5567975202259500`**<br>• **Card Discretionary Block Data** = **`3006`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442911`**<br>• **Approval Number** = **`P7N364`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-044291.step1.purchase.json line 10](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044291.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-044428 → TD-TC-044428.step1.purchase.json, TD-TC-044428.step2.reversal.json<br>TC-044429 → TD-TC-044429.step1.purchase.json, TD-TC-044429.step2.reversal.json<br>TC-044430 → TD-TC-044430.step1.purchase.json, TD-TC-044430.step2.timeout-reversal.json<br>TC-044431 → TD-TC-044431.step1.purchase.json, TD-TC-044431.step2.timeout-reversal.json<br>TC-044437 → TD-TC-044437.step1.purchase.json, TD-TC-044437.step2.timeout-reversal.json, TD-TC-044437.step3.timeout-reversal.json<br>TC-044438 → TD-TC-044438.step1.purchase.json, TD-TC-044438.step2.timeout-reversal.json<br>TC-044536 → TD-TC-044536.step1.auth-only.json, TD-TC-044536.step2.completion.json<br>TC-044537 → TD-TC-044537.step1.auth-only.json, TD-TC-044537.step2.completion.json<br>TC-044545 → TD-TC-044545.step1.auth-only.json, TD-TC-044545.step2.completion.json<br>TC-044546 → TD-TC-044546.json<br>TC-044598 → TD-TC-044598.step1.return.json, TD-TC-044598.step2.void-return.json<br>TC-044599 → TD-TC-044599.step1.return.json, TD-TC-044599.step2.void-return.json<br>TC-044601 → TD-TC-044601.step1.return.json, TD-TC-044601.step2.void-return.json, TD-TC-044601.step3.void-return.json<br>TC-044604 → TD-TC-044604.json<br>TC-044672 → TD-TC-044672.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044428** (BR79_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-044428.step1.purchase.json`, `TD-TC-044428.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044428.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533794524818427`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`444281`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-044428.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5533794524818427`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`8BXFOR`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-044428.step1.purchase.json line 58](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044428.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-044662 → TD-TC-044662.json<br>TC-044668 → TD-TC-044668.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 005 value is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 005 value is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** 021<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044662** (BR79_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-044662.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5563659475656527`**<br>• **Card Discretionary Block Data** = **`30031012190572523512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`446621`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-044662.json line 58](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044662.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-044672 → TD-TC-044672.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Table 030 (POS Condition Code) is missing (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19), Appendix I. Variable Information Data Layouts - POS Condition Code (Table 030): "Required for all EMV transactions, all internet based transactions (Ex: Mobile Commerce, ecommerce and In App), and all Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.561** (printed Appendix I-19): definition of Table 030 POS Condition Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=561>)<br>
**Compendium p.232**: Table 030 POS Condition Code, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=232>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044672** (BR79_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-044672.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560947730750224`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`446721`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-044672.json line 58](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044672.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**259 TCs** (Main)<br>TC-044278 → TD-TC-044278.json<br>TC-044279 → TD-TC-044279.json<br>TC-044280 → TD-TC-044280.json<br>TC-044281 → TD-TC-044281.json<br>TC-044282 → TD-TC-044282.json<br>TC-044283 → TD-TC-044283.json<br>TC-044285 → TD-TC-044285.json<br>TC-044286 → TD-TC-044286.json<br>TC-044287 → TD-TC-044287.json<br>TC-044288 → TD-TC-044288.json<br>TC-044294 → TD-TC-044294.json<br>TC-044296 → TD-TC-044296.json<br>TC-044297 → TD-TC-044297.json<br>TC-044298 → TD-TC-044298.json<br>TC-044299 → TD-TC-044299.step1.purchase.json, TD-TC-044299.step2.reversal.json<br>TC-044300 → TD-TC-044300.step1.purchase.json, TD-TC-044300.step2.timeout-reversal.json<br>TC-044303 → TD-TC-044303.step1.purchase.json, TD-TC-044303.step2.timeout-reversal.json<br>TC-044304 → TD-TC-044304.step1.purchase.json, TD-TC-044304.step2.timeout-reversal.json<br>TC-044305 → TD-TC-044305.step1.purchase.json, TD-TC-044305.step2.timeout-reversal.json, TD-TC-044305.step3.timeout-reversal.json, TD-TC-044305.step4.timeout-reversal.json<br>TC-044306 → TD-TC-044306.step1.purchase.json, TD-TC-044306.step2.reversal.json, TD-TC-044306.step3.totals.json<br>TC-044307 → TD-TC-044307.step1.purchase.json, TD-TC-044307.step2.totals.json<br>TC-044308 → TD-TC-044308.json<br>TC-044309 → TD-TC-044309.json<br>TC-044311 → TD-TC-044311.json<br>TC-044312 → TD-TC-044312.json<br>TC-044314 → TD-TC-044314.json<br>TC-044316 → TD-TC-044316.json<br>TC-044317 → TD-TC-044317.json<br>TC-044318 → TD-TC-044318.json<br>TC-044319 → TD-TC-044319.json<br>TC-044320 → TD-TC-044320.json<br>TC-044321 → TD-TC-044321.json<br>TC-044322 → TD-TC-044322.json<br>TC-044324 → TD-TC-044324.json<br>TC-044325 → TD-TC-044325.json<br>TC-044326 → TD-TC-044326.json<br>TC-044327 → TD-TC-044327.json<br>TC-044333 → TD-TC-044333.json<br>TC-044335 → TD-TC-044335.json<br>TC-044336 → TD-TC-044336.json<br>TC-044337 → TD-TC-044337.json<br>TC-044338 → TD-TC-044338.step1.purchase.json, TD-TC-044338.step2.reversal.json<br>TC-044339 → TD-TC-044339.step1.purchase.json, TD-TC-044339.step2.timeout-reversal.json<br>TC-044342 → TD-TC-044342.step1.purchase.json, TD-TC-044342.step2.timeout-reversal.json<br>TC-044343 → TD-TC-044343.step1.purchase.json, TD-TC-044343.step2.timeout-reversal.json<br>TC-044344 → TD-TC-044344.step1.purchase.json, TD-TC-044344.step2.timeout-reversal.json, TD-TC-044344.step3.timeout-reversal.json, TD-TC-044344.step4.timeout-reversal.json<br>TC-044345 → TD-TC-044345.step1.purchase.json, TD-TC-044345.step2.reversal.json, TD-TC-044345.step3.totals.json<br>TC-044346 → TD-TC-044346.step1.purchase.json, TD-TC-044346.step2.totals.json<br>TC-044347 → TD-TC-044347.json<br>TC-044348 → TD-TC-044348.json<br>TC-044350 → TD-TC-044350.json<br>TC-044351 → TD-TC-044351.json<br>TC-044352 → TD-TC-044352.json<br>TC-044353 → TD-TC-044353.json<br>TC-044354 → TD-TC-044354.json<br>TC-044355 → TD-TC-044355.json<br>TC-044357 → TD-TC-044357.json<br>TC-044358 → TD-TC-044358.json<br>TC-044359 → TD-TC-044359.json<br>TC-044360 → TD-TC-044360.json<br>TC-044366 → TD-TC-044366.json<br>TC-044368 → TD-TC-044368.json<br>TC-044369 → TD-TC-044369.json<br>TC-044370 → TD-TC-044370.json<br>TC-044371 → TD-TC-044371.step1.purchase.json, TD-TC-044371.step2.reversal.json<br>TC-044372 → TD-TC-044372.step1.purchase.json, TD-TC-044372.step2.timeout-reversal.json<br>TC-044375 → TD-TC-044375.step1.purchase.json, TD-TC-044375.step2.timeout-reversal.json<br>TC-044376 → TD-TC-044376.step1.purchase.json, TD-TC-044376.step2.timeout-reversal.json<br>TC-044377 → TD-TC-044377.step1.purchase.json, TD-TC-044377.step2.timeout-reversal.json, TD-TC-044377.step3.timeout-reversal.json, TD-TC-044377.step4.timeout-reversal.json<br>TC-044378 → TD-TC-044378.step1.purchase.json, TD-TC-044378.step2.reversal.json, TD-TC-044378.step3.totals.json<br>TC-044379 → TD-TC-044379.step1.purchase.json, TD-TC-044379.step2.totals.json<br>TC-044380 → TD-TC-044380.json<br>TC-044381 → TD-TC-044381.json<br>TC-044383 → TD-TC-044383.json<br>TC-044384 → TD-TC-044384.json<br>TC-044385 → TD-TC-044385.json<br>TC-044386 → TD-TC-044386.json<br>TC-044387 → TD-TC-044387.json<br>TC-044388 → TD-TC-044388.json<br>TC-044390 → TD-TC-044390.json<br>TC-044391 → TD-TC-044391.json<br>TC-044392 → TD-TC-044392.json<br>TC-044393 → TD-TC-044393.json<br>TC-044399 → TD-TC-044399.json<br>TC-044401 → TD-TC-044401.json<br>TC-044402 → TD-TC-044402.json<br>TC-044403 → TD-TC-044403.json<br>TC-044404 → TD-TC-044404.step1.purchase.json, TD-TC-044404.step2.reversal.json<br>TC-044405 → TD-TC-044405.step1.purchase.json, TD-TC-044405.step2.timeout-reversal.json<br>TC-044408 → TD-TC-044408.step1.purchase.json, TD-TC-044408.step2.timeout-reversal.json<br>TC-044409 → TD-TC-044409.step1.purchase.json, TD-TC-044409.step2.timeout-reversal.json<br>TC-044410 → TD-TC-044410.step1.purchase.json, TD-TC-044410.step2.timeout-reversal.json, TD-TC-044410.step3.timeout-reversal.json, TD-TC-044410.step4.timeout-reversal.json<br>TC-044411 → TD-TC-044411.step1.purchase.json, TD-TC-044411.step2.reversal.json, TD-TC-044411.step3.totals.json<br>TC-044412 → TD-TC-044412.step1.purchase.json, TD-TC-044412.step2.totals.json<br>TC-044413 → TD-TC-044413.json<br>TC-044414 → TD-TC-044414.json<br>TC-044416 → TD-TC-044416.json<br>TC-044417 → TD-TC-044417.json<br>TC-044418 → TD-TC-044418.json<br>TC-044419 → TD-TC-044419.json<br>TC-044420 → TD-TC-044420.json<br>TC-044421 → TD-TC-044421.json<br>TC-044423 → TD-TC-044423.json<br>TC-044424 → TD-TC-044424.json<br>TC-044425 → TD-TC-044425.json<br>TC-044426 → TD-TC-044426.json<br>TC-044432 → TD-TC-044432.json<br>TC-044433 → TD-TC-044433.json<br>TC-044434 → TD-TC-044434.json<br>TC-044435 → TD-TC-044435.step1.purchase.json, TD-TC-044435.step2.reversal.json<br>TC-044436 → TD-TC-044436.step1.purchase.json, TD-TC-044436.step2.timeout-reversal.json<br>TC-044439 → TD-TC-044439.step1.purchase.json, TD-TC-044439.step2.timeout-reversal.json<br>TC-044440 → TD-TC-044440.step1.purchase.json, TD-TC-044440.step2.timeout-reversal.json<br>TC-044441 → TD-TC-044441.step1.purchase.json, TD-TC-044441.step2.timeout-reversal.json, TD-TC-044441.step3.timeout-reversal.json, TD-TC-044441.step4.timeout-reversal.json<br>TC-044442 → TD-TC-044442.step1.purchase.json, TD-TC-044442.step2.reversal.json, TD-TC-044442.step3.totals.json<br>TC-044443 → TD-TC-044443.step1.purchase.json, TD-TC-044443.step2.totals.json<br>TC-044444 → TD-TC-044444.json<br>TC-044445 → TD-TC-044445.json<br>TC-044448 → TD-TC-044448.json<br>TC-044449 → TD-TC-044449.json<br>TC-044450 → TD-TC-044450.json<br>TC-044451 → TD-TC-044451.json<br>TC-044452 → TD-TC-044452.json<br>TC-044453 → TD-TC-044453.json<br>TC-044454 → TD-TC-044454.json<br>TC-044456 → TD-TC-044456.json<br>TC-044457 → TD-TC-044457.json<br>TC-044458 → TD-TC-044458.json<br>TC-044459 → TD-TC-044459.json<br>TC-044465 → TD-TC-044465.json<br>TC-044467 → TD-TC-044467.json<br>TC-044468 → TD-TC-044468.json<br>TC-044469 → TD-TC-044469.json<br>TC-044470 → TD-TC-044470.step1.purchase.json, TD-TC-044470.step2.reversal.json<br>TC-044471 → TD-TC-044471.step1.purchase.json, TD-TC-044471.step2.timeout-reversal.json<br>TC-044474 → TD-TC-044474.step1.purchase.json, TD-TC-044474.step2.timeout-reversal.json<br>TC-044475 → TD-TC-044475.step1.purchase.json, TD-TC-044475.step2.timeout-reversal.json<br>TC-044476 → TD-TC-044476.step1.purchase.json, TD-TC-044476.step2.timeout-reversal.json, TD-TC-044476.step3.timeout-reversal.json, TD-TC-044476.step4.timeout-reversal.json<br>TC-044477 → TD-TC-044477.step1.purchase.json, TD-TC-044477.step2.reversal.json, TD-TC-044477.step3.totals.json<br>TC-044478 → TD-TC-044478.step1.purchase.json, TD-TC-044478.step2.totals.json<br>TC-044479 → TD-TC-044479.json<br>TC-044480 → TD-TC-044480.json<br>TC-044482 → TD-TC-044482.step1.auth-only.json, TD-TC-044482.step2.completion.json<br>TC-044483 → TD-TC-044483.json<br>TC-044486 → TD-TC-044486.step1.auth-only.json, TD-TC-044486.step2.completion.json<br>TC-044487 → TD-TC-044487.step1.auth-only.json, TD-TC-044487.step2.completion.json, TD-TC-044487.step3.reversal.json<br>TC-044488 → TD-TC-044488.step1.auth-only.json, TD-TC-044488.step2.completion.json, TD-TC-044488.step3.timeout-reversal.json<br>TC-044489 → TD-TC-044489.step1.auth-only.json, TD-TC-044489.step2.completion.json<br>TC-044490 → TD-TC-044490.step1.auth-only.json, TD-TC-044490.step2.completion.json<br>TC-044491 → TD-TC-044491.step1.auth-only.json, TD-TC-044491.step2.completion.json, TD-TC-044491.step3.totals.json<br>TC-044492 → TD-TC-044492.step1.auth-only.json, TD-TC-044492.step2.totals.json<br>TC-044496 → TD-TC-044496.json<br>TC-044499 → TD-TC-044499.step1.auth-only.json, TD-TC-044499.step2.completion.json<br>TC-044500 → TD-TC-044500.step1.auth-only.json, TD-TC-044500.step2.completion.json, TD-TC-044500.step3.reversal.json<br>TC-044501 → TD-TC-044501.step1.auth-only.json, TD-TC-044501.step2.completion.json, TD-TC-044501.step3.timeout-reversal.json<br>TC-044502 → TD-TC-044502.step1.auth-only.json, TD-TC-044502.step2.completion.json<br>TC-044503 → TD-TC-044503.step1.auth-only.json, TD-TC-044503.step2.completion.json<br>TC-044504 → TD-TC-044504.step1.auth-only.json, TD-TC-044504.step2.completion.json, TD-TC-044504.step3.totals.json<br>TC-044505 → TD-TC-044505.step1.auth-only.json, TD-TC-044505.step2.totals.json<br>TC-044509 → TD-TC-044509.json<br>TC-044512 → TD-TC-044512.step1.auth-only.json, TD-TC-044512.step2.completion.json<br>TC-044513 → TD-TC-044513.step1.auth-only.json, TD-TC-044513.step2.completion.json, TD-TC-044513.step3.reversal.json<br>TC-044514 → TD-TC-044514.step1.auth-only.json, TD-TC-044514.step2.completion.json, TD-TC-044514.step3.timeout-reversal.json<br>TC-044515 → TD-TC-044515.step1.auth-only.json, TD-TC-044515.step2.completion.json<br>TC-044516 → TD-TC-044516.step1.auth-only.json, TD-TC-044516.step2.completion.json<br>TC-044517 → TD-TC-044517.step1.auth-only.json, TD-TC-044517.step2.completion.json, TD-TC-044517.step3.totals.json<br>TC-044518 → TD-TC-044518.step1.auth-only.json, TD-TC-044518.step2.totals.json<br>TC-044522 → TD-TC-044522.json<br>TC-044525 → TD-TC-044525.step1.auth-only.json, TD-TC-044525.step2.completion.json<br>TC-044526 → TD-TC-044526.step1.auth-only.json, TD-TC-044526.step2.completion.json, TD-TC-044526.step3.reversal.json<br>TC-044527 → TD-TC-044527.step1.auth-only.json, TD-TC-044527.step2.completion.json, TD-TC-044527.step3.timeout-reversal.json<br>TC-044528 → TD-TC-044528.step1.auth-only.json, TD-TC-044528.step2.completion.json<br>TC-044529 → TD-TC-044529.step1.auth-only.json, TD-TC-044529.step2.completion.json<br>TC-044530 → TD-TC-044530.step1.auth-only.json, TD-TC-044530.step2.completion.json, TD-TC-044530.step3.totals.json<br>TC-044531 → TD-TC-044531.step1.auth-only.json, TD-TC-044531.step2.totals.json<br>TC-044535 → TD-TC-044535.json<br>TC-044538 → TD-TC-044538.step1.auth-only.json, TD-TC-044538.step2.completion.json<br>TC-044539 → TD-TC-044539.step1.auth-only.json, TD-TC-044539.step2.completion.json, TD-TC-044539.step3.reversal.json<br>TC-044540 → TD-TC-044540.step1.auth-only.json, TD-TC-044540.step2.completion.json, TD-TC-044540.step3.timeout-reversal.json<br>TC-044541 → TD-TC-044541.step1.auth-only.json, TD-TC-044541.step2.completion.json<br>TC-044542 → TD-TC-044542.step1.auth-only.json, TD-TC-044542.step2.completion.json<br>TC-044543 → TD-TC-044543.step1.auth-only.json, TD-TC-044543.step2.completion.json, TD-TC-044543.step3.totals.json<br>TC-044544 → TD-TC-044544.step1.auth-only.json, TD-TC-044544.step2.totals.json<br>TC-044547 → TD-TC-044547.json<br>TC-044550 → TD-TC-044550.step1.auth-only.json, TD-TC-044550.step2.completion.json<br>TC-044551 → TD-TC-044551.step1.auth-only.json, TD-TC-044551.step2.completion.json, TD-TC-044551.step3.reversal.json<br>TC-044552 → TD-TC-044552.step1.auth-only.json, TD-TC-044552.step2.completion.json, TD-TC-044552.step3.timeout-reversal.json<br>TC-044553 → TD-TC-044553.step1.auth-only.json, TD-TC-044553.step2.completion.json<br>TC-044554 → TD-TC-044554.step1.auth-only.json, TD-TC-044554.step2.completion.json<br>TC-044555 → TD-TC-044555.step1.auth-only.json, TD-TC-044555.step2.completion.json, TD-TC-044555.step3.totals.json<br>TC-044556 → TD-TC-044556.step1.auth-only.json, TD-TC-044556.step2.totals.json<br>TC-044560 → TD-TC-044560.step1.return.json, TD-TC-044560.step2.void-return.json<br>TC-044561 → TD-TC-044561.json<br>TC-044564 → TD-TC-044564.step1.return.json, TD-TC-044564.step2.void-return.json<br>TC-044566 → TD-TC-044566.step1.return.json, TD-TC-044566.step2.void-return.json, TD-TC-044566.step3.totals.json<br>TC-044567 → TD-TC-044567.step1.return.json, TD-TC-044567.step2.totals.json<br>TC-044570 → TD-TC-044570.json<br>TC-044573 → TD-TC-044573.step1.return.json, TD-TC-044573.step2.void-return.json<br>TC-044575 → TD-TC-044575.step1.return.json, TD-TC-044575.step2.void-return.json, TD-TC-044575.step3.totals.json<br>TC-044576 → TD-TC-044576.step1.return.json, TD-TC-044576.step2.totals.json<br>TC-044579 → TD-TC-044579.json<br>TC-044582 → TD-TC-044582.step1.return.json, TD-TC-044582.step2.void-return.json<br>TC-044584 → TD-TC-044584.step1.return.json, TD-TC-044584.step2.void-return.json, TD-TC-044584.step3.totals.json<br>TC-044585 → TD-TC-044585.step1.return.json, TD-TC-044585.step2.totals.json<br>TC-044588 → TD-TC-044588.json<br>TC-044591 → TD-TC-044591.step1.return.json, TD-TC-044591.step2.void-return.json<br>TC-044593 → TD-TC-044593.step1.return.json, TD-TC-044593.step2.void-return.json, TD-TC-044593.step3.totals.json<br>TC-044594 → TD-TC-044594.step1.return.json, TD-TC-044594.step2.totals.json<br>TC-044597 → TD-TC-044597.json<br>TC-044600 → TD-TC-044600.step1.return.json, TD-TC-044600.step2.void-return.json<br>TC-044602 → TD-TC-044602.step1.return.json, TD-TC-044602.step2.void-return.json, TD-TC-044602.step3.totals.json<br>TC-044603 → TD-TC-044603.step1.return.json, TD-TC-044603.step2.totals.json<br>TC-044605 → TD-TC-044605.json<br>TC-044608 → TD-TC-044608.step1.return.json, TD-TC-044608.step2.void-return.json<br>TC-044610 → TD-TC-044610.step1.return.json, TD-TC-044610.step2.void-return.json, TD-TC-044610.step3.totals.json<br>TC-044611 → TD-TC-044611.step1.return.json, TD-TC-044611.step2.totals.json<br>TC-044614 → TD-TC-044614.json<br>TC-044615 → TD-TC-044615.json<br>TC-044616 → TD-TC-044616.json<br>TC-044617 → TD-TC-044617.json<br>TC-044618 → TD-TC-044618.json<br>TC-044619 → TD-TC-044619.json<br>TC-044623 → TD-TC-044623.json<br>TC-044626 → TD-TC-044626.json<br>TC-044629 → TD-TC-044629.json<br>TC-044632 → TD-TC-044632.json<br>TC-044635 → TD-TC-044635.json<br>TC-044636 → TD-TC-044636.json<br>TC-044638 → TD-TC-044638.json<br>TC-044639 → TD-TC-044639.json<br>TC-044641 → TD-TC-044641.json<br>TC-044642 → TD-TC-044642.json<br>TC-044644 → TD-TC-044644.json<br>TC-044645 → TD-TC-044645.json<br>TC-044647 → TD-TC-044647.json<br>TC-044648 → TD-TC-044648.json<br>TC-044650 → TD-TC-044650.json<br>TC-044651 → TD-TC-044651.json<br>TC-044652 → TD-TC-044652.json<br>TC-044653 → TD-TC-044653.json<br>TC-044654 → TD-TC-044654.json<br>TC-044673 → TD-TC-044673.json<br>TC-044674 → TD-TC-044674.json<br>TC-044675 → TD-TC-044675.json<br>TC-044676 → TD-TC-044676.json<br>TC-044677 → TD-TC-044677.json<br>TC-044678 → TD-TC-044678.json<br>TC-044679 → TD-TC-044679.json<br>TC-044680 → TD-TC-044680.json<br>TC-044681 → TD-TC-044681.json<br>TC-044682 → TD-TC-044682.json<br>TC-044683 → TD-TC-044683.json<br>TC-044684 → TD-TC-044684.json<br>TC-044685 → TD-TC-044685.json<br>TC-044686 → TD-TC-044686.json<br>TC-044687 → TD-TC-044687.json<br>TC-044688 → TD-TC-044688.json<br>TC-044689 → TD-TC-044689.json<br>TC-044690 → TD-TC-044690.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-044277.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044278** (BR79_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044278.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5533675563681679`**<br>• **Card Discretionary Block Data** = **`31051012197654848012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442781`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-044278.json line 10](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044278.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-044416 → TD-TC-044416.json<br>TC-044417 → TD-TC-044417.json<br>TC-044418 → TD-TC-044418.json<br>TC-044419 → TD-TC-044419.json<br>TC-044420 → TD-TC-044420.json<br>TC-044421 → TD-TC-044421.json<br>TC-044423 → TD-TC-044423.json<br>TC-044424 → TD-TC-044424.json<br>TC-044425 → TD-TC-044425.json<br>TC-044426 → TD-TC-044426.json<br>TC-044432 → TD-TC-044432.json<br>TC-044433 → TD-TC-044433.json<br>TC-044434 → TD-TC-044434.json<br>TC-044435 → TD-TC-044435.step1.purchase.json, TD-TC-044435.step2.reversal.json<br>TC-044436 → TD-TC-044436.step1.purchase.json, TD-TC-044436.step2.timeout-reversal.json<br>TC-044439 → TD-TC-044439.step1.purchase.json, TD-TC-044439.step2.timeout-reversal.json<br>TC-044440 → TD-TC-044440.step1.purchase.json, TD-TC-044440.step2.timeout-reversal.json<br>TC-044441 → TD-TC-044441.step1.purchase.json, TD-TC-044441.step2.timeout-reversal.json, TD-TC-044441.step3.timeout-reversal.json, TD-TC-044441.step4.timeout-reversal.json<br>TC-044442 → TD-TC-044442.step1.purchase.json, TD-TC-044442.step2.reversal.json, TD-TC-044442.step3.totals.json<br>TC-044443 → TD-TC-044443.step1.purchase.json, TD-TC-044443.step2.totals.json<br>TC-044444 → TD-TC-044444.json<br>TC-044445 → TD-TC-044445.json<br>TC-044448 → TD-TC-044448.json<br>TC-044535 → TD-TC-044535.json<br>TC-044538 → TD-TC-044538.step1.auth-only.json, TD-TC-044538.step2.completion.json<br>TC-044539 → TD-TC-044539.step1.auth-only.json, TD-TC-044539.step2.completion.json, TD-TC-044539.step3.reversal.json<br>TC-044540 → TD-TC-044540.step1.auth-only.json, TD-TC-044540.step2.completion.json, TD-TC-044540.step3.timeout-reversal.json<br>TC-044541 → TD-TC-044541.step1.auth-only.json, TD-TC-044541.step2.completion.json<br>TC-044542 → TD-TC-044542.step1.auth-only.json, TD-TC-044542.step2.completion.json<br>TC-044543 → TD-TC-044543.step1.auth-only.json, TD-TC-044543.step2.completion.json, TD-TC-044543.step3.totals.json<br>TC-044544 → TD-TC-044544.step1.auth-only.json, TD-TC-044544.step2.totals.json<br>TC-044597 → TD-TC-044597.json<br>TC-044600 → TD-TC-044600.step1.return.json, TD-TC-044600.step2.void-return.json<br>TC-044602 → TD-TC-044602.step1.return.json, TD-TC-044602.step2.void-return.json, TD-TC-044602.step3.totals.json<br>TC-044603 → TD-TC-044603.step1.return.json, TD-TC-044603.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565620521666587`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`444161`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-044416.json line 58](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044416.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-044307 → TD-TC-044307.step1.purchase.json, TD-TC-044307.step2.totals.json<br>TC-044346 → TD-TC-044346.step1.purchase.json, TD-TC-044346.step2.totals.json<br>TC-044379 → TD-TC-044379.step1.purchase.json, TD-TC-044379.step2.totals.json<br>TC-044412 → TD-TC-044412.step1.purchase.json, TD-TC-044412.step2.totals.json<br>TC-044443 → TD-TC-044443.step1.purchase.json, TD-TC-044443.step2.totals.json<br>TC-044478 → TD-TC-044478.step1.purchase.json, TD-TC-044478.step2.totals.json<br>TC-044491 → TD-TC-044491.step1.auth-only.json, TD-TC-044491.step2.completion.json, TD-TC-044491.step3.totals.json<br>TC-044492 → TD-TC-044492.step1.auth-only.json, TD-TC-044492.step2.totals.json<br>TC-044504 → TD-TC-044504.step1.auth-only.json, TD-TC-044504.step2.completion.json, TD-TC-044504.step3.totals.json<br>TC-044505 → TD-TC-044505.step1.auth-only.json, TD-TC-044505.step2.totals.json<br>TC-044517 → TD-TC-044517.step1.auth-only.json, TD-TC-044517.step2.completion.json, TD-TC-044517.step3.totals.json<br>TC-044518 → TD-TC-044518.step1.auth-only.json, TD-TC-044518.step2.totals.json<br>TC-044530 → TD-TC-044530.step1.auth-only.json, TD-TC-044530.step2.completion.json, TD-TC-044530.step3.totals.json<br>TC-044531 → TD-TC-044531.step1.auth-only.json, TD-TC-044531.step2.totals.json<br>TC-044543 → TD-TC-044543.step1.auth-only.json, TD-TC-044543.step2.completion.json, TD-TC-044543.step3.totals.json<br>TC-044544 → TD-TC-044544.step1.auth-only.json, TD-TC-044544.step2.totals.json<br>TC-044555 → TD-TC-044555.step1.auth-only.json, TD-TC-044555.step2.completion.json, TD-TC-044555.step3.totals.json<br>TC-044556 → TD-TC-044556.step1.auth-only.json, TD-TC-044556.step2.totals.json<br>TC-044566 → TD-TC-044566.step1.return.json, TD-TC-044566.step2.void-return.json, TD-TC-044566.step3.totals.json<br>TC-044567 → TD-TC-044567.step1.return.json, TD-TC-044567.step2.totals.json<br>TC-044575 → TD-TC-044575.step1.return.json, TD-TC-044575.step2.void-return.json, TD-TC-044575.step3.totals.json<br>TC-044576 → TD-TC-044576.step1.return.json, TD-TC-044576.step2.totals.json<br>TC-044584 → TD-TC-044584.step1.return.json, TD-TC-044584.step2.void-return.json, TD-TC-044584.step3.totals.json<br>TC-044585 → TD-TC-044585.step1.return.json, TD-TC-044585.step2.totals.json<br>TC-044593 → TD-TC-044593.step1.return.json, TD-TC-044593.step2.void-return.json, TD-TC-044593.step3.totals.json<br>TC-044594 → TD-TC-044594.step1.return.json, TD-TC-044594.step2.totals.json<br>TC-044602 → TD-TC-044602.step1.return.json, TD-TC-044602.step2.void-return.json, TD-TC-044602.step3.totals.json<br>TC-044603 → TD-TC-044603.step1.return.json, TD-TC-044603.step2.totals.json<br>TC-044610 → TD-TC-044610.step1.return.json, TD-TC-044610.step2.void-return.json, TD-TC-044610.step3.totals.json<br>TC-044611 → TD-TC-044611.step1.return.json, TD-TC-044611.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'FL  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044307** (BR79_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-044307.step1.purchase.json`, `TD-TC-044307.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044307.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560893094871547`**<br>• **Card Discretionary Block Data** = **`30051012723948275812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`443071`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-044307.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`R21ZIEUN`**<br>• **Software Version** = **`X56GVCYZ`**<br>• **Firmware Version** = **`0X9M3GZC`**<br>• **Sequence Number** = **`443072`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-044307.step2.totals.json line 20](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044307.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-044314 → TD-TC-044314.json<br>TC-044676 → TD-TC-044676.json<br>TC-044685 → TD-TC-044685.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** The field is empty, but the Approval Number is required on a cancellation.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Populate Approval Number.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.83** (printed 10-6), Section 10.1.2.2 Authorization Only Reversal Transaction: "Element No. 5 (Approval Number)—present in the original transaction—must be present and identical in the Authorization Only Reversal transaction." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=83>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=58>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044314** (BR79_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-044314.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5569971903879025`**<br>• **Card Discretionary Block Data** = **`2703`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`443141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-044314.json line 23](<../../../../30_11_11_full_run/gascard_fleet/test_data/TD-TC-044314.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-044656 → TD-TC-044656.json<br>TC-044672 → TD-TC-044672.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-044313.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044656** (BR79_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-044656.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533532737301413`**<br>• **Card Discretionary Block Data** = **`29121018285316726612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`446561`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 344](<../../../../30_11_11_full_run/gascard_fleet/test_cases/test_cases.jsonl#L344>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**113 TCs** (Main)<br>TC-044299 → TD-TC-044299.step1.purchase.json, TD-TC-044299.step2.reversal.json<br>TC-044300 → TD-TC-044300.step1.purchase.json, TD-TC-044300.step2.timeout-reversal.json<br>TC-044301 → TD-TC-044301.step1.purchase.json, TD-TC-044301.step2.timeout-reversal.json, TD-TC-044301.step3.timeout-reversal.json<br>TC-044303 → TD-TC-044303.step1.purchase.json, TD-TC-044303.step2.timeout-reversal.json<br>TC-044304 → TD-TC-044304.step1.purchase.json, TD-TC-044304.step2.timeout-reversal.json<br>TC-044305 → TD-TC-044305.step1.purchase.json, TD-TC-044305.step2.timeout-reversal.json, TD-TC-044305.step3.timeout-reversal.json, TD-TC-044305.step4.timeout-reversal.json<br>TC-044306 → TD-TC-044306.step1.purchase.json, TD-TC-044306.step2.reversal.json, TD-TC-044306.step3.totals.json<br>TC-044314 → TD-TC-044314.json<br>TC-044316 → TD-TC-044316.json<br>TC-044338 → TD-TC-044338.step1.purchase.json, TD-TC-044338.step2.reversal.json<br>TC-044339 → TD-TC-044339.step1.purchase.json, TD-TC-044339.step2.timeout-reversal.json<br>TC-044340 → TD-TC-044340.step1.purchase.json, TD-TC-044340.step2.timeout-reversal.json, TD-TC-044340.step3.timeout-reversal.json<br>TC-044342 → TD-TC-044342.step1.purchase.json, TD-TC-044342.step2.timeout-reversal.json<br>TC-044343 → TD-TC-044343.step1.purchase.json, TD-TC-044343.step2.timeout-reversal.json<br>TC-044344 → TD-TC-044344.step1.purchase.json, TD-TC-044344.step2.timeout-reversal.json, TD-TC-044344.step3.timeout-reversal.json, TD-TC-044344.step4.timeout-reversal.json<br>TC-044345 → TD-TC-044345.step1.purchase.json, TD-TC-044345.step2.reversal.json, TD-TC-044345.step3.totals.json<br>TC-044371 → TD-TC-044371.step1.purchase.json, TD-TC-044371.step2.reversal.json<br>TC-044372 → TD-TC-044372.step1.purchase.json, TD-TC-044372.step2.timeout-reversal.json<br>TC-044373 → TD-TC-044373.step1.purchase.json, TD-TC-044373.step2.timeout-reversal.json, TD-TC-044373.step3.timeout-reversal.json<br>TC-044375 → TD-TC-044375.step1.purchase.json, TD-TC-044375.step2.timeout-reversal.json<br>TC-044376 → TD-TC-044376.step1.purchase.json, TD-TC-044376.step2.timeout-reversal.json<br>TC-044377 → TD-TC-044377.step1.purchase.json, TD-TC-044377.step2.timeout-reversal.json, TD-TC-044377.step3.timeout-reversal.json, TD-TC-044377.step4.timeout-reversal.json<br>TC-044378 → TD-TC-044378.step1.purchase.json, TD-TC-044378.step2.reversal.json, TD-TC-044378.step3.totals.json<br>TC-044404 → TD-TC-044404.step1.purchase.json, TD-TC-044404.step2.reversal.json<br>TC-044405 → TD-TC-044405.step1.purchase.json, TD-TC-044405.step2.timeout-reversal.json<br>TC-044406 → TD-TC-044406.step1.purchase.json, TD-TC-044406.step2.timeout-reversal.json, TD-TC-044406.step3.timeout-reversal.json<br>TC-044408 → TD-TC-044408.step1.purchase.json, TD-TC-044408.step2.timeout-reversal.json<br>TC-044409 → TD-TC-044409.step1.purchase.json, TD-TC-044409.step2.timeout-reversal.json<br>TC-044410 → TD-TC-044410.step1.purchase.json, TD-TC-044410.step2.timeout-reversal.json, TD-TC-044410.step3.timeout-reversal.json, TD-TC-044410.step4.timeout-reversal.json<br>TC-044411 → TD-TC-044411.step1.purchase.json, TD-TC-044411.step2.reversal.json, TD-TC-044411.step3.totals.json<br>TC-044435 → TD-TC-044435.step1.purchase.json, TD-TC-044435.step2.reversal.json<br>TC-044436 → TD-TC-044436.step1.purchase.json, TD-TC-044436.step2.timeout-reversal.json<br>TC-044437 → TD-TC-044437.step1.purchase.json, TD-TC-044437.step2.timeout-reversal.json, TD-TC-044437.step3.timeout-reversal.json<br>TC-044439 → TD-TC-044439.step1.purchase.json, TD-TC-044439.step2.timeout-reversal.json<br>TC-044440 → TD-TC-044440.step1.purchase.json, TD-TC-044440.step2.timeout-reversal.json<br>TC-044441 → TD-TC-044441.step1.purchase.json, TD-TC-044441.step2.timeout-reversal.json, TD-TC-044441.step3.timeout-reversal.json, TD-TC-044441.step4.timeout-reversal.json<br>TC-044442 → TD-TC-044442.step1.purchase.json, TD-TC-044442.step2.reversal.json, TD-TC-044442.step3.totals.json<br>TC-044470 → TD-TC-044470.step1.purchase.json, TD-TC-044470.step2.reversal.json<br>TC-044471 → TD-TC-044471.step1.purchase.json, TD-TC-044471.step2.timeout-reversal.json<br>TC-044472 → TD-TC-044472.step1.purchase.json, TD-TC-044472.step2.timeout-reversal.json, TD-TC-044472.step3.timeout-reversal.json<br>TC-044474 → TD-TC-044474.step1.purchase.json, TD-TC-044474.step2.timeout-reversal.json<br>TC-044475 → TD-TC-044475.step1.purchase.json, TD-TC-044475.step2.timeout-reversal.json<br>TC-044476 → TD-TC-044476.step1.purchase.json, TD-TC-044476.step2.timeout-reversal.json, TD-TC-044476.step3.timeout-reversal.json, TD-TC-044476.step4.timeout-reversal.json<br>TC-044477 → TD-TC-044477.step1.purchase.json, TD-TC-044477.step2.reversal.json, TD-TC-044477.step3.totals.json<br>TC-044487 → TD-TC-044487.step1.auth-only.json, TD-TC-044487.step2.completion.json, TD-TC-044487.step3.reversal.json<br>TC-044488 → TD-TC-044488.step1.auth-only.json, TD-TC-044488.step2.completion.json, TD-TC-044488.step3.timeout-reversal.json<br>TC-044500 → TD-TC-044500.step1.auth-only.json, TD-TC-044500.step2.completion.json, TD-TC-044500.step3.reversal.json<br>TC-044501 → TD-TC-044501.step1.auth-only.json, TD-TC-044501.step2.completion.json, TD-TC-044501.step3.timeout-reversal.json<br>TC-044513 → TD-TC-044513.step1.auth-only.json, TD-TC-044513.step2.completion.json, TD-TC-044513.step3.reversal.json<br>TC-044514 → TD-TC-044514.step1.auth-only.json, TD-TC-044514.step2.completion.json, TD-TC-044514.step3.timeout-reversal.json<br>TC-044526 → TD-TC-044526.step1.auth-only.json, TD-TC-044526.step2.completion.json, TD-TC-044526.step3.reversal.json<br>TC-044527 → TD-TC-044527.step1.auth-only.json, TD-TC-044527.step2.completion.json, TD-TC-044527.step3.timeout-reversal.json<br>TC-044539 → TD-TC-044539.step1.auth-only.json, TD-TC-044539.step2.completion.json, TD-TC-044539.step3.reversal.json<br>TC-044540 → TD-TC-044540.step1.auth-only.json, TD-TC-044540.step2.completion.json, TD-TC-044540.step3.timeout-reversal.json<br>TC-044551 → TD-TC-044551.step1.auth-only.json, TD-TC-044551.step2.completion.json, TD-TC-044551.step3.reversal.json<br>TC-044552 → TD-TC-044552.step1.auth-only.json, TD-TC-044552.step2.completion.json, TD-TC-044552.step3.timeout-reversal.json<br>TC-044560 → TD-TC-044560.step1.return.json, TD-TC-044560.step2.void-return.json<br>TC-044561 → TD-TC-044561.json<br>TC-044562 → TD-TC-044562.step1.return.json, TD-TC-044562.step2.void-return.json<br>TC-044563 → TD-TC-044563.step1.return.json, TD-TC-044563.step2.void-return.json<br>TC-044564 → TD-TC-044564.step1.return.json, TD-TC-044564.step2.void-return.json<br>TC-044565 → TD-TC-044565.step1.return.json, TD-TC-044565.step2.void-return.json, TD-TC-044565.step3.void-return.json<br>TC-044566 → TD-TC-044566.step1.return.json, TD-TC-044566.step2.void-return.json, TD-TC-044566.step3.totals.json<br>TC-044567 → TD-TC-044567.step1.return.json, TD-TC-044567.step2.totals.json<br>TC-044570 → TD-TC-044570.json<br>TC-044571 → TD-TC-044571.step1.return.json, TD-TC-044571.step2.void-return.json<br>TC-044572 → TD-TC-044572.step1.return.json, TD-TC-044572.step2.void-return.json<br>TC-044573 → TD-TC-044573.step1.return.json, TD-TC-044573.step2.void-return.json<br>TC-044574 → TD-TC-044574.step1.return.json, TD-TC-044574.step2.void-return.json, TD-TC-044574.step3.void-return.json<br>TC-044575 → TD-TC-044575.step1.return.json, TD-TC-044575.step2.void-return.json, TD-TC-044575.step3.totals.json<br>TC-044576 → TD-TC-044576.step1.return.json, TD-TC-044576.step2.totals.json<br>TC-044579 → TD-TC-044579.json<br>TC-044580 → TD-TC-044580.step1.return.json, TD-TC-044580.step2.void-return.json<br>TC-044581 → TD-TC-044581.step1.return.json, TD-TC-044581.step2.void-return.json<br>TC-044582 → TD-TC-044582.step1.return.json, TD-TC-044582.step2.void-return.json<br>TC-044583 → TD-TC-044583.step1.return.json, TD-TC-044583.step2.void-return.json, TD-TC-044583.step3.void-return.json<br>TC-044584 → TD-TC-044584.step1.return.json, TD-TC-044584.step2.void-return.json, TD-TC-044584.step3.totals.json<br>TC-044585 → TD-TC-044585.step1.return.json, TD-TC-044585.step2.totals.json<br>TC-044588 → TD-TC-044588.json<br>TC-044589 → TD-TC-044589.step1.return.json, TD-TC-044589.step2.void-return.json<br>TC-044590 → TD-TC-044590.step1.return.json, TD-TC-044590.step2.void-return.json<br>TC-044591 → TD-TC-044591.step1.return.json, TD-TC-044591.step2.void-return.json<br>TC-044592 → TD-TC-044592.step1.return.json, TD-TC-044592.step2.void-return.json, TD-TC-044592.step3.void-return.json<br>TC-044593 → TD-TC-044593.step1.return.json, TD-TC-044593.step2.void-return.json, TD-TC-044593.step3.totals.json<br>TC-044594 → TD-TC-044594.step1.return.json, TD-TC-044594.step2.totals.json<br>TC-044597 → TD-TC-044597.json<br>TC-044598 → TD-TC-044598.step1.return.json, TD-TC-044598.step2.void-return.json<br>TC-044599 → TD-TC-044599.step1.return.json, TD-TC-044599.step2.void-return.json<br>TC-044600 → TD-TC-044600.step1.return.json, TD-TC-044600.step2.void-return.json<br>TC-044601 → TD-TC-044601.step1.return.json, TD-TC-044601.step2.void-return.json, TD-TC-044601.step3.void-return.json<br>TC-044602 → TD-TC-044602.step1.return.json, TD-TC-044602.step2.void-return.json, TD-TC-044602.step3.totals.json<br>TC-044603 → TD-TC-044603.step1.return.json, TD-TC-044603.step2.totals.json<br>TC-044605 → TD-TC-044605.json<br>TC-044606 → TD-TC-044606.step1.return.json, TD-TC-044606.step2.void-return.json<br>TC-044607 → TD-TC-044607.step1.return.json, TD-TC-044607.step2.void-return.json<br>TC-044608 → TD-TC-044608.step1.return.json, TD-TC-044608.step2.void-return.json<br>TC-044609 → TD-TC-044609.step1.return.json, TD-TC-044609.step2.void-return.json, TD-TC-044609.step3.void-return.json<br>TC-044610 → TD-TC-044610.step1.return.json, TD-TC-044610.step2.void-return.json, TD-TC-044610.step3.totals.json<br>TC-044611 → TD-TC-044611.step1.return.json, TD-TC-044611.step2.totals.json<br>TC-044621 → TD-TC-044621.step1.purchase.json, TD-TC-044621.step2.reversal.json, TD-TC-044621.step3.reversal.json<br>TC-044624 → TD-TC-044624.step1.purchase.json, TD-TC-044624.step2.reversal.json, TD-TC-044624.step3.reversal.json<br>TC-044627 → TD-TC-044627.step1.purchase.json, TD-TC-044627.step2.reversal.json, TD-TC-044627.step3.reversal.json<br>TC-044630 → TD-TC-044630.step1.purchase.json, TD-TC-044630.step2.reversal.json, TD-TC-044630.step3.reversal.json<br>TC-044633 → TD-TC-044633.step1.purchase.json, TD-TC-044633.step2.reversal.json, TD-TC-044633.step3.reversal.json<br>TC-044650 → TD-TC-044650.json<br>TC-044651 → TD-TC-044651.json<br>TC-044652 → TD-TC-044652.json<br>TC-044653 → TD-TC-044653.json<br>TC-044654 → TD-TC-044654.json<br>TC-044676 → TD-TC-044676.json<br>TC-044677 → TD-TC-044677.json<br>TC-044685 → TD-TC-044685.json<br>TC-044686 → TD-TC-044686.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-044277.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044299** (BR79_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-044299.step1.purchase.json`, `TD-TC-044299.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-044299.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568375026147453`**<br>• **Card Discretionary Block Data** = **`31071010042511786612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-044299.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568375026147453`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442991`**<br>• **Approval Number** = **`8ETSXK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/gascard_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-044278 → TD-TC-044278.json<br>TC-044285 → TD-TC-044285.json<br>TC-044294 → TD-TC-044294.json<br>TC-044317 → TD-TC-044317.json<br>TC-044324 → TD-TC-044324.json<br>TC-044333 → TD-TC-044333.json<br>TC-044350 → TD-TC-044350.json<br>TC-044357 → TD-TC-044357.json<br>TC-044366 → TD-TC-044366.json<br>TC-044383 → TD-TC-044383.json<br>TC-044390 → TD-TC-044390.json<br>TC-044399 → TD-TC-044399.json<br>TC-044416 → TD-TC-044416.json<br>TC-044423 → TD-TC-044423.json<br>TC-044432 → TD-TC-044432.json<br>TC-044449 → TD-TC-044449.json<br>TC-044456 → TD-TC-044456.json<br>TC-044465 → TD-TC-044465.json<br>TC-044656 → TD-TC-044656.json<br>TC-044657 → TD-TC-044657.json<br>TC-044658 → TD-TC-044658.json<br>TC-044659 → TD-TC-044659.json<br>TC-044660 → TD-TC-044660.json<br>TC-044661 → TD-TC-044661.json<br>TC-044662 → TD-TC-044662.json<br>TC-044663 → TD-TC-044663.json<br>TC-044664 → TD-TC-044664.json<br>TC-044665 → TD-TC-044665.json<br>TC-044666 → TD-TC-044666.json<br>TC-044667 → TD-TC-044667.json<br>TC-044668 → TD-TC-044668.json<br>TC-044669 → TD-TC-044669.json<br>TC-044670 → TD-TC-044670.json<br>TC-044671 → TD-TC-044671.json<br>TC-044672 → TD-TC-044672.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044278** (BR79_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044278.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533675563681679`**<br>• **Card Discretionary Block Data** = **`31051012197654848012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`442781`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/gascard_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-044277`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 Table 078.**<br><br>Worklist main A1 (30-11): opened TC-044277, TC-044278, TC-044279; a Non-Fuel product is sent in DS 102 without Table 078, but the rule stresses MasterCard Enhanced Fleet EMV and these are magstripe fleet cards (type 001) - whether Table 078 is required here needs SME.<br><br>**Action:** Table 078 sub-table 14 for Non-Fuel products (scope per brand unclear)<br><br>**Recorded review:** `f77440b1`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044277** (BR79_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-044277.step1.purchase.json`, `TD-TC-044277.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 Product Code 400 (Appendix F: General merchandise); no Table 078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TC-044277, TC-044278, TC-044279; a Non-Fuel product is sent in DS 102 without Table 078, but the rule stresses MasterCard Enhanced Fleet EMV and these are magstripe fleet cards (type 001) - whether Table 078 is required here needs SME. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 for Non-Fuel products (scope per brand unclear)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-044416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 034 (response); request Segment 111 Table 049.**<br><br>Worklist main A8 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-046 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 034 returned by the host only under the rule's condition<br><br>**Recorded review:** `a7505047`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 034 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-046 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 034 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-044416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 038 (response); request Segment 111 Table 049.**<br><br>Worklist main A9 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-051 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 038 returned by the host only under the rule's condition<br><br>**Recorded review:** `8bc38056`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 038 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-051 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 038 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-044416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 039 (response); request Segment 111 Table 049.**<br><br>Worklist main A10 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 039 returned by the host only under the rule's condition<br><br>**Recorded review:** `bc92bc7a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 039 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 039 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-044416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 044 (response); request Segment 111 Table 049.**<br><br>Worklist main A11 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-060 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 044 returned by the host only under the rule's condition<br><br>**Recorded review:** `688bdf77`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 044 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-060 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 044 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-044416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 045 (response); request Segment 111 Table 049.**<br><br>Worklist main A12 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 045 returned by the host only under the rule's condition<br><br>**Recorded review:** `8e79f251`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 045 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 045 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-044416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 046 (response); request Segment 111 Table 049.**<br><br>Worklist main A13 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-062 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 046 returned by the host only under the rule's condition<br><br>**Recorded review:** `94bfe28f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 046 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-062 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 046 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-044416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 047 (response); request Segment 111 Table 049.**<br><br>Worklist main A14 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-063 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 047 returned by the host only under the rule's condition<br><br>**Recorded review:** `32fdcb38`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 047 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TC-044416, TC-044417, TC-044418; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-063 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 047 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-044290`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-044290; the validator's expectation of 020 Credit does not fit a fleet card, but Appendix E 2b (compendium p.275) has 081 'Fuelman/Gascard' besides 001 'BUYPASS fleet' - which card type this program must send needs SME.<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `7d11e8c4`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044290** (BR79_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-044290.step1.purchase.json`, `TD-TC-044290.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001 BUYPASS fleet)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-044290; the validator's expectation of 020 Credit does not fit a fleet card, but Appendix E 2b (compendium p.275) has 081 'Fuelman/Gascard' besides 001 'BUYPASS fleet' - which card type this program must send needs SME. ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-044277`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-044277; the validator's expectation of 020 Credit does not fit a fleet card, but Appendix E 2b (compendium p.275) has 081 'Fuelman/Gascard' besides 001 'BUYPASS fleet' - which card type this program must send needs SME.<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `5ba64742`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044277** (BR79_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-044277.step1.purchase.json`, `TD-TC-044277.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001 BUYPASS fleet)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-044277; the validator's expectation of 020 Credit does not fit a fleet card, but Appendix E 2b (compendium p.275) has 081 'Fuelman/Gascard' besides 001 'BUYPASS fleet' - which card type this program must send needs SME. ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-044313`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-044313 (Transaction Type C, card type 001). The validator cites the credit-card list (Section 10.1.2), which does not cover fleet; ATL105 Section 10.6 (PDF p.121) refers fleet processing to separate BUYPASS fleet documents, so ATL105 decides neither way.<br><br>**Action:** an ATL105 rule for fleet supported transactions<br><br>**Recorded review:** `fa2e1a40`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044313** (BR79_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Gascard Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-044313.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported on a fleet card` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-044313 (Transaction Type C, card type 001). The validator cites the credit-card list (Section 10.1.2), which does not cover fleet; ATL105 Section 10.6 (PDF p.121) refers fleet processing to separate BUYPASS fleet documents, so ATL105 decides neither way. ⚠️<br><br>**Step 4: Action.** an ATL105 rule for fleet supported transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-044291`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both steps of TC-044291; a genuine 'different terminal' reversal using a generated identifier - an environment value BUYPASS must set up (BA/dev filter), not decidable from the files.<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `af0f7077`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044291** (BR79_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-044291.step1.purchase.json`, `TD-TC-044291.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1: JX41894821001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps of TC-044291; a genuine 'different terminal' reversal using a generated identifier - an environment value BUYPASS must set up (BA/dev filter), not decidable from the files. ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-044277`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-044277 (purchase then reversal); several acceptable codes without a stated host setup - precedent NEEDS_SME.<br><br>**Action:** one stated Response Code per step<br><br>**Recorded review:** `757b736d`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044277** (BR79_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-044277.step1.purchase.json`, `TD-TC-044277.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `tier INFER, value null (any of 0, 2)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-044277 (purchase then reversal); several acceptable codes without a stated host setup - precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-044416`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-044416 (Table 005 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `b56c7148`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044416** (BR79_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-044416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0527` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-044416 (Table 005 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-044491`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened all steps of TC-044491; CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion.<br><br>**Action:** BUYPASS to state whether the AO bucket is sent after completion<br><br>**Recorded review:** `68253c1b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044491** (BR79_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-044491.step1.auth-only.json`, `TD-TC-044491.step2.completion.json`, `TD-TC-044491.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → Card Label`<br><br>**Step 2: What the test data sends / setup.** `FL  count 00001 amount 00000000 (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened all steps of TC-044491; CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion. ⚠️<br><br>**Step 4: Action.** BUYPASS to state whether the AO bucket is sent after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-044567`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened TC-044567; Merchandise Return gives +count/-amount (CODE-RULE-052), a negative net amount whose sign ATL105 does not define - to confirm with BUYPASS.<br><br>**Action:** sign of a negative net amount not defined<br><br>**Recorded review:** `bf7c0cd8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/gascard_fleet/Gascard_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-044567** (BR79_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-044567.step1.return.json`, `TD-TC-044567.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `FL count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TC-044567; Merchandise Return gives +count/-amount (CODE-RULE-052), a negative net amount whose sign ATL105 does not define - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** sign of a negative net amount not defined

</td>
</tr>
</tbody>
</table>
