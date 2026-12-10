# Run Set 30-11-2026: Defect Sheet (BUYPASS Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/buypass_fleet/test_cases/test_cases.jsonl>) (380 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/buypass_fleet/test_data>) (621 files)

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

**Main:** `atl105-full-generated-196870996d`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `buypass_fleet:main:20261130-222127-ea3439` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 378

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [BUYPASS_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md>) · easy-read: [BUYPASS_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md>)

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

11-14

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

15-28

</td>
<td align="left" valign="top">

**Open items**: cannot be decided from the available evidence, or waiting for BUYPASS / SME

</td>
<td align="left" valign="top">

SME / client

</td>
</tr>
<tr>
<td align="left" valign="top">

29-30

</td>
<td align="left" valign="top">

**Validator (framework) findings rejected**: the checker wrongly classified the reviewed example

</td>
<td align="left" valign="top">

Framework owners / reviewers (no test-data change for the rejected finding)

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

§ Main: all 14 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-14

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (14 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

15-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

29-30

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

Generated from the finalized batch(es) `buypass_fleet@20261130-222127-ea3439`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-017432 → TD-TC-017432.step1.purchase.json, TD-TC-017432.step2.reversal.json<br>TC-017433 → TD-TC-017433.step1.purchase.json, TD-TC-017433.step2.reversal.json<br>TC-017434 → TD-TC-017434.step1.purchase.json, TD-TC-017434.step2.timeout-reversal.json<br>TC-017435 → TD-TC-017435.step1.purchase.json, TD-TC-017435.step2.timeout-reversal.json<br>TC-017441 → TD-TC-017441.step1.purchase.json, TD-TC-017441.step2.reversal.json<br>TC-017442 → TD-TC-017442.step1.purchase.json, TD-TC-017442.step2.timeout-reversal.json<br>TC-017443 → TD-TC-017443.step1.purchase.json, TD-TC-017443.step2.timeout-reversal.json, TD-TC-017443.step3.timeout-reversal.json<br>TC-017444 → TD-TC-017444.step1.purchase.json, TD-TC-017444.step2.timeout-reversal.json<br>TC-017445 → TD-TC-017445.step1.purchase.json, TD-TC-017445.step2.timeout-reversal.json<br>TC-017446 → TD-TC-017446.step1.purchase.json, TD-TC-017446.step2.timeout-reversal.json<br>TC-017447 → TD-TC-017447.step1.purchase.json, TD-TC-017447.step2.timeout-reversal.json, TD-TC-017447.step3.timeout-reversal.json, TD-TC-017447.step4.timeout-reversal.json<br>TC-017448 → TD-TC-017448.step1.purchase.json, TD-TC-017448.step2.reversal.json, TD-TC-017448.step3.totals.json<br>TC-017465 → TD-TC-017465.step1.purchase.json, TD-TC-017465.step2.reversal.json<br>TC-017466 → TD-TC-017466.step1.purchase.json, TD-TC-017466.step2.reversal.json<br>TC-017467 → TD-TC-017467.step1.purchase.json, TD-TC-017467.step2.timeout-reversal.json<br>TC-017468 → TD-TC-017468.step1.purchase.json, TD-TC-017468.step2.timeout-reversal.json<br>TC-017474 → TD-TC-017474.step1.purchase.json, TD-TC-017474.step2.reversal.json<br>TC-017475 → TD-TC-017475.step1.purchase.json, TD-TC-017475.step2.timeout-reversal.json<br>TC-017476 → TD-TC-017476.step1.purchase.json, TD-TC-017476.step2.timeout-reversal.json, TD-TC-017476.step3.timeout-reversal.json<br>TC-017477 → TD-TC-017477.step1.purchase.json, TD-TC-017477.step2.timeout-reversal.json<br>TC-017478 → TD-TC-017478.step1.purchase.json, TD-TC-017478.step2.timeout-reversal.json<br>TC-017479 → TD-TC-017479.step1.purchase.json, TD-TC-017479.step2.timeout-reversal.json<br>TC-017480 → TD-TC-017480.step1.purchase.json, TD-TC-017480.step2.timeout-reversal.json, TD-TC-017480.step3.timeout-reversal.json, TD-TC-017480.step4.timeout-reversal.json<br>TC-017481 → TD-TC-017481.step1.purchase.json, TD-TC-017481.step2.reversal.json, TD-TC-017481.step3.totals.json<br>TC-017498 → TD-TC-017498.step1.purchase.json, TD-TC-017498.step2.reversal.json<br>TC-017499 → TD-TC-017499.step1.purchase.json, TD-TC-017499.step2.reversal.json<br>TC-017500 → TD-TC-017500.step1.purchase.json, TD-TC-017500.step2.timeout-reversal.json<br>TC-017501 → TD-TC-017501.step1.purchase.json, TD-TC-017501.step2.timeout-reversal.json<br>TC-017505 → TD-TC-017505.step1.purchase.json, TD-TC-017505.step2.reversal.json<br>TC-017506 → TD-TC-017506.step1.purchase.json, TD-TC-017506.step2.timeout-reversal.json<br>TC-017507 → TD-TC-017507.step1.purchase.json, TD-TC-017507.step2.timeout-reversal.json, TD-TC-017507.step3.timeout-reversal.json<br>TC-017508 → TD-TC-017508.step1.purchase.json, TD-TC-017508.step2.timeout-reversal.json<br>TC-017509 → TD-TC-017509.step1.purchase.json, TD-TC-017509.step2.timeout-reversal.json<br>TC-017510 → TD-TC-017510.step1.purchase.json, TD-TC-017510.step2.timeout-reversal.json<br>TC-017511 → TD-TC-017511.step1.purchase.json, TD-TC-017511.step2.timeout-reversal.json, TD-TC-017511.step3.timeout-reversal.json, TD-TC-017511.step4.timeout-reversal.json<br>TC-017512 → TD-TC-017512.step1.purchase.json, TD-TC-017512.step2.reversal.json, TD-TC-017512.step3.totals.json<br>TC-017583 → TD-TC-017583.step1.auth-only.json, TD-TC-017583.step2.completion.json, TD-TC-017583.step3.reversal.json<br>TC-017584 → TD-TC-017584.step1.auth-only.json, TD-TC-017584.step2.completion.json, TD-TC-017584.step3.timeout-reversal.json<br>TC-017596 → TD-TC-017596.step1.auth-only.json, TD-TC-017596.step2.completion.json, TD-TC-017596.step3.reversal.json<br>TC-017597 → TD-TC-017597.step1.auth-only.json, TD-TC-017597.step2.completion.json, TD-TC-017597.step3.timeout-reversal.json<br>TC-017609 → TD-TC-017609.step1.auth-only.json, TD-TC-017609.step2.completion.json, TD-TC-017609.step3.reversal.json<br>TC-017610 → TD-TC-017610.step1.auth-only.json, TD-TC-017610.step2.completion.json, TD-TC-017610.step3.timeout-reversal.json<br>TC-017650 → TD-TC-017650.step1.return.json, TD-TC-017650.step2.void-return.json<br>TC-017651 → TD-TC-017651.step1.return.json, TD-TC-017651.step2.void-return.json<br>TC-017652 → TD-TC-017652.step1.return.json, TD-TC-017652.step2.void-return.json<br>TC-017653 → TD-TC-017653.step1.return.json, TD-TC-017653.step2.void-return.json, TD-TC-017653.step3.void-return.json<br>TC-017654 → TD-TC-017654.step1.return.json, TD-TC-017654.step2.void-return.json, TD-TC-017654.step3.totals.json<br>TC-017659 → TD-TC-017659.step1.return.json, TD-TC-017659.step2.void-return.json<br>TC-017660 → TD-TC-017660.step1.return.json, TD-TC-017660.step2.void-return.json<br>TC-017661 → TD-TC-017661.step1.return.json, TD-TC-017661.step2.void-return.json<br>TC-017662 → TD-TC-017662.step1.return.json, TD-TC-017662.step2.void-return.json, TD-TC-017662.step3.void-return.json<br>TC-017663 → TD-TC-017663.step1.return.json, TD-TC-017663.step2.void-return.json, TD-TC-017663.step3.totals.json<br>TC-017668 → TD-TC-017668.step1.return.json, TD-TC-017668.step2.void-return.json<br>TC-017669 → TD-TC-017669.step1.return.json, TD-TC-017669.step2.void-return.json<br>TC-017670 → TD-TC-017670.step1.return.json, TD-TC-017670.step2.void-return.json<br>TC-017671 → TD-TC-017671.step1.return.json, TD-TC-017671.step2.void-return.json, TD-TC-017671.step3.void-return.json<br>TC-017672 → TD-TC-017672.step1.return.json, TD-TC-017672.step2.void-return.json, TD-TC-017672.step3.totals.json<br>TC-017697 → TD-TC-017697.step1.purchase.json, TD-TC-017697.step2.reversal.json, TD-TC-017697.step3.reversal.json<br>TC-017700 → TD-TC-017700.step1.purchase.json, TD-TC-017700.step2.reversal.json, TD-TC-017700.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1029' (October 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2910'; the file repeats '1029', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2910 (follow-on expiry as YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017432** (BR15_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017432.step1.purchase.json`, `TD-TC-017432.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017432.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567580359511602`**<br>• **Card Discretionary Block Data** = **`1029`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`174321`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017432.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5567580359511602`**<br>• **Card Discretionary Block Data** = **`1029`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`QLA1DR`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1029' (October 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2910'; the file repeats '1029', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `1029` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2910` - the expiry as YYMM (the original's MMYY `1029` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2910 (follow-on expiry as YYMM)<br><br>**Check by hand:** step 2, [TD-TC-017432.step2.reversal.json line 15](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017432.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-017561 → TD-TC-017561.step1.auth-only.json, TD-TC-017561.step2.completion.json, TD-TC-017561.step3.totals.json<br>TC-017562 → TD-TC-017562.step1.auth-only.json, TD-TC-017562.step2.totals.json<br>TC-017574 → TD-TC-017574.step1.auth-only.json, TD-TC-017574.step2.completion.json, TD-TC-017574.step3.totals.json<br>TC-017575 → TD-TC-017575.step1.auth-only.json, TD-TC-017575.step2.totals.json<br>TC-017587 → TD-TC-017587.step1.auth-only.json, TD-TC-017587.step2.completion.json, TD-TC-017587.step3.totals.json<br>TC-017588 → TD-TC-017588.step1.auth-only.json, TD-TC-017588.step2.totals.json<br>TC-017600 → TD-TC-017600.step1.auth-only.json, TD-TC-017600.step2.completion.json, TD-TC-017600.step3.totals.json<br>TC-017601 → TD-TC-017601.step1.auth-only.json, TD-TC-017601.step2.totals.json<br>TC-017613 → TD-TC-017613.step1.auth-only.json, TD-TC-017613.step2.completion.json, TD-TC-017613.step3.totals.json<br>TC-017614 → TD-TC-017614.step1.auth-only.json, TD-TC-017614.step2.totals.json<br>TC-017625 → TD-TC-017625.step1.auth-only.json, TD-TC-017625.step2.completion.json, TD-TC-017625.step3.totals.json<br>TC-017626 → TD-TC-017626.step1.auth-only.json, TD-TC-017626.step2.totals.json<br>TC-017636 → TD-TC-017636.step1.return.json, TD-TC-017636.step2.void-return.json, TD-TC-017636.step3.totals.json<br>TC-017645 → TD-TC-017645.step1.return.json, TD-TC-017645.step2.void-return.json, TD-TC-017645.step3.totals.json<br>TC-017654 → TD-TC-017654.step1.return.json, TD-TC-017654.step2.void-return.json, TD-TC-017654.step3.totals.json<br>TC-017663 → TD-TC-017663.step1.return.json, TD-TC-017663.step2.void-return.json, TD-TC-017663.step3.totals.json<br>TC-017672 → TD-TC-017672.step1.return.json, TD-TC-017672.step2.void-return.json, TD-TC-017672.step3.totals.json<br>TC-017680 → TD-TC-017680.step1.return.json, TD-TC-017680.step2.void-return.json, TD-TC-017680.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500 after the 1500 Purchase/Capture<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017561** (BR15_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017561.step1.auth-only.json`, `TD-TC-017561.step2.completion.json`, `TD-TC-017561.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017561.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5560995156878326`**<br>• **Card Discretionary Block Data** = **`30041016742535699512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`175611`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017561.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560995156878326`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`175611`**<br>• **Approval Number** = **`UWLYQ6`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-017561.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`FMFN3A4G`**<br>• **Software Version** = **`UHPX4Q68`**<br>• **Firmware Version** = **`RQ5FK6WH`**<br>• **Sequence Number** = **`175612`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500 after the 1500 Purchase/Capture<br><br>**Check by hand:** step 3, [TD-TC-017561.step3.totals.json line 5](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017561.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**114 TCs** (Main)<br>TC-017361 → TD-TC-017361.step1.purchase.json, TD-TC-017361.step2.reversal.json<br>TC-017362 → TD-TC-017362.step1.purchase.json, TD-TC-017362.step2.timeout-reversal.json<br>TC-017363 → TD-TC-017363.step1.purchase.json, TD-TC-017363.step2.timeout-reversal.json<br>TC-017371 → TD-TC-017371.step1.purchase.json, TD-TC-017371.step2.timeout-reversal.json, TD-TC-017371.step3.timeout-reversal.json<br>TC-017372 → TD-TC-017372.step1.purchase.json, TD-TC-017372.step2.timeout-reversal.json<br>TC-017383 → TD-TC-017383.json<br>TC-017399 → TD-TC-017399.step1.purchase.json, TD-TC-017399.step2.reversal.json<br>TC-017400 → TD-TC-017400.step1.purchase.json, TD-TC-017400.step2.reversal.json<br>TC-017401 → TD-TC-017401.step1.purchase.json, TD-TC-017401.step2.timeout-reversal.json<br>TC-017402 → TD-TC-017402.step1.purchase.json, TD-TC-017402.step2.timeout-reversal.json<br>TC-017410 → TD-TC-017410.step1.purchase.json, TD-TC-017410.step2.timeout-reversal.json, TD-TC-017410.step3.timeout-reversal.json<br>TC-017411 → TD-TC-017411.step1.purchase.json, TD-TC-017411.step2.timeout-reversal.json<br>TC-017432 → TD-TC-017432.step1.purchase.json, TD-TC-017432.step2.reversal.json<br>TC-017433 → TD-TC-017433.step1.purchase.json, TD-TC-017433.step2.reversal.json<br>TC-017434 → TD-TC-017434.step1.purchase.json, TD-TC-017434.step2.timeout-reversal.json<br>TC-017435 → TD-TC-017435.step1.purchase.json, TD-TC-017435.step2.timeout-reversal.json<br>TC-017443 → TD-TC-017443.step1.purchase.json, TD-TC-017443.step2.timeout-reversal.json, TD-TC-017443.step3.timeout-reversal.json<br>TC-017444 → TD-TC-017444.step1.purchase.json, TD-TC-017444.step2.timeout-reversal.json<br>TC-017465 → TD-TC-017465.step1.purchase.json, TD-TC-017465.step2.reversal.json<br>TC-017466 → TD-TC-017466.step1.purchase.json, TD-TC-017466.step2.reversal.json<br>TC-017467 → TD-TC-017467.step1.purchase.json, TD-TC-017467.step2.timeout-reversal.json<br>TC-017468 → TD-TC-017468.step1.purchase.json, TD-TC-017468.step2.timeout-reversal.json<br>TC-017476 → TD-TC-017476.step1.purchase.json, TD-TC-017476.step2.timeout-reversal.json, TD-TC-017476.step3.timeout-reversal.json<br>TC-017477 → TD-TC-017477.step1.purchase.json, TD-TC-017477.step2.timeout-reversal.json<br>TC-017498 → TD-TC-017498.step1.purchase.json, TD-TC-017498.step2.reversal.json<br>TC-017499 → TD-TC-017499.step1.purchase.json, TD-TC-017499.step2.reversal.json<br>TC-017500 → TD-TC-017500.step1.purchase.json, TD-TC-017500.step2.timeout-reversal.json<br>TC-017501 → TD-TC-017501.step1.purchase.json, TD-TC-017501.step2.timeout-reversal.json<br>TC-017507 → TD-TC-017507.step1.purchase.json, TD-TC-017507.step2.timeout-reversal.json, TD-TC-017507.step3.timeout-reversal.json<br>TC-017508 → TD-TC-017508.step1.purchase.json, TD-TC-017508.step2.timeout-reversal.json<br>TC-017531 → TD-TC-017531.step1.purchase.json, TD-TC-017531.step2.reversal.json<br>TC-017532 → TD-TC-017532.step1.purchase.json, TD-TC-017532.step2.reversal.json<br>TC-017533 → TD-TC-017533.step1.purchase.json, TD-TC-017533.step2.timeout-reversal.json<br>TC-017534 → TD-TC-017534.step1.purchase.json, TD-TC-017534.step2.timeout-reversal.json<br>TC-017542 → TD-TC-017542.step1.purchase.json, TD-TC-017542.step2.timeout-reversal.json, TD-TC-017542.step3.timeout-reversal.json<br>TC-017543 → TD-TC-017543.step1.purchase.json, TD-TC-017543.step2.timeout-reversal.json<br>TC-017554 → TD-TC-017554.step1.auth-only.json, TD-TC-017554.step2.completion.json<br>TC-017555 → TD-TC-017555.step1.auth-only.json, TD-TC-017555.step2.completion.json<br>TC-017564 → TD-TC-017564.step1.auth-only.json, TD-TC-017564.step2.completion.json<br>TC-017565 → TD-TC-017565.json<br>TC-017567 → TD-TC-017567.step1.auth-only.json, TD-TC-017567.step2.completion.json<br>TC-017568 → TD-TC-017568.step1.auth-only.json, TD-TC-017568.step2.completion.json<br>TC-017577 → TD-TC-017577.step1.auth-only.json, TD-TC-017577.step2.completion.json<br>TC-017578 → TD-TC-017578.json<br>TC-017580 → TD-TC-017580.step1.auth-only.json, TD-TC-017580.step2.completion.json<br>TC-017581 → TD-TC-017581.step1.auth-only.json, TD-TC-017581.step2.completion.json<br>TC-017590 → TD-TC-017590.step1.auth-only.json, TD-TC-017590.step2.completion.json<br>TC-017591 → TD-TC-017591.json<br>TC-017593 → TD-TC-017593.step1.auth-only.json, TD-TC-017593.step2.completion.json<br>TC-017594 → TD-TC-017594.step1.auth-only.json, TD-TC-017594.step2.completion.json<br>TC-017603 → TD-TC-017603.step1.auth-only.json, TD-TC-017603.step2.completion.json<br>TC-017604 → TD-TC-017604.json<br>TC-017606 → TD-TC-017606.step1.auth-only.json, TD-TC-017606.step2.completion.json<br>TC-017607 → TD-TC-017607.step1.auth-only.json, TD-TC-017607.step2.completion.json<br>TC-017615 → TD-TC-017615.step1.auth-only.json, TD-TC-017615.step2.completion.json<br>TC-017616 → TD-TC-017616.json<br>TC-017618 → TD-TC-017618.step1.auth-only.json, TD-TC-017618.step2.completion.json<br>TC-017619 → TD-TC-017619.step1.auth-only.json, TD-TC-017619.step2.completion.json<br>TC-017628 → TD-TC-017628.step1.auth-only.json, TD-TC-017628.step2.completion.json<br>TC-017629 → TD-TC-017629.json<br>TC-017632 → TD-TC-017632.step1.return.json, TD-TC-017632.step2.void-return.json<br>TC-017633 → TD-TC-017633.step1.return.json, TD-TC-017633.step2.void-return.json<br>TC-017635 → TD-TC-017635.step1.return.json, TD-TC-017635.step2.void-return.json, TD-TC-017635.step3.void-return.json<br>TC-017639 → TD-TC-017639.json<br>TC-017641 → TD-TC-017641.step1.return.json, TD-TC-017641.step2.void-return.json<br>TC-017642 → TD-TC-017642.step1.return.json, TD-TC-017642.step2.void-return.json<br>TC-017644 → TD-TC-017644.step1.return.json, TD-TC-017644.step2.void-return.json, TD-TC-017644.step3.void-return.json<br>TC-017648 → TD-TC-017648.json<br>TC-017650 → TD-TC-017650.step1.return.json, TD-TC-017650.step2.void-return.json<br>TC-017651 → TD-TC-017651.step1.return.json, TD-TC-017651.step2.void-return.json<br>TC-017653 → TD-TC-017653.step1.return.json, TD-TC-017653.step2.void-return.json, TD-TC-017653.step3.void-return.json<br>TC-017657 → TD-TC-017657.json<br>TC-017659 → TD-TC-017659.step1.return.json, TD-TC-017659.step2.void-return.json<br>TC-017660 → TD-TC-017660.step1.return.json, TD-TC-017660.step2.void-return.json<br>TC-017662 → TD-TC-017662.step1.return.json, TD-TC-017662.step2.void-return.json, TD-TC-017662.step3.void-return.json<br>TC-017666 → TD-TC-017666.json<br>TC-017668 → TD-TC-017668.step1.return.json, TD-TC-017668.step2.void-return.json<br>TC-017669 → TD-TC-017669.step1.return.json, TD-TC-017669.step2.void-return.json<br>TC-017671 → TD-TC-017671.step1.return.json, TD-TC-017671.step2.void-return.json, TD-TC-017671.step3.void-return.json<br>TC-017674 → TD-TC-017674.json<br>TC-017676 → TD-TC-017676.step1.return.json, TD-TC-017676.step2.void-return.json<br>TC-017677 → TD-TC-017677.step1.return.json, TD-TC-017677.step2.void-return.json<br>TC-017679 → TD-TC-017679.step1.return.json, TD-TC-017679.step2.void-return.json, TD-TC-017679.step3.void-return.json<br>TC-017683 → TD-TC-017683.json<br>TC-017691 → TD-TC-017691.step1.purchase.json, TD-TC-017691.step2.reversal.json, TD-TC-017691.step3.reversal.json<br>TC-017692 → TD-TC-017692.json<br>TC-017694 → TD-TC-017694.step1.purchase.json, TD-TC-017694.step2.reversal.json, TD-TC-017694.step3.reversal.json<br>TC-017695 → TD-TC-017695.json<br>TC-017697 → TD-TC-017697.step1.purchase.json, TD-TC-017697.step2.reversal.json, TD-TC-017697.step3.reversal.json<br>TC-017698 → TD-TC-017698.json<br>TC-017700 → TD-TC-017700.step1.purchase.json, TD-TC-017700.step2.reversal.json, TD-TC-017700.step3.reversal.json<br>TC-017701 → TD-TC-017701.json<br>TC-017703 → TD-TC-017703.step1.purchase.json, TD-TC-017703.step2.reversal.json, TD-TC-017703.step3.reversal.json<br>TC-017704 → TD-TC-017704.json<br>TC-017707 → TD-TC-017707.json<br>TC-017710 → TD-TC-017710.json<br>TC-017713 → TD-TC-017713.json<br>TC-017716 → TD-TC-017716.json<br>TC-017719 → TD-TC-017719.json<br>TC-017726 → TD-TC-017726.json<br>TC-017727 → TD-TC-017727.json<br>TC-017728 → TD-TC-017728.json<br>TC-017729 → TD-TC-017729.json<br>TC-017730 → TD-TC-017730.json<br>TC-017731 → TD-TC-017731.json<br>TC-017732 → TD-TC-017732.json<br>TC-017733 → TD-TC-017733.json<br>TC-017734 → TD-TC-017734.json<br>TC-017735 → TD-TC-017735.json<br>TC-017736 → TD-TC-017736.json<br>TC-017737 → TD-TC-017737.json<br>TC-017738 → TD-TC-017738.json<br>TC-017741 → TD-TC-017741.json<br>TC-017742 → TD-TC-017742.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-017360.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017361** (BR15_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-017361.step1.purchase.json`, `TD-TC-017361.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017361.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5533543508247297`**<br>• **Card Discretionary Block Data** = **`32011015187010569012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173611`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017361.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5533543508247297`**<br>• **Card Discretionary Block Data** = **`3201`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173611`**<br>• **Approval Number** = **`6VSP02`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-017361.step1.purchase.json line 10](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017361.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-017498 → TD-TC-017498.step1.purchase.json, TD-TC-017498.step2.reversal.json<br>TC-017499 → TD-TC-017499.step1.purchase.json, TD-TC-017499.step2.reversal.json<br>TC-017500 → TD-TC-017500.step1.purchase.json, TD-TC-017500.step2.timeout-reversal.json<br>TC-017501 → TD-TC-017501.step1.purchase.json, TD-TC-017501.step2.timeout-reversal.json<br>TC-017507 → TD-TC-017507.step1.purchase.json, TD-TC-017507.step2.timeout-reversal.json, TD-TC-017507.step3.timeout-reversal.json<br>TC-017508 → TD-TC-017508.step1.purchase.json, TD-TC-017508.step2.timeout-reversal.json<br>TC-017606 → TD-TC-017606.step1.auth-only.json, TD-TC-017606.step2.completion.json<br>TC-017607 → TD-TC-017607.step1.auth-only.json, TD-TC-017607.step2.completion.json<br>TC-017615 → TD-TC-017615.step1.auth-only.json, TD-TC-017615.step2.completion.json<br>TC-017616 → TD-TC-017616.json<br>TC-017668 → TD-TC-017668.step1.return.json, TD-TC-017668.step2.void-return.json<br>TC-017669 → TD-TC-017669.step1.return.json, TD-TC-017669.step2.void-return.json<br>TC-017671 → TD-TC-017671.step1.return.json, TD-TC-017671.step2.void-return.json, TD-TC-017671.step3.void-return.json<br>TC-017674 → TD-TC-017674.json<br>TC-017742 → TD-TC-017742.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017498** (BR15_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017498.step1.purchase.json`, `TD-TC-017498.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017498.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533489903129583`**<br>• **Card Discretionary Block Data** = **`0131`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`174981`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-017498.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5533489903129583`**<br>• **Card Discretionary Block Data** = **`0131`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`ATNVEY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-017498.step1.purchase.json line 58](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017498.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-017732 → TD-TC-017732.json<br>TC-017738 → TD-TC-017738.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017732** (BR15_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-017732.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5568171537524961`**<br>• **Card Discretionary Block Data** = **`29051019351301232012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177321`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-017732.json line 58](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017732.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-017742 → TD-TC-017742.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017742** (BR15_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-017742.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562180821161865`**<br>• **Card Discretionary Block Data** = **`0328`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177421`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-017742.json line 58](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017742.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**262 TCs** (Main)<br>TC-017348 → TD-TC-017348.json<br>TC-017349 → TD-TC-017349.json<br>TC-017350 → TD-TC-017350.json<br>TC-017351 → TD-TC-017351.json<br>TC-017352 → TD-TC-017352.json<br>TC-017353 → TD-TC-017353.json<br>TC-017355 → TD-TC-017355.json<br>TC-017356 → TD-TC-017356.json<br>TC-017357 → TD-TC-017357.json<br>TC-017358 → TD-TC-017358.json<br>TC-017364 → TD-TC-017364.json<br>TC-017366 → TD-TC-017366.json<br>TC-017367 → TD-TC-017367.json<br>TC-017368 → TD-TC-017368.json<br>TC-017369 → TD-TC-017369.step1.purchase.json, TD-TC-017369.step2.reversal.json<br>TC-017370 → TD-TC-017370.step1.purchase.json, TD-TC-017370.step2.timeout-reversal.json<br>TC-017373 → TD-TC-017373.step1.purchase.json, TD-TC-017373.step2.timeout-reversal.json<br>TC-017374 → TD-TC-017374.step1.purchase.json, TD-TC-017374.step2.timeout-reversal.json<br>TC-017375 → TD-TC-017375.step1.purchase.json, TD-TC-017375.step2.timeout-reversal.json, TD-TC-017375.step3.timeout-reversal.json, TD-TC-017375.step4.timeout-reversal.json<br>TC-017376 → TD-TC-017376.step1.purchase.json, TD-TC-017376.step2.reversal.json, TD-TC-017376.step3.totals.json<br>TC-017377 → TD-TC-017377.step1.purchase.json, TD-TC-017377.step2.totals.json<br>TC-017378 → TD-TC-017378.json<br>TC-017379 → TD-TC-017379.json<br>TC-017381 → TD-TC-017381.json<br>TC-017382 → TD-TC-017382.json<br>TC-017384 → TD-TC-017384.json<br>TC-017385 → TD-TC-017385.json<br>TC-017386 → TD-TC-017386.json<br>TC-017387 → TD-TC-017387.json<br>TC-017388 → TD-TC-017388.json<br>TC-017389 → TD-TC-017389.json<br>TC-017390 → TD-TC-017390.json<br>TC-017391 → TD-TC-017391.json<br>TC-017392 → TD-TC-017392.json<br>TC-017394 → TD-TC-017394.json<br>TC-017395 → TD-TC-017395.json<br>TC-017396 → TD-TC-017396.json<br>TC-017397 → TD-TC-017397.json<br>TC-017403 → TD-TC-017403.json<br>TC-017405 → TD-TC-017405.json<br>TC-017406 → TD-TC-017406.json<br>TC-017407 → TD-TC-017407.json<br>TC-017408 → TD-TC-017408.step1.purchase.json, TD-TC-017408.step2.reversal.json<br>TC-017409 → TD-TC-017409.step1.purchase.json, TD-TC-017409.step2.timeout-reversal.json<br>TC-017412 → TD-TC-017412.step1.purchase.json, TD-TC-017412.step2.timeout-reversal.json<br>TC-017413 → TD-TC-017413.step1.purchase.json, TD-TC-017413.step2.timeout-reversal.json<br>TC-017414 → TD-TC-017414.step1.purchase.json, TD-TC-017414.step2.timeout-reversal.json, TD-TC-017414.step3.timeout-reversal.json, TD-TC-017414.step4.timeout-reversal.json<br>TC-017415 → TD-TC-017415.step1.purchase.json, TD-TC-017415.step2.reversal.json, TD-TC-017415.step3.totals.json<br>TC-017416 → TD-TC-017416.step1.purchase.json, TD-TC-017416.step2.totals.json<br>TC-017417 → TD-TC-017417.json<br>TC-017418 → TD-TC-017418.json<br>TC-017420 → TD-TC-017420.json<br>TC-017421 → TD-TC-017421.json<br>TC-017422 → TD-TC-017422.json<br>TC-017423 → TD-TC-017423.json<br>TC-017424 → TD-TC-017424.json<br>TC-017425 → TD-TC-017425.json<br>TC-017427 → TD-TC-017427.json<br>TC-017428 → TD-TC-017428.json<br>TC-017429 → TD-TC-017429.json<br>TC-017430 → TD-TC-017430.json<br>TC-017436 → TD-TC-017436.json<br>TC-017438 → TD-TC-017438.json<br>TC-017439 → TD-TC-017439.json<br>TC-017440 → TD-TC-017440.json<br>TC-017441 → TD-TC-017441.step1.purchase.json, TD-TC-017441.step2.reversal.json<br>TC-017442 → TD-TC-017442.step1.purchase.json, TD-TC-017442.step2.timeout-reversal.json<br>TC-017445 → TD-TC-017445.step1.purchase.json, TD-TC-017445.step2.timeout-reversal.json<br>TC-017446 → TD-TC-017446.step1.purchase.json, TD-TC-017446.step2.timeout-reversal.json<br>TC-017447 → TD-TC-017447.step1.purchase.json, TD-TC-017447.step2.timeout-reversal.json, TD-TC-017447.step3.timeout-reversal.json, TD-TC-017447.step4.timeout-reversal.json<br>TC-017448 → TD-TC-017448.step1.purchase.json, TD-TC-017448.step2.reversal.json, TD-TC-017448.step3.totals.json<br>TC-017449 → TD-TC-017449.step1.purchase.json, TD-TC-017449.step2.totals.json<br>TC-017450 → TD-TC-017450.json<br>TC-017451 → TD-TC-017451.json<br>TC-017453 → TD-TC-017453.json<br>TC-017454 → TD-TC-017454.json<br>TC-017455 → TD-TC-017455.json<br>TC-017456 → TD-TC-017456.json<br>TC-017457 → TD-TC-017457.json<br>TC-017458 → TD-TC-017458.json<br>TC-017460 → TD-TC-017460.json<br>TC-017461 → TD-TC-017461.json<br>TC-017462 → TD-TC-017462.json<br>TC-017463 → TD-TC-017463.json<br>TC-017469 → TD-TC-017469.json<br>TC-017471 → TD-TC-017471.json<br>TC-017472 → TD-TC-017472.json<br>TC-017473 → TD-TC-017473.json<br>TC-017474 → TD-TC-017474.step1.purchase.json, TD-TC-017474.step2.reversal.json<br>TC-017475 → TD-TC-017475.step1.purchase.json, TD-TC-017475.step2.timeout-reversal.json<br>TC-017478 → TD-TC-017478.step1.purchase.json, TD-TC-017478.step2.timeout-reversal.json<br>TC-017479 → TD-TC-017479.step1.purchase.json, TD-TC-017479.step2.timeout-reversal.json<br>TC-017480 → TD-TC-017480.step1.purchase.json, TD-TC-017480.step2.timeout-reversal.json, TD-TC-017480.step3.timeout-reversal.json, TD-TC-017480.step4.timeout-reversal.json<br>TC-017481 → TD-TC-017481.step1.purchase.json, TD-TC-017481.step2.reversal.json, TD-TC-017481.step3.totals.json<br>TC-017482 → TD-TC-017482.step1.purchase.json, TD-TC-017482.step2.totals.json<br>TC-017483 → TD-TC-017483.json<br>TC-017484 → TD-TC-017484.json<br>TC-017486 → TD-TC-017486.json<br>TC-017487 → TD-TC-017487.json<br>TC-017488 → TD-TC-017488.json<br>TC-017489 → TD-TC-017489.json<br>TC-017490 → TD-TC-017490.json<br>TC-017491 → TD-TC-017491.json<br>TC-017493 → TD-TC-017493.json<br>TC-017494 → TD-TC-017494.json<br>TC-017495 → TD-TC-017495.json<br>TC-017496 → TD-TC-017496.json<br>TC-017502 → TD-TC-017502.json<br>TC-017503 → TD-TC-017503.json<br>TC-017504 → TD-TC-017504.json<br>TC-017505 → TD-TC-017505.step1.purchase.json, TD-TC-017505.step2.reversal.json<br>TC-017506 → TD-TC-017506.step1.purchase.json, TD-TC-017506.step2.timeout-reversal.json<br>TC-017509 → TD-TC-017509.step1.purchase.json, TD-TC-017509.step2.timeout-reversal.json<br>TC-017510 → TD-TC-017510.step1.purchase.json, TD-TC-017510.step2.timeout-reversal.json<br>TC-017511 → TD-TC-017511.step1.purchase.json, TD-TC-017511.step2.timeout-reversal.json, TD-TC-017511.step3.timeout-reversal.json, TD-TC-017511.step4.timeout-reversal.json<br>TC-017512 → TD-TC-017512.step1.purchase.json, TD-TC-017512.step2.reversal.json, TD-TC-017512.step3.totals.json<br>TC-017513 → TD-TC-017513.step1.purchase.json, TD-TC-017513.step2.totals.json<br>TC-017514 → TD-TC-017514.json<br>TC-017515 → TD-TC-017515.json<br>TC-017518 → TD-TC-017518.json<br>TC-017519 → TD-TC-017519.json<br>TC-017520 → TD-TC-017520.json<br>TC-017521 → TD-TC-017521.json<br>TC-017522 → TD-TC-017522.json<br>TC-017523 → TD-TC-017523.json<br>TC-017524 → TD-TC-017524.json<br>TC-017526 → TD-TC-017526.json<br>TC-017527 → TD-TC-017527.json<br>TC-017528 → TD-TC-017528.json<br>TC-017529 → TD-TC-017529.json<br>TC-017535 → TD-TC-017535.json<br>TC-017537 → TD-TC-017537.json<br>TC-017538 → TD-TC-017538.json<br>TC-017539 → TD-TC-017539.json<br>TC-017540 → TD-TC-017540.step1.purchase.json, TD-TC-017540.step2.reversal.json<br>TC-017541 → TD-TC-017541.step1.purchase.json, TD-TC-017541.step2.timeout-reversal.json<br>TC-017544 → TD-TC-017544.step1.purchase.json, TD-TC-017544.step2.timeout-reversal.json<br>TC-017545 → TD-TC-017545.step1.purchase.json, TD-TC-017545.step2.timeout-reversal.json<br>TC-017546 → TD-TC-017546.step1.purchase.json, TD-TC-017546.step2.timeout-reversal.json, TD-TC-017546.step3.timeout-reversal.json, TD-TC-017546.step4.timeout-reversal.json<br>TC-017547 → TD-TC-017547.step1.purchase.json, TD-TC-017547.step2.reversal.json, TD-TC-017547.step3.totals.json<br>TC-017548 → TD-TC-017548.step1.purchase.json, TD-TC-017548.step2.totals.json<br>TC-017549 → TD-TC-017549.json<br>TC-017550 → TD-TC-017550.json<br>TC-017552 → TD-TC-017552.step1.auth-only.json, TD-TC-017552.step2.completion.json<br>TC-017553 → TD-TC-017553.json<br>TC-017556 → TD-TC-017556.step1.auth-only.json, TD-TC-017556.step2.completion.json<br>TC-017557 → TD-TC-017557.step1.auth-only.json, TD-TC-017557.step2.completion.json, TD-TC-017557.step3.reversal.json<br>TC-017558 → TD-TC-017558.step1.auth-only.json, TD-TC-017558.step2.completion.json, TD-TC-017558.step3.timeout-reversal.json<br>TC-017559 → TD-TC-017559.step1.auth-only.json, TD-TC-017559.step2.completion.json<br>TC-017560 → TD-TC-017560.step1.auth-only.json, TD-TC-017560.step2.completion.json<br>TC-017561 → TD-TC-017561.step1.auth-only.json, TD-TC-017561.step2.completion.json, TD-TC-017561.step3.totals.json<br>TC-017562 → TD-TC-017562.step1.auth-only.json, TD-TC-017562.step2.totals.json<br>TC-017566 → TD-TC-017566.json<br>TC-017569 → TD-TC-017569.step1.auth-only.json, TD-TC-017569.step2.completion.json<br>TC-017570 → TD-TC-017570.step1.auth-only.json, TD-TC-017570.step2.completion.json, TD-TC-017570.step3.reversal.json<br>TC-017571 → TD-TC-017571.step1.auth-only.json, TD-TC-017571.step2.completion.json, TD-TC-017571.step3.timeout-reversal.json<br>TC-017572 → TD-TC-017572.step1.auth-only.json, TD-TC-017572.step2.completion.json<br>TC-017573 → TD-TC-017573.step1.auth-only.json, TD-TC-017573.step2.completion.json<br>TC-017574 → TD-TC-017574.step1.auth-only.json, TD-TC-017574.step2.completion.json, TD-TC-017574.step3.totals.json<br>TC-017575 → TD-TC-017575.step1.auth-only.json, TD-TC-017575.step2.totals.json<br>TC-017579 → TD-TC-017579.json<br>TC-017582 → TD-TC-017582.step1.auth-only.json, TD-TC-017582.step2.completion.json<br>TC-017583 → TD-TC-017583.step1.auth-only.json, TD-TC-017583.step2.completion.json, TD-TC-017583.step3.reversal.json<br>TC-017584 → TD-TC-017584.step1.auth-only.json, TD-TC-017584.step2.completion.json, TD-TC-017584.step3.timeout-reversal.json<br>TC-017585 → TD-TC-017585.step1.auth-only.json, TD-TC-017585.step2.completion.json<br>TC-017586 → TD-TC-017586.step1.auth-only.json, TD-TC-017586.step2.completion.json<br>TC-017587 → TD-TC-017587.step1.auth-only.json, TD-TC-017587.step2.completion.json, TD-TC-017587.step3.totals.json<br>TC-017588 → TD-TC-017588.step1.auth-only.json, TD-TC-017588.step2.totals.json<br>TC-017592 → TD-TC-017592.json<br>TC-017595 → TD-TC-017595.step1.auth-only.json, TD-TC-017595.step2.completion.json<br>TC-017596 → TD-TC-017596.step1.auth-only.json, TD-TC-017596.step2.completion.json, TD-TC-017596.step3.reversal.json<br>TC-017597 → TD-TC-017597.step1.auth-only.json, TD-TC-017597.step2.completion.json, TD-TC-017597.step3.timeout-reversal.json<br>TC-017598 → TD-TC-017598.step1.auth-only.json, TD-TC-017598.step2.completion.json<br>TC-017599 → TD-TC-017599.step1.auth-only.json, TD-TC-017599.step2.completion.json<br>TC-017600 → TD-TC-017600.step1.auth-only.json, TD-TC-017600.step2.completion.json, TD-TC-017600.step3.totals.json<br>TC-017601 → TD-TC-017601.step1.auth-only.json, TD-TC-017601.step2.totals.json<br>TC-017605 → TD-TC-017605.json<br>TC-017608 → TD-TC-017608.step1.auth-only.json, TD-TC-017608.step2.completion.json<br>TC-017609 → TD-TC-017609.step1.auth-only.json, TD-TC-017609.step2.completion.json, TD-TC-017609.step3.reversal.json<br>TC-017610 → TD-TC-017610.step1.auth-only.json, TD-TC-017610.step2.completion.json, TD-TC-017610.step3.timeout-reversal.json<br>TC-017611 → TD-TC-017611.step1.auth-only.json, TD-TC-017611.step2.completion.json<br>TC-017612 → TD-TC-017612.step1.auth-only.json, TD-TC-017612.step2.completion.json<br>TC-017613 → TD-TC-017613.step1.auth-only.json, TD-TC-017613.step2.completion.json, TD-TC-017613.step3.totals.json<br>TC-017614 → TD-TC-017614.step1.auth-only.json, TD-TC-017614.step2.totals.json<br>TC-017617 → TD-TC-017617.json<br>TC-017620 → TD-TC-017620.step1.auth-only.json, TD-TC-017620.step2.completion.json<br>TC-017621 → TD-TC-017621.step1.auth-only.json, TD-TC-017621.step2.completion.json, TD-TC-017621.step3.reversal.json<br>TC-017622 → TD-TC-017622.step1.auth-only.json, TD-TC-017622.step2.completion.json, TD-TC-017622.step3.timeout-reversal.json<br>TC-017623 → TD-TC-017623.step1.auth-only.json, TD-TC-017623.step2.completion.json<br>TC-017624 → TD-TC-017624.step1.auth-only.json, TD-TC-017624.step2.completion.json<br>TC-017625 → TD-TC-017625.step1.auth-only.json, TD-TC-017625.step2.completion.json, TD-TC-017625.step3.totals.json<br>TC-017626 → TD-TC-017626.step1.auth-only.json, TD-TC-017626.step2.totals.json<br>TC-017630 → TD-TC-017630.step1.return.json, TD-TC-017630.step2.void-return.json<br>TC-017631 → TD-TC-017631.json<br>TC-017634 → TD-TC-017634.step1.return.json, TD-TC-017634.step2.void-return.json<br>TC-017636 → TD-TC-017636.step1.return.json, TD-TC-017636.step2.void-return.json, TD-TC-017636.step3.totals.json<br>TC-017637 → TD-TC-017637.step1.return.json, TD-TC-017637.step2.totals.json<br>TC-017640 → TD-TC-017640.json<br>TC-017643 → TD-TC-017643.step1.return.json, TD-TC-017643.step2.void-return.json<br>TC-017645 → TD-TC-017645.step1.return.json, TD-TC-017645.step2.void-return.json, TD-TC-017645.step3.totals.json<br>TC-017646 → TD-TC-017646.step1.return.json, TD-TC-017646.step2.totals.json<br>TC-017649 → TD-TC-017649.json<br>TC-017652 → TD-TC-017652.step1.return.json, TD-TC-017652.step2.void-return.json<br>TC-017654 → TD-TC-017654.step1.return.json, TD-TC-017654.step2.void-return.json, TD-TC-017654.step3.totals.json<br>TC-017655 → TD-TC-017655.step1.return.json, TD-TC-017655.step2.totals.json<br>TC-017658 → TD-TC-017658.json<br>TC-017661 → TD-TC-017661.step1.return.json, TD-TC-017661.step2.void-return.json<br>TC-017663 → TD-TC-017663.step1.return.json, TD-TC-017663.step2.void-return.json, TD-TC-017663.step3.totals.json<br>TC-017664 → TD-TC-017664.step1.return.json, TD-TC-017664.step2.totals.json<br>TC-017667 → TD-TC-017667.json<br>TC-017670 → TD-TC-017670.step1.return.json, TD-TC-017670.step2.void-return.json<br>TC-017672 → TD-TC-017672.step1.return.json, TD-TC-017672.step2.void-return.json, TD-TC-017672.step3.totals.json<br>TC-017673 → TD-TC-017673.step1.return.json, TD-TC-017673.step2.totals.json<br>TC-017675 → TD-TC-017675.json<br>TC-017678 → TD-TC-017678.step1.return.json, TD-TC-017678.step2.void-return.json<br>TC-017680 → TD-TC-017680.step1.return.json, TD-TC-017680.step2.void-return.json, TD-TC-017680.step3.totals.json<br>TC-017681 → TD-TC-017681.step1.return.json, TD-TC-017681.step2.totals.json<br>TC-017684 → TD-TC-017684.json<br>TC-017685 → TD-TC-017685.json<br>TC-017686 → TD-TC-017686.json<br>TC-017687 → TD-TC-017687.json<br>TC-017688 → TD-TC-017688.json<br>TC-017689 → TD-TC-017689.json<br>TC-017693 → TD-TC-017693.json<br>TC-017696 → TD-TC-017696.json<br>TC-017699 → TD-TC-017699.json<br>TC-017702 → TD-TC-017702.json<br>TC-017705 → TD-TC-017705.json<br>TC-017706 → TD-TC-017706.json<br>TC-017708 → TD-TC-017708.json<br>TC-017709 → TD-TC-017709.json<br>TC-017711 → TD-TC-017711.json<br>TC-017712 → TD-TC-017712.json<br>TC-017714 → TD-TC-017714.json<br>TC-017715 → TD-TC-017715.json<br>TC-017717 → TD-TC-017717.json<br>TC-017718 → TD-TC-017718.json<br>TC-017720 → TD-TC-017720.json<br>TC-017721 → TD-TC-017721.json<br>TC-017722 → TD-TC-017722.json<br>TC-017723 → TD-TC-017723.json<br>TC-017724 → TD-TC-017724.json<br>TC-017743 → TD-TC-017743.json<br>TC-017744 → TD-TC-017744.json<br>TC-017745 → TD-TC-017745.json<br>TC-017746 → TD-TC-017746.json<br>TC-017747 → TD-TC-017747.json<br>TC-017748 → TD-TC-017748.json<br>TC-017749 → TD-TC-017749.json<br>TC-017750 → TD-TC-017750.json<br>TC-017751 → TD-TC-017751.json<br>TC-017752 → TD-TC-017752.json<br>TC-017753 → TD-TC-017753.json<br>TC-017754 → TD-TC-017754.json<br>TC-017755 → TD-TC-017755.json<br>TC-017756 → TD-TC-017756.json<br>TC-017757 → TD-TC-017757.json<br>TC-017758 → TD-TC-017758.json<br>TC-017759 → TD-TC-017759.json<br>TC-017760 → TD-TC-017760.json<br>TC-017761 → TD-TC-017761.json<br>TC-017762 → TD-TC-017762.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-017347.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017348** (BR15_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017348.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5564206687405720`**<br>• **Card Discretionary Block Data** = **`28021019414459137312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173481`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-017348.json line 10](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017348.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-017486 → TD-TC-017486.json<br>TC-017487 → TD-TC-017487.json<br>TC-017488 → TD-TC-017488.json<br>TC-017489 → TD-TC-017489.json<br>TC-017490 → TD-TC-017490.json<br>TC-017491 → TD-TC-017491.json<br>TC-017493 → TD-TC-017493.json<br>TC-017494 → TD-TC-017494.json<br>TC-017495 → TD-TC-017495.json<br>TC-017496 → TD-TC-017496.json<br>TC-017502 → TD-TC-017502.json<br>TC-017503 → TD-TC-017503.json<br>TC-017504 → TD-TC-017504.json<br>TC-017505 → TD-TC-017505.step1.purchase.json, TD-TC-017505.step2.reversal.json<br>TC-017506 → TD-TC-017506.step1.purchase.json, TD-TC-017506.step2.timeout-reversal.json<br>TC-017509 → TD-TC-017509.step1.purchase.json, TD-TC-017509.step2.timeout-reversal.json<br>TC-017510 → TD-TC-017510.step1.purchase.json, TD-TC-017510.step2.timeout-reversal.json<br>TC-017511 → TD-TC-017511.step1.purchase.json, TD-TC-017511.step2.timeout-reversal.json, TD-TC-017511.step3.timeout-reversal.json, TD-TC-017511.step4.timeout-reversal.json<br>TC-017512 → TD-TC-017512.step1.purchase.json, TD-TC-017512.step2.reversal.json, TD-TC-017512.step3.totals.json<br>TC-017513 → TD-TC-017513.step1.purchase.json, TD-TC-017513.step2.totals.json<br>TC-017514 → TD-TC-017514.json<br>TC-017515 → TD-TC-017515.json<br>TC-017518 → TD-TC-017518.json<br>TC-017605 → TD-TC-017605.json<br>TC-017608 → TD-TC-017608.step1.auth-only.json, TD-TC-017608.step2.completion.json<br>TC-017609 → TD-TC-017609.step1.auth-only.json, TD-TC-017609.step2.completion.json, TD-TC-017609.step3.reversal.json<br>TC-017610 → TD-TC-017610.step1.auth-only.json, TD-TC-017610.step2.completion.json, TD-TC-017610.step3.timeout-reversal.json<br>TC-017611 → TD-TC-017611.step1.auth-only.json, TD-TC-017611.step2.completion.json<br>TC-017612 → TD-TC-017612.step1.auth-only.json, TD-TC-017612.step2.completion.json<br>TC-017613 → TD-TC-017613.step1.auth-only.json, TD-TC-017613.step2.completion.json, TD-TC-017613.step3.totals.json<br>TC-017614 → TD-TC-017614.step1.auth-only.json, TD-TC-017614.step2.totals.json<br>TC-017667 → TD-TC-017667.json<br>TC-017670 → TD-TC-017670.step1.return.json, TD-TC-017670.step2.void-return.json<br>TC-017672 → TD-TC-017672.step1.return.json, TD-TC-017672.step2.void-return.json, TD-TC-017672.step3.totals.json<br>TC-017673 → TD-TC-017673.step1.return.json, TD-TC-017673.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532603637630689`**<br>• **Card Discretionary Block Data** = **`0230`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`174861`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-017486.json line 58](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017486.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-017377 → TD-TC-017377.step1.purchase.json, TD-TC-017377.step2.totals.json<br>TC-017416 → TD-TC-017416.step1.purchase.json, TD-TC-017416.step2.totals.json<br>TC-017449 → TD-TC-017449.step1.purchase.json, TD-TC-017449.step2.totals.json<br>TC-017482 → TD-TC-017482.step1.purchase.json, TD-TC-017482.step2.totals.json<br>TC-017513 → TD-TC-017513.step1.purchase.json, TD-TC-017513.step2.totals.json<br>TC-017548 → TD-TC-017548.step1.purchase.json, TD-TC-017548.step2.totals.json<br>TC-017561 → TD-TC-017561.step1.auth-only.json, TD-TC-017561.step2.completion.json, TD-TC-017561.step3.totals.json<br>TC-017562 → TD-TC-017562.step1.auth-only.json, TD-TC-017562.step2.totals.json<br>TC-017574 → TD-TC-017574.step1.auth-only.json, TD-TC-017574.step2.completion.json, TD-TC-017574.step3.totals.json<br>TC-017575 → TD-TC-017575.step1.auth-only.json, TD-TC-017575.step2.totals.json<br>TC-017587 → TD-TC-017587.step1.auth-only.json, TD-TC-017587.step2.completion.json, TD-TC-017587.step3.totals.json<br>TC-017588 → TD-TC-017588.step1.auth-only.json, TD-TC-017588.step2.totals.json<br>TC-017600 → TD-TC-017600.step1.auth-only.json, TD-TC-017600.step2.completion.json, TD-TC-017600.step3.totals.json<br>TC-017601 → TD-TC-017601.step1.auth-only.json, TD-TC-017601.step2.totals.json<br>TC-017613 → TD-TC-017613.step1.auth-only.json, TD-TC-017613.step2.completion.json, TD-TC-017613.step3.totals.json<br>TC-017614 → TD-TC-017614.step1.auth-only.json, TD-TC-017614.step2.totals.json<br>TC-017625 → TD-TC-017625.step1.auth-only.json, TD-TC-017625.step2.completion.json, TD-TC-017625.step3.totals.json<br>TC-017626 → TD-TC-017626.step1.auth-only.json, TD-TC-017626.step2.totals.json<br>TC-017636 → TD-TC-017636.step1.return.json, TD-TC-017636.step2.void-return.json, TD-TC-017636.step3.totals.json<br>TC-017637 → TD-TC-017637.step1.return.json, TD-TC-017637.step2.totals.json<br>TC-017645 → TD-TC-017645.step1.return.json, TD-TC-017645.step2.void-return.json, TD-TC-017645.step3.totals.json<br>TC-017646 → TD-TC-017646.step1.return.json, TD-TC-017646.step2.totals.json<br>TC-017654 → TD-TC-017654.step1.return.json, TD-TC-017654.step2.void-return.json, TD-TC-017654.step3.totals.json<br>TC-017655 → TD-TC-017655.step1.return.json, TD-TC-017655.step2.totals.json<br>TC-017663 → TD-TC-017663.step1.return.json, TD-TC-017663.step2.void-return.json, TD-TC-017663.step3.totals.json<br>TC-017664 → TD-TC-017664.step1.return.json, TD-TC-017664.step2.totals.json<br>TC-017672 → TD-TC-017672.step1.return.json, TD-TC-017672.step2.void-return.json, TD-TC-017672.step3.totals.json<br>TC-017673 → TD-TC-017673.step1.return.json, TD-TC-017673.step2.totals.json<br>TC-017680 → TD-TC-017680.step1.return.json, TD-TC-017680.step2.void-return.json, TD-TC-017680.step3.totals.json<br>TC-017681 → TD-TC-017681.step1.return.json, TD-TC-017681.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017377** (BR15_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-017377.step1.purchase.json`, `TD-TC-017377.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017377.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567465475526264`**<br>• **Card Discretionary Block Data** = **`28091018652721960512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017377.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`XSS6PHBP`**<br>• **Software Version** = **`HM9TZRF0`**<br>• **Firmware Version** = **`HDI6F5N2`**<br>• **Sequence Number** = **`173772`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-017377.step2.totals.json line 20](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017377.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-017384 → TD-TC-017384.json<br>TC-017746 → TD-TC-017746.json<br>TC-017756 → TD-TC-017756.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017384** (BR15_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-017384.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5560839462331804`**<br>• **Card Discretionary Block Data** = **`3201`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173841`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-017384.json line 23](<../../../../30_11_11_full_run/buypass_fleet/test_data/TD-TC-017384.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-017726 → TD-TC-017726.json<br>TC-017742 → TD-TC-017742.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-017383.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017726** (BR15_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-017726.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569474858736803`**<br>• **Card Discretionary Block Data** = **`28071010473356423412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177261`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 344](<../../../../30_11_11_full_run/buypass_fleet/test_cases/test_cases.jsonl#L344>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**116 TCs** (Main)<br>TC-017369 → TD-TC-017369.step1.purchase.json, TD-TC-017369.step2.reversal.json<br>TC-017370 → TD-TC-017370.step1.purchase.json, TD-TC-017370.step2.timeout-reversal.json<br>TC-017371 → TD-TC-017371.step1.purchase.json, TD-TC-017371.step2.timeout-reversal.json, TD-TC-017371.step3.timeout-reversal.json<br>TC-017373 → TD-TC-017373.step1.purchase.json, TD-TC-017373.step2.timeout-reversal.json<br>TC-017374 → TD-TC-017374.step1.purchase.json, TD-TC-017374.step2.timeout-reversal.json<br>TC-017375 → TD-TC-017375.step1.purchase.json, TD-TC-017375.step2.timeout-reversal.json, TD-TC-017375.step3.timeout-reversal.json, TD-TC-017375.step4.timeout-reversal.json<br>TC-017376 → TD-TC-017376.step1.purchase.json, TD-TC-017376.step2.reversal.json, TD-TC-017376.step3.totals.json<br>TC-017384 → TD-TC-017384.json<br>TC-017385 → TD-TC-017385.json<br>TC-017386 → TD-TC-017386.json<br>TC-017408 → TD-TC-017408.step1.purchase.json, TD-TC-017408.step2.reversal.json<br>TC-017409 → TD-TC-017409.step1.purchase.json, TD-TC-017409.step2.timeout-reversal.json<br>TC-017410 → TD-TC-017410.step1.purchase.json, TD-TC-017410.step2.timeout-reversal.json, TD-TC-017410.step3.timeout-reversal.json<br>TC-017412 → TD-TC-017412.step1.purchase.json, TD-TC-017412.step2.timeout-reversal.json<br>TC-017413 → TD-TC-017413.step1.purchase.json, TD-TC-017413.step2.timeout-reversal.json<br>TC-017414 → TD-TC-017414.step1.purchase.json, TD-TC-017414.step2.timeout-reversal.json, TD-TC-017414.step3.timeout-reversal.json, TD-TC-017414.step4.timeout-reversal.json<br>TC-017415 → TD-TC-017415.step1.purchase.json, TD-TC-017415.step2.reversal.json, TD-TC-017415.step3.totals.json<br>TC-017441 → TD-TC-017441.step1.purchase.json, TD-TC-017441.step2.reversal.json<br>TC-017442 → TD-TC-017442.step1.purchase.json, TD-TC-017442.step2.timeout-reversal.json<br>TC-017443 → TD-TC-017443.step1.purchase.json, TD-TC-017443.step2.timeout-reversal.json, TD-TC-017443.step3.timeout-reversal.json<br>TC-017445 → TD-TC-017445.step1.purchase.json, TD-TC-017445.step2.timeout-reversal.json<br>TC-017446 → TD-TC-017446.step1.purchase.json, TD-TC-017446.step2.timeout-reversal.json<br>TC-017447 → TD-TC-017447.step1.purchase.json, TD-TC-017447.step2.timeout-reversal.json, TD-TC-017447.step3.timeout-reversal.json, TD-TC-017447.step4.timeout-reversal.json<br>TC-017448 → TD-TC-017448.step1.purchase.json, TD-TC-017448.step2.reversal.json, TD-TC-017448.step3.totals.json<br>TC-017474 → TD-TC-017474.step1.purchase.json, TD-TC-017474.step2.reversal.json<br>TC-017475 → TD-TC-017475.step1.purchase.json, TD-TC-017475.step2.timeout-reversal.json<br>TC-017476 → TD-TC-017476.step1.purchase.json, TD-TC-017476.step2.timeout-reversal.json, TD-TC-017476.step3.timeout-reversal.json<br>TC-017478 → TD-TC-017478.step1.purchase.json, TD-TC-017478.step2.timeout-reversal.json<br>TC-017479 → TD-TC-017479.step1.purchase.json, TD-TC-017479.step2.timeout-reversal.json<br>TC-017480 → TD-TC-017480.step1.purchase.json, TD-TC-017480.step2.timeout-reversal.json, TD-TC-017480.step3.timeout-reversal.json, TD-TC-017480.step4.timeout-reversal.json<br>TC-017481 → TD-TC-017481.step1.purchase.json, TD-TC-017481.step2.reversal.json, TD-TC-017481.step3.totals.json<br>TC-017505 → TD-TC-017505.step1.purchase.json, TD-TC-017505.step2.reversal.json<br>TC-017506 → TD-TC-017506.step1.purchase.json, TD-TC-017506.step2.timeout-reversal.json<br>TC-017507 → TD-TC-017507.step1.purchase.json, TD-TC-017507.step2.timeout-reversal.json, TD-TC-017507.step3.timeout-reversal.json<br>TC-017509 → TD-TC-017509.step1.purchase.json, TD-TC-017509.step2.timeout-reversal.json<br>TC-017510 → TD-TC-017510.step1.purchase.json, TD-TC-017510.step2.timeout-reversal.json<br>TC-017511 → TD-TC-017511.step1.purchase.json, TD-TC-017511.step2.timeout-reversal.json, TD-TC-017511.step3.timeout-reversal.json, TD-TC-017511.step4.timeout-reversal.json<br>TC-017512 → TD-TC-017512.step1.purchase.json, TD-TC-017512.step2.reversal.json, TD-TC-017512.step3.totals.json<br>TC-017540 → TD-TC-017540.step1.purchase.json, TD-TC-017540.step2.reversal.json<br>TC-017541 → TD-TC-017541.step1.purchase.json, TD-TC-017541.step2.timeout-reversal.json<br>TC-017542 → TD-TC-017542.step1.purchase.json, TD-TC-017542.step2.timeout-reversal.json, TD-TC-017542.step3.timeout-reversal.json<br>TC-017544 → TD-TC-017544.step1.purchase.json, TD-TC-017544.step2.timeout-reversal.json<br>TC-017545 → TD-TC-017545.step1.purchase.json, TD-TC-017545.step2.timeout-reversal.json<br>TC-017546 → TD-TC-017546.step1.purchase.json, TD-TC-017546.step2.timeout-reversal.json, TD-TC-017546.step3.timeout-reversal.json, TD-TC-017546.step4.timeout-reversal.json<br>TC-017547 → TD-TC-017547.step1.purchase.json, TD-TC-017547.step2.reversal.json, TD-TC-017547.step3.totals.json<br>TC-017557 → TD-TC-017557.step1.auth-only.json, TD-TC-017557.step2.completion.json, TD-TC-017557.step3.reversal.json<br>TC-017558 → TD-TC-017558.step1.auth-only.json, TD-TC-017558.step2.completion.json, TD-TC-017558.step3.timeout-reversal.json<br>TC-017570 → TD-TC-017570.step1.auth-only.json, TD-TC-017570.step2.completion.json, TD-TC-017570.step3.reversal.json<br>TC-017571 → TD-TC-017571.step1.auth-only.json, TD-TC-017571.step2.completion.json, TD-TC-017571.step3.timeout-reversal.json<br>TC-017583 → TD-TC-017583.step1.auth-only.json, TD-TC-017583.step2.completion.json, TD-TC-017583.step3.reversal.json<br>TC-017584 → TD-TC-017584.step1.auth-only.json, TD-TC-017584.step2.completion.json, TD-TC-017584.step3.timeout-reversal.json<br>TC-017596 → TD-TC-017596.step1.auth-only.json, TD-TC-017596.step2.completion.json, TD-TC-017596.step3.reversal.json<br>TC-017597 → TD-TC-017597.step1.auth-only.json, TD-TC-017597.step2.completion.json, TD-TC-017597.step3.timeout-reversal.json<br>TC-017609 → TD-TC-017609.step1.auth-only.json, TD-TC-017609.step2.completion.json, TD-TC-017609.step3.reversal.json<br>TC-017610 → TD-TC-017610.step1.auth-only.json, TD-TC-017610.step2.completion.json, TD-TC-017610.step3.timeout-reversal.json<br>TC-017621 → TD-TC-017621.step1.auth-only.json, TD-TC-017621.step2.completion.json, TD-TC-017621.step3.reversal.json<br>TC-017622 → TD-TC-017622.step1.auth-only.json, TD-TC-017622.step2.completion.json, TD-TC-017622.step3.timeout-reversal.json<br>TC-017630 → TD-TC-017630.step1.return.json, TD-TC-017630.step2.void-return.json<br>TC-017631 → TD-TC-017631.json<br>TC-017632 → TD-TC-017632.step1.return.json, TD-TC-017632.step2.void-return.json<br>TC-017633 → TD-TC-017633.step1.return.json, TD-TC-017633.step2.void-return.json<br>TC-017634 → TD-TC-017634.step1.return.json, TD-TC-017634.step2.void-return.json<br>TC-017635 → TD-TC-017635.step1.return.json, TD-TC-017635.step2.void-return.json, TD-TC-017635.step3.void-return.json<br>TC-017636 → TD-TC-017636.step1.return.json, TD-TC-017636.step2.void-return.json, TD-TC-017636.step3.totals.json<br>TC-017637 → TD-TC-017637.step1.return.json, TD-TC-017637.step2.totals.json<br>TC-017640 → TD-TC-017640.json<br>TC-017641 → TD-TC-017641.step1.return.json, TD-TC-017641.step2.void-return.json<br>TC-017642 → TD-TC-017642.step1.return.json, TD-TC-017642.step2.void-return.json<br>TC-017643 → TD-TC-017643.step1.return.json, TD-TC-017643.step2.void-return.json<br>TC-017644 → TD-TC-017644.step1.return.json, TD-TC-017644.step2.void-return.json, TD-TC-017644.step3.void-return.json<br>TC-017645 → TD-TC-017645.step1.return.json, TD-TC-017645.step2.void-return.json, TD-TC-017645.step3.totals.json<br>TC-017646 → TD-TC-017646.step1.return.json, TD-TC-017646.step2.totals.json<br>TC-017649 → TD-TC-017649.json<br>TC-017650 → TD-TC-017650.step1.return.json, TD-TC-017650.step2.void-return.json<br>TC-017651 → TD-TC-017651.step1.return.json, TD-TC-017651.step2.void-return.json<br>TC-017652 → TD-TC-017652.step1.return.json, TD-TC-017652.step2.void-return.json<br>TC-017653 → TD-TC-017653.step1.return.json, TD-TC-017653.step2.void-return.json, TD-TC-017653.step3.void-return.json<br>TC-017654 → TD-TC-017654.step1.return.json, TD-TC-017654.step2.void-return.json, TD-TC-017654.step3.totals.json<br>TC-017655 → TD-TC-017655.step1.return.json, TD-TC-017655.step2.totals.json<br>TC-017658 → TD-TC-017658.json<br>TC-017659 → TD-TC-017659.step1.return.json, TD-TC-017659.step2.void-return.json<br>TC-017660 → TD-TC-017660.step1.return.json, TD-TC-017660.step2.void-return.json<br>TC-017661 → TD-TC-017661.step1.return.json, TD-TC-017661.step2.void-return.json<br>TC-017662 → TD-TC-017662.step1.return.json, TD-TC-017662.step2.void-return.json, TD-TC-017662.step3.void-return.json<br>TC-017663 → TD-TC-017663.step1.return.json, TD-TC-017663.step2.void-return.json, TD-TC-017663.step3.totals.json<br>TC-017664 → TD-TC-017664.step1.return.json, TD-TC-017664.step2.totals.json<br>TC-017667 → TD-TC-017667.json<br>TC-017668 → TD-TC-017668.step1.return.json, TD-TC-017668.step2.void-return.json<br>TC-017669 → TD-TC-017669.step1.return.json, TD-TC-017669.step2.void-return.json<br>TC-017670 → TD-TC-017670.step1.return.json, TD-TC-017670.step2.void-return.json<br>TC-017671 → TD-TC-017671.step1.return.json, TD-TC-017671.step2.void-return.json, TD-TC-017671.step3.void-return.json<br>TC-017672 → TD-TC-017672.step1.return.json, TD-TC-017672.step2.void-return.json, TD-TC-017672.step3.totals.json<br>TC-017673 → TD-TC-017673.step1.return.json, TD-TC-017673.step2.totals.json<br>TC-017675 → TD-TC-017675.json<br>TC-017676 → TD-TC-017676.step1.return.json, TD-TC-017676.step2.void-return.json<br>TC-017677 → TD-TC-017677.step1.return.json, TD-TC-017677.step2.void-return.json<br>TC-017678 → TD-TC-017678.step1.return.json, TD-TC-017678.step2.void-return.json<br>TC-017679 → TD-TC-017679.step1.return.json, TD-TC-017679.step2.void-return.json, TD-TC-017679.step3.void-return.json<br>TC-017680 → TD-TC-017680.step1.return.json, TD-TC-017680.step2.void-return.json, TD-TC-017680.step3.totals.json<br>TC-017681 → TD-TC-017681.step1.return.json, TD-TC-017681.step2.totals.json<br>TC-017691 → TD-TC-017691.step1.purchase.json, TD-TC-017691.step2.reversal.json, TD-TC-017691.step3.reversal.json<br>TC-017694 → TD-TC-017694.step1.purchase.json, TD-TC-017694.step2.reversal.json, TD-TC-017694.step3.reversal.json<br>TC-017697 → TD-TC-017697.step1.purchase.json, TD-TC-017697.step2.reversal.json, TD-TC-017697.step3.reversal.json<br>TC-017700 → TD-TC-017700.step1.purchase.json, TD-TC-017700.step2.reversal.json, TD-TC-017700.step3.reversal.json<br>TC-017703 → TD-TC-017703.step1.purchase.json, TD-TC-017703.step2.reversal.json, TD-TC-017703.step3.reversal.json<br>TC-017720 → TD-TC-017720.json<br>TC-017721 → TD-TC-017721.json<br>TC-017722 → TD-TC-017722.json<br>TC-017723 → TD-TC-017723.json<br>TC-017724 → TD-TC-017724.json<br>TC-017746 → TD-TC-017746.json<br>TC-017747 → TD-TC-017747.json<br>TC-017748 → TD-TC-017748.json<br>TC-017756 → TD-TC-017756.json<br>TC-017757 → TD-TC-017757.json<br>TC-017758 → TD-TC-017758.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-017347.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017369** (BR15_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-017369.step1.purchase.json`, `TD-TC-017369.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017369.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568110260872478`**<br>• **Card Discretionary Block Data** = **`28091015134270191612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017369.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568110260872478`**<br>• **Card Discretionary Block Data** = **`2809`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173691`**<br>• **Approval Number** = **`CA1TKX`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/buypass_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**40 TCs** (Main)<br>TC-017348 → TD-TC-017348.json<br>TC-017355 → TD-TC-017355.json<br>TC-017364 → TD-TC-017364.json<br>TC-017387 → TD-TC-017387.json<br>TC-017394 → TD-TC-017394.json<br>TC-017395 → TD-TC-017395.json<br>TC-017403 → TD-TC-017403.json<br>TC-017420 → TD-TC-017420.json<br>TC-017427 → TD-TC-017427.json<br>TC-017428 → TD-TC-017428.json<br>TC-017436 → TD-TC-017436.json<br>TC-017453 → TD-TC-017453.json<br>TC-017460 → TD-TC-017460.json<br>TC-017461 → TD-TC-017461.json<br>TC-017469 → TD-TC-017469.json<br>TC-017486 → TD-TC-017486.json<br>TC-017493 → TD-TC-017493.json<br>TC-017494 → TD-TC-017494.json<br>TC-017502 → TD-TC-017502.json<br>TC-017519 → TD-TC-017519.json<br>TC-017526 → TD-TC-017526.json<br>TC-017527 → TD-TC-017527.json<br>TC-017535 → TD-TC-017535.json<br>TC-017726 → TD-TC-017726.json<br>TC-017727 → TD-TC-017727.json<br>TC-017728 → TD-TC-017728.json<br>TC-017729 → TD-TC-017729.json<br>TC-017730 → TD-TC-017730.json<br>TC-017731 → TD-TC-017731.json<br>TC-017732 → TD-TC-017732.json<br>TC-017733 → TD-TC-017733.json<br>TC-017734 → TD-TC-017734.json<br>TC-017735 → TD-TC-017735.json<br>TC-017736 → TD-TC-017736.json<br>TC-017737 → TD-TC-017737.json<br>TC-017738 → TD-TC-017738.json<br>TC-017739 → TD-TC-017739.json<br>TC-017740 → TD-TC-017740.json<br>TC-017741 → TD-TC-017741.json<br>TC-017742 → TD-TC-017742.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017348** (BR15_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017348.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564206687405720`**<br>• **Card Discretionary Block Data** = **`28021019414459137312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173481`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/buypass_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**5 TCs** (Main)<br>TC-017395 → TD-TC-017395.json<br>TC-017428 → TD-TC-017428.json<br>TC-017461 → TD-TC-017461.json<br>TC-017494 → TD-TC-017494.json<br>TC-017527 → TD-TC-017527.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-02`

</td>
<td align="left" valign="top">

**The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite p.584 instead of p.583.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 14](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017395** (BR15_TS2_TC8)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 042 Cardholder Language<br>**File:** `TD-TC-017395.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532539873455441`**<br>• **Card Discretionary Block Data** = **`27082014150138652112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`173951`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `035`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `042` **Cardholder Language**: Length = **`003`**, Data = **`eng`**<br><br>**The question.** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). ⚠️<br>• **Actual** = `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." ⚠️<br>• **Expected** = Cite p.584 instead of p.583.<br><br>**Corrected version.** Cite p.584 instead of p.583.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 44](<../../../../30_11_11_full_run/buypass_fleet/test_cases/test_cases.jsonl#L44>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-017347`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 Table 078 sub-table 14.**<br><br>Worklist main A1 (30-11): opened TD-TC-017347 steps 1-2 (card type 001 BUYPASS fleet, product 400, no Table 078). The rule describes Element 243 for Non-Fuel products 'especially MasterCard Enhanced Fleet EMV' and does not say whether a BUYPASS fleet magstripe purchase must send Table 078/14, so SME to confirm.<br><br>**Action:** Non-Fuel product measurement code carried in Table 078/14 where it applies<br><br>**Recorded review:** `a6b6e88b`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017347** (BR15_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 Table 078 sub-table 14`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 ProductCode 400 (U, qty 01, 1500); Seg 111 tables 005/031/029 only, no Table 078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TD-TC-017347 steps 1-2 (card type 001 BUYPASS fleet, product 400, no Table 078). The rule describes Element 243 for Non-Fuel products 'especially MasterCard Enhanced Fleet EMV' and does not say whether a BUYPASS fleet magstripe purchase must send Table 078/14, so SME to confirm. ⚠️<br><br>**Step 4: Action.** Non-Fuel product measurement code carried in Table 078/14 where it applies

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-017486`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 034.**<br><br>Worklist main A8 (30-11): opened TD-TC-017486/017487/017488; the rule is about data returned in the response (Table 034), which cannot be certified from the request.<br><br>**Action:** Table 034 returned per network/I-049/18<br><br>**Recorded review:** `4508806d`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 034`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only, no 18)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-017486/017487/017488; the rule is about data returned in the response (Table 034), which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 034 returned per network/I-049/18

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-017486`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 038.**<br><br>Worklist main A9 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 038 returned), cannot be certified from the request.<br><br>**Action:** Table 038 returned only with I-049/22 = Y<br><br>**Recorded review:** `ed35f124`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 038`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 22)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 038 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 038 returned only with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-017486`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 039.**<br><br>Worklist main A10 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 039 returned), cannot be certified from the request.<br><br>**Action:** Table 039 returned only with I-049/26<br><br>**Recorded review:** `f0aef041`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 039`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 26)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 039 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 returned only with I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-017486`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 044.**<br><br>Worklist main A11 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 044 echoed), cannot be certified from the request.<br><br>**Action:** Table 044 echoed only with I-049/25 = Y<br><br>**Recorded review:** `5b424709`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 044`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 25)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 044 echoed), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only with I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-017486`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 045.**<br><br>Worklist main A12 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 045 returned), cannot be certified from the request.<br><br>**Action:** Table 045 returned only with I-049/27 = Y<br><br>**Recorded review:** `c64f95b5`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 045`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 27)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 045 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 returned only with I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-017486`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 046.**<br><br>Worklist main A13 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 046 returned), cannot be certified from the request.<br><br>**Action:** Table 046 returned only with I-049/28 = Y<br><br>**Recorded review:** `32300774`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 046`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 28)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 046 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 046 returned only with I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-017486`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 047.**<br><br>Worklist main A14 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 047 returned), cannot be certified from the request.<br><br>**Action:** Table 047 returned only for Visa with I-049/30<br><br>**Recorded review:** `96418694`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 047`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 30), card type 001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TD-TC-017486/017487/017488; response-side rule (Table 047 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-017383`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-017383 (C001) and searched the KB for 'Mail/Phone Reversal': Appendix G lists C as a valid type and no card-type restriction was found, but card-support limits may sit outside the compendium - BUYPASS/SME to confirm.<br><br>**Action:** an ATL105 rule stating Mail/Phone Reversal is not supported for card type 001<br><br>**Recorded review:** `2db919cb`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017383** (BR15_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 BUYPASS Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-017383.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (prompt C001) on a BUYPASS Fleet card expected declined as not supported` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-017383 (C001) and searched the KB for 'Mail/Phone Reversal': Appendix G lists C as a valid type and no card-type restriction was found, but card-support limits may sit outside the compendium - BUYPASS/SME to confirm. ⚠️<br><br>**Step 4: Action.** an ATL105 rule stating Mail/Phone Reversal is not supported for card type 001

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-017361`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both steps; the test really targets a different terminal on the reversal, so the precedent REJECTED cases (Seg 100 omission / malformed TID) do not apply; the BA filter treats it as an environment value - BUYPASS to supply the second terminal.<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `1e180841`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017361** (BR15_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-017361.step1.purchase.json`, `TD-TC-017361.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-017361.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1: JX41894821001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps; the test really targets a different terminal on the reversal, so the precedent REJECTED cases (Seg 100 omission / malformed TID) do not apply; the BA filter treats it as an environment value - BUYPASS to supply the second terminal. ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-017347`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-017347 (response_code tier INFER, value null) - several acceptable codes without a stated host setup; precedent G-14 C-04 → NEEDS_SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `37536d35`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017347** (BR15_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-017347 (response_code tier INFER, value null) - several acceptable codes without a stated host setup; precedent G-14 C-04 → NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-017486`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-017486 (COF purchase, entry mode 10, expiry 0230); no rule decides the stored-credential expiry format - S-xx point, NEEDS_SME.<br><br>**Action:** expiry format for stored credentials to be stated by BUYPASS<br><br>**Recorded review:** `83be0906`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017486** (BR15_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017486.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0230 with Table 005 D=101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-017486 (COF purchase, entry mode 10, expiry 0230); no rule decides the stored-credential expiry format - S-xx point, NEEDS_SME. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials to be stated by BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-017561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened all 3 steps; the rule only excludes AO from the grand total and does not say whether a completed AO still appears as a bucket - SME.<br><br>**Action:** BUYPASS to confirm whether the AO bucket is sent after the authorization is completed<br><br>**Recorded review:** `bb8e7e68`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017561** (BR15_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017561.step1.auth-only.json`, `TD-TC-017561.step2.completion.json`, `TD-TC-017561.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-017561.step3.totals.json → Totals Data Segment → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `FL bucket only, no AO bucket after AO 3001 + completion 0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened all 3 steps; the rule only excludes AO from the grand total and does not say whether a completed AO still appears as a bucket - SME. ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm whether the AO bucket is sent after the authorization is completed

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-017637`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened both steps; the return gives a negative net amount and ATL105 defines no sign for the totals amount fields, so the correct sent value needs BUYPASS/SME.<br><br>**Action:** count +1, amount -1500 - sign representation not defined<br><br>**Recorded review:** `c0cefcfb`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017637** (BR15_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-017637.step1.return.json`, `TD-TC-017637.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-017637.step2.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after Merchandise Return 7001 of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both steps; the return gives a negative net amount and ATL105 defines no sign for the totals amount fields, so the correct sent value needs BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** count +1, amount -1500 - sign representation not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-017360`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-017360 steps 1-2 and ran 'code E-2b 001' = 'BUYPASS fleet Fleet'; card type 001 is the correct Appendix E code for this BUYPASS Fleet BR, the validator wrongly required 020 (Credit).<br><br>**Conclusion:** validator expected card type 020 (Credit)<br><br>**Recorded review:** `3f1c8ee6`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017360** (BR15_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017360.step1.purchase.json`, `TD-TC-017360.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-017360.step1.purchase.json → Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 (step 2: 8001), card type 001` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-017360 steps 1-2 and ran 'code E-2b 001' = 'BUYPASS fleet Fleet'; card type 001 is the correct Appendix E code for this BUYPASS Fleet BR, the validator wrongly required 020 (Credit).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expected card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-017347`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-017347 steps 1-2 and Result_MD reason ('not 020 (Credit)'); 'code E-2b 001' = 'BUYPASS fleet Fleet', the correct card type for this BR - false positive.<br><br>**Conclusion:** validator expected card type 020 (Credit)<br><br>**Recorded review:** `a3c027df`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/buypass_fleet/BUYPASS_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017347** (BR15_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 BUYPASS Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017347.step1.purchase.json`, `TD-TC-017347.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-017347.step1.purchase.json → Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 (step 2: 8001), card type 001` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-017347 steps 1-2 and Result_MD reason ('not 020 (Credit)'); 'code E-2b 001' = 'BUYPASS fleet Fleet', the correct card type for this BR - false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expected card type 020 (Credit)

</td>
</tr>
</tbody>
</table>
