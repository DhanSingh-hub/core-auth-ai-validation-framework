# Run Set 30-11-2026: Defect Sheet (Car Care Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/car_care_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/car_care_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-db9aadc343`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `car_care_proprietary:main:20261130-222129-9ba1fa` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 1 · FAIL 372

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Car_Care_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Car_Care_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md>)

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

11-12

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

13-25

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

26-27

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

§ Main: all 12 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-12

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (13 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

26-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `car_care_proprietary@20261130-222129-9ba1fa`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-028213 → TD-TC-028213.step1.purchase.json, TD-TC-028213.step2.reversal.json<br>TC-028214 → TD-TC-028214.step1.purchase.json, TD-TC-028214.step2.reversal.json<br>TC-028215 → TD-TC-028215.step1.purchase.json, TD-TC-028215.step2.timeout-reversal.json<br>TC-028216 → TD-TC-028216.step1.purchase.json, TD-TC-028216.step2.timeout-reversal.json<br>TC-028221 → TD-TC-028221.step1.purchase.json, TD-TC-028221.step2.reversal.json<br>TC-028222 → TD-TC-028222.step1.purchase.json, TD-TC-028222.step2.timeout-reversal.json<br>TC-028223 → TD-TC-028223.step1.purchase.json, TD-TC-028223.step2.timeout-reversal.json, TD-TC-028223.step3.timeout-reversal.json<br>TC-028224 → TD-TC-028224.step1.purchase.json, TD-TC-028224.step2.timeout-reversal.json<br>TC-028225 → TD-TC-028225.step1.purchase.json, TD-TC-028225.step2.timeout-reversal.json<br>TC-028226 → TD-TC-028226.step1.purchase.json, TD-TC-028226.step2.timeout-reversal.json<br>TC-028227 → TD-TC-028227.step1.purchase.json, TD-TC-028227.step2.timeout-reversal.json, TD-TC-028227.step3.timeout-reversal.json, TD-TC-028227.step4.timeout-reversal.json<br>TC-028228 → TD-TC-028228.step1.purchase.json, TD-TC-028228.step2.reversal.json, TD-TC-028228.step3.totals.json<br>TC-028243 → TD-TC-028243.step1.purchase.json, TD-TC-028243.step2.reversal.json<br>TC-028244 → TD-TC-028244.step1.purchase.json, TD-TC-028244.step2.reversal.json<br>TC-028245 → TD-TC-028245.step1.purchase.json, TD-TC-028245.step2.timeout-reversal.json<br>TC-028246 → TD-TC-028246.step1.purchase.json, TD-TC-028246.step2.timeout-reversal.json<br>TC-028251 → TD-TC-028251.step1.purchase.json, TD-TC-028251.step2.reversal.json<br>TC-028252 → TD-TC-028252.step1.purchase.json, TD-TC-028252.step2.timeout-reversal.json<br>TC-028253 → TD-TC-028253.step1.purchase.json, TD-TC-028253.step2.timeout-reversal.json, TD-TC-028253.step3.timeout-reversal.json<br>TC-028254 → TD-TC-028254.step1.purchase.json, TD-TC-028254.step2.timeout-reversal.json<br>TC-028255 → TD-TC-028255.step1.purchase.json, TD-TC-028255.step2.timeout-reversal.json<br>TC-028256 → TD-TC-028256.step1.purchase.json, TD-TC-028256.step2.timeout-reversal.json<br>TC-028257 → TD-TC-028257.step1.purchase.json, TD-TC-028257.step2.timeout-reversal.json, TD-TC-028257.step3.timeout-reversal.json, TD-TC-028257.step4.timeout-reversal.json<br>TC-028258 → TD-TC-028258.step1.purchase.json, TD-TC-028258.step2.reversal.json, TD-TC-028258.step3.totals.json<br>TC-028273 → TD-TC-028273.step1.purchase.json, TD-TC-028273.step2.reversal.json<br>TC-028274 → TD-TC-028274.step1.purchase.json, TD-TC-028274.step2.reversal.json<br>TC-028275 → TD-TC-028275.step1.purchase.json, TD-TC-028275.step2.timeout-reversal.json<br>TC-028276 → TD-TC-028276.step1.purchase.json, TD-TC-028276.step2.timeout-reversal.json<br>TC-028279 → TD-TC-028279.step1.purchase.json, TD-TC-028279.step2.reversal.json<br>TC-028280 → TD-TC-028280.step1.purchase.json, TD-TC-028280.step2.timeout-reversal.json<br>TC-028281 → TD-TC-028281.step1.purchase.json, TD-TC-028281.step2.timeout-reversal.json, TD-TC-028281.step3.timeout-reversal.json<br>TC-028282 → TD-TC-028282.step1.purchase.json, TD-TC-028282.step2.timeout-reversal.json<br>TC-028283 → TD-TC-028283.step1.purchase.json, TD-TC-028283.step2.timeout-reversal.json<br>TC-028284 → TD-TC-028284.step1.purchase.json, TD-TC-028284.step2.timeout-reversal.json<br>TC-028285 → TD-TC-028285.step1.purchase.json, TD-TC-028285.step2.timeout-reversal.json, TD-TC-028285.step3.timeout-reversal.json, TD-TC-028285.step4.timeout-reversal.json<br>TC-028286 → TD-TC-028286.step1.purchase.json, TD-TC-028286.step2.reversal.json, TD-TC-028286.step3.totals.json<br>TC-028323 → TD-TC-028323.step1.moto-purchase.json, TD-TC-028323.step2.moto-reversal.json<br>TC-028325 → TD-TC-028325.step1.moto-purchase.json, TD-TC-028325.step2.moto-reversal.json<br>TC-028326 → TD-TC-028326.step1.moto-purchase.json, TD-TC-028326.step2.moto-reversal.json<br>TC-028327 → TD-TC-028327.step1.moto-purchase.json, TD-TC-028327.step2.timeout-reversal.json<br>TC-028328 → TD-TC-028328.step1.moto-purchase.json, TD-TC-028328.step2.timeout-reversal.json<br>TC-028330 → TD-TC-028330.step1.moto-purchase.json, TD-TC-028330.step2.moto-reversal.json<br>TC-028331 → TD-TC-028331.step1.moto-purchase.json, TD-TC-028331.step2.timeout-reversal.json<br>TC-028332 → TD-TC-028332.step1.moto-purchase.json, TD-TC-028332.step2.moto-reversal.json, TD-TC-028332.step3.moto-reversal.json<br>TC-028333 → TD-TC-028333.step1.moto-purchase.json, TD-TC-028333.step2.timeout-reversal.json, TD-TC-028333.step3.timeout-reversal.json<br>TC-028334 → TD-TC-028334.step1.moto-purchase.json, TD-TC-028334.step2.timeout-reversal.json<br>TC-028335 → TD-TC-028335.step1.moto-purchase.json, TD-TC-028335.step2.moto-reversal.json, TD-TC-028335.step3.totals.json<br>TC-028340 → TD-TC-028340.step1.moto-purchase.json, TD-TC-028340.step2.moto-reversal.json<br>TC-028341 → TD-TC-028341.step1.moto-purchase.json, TD-TC-028341.step2.moto-reversal.json<br>TC-028342 → TD-TC-028342.step1.moto-purchase.json, TD-TC-028342.step2.timeout-reversal.json<br>TC-028343 → TD-TC-028343.step1.moto-purchase.json, TD-TC-028343.step2.timeout-reversal.json<br>TC-028345 → TD-TC-028345.step1.moto-purchase.json, TD-TC-028345.step2.moto-reversal.json<br>TC-028346 → TD-TC-028346.step1.moto-purchase.json, TD-TC-028346.step2.timeout-reversal.json<br>TC-028347 → TD-TC-028347.step1.moto-purchase.json, TD-TC-028347.step2.moto-reversal.json, TD-TC-028347.step3.moto-reversal.json<br>TC-028348 → TD-TC-028348.step1.moto-purchase.json, TD-TC-028348.step2.timeout-reversal.json, TD-TC-028348.step3.timeout-reversal.json<br>TC-028349 → TD-TC-028349.step1.moto-purchase.json, TD-TC-028349.step2.timeout-reversal.json<br>TC-028350 → TD-TC-028350.step1.moto-purchase.json, TD-TC-028350.step2.moto-reversal.json, TD-TC-028350.step3.totals.json<br>TC-028384 → TD-TC-028384.step1.auth-only.json, TD-TC-028384.step2.completion.json, TD-TC-028384.step3.reversal.json<br>TC-028385 → TD-TC-028385.step1.auth-only.json, TD-TC-028385.step2.completion.json, TD-TC-028385.step3.timeout-reversal.json<br>TC-028397 → TD-TC-028397.step1.auth-only.json, TD-TC-028397.step2.completion.json, TD-TC-028397.step3.reversal.json<br>TC-028398 → TD-TC-028398.step1.auth-only.json, TD-TC-028398.step2.completion.json, TD-TC-028398.step3.timeout-reversal.json<br>TC-028410 → TD-TC-028410.step1.auth-only.json, TD-TC-028410.step2.completion.json, TD-TC-028410.step3.reversal.json<br>TC-028411 → TD-TC-028411.step1.auth-only.json, TD-TC-028411.step2.completion.json, TD-TC-028411.step3.timeout-reversal.json<br>TC-028472 → TD-TC-028472.step1.return.json, TD-TC-028472.step2.void-return.json<br>TC-028473 → TD-TC-028473.step1.return.json, TD-TC-028473.step2.void-return.json<br>TC-028474 → TD-TC-028474.step1.return.json, TD-TC-028474.step2.void-return.json<br>TC-028475 → TD-TC-028475.step1.return.json, TD-TC-028475.step2.void-return.json, TD-TC-028475.step3.void-return.json<br>TC-028476 → TD-TC-028476.step1.return.json, TD-TC-028476.step2.void-return.json, TD-TC-028476.step3.totals.json<br>TC-028481 → TD-TC-028481.step1.return.json, TD-TC-028481.step2.void-return.json<br>TC-028482 → TD-TC-028482.step1.return.json, TD-TC-028482.step2.void-return.json<br>TC-028483 → TD-TC-028483.step1.return.json, TD-TC-028483.step2.void-return.json<br>TC-028484 → TD-TC-028484.step1.return.json, TD-TC-028484.step2.void-return.json, TD-TC-028484.step3.void-return.json<br>TC-028485 → TD-TC-028485.step1.return.json, TD-TC-028485.step2.void-return.json, TD-TC-028485.step3.totals.json<br>TC-028490 → TD-TC-028490.step1.return.json, TD-TC-028490.step2.void-return.json<br>TC-028491 → TD-TC-028491.step1.return.json, TD-TC-028491.step2.void-return.json<br>TC-028492 → TD-TC-028492.step1.return.json, TD-TC-028492.step2.void-return.json<br>TC-028493 → TD-TC-028493.step1.return.json, TD-TC-028493.step2.void-return.json, TD-TC-028493.step3.void-return.json<br>TC-028494 → TD-TC-028494.step1.return.json, TD-TC-028494.step2.void-return.json, TD-TC-028494.step3.totals.json<br>TC-028541 → TD-TC-028541.step1.purchase.json, TD-TC-028541.step2.reversal.json, TD-TC-028541.step3.reversal.json<br>TC-028544 → TD-TC-028544.step1.purchase.json, TD-TC-028544.step2.reversal.json, TD-TC-028544.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-028213.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0327' (March 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2703'; the file repeats '0327', which read as YYMM is month '27' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2703 (follow-on expiry as YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028213** (BR39_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028213.step1.purchase.json`, `TD-TC-028213.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028213.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560854063156369`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`282131`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-028213.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560854063156369`**<br>• **Card Discretionary Block Data** = **`0327`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`9L7VT1`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-028213.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0327' (March 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2703'; the file repeats '0327', which read as YYMM is month '27' - not a valid month. ❌<br>• **Actual** = `0327` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2703` - the expiry as YYMM (the original's MMYY `0327` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2703 (follow-on expiry as YYMM)<br><br>**Check by hand:** step 2, [TD-TC-028213.step2.reversal.json line 15](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028213.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-028362 → TD-TC-028362.step1.auth-only.json, TD-TC-028362.step2.completion.json, TD-TC-028362.step3.totals.json<br>TC-028363 → TD-TC-028363.step1.auth-only.json, TD-TC-028363.step2.totals.json<br>TC-028375 → TD-TC-028375.step1.auth-only.json, TD-TC-028375.step2.completion.json, TD-TC-028375.step3.totals.json<br>TC-028376 → TD-TC-028376.step1.auth-only.json, TD-TC-028376.step2.totals.json<br>TC-028388 → TD-TC-028388.step1.auth-only.json, TD-TC-028388.step2.completion.json, TD-TC-028388.step3.totals.json<br>TC-028389 → TD-TC-028389.step1.auth-only.json, TD-TC-028389.step2.totals.json<br>TC-028401 → TD-TC-028401.step1.auth-only.json, TD-TC-028401.step2.completion.json, TD-TC-028401.step3.totals.json<br>TC-028402 → TD-TC-028402.step1.auth-only.json, TD-TC-028402.step2.totals.json<br>TC-028414 → TD-TC-028414.step1.auth-only.json, TD-TC-028414.step2.completion.json, TD-TC-028414.step3.totals.json<br>TC-028415 → TD-TC-028415.step1.auth-only.json, TD-TC-028415.step2.totals.json<br>TC-028426 → TD-TC-028426.step1.auth-only.json, TD-TC-028426.step2.completion.json, TD-TC-028426.step3.totals.json<br>TC-028427 → TD-TC-028427.step1.auth-only.json, TD-TC-028427.step2.totals.json<br>TC-028435 → TD-TC-028435.step1.moto-auth-only.json, TD-TC-028435.step2.completion.json, TD-TC-028435.step3.totals.json<br>TC-028436 → TD-TC-028436.step1.moto-auth-only.json, TD-TC-028436.step2.totals.json<br>TC-028448 → TD-TC-028448.step1.moto-auth-only.json, TD-TC-028448.step2.completion.json, TD-TC-028448.step3.totals.json<br>TC-028449 → TD-TC-028449.step1.moto-auth-only.json, TD-TC-028449.step2.totals.json<br>TC-028458 → TD-TC-028458.step1.return.json, TD-TC-028458.step2.void-return.json, TD-TC-028458.step3.totals.json<br>TC-028467 → TD-TC-028467.step1.return.json, TD-TC-028467.step2.void-return.json, TD-TC-028467.step3.totals.json<br>TC-028476 → TD-TC-028476.step1.return.json, TD-TC-028476.step2.void-return.json, TD-TC-028476.step3.totals.json<br>TC-028485 → TD-TC-028485.step1.return.json, TD-TC-028485.step2.void-return.json, TD-TC-028485.step3.totals.json<br>TC-028494 → TD-TC-028494.step1.return.json, TD-TC-028494.step2.void-return.json, TD-TC-028494.step3.totals.json<br>TC-028502 → TD-TC-028502.step1.return.json, TD-TC-028502.step2.void-return.json, TD-TC-028502.step3.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028362** (BR39_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-028362.step1.auth-only.json`, `TD-TC-028362.step2.completion.json`, `TD-TC-028362.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028362.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5568834866167989`**<br>• **Card Discretionary Block Data** = **`27101015304342657210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`283621`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-028362.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568834866167989`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`283621`**<br>• **Approval Number** = **`09K9KW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-028362.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`5SBGTD14`**<br>• **Software Version** = **`T7P6AXCA`**<br>• **Firmware Version** = **`BXV3ESB5`**<br>• **Sequence Number** = **`283622`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500 after the 1500 Purchase/Capture<br><br>**Check by hand:** step 3, [TD-TC-028362.step3.totals.json line 5](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028362.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-028152 → TD-TC-028152.step1.purchase.json, TD-TC-028152.step2.reversal.json<br>TC-028153 → TD-TC-028153.step1.purchase.json, TD-TC-028153.step2.timeout-reversal.json<br>TC-028154 → TD-TC-028154.step1.purchase.json, TD-TC-028154.step2.timeout-reversal.json<br>TC-028161 → TD-TC-028161.step1.purchase.json, TD-TC-028161.step2.timeout-reversal.json, TD-TC-028161.step3.timeout-reversal.json<br>TC-028162 → TD-TC-028162.step1.purchase.json, TD-TC-028162.step2.timeout-reversal.json<br>TC-028172 → TD-TC-028172.json<br>TC-028183 → TD-TC-028183.step1.purchase.json, TD-TC-028183.step2.reversal.json<br>TC-028184 → TD-TC-028184.step1.purchase.json, TD-TC-028184.step2.reversal.json<br>TC-028185 → TD-TC-028185.step1.purchase.json, TD-TC-028185.step2.timeout-reversal.json<br>TC-028186 → TD-TC-028186.step1.purchase.json, TD-TC-028186.step2.timeout-reversal.json<br>TC-028193 → TD-TC-028193.step1.purchase.json, TD-TC-028193.step2.timeout-reversal.json, TD-TC-028193.step3.timeout-reversal.json<br>TC-028194 → TD-TC-028194.step1.purchase.json, TD-TC-028194.step2.timeout-reversal.json<br>TC-028213 → TD-TC-028213.step1.purchase.json, TD-TC-028213.step2.reversal.json<br>TC-028214 → TD-TC-028214.step1.purchase.json, TD-TC-028214.step2.reversal.json<br>TC-028215 → TD-TC-028215.step1.purchase.json, TD-TC-028215.step2.timeout-reversal.json<br>TC-028216 → TD-TC-028216.step1.purchase.json, TD-TC-028216.step2.timeout-reversal.json<br>TC-028223 → TD-TC-028223.step1.purchase.json, TD-TC-028223.step2.timeout-reversal.json, TD-TC-028223.step3.timeout-reversal.json<br>TC-028224 → TD-TC-028224.step1.purchase.json, TD-TC-028224.step2.timeout-reversal.json<br>TC-028243 → TD-TC-028243.step1.purchase.json, TD-TC-028243.step2.reversal.json<br>TC-028244 → TD-TC-028244.step1.purchase.json, TD-TC-028244.step2.reversal.json<br>TC-028245 → TD-TC-028245.step1.purchase.json, TD-TC-028245.step2.timeout-reversal.json<br>TC-028246 → TD-TC-028246.step1.purchase.json, TD-TC-028246.step2.timeout-reversal.json<br>TC-028253 → TD-TC-028253.step1.purchase.json, TD-TC-028253.step2.timeout-reversal.json, TD-TC-028253.step3.timeout-reversal.json<br>TC-028254 → TD-TC-028254.step1.purchase.json, TD-TC-028254.step2.timeout-reversal.json<br>TC-028273 → TD-TC-028273.step1.purchase.json, TD-TC-028273.step2.reversal.json<br>TC-028274 → TD-TC-028274.step1.purchase.json, TD-TC-028274.step2.reversal.json<br>TC-028275 → TD-TC-028275.step1.purchase.json, TD-TC-028275.step2.timeout-reversal.json<br>TC-028276 → TD-TC-028276.step1.purchase.json, TD-TC-028276.step2.timeout-reversal.json<br>TC-028281 → TD-TC-028281.step1.purchase.json, TD-TC-028281.step2.timeout-reversal.json, TD-TC-028281.step3.timeout-reversal.json<br>TC-028282 → TD-TC-028282.step1.purchase.json, TD-TC-028282.step2.timeout-reversal.json<br>TC-028303 → TD-TC-028303.step1.purchase.json, TD-TC-028303.step2.reversal.json<br>TC-028304 → TD-TC-028304.step1.purchase.json, TD-TC-028304.step2.reversal.json<br>TC-028305 → TD-TC-028305.step1.purchase.json, TD-TC-028305.step2.timeout-reversal.json<br>TC-028306 → TD-TC-028306.step1.purchase.json, TD-TC-028306.step2.timeout-reversal.json<br>TC-028313 → TD-TC-028313.step1.purchase.json, TD-TC-028313.step2.timeout-reversal.json, TD-TC-028313.step3.timeout-reversal.json<br>TC-028314 → TD-TC-028314.step1.purchase.json, TD-TC-028314.step2.timeout-reversal.json<br>TC-028325 → TD-TC-028325.step1.moto-purchase.json, TD-TC-028325.step2.moto-reversal.json<br>TC-028326 → TD-TC-028326.step1.moto-purchase.json, TD-TC-028326.step2.moto-reversal.json<br>TC-028327 → TD-TC-028327.step1.moto-purchase.json, TD-TC-028327.step2.timeout-reversal.json<br>TC-028328 → TD-TC-028328.step1.moto-purchase.json, TD-TC-028328.step2.timeout-reversal.json<br>TC-028332 → TD-TC-028332.step1.moto-purchase.json, TD-TC-028332.step2.moto-reversal.json, TD-TC-028332.step3.moto-reversal.json<br>TC-028333 → TD-TC-028333.step1.moto-purchase.json, TD-TC-028333.step2.timeout-reversal.json, TD-TC-028333.step3.timeout-reversal.json<br>TC-028340 → TD-TC-028340.step1.moto-purchase.json, TD-TC-028340.step2.moto-reversal.json<br>TC-028341 → TD-TC-028341.step1.moto-purchase.json, TD-TC-028341.step2.moto-reversal.json<br>TC-028342 → TD-TC-028342.step1.moto-purchase.json, TD-TC-028342.step2.timeout-reversal.json<br>TC-028343 → TD-TC-028343.step1.moto-purchase.json, TD-TC-028343.step2.timeout-reversal.json<br>TC-028347 → TD-TC-028347.step1.moto-purchase.json, TD-TC-028347.step2.moto-reversal.json, TD-TC-028347.step3.moto-reversal.json<br>TC-028348 → TD-TC-028348.step1.moto-purchase.json, TD-TC-028348.step2.timeout-reversal.json, TD-TC-028348.step3.timeout-reversal.json<br>TC-028355 → TD-TC-028355.step1.auth-only.json, TD-TC-028355.step2.completion.json<br>TC-028356 → TD-TC-028356.step1.auth-only.json, TD-TC-028356.step2.completion.json<br>TC-028365 → TD-TC-028365.step1.auth-only.json, TD-TC-028365.step2.completion.json<br>TC-028368 → TD-TC-028368.step1.auth-only.json, TD-TC-028368.step2.completion.json<br>TC-028369 → TD-TC-028369.step1.auth-only.json, TD-TC-028369.step2.completion.json<br>TC-028378 → TD-TC-028378.step1.auth-only.json, TD-TC-028378.step2.completion.json<br>TC-028381 → TD-TC-028381.step1.auth-only.json, TD-TC-028381.step2.completion.json<br>TC-028382 → TD-TC-028382.step1.auth-only.json, TD-TC-028382.step2.completion.json<br>TC-028391 → TD-TC-028391.step1.auth-only.json, TD-TC-028391.step2.completion.json<br>TC-028394 → TD-TC-028394.step1.auth-only.json, TD-TC-028394.step2.completion.json<br>TC-028395 → TD-TC-028395.step1.auth-only.json, TD-TC-028395.step2.completion.json<br>TC-028404 → TD-TC-028404.step1.auth-only.json, TD-TC-028404.step2.completion.json<br>TC-028407 → TD-TC-028407.step1.auth-only.json, TD-TC-028407.step2.completion.json<br>TC-028408 → TD-TC-028408.step1.auth-only.json, TD-TC-028408.step2.completion.json<br>TC-028416 → TD-TC-028416.step1.auth-only.json, TD-TC-028416.step2.completion.json<br>TC-028419 → TD-TC-028419.step1.auth-only.json, TD-TC-028419.step2.completion.json<br>TC-028420 → TD-TC-028420.step1.auth-only.json, TD-TC-028420.step2.completion.json<br>TC-028429 → TD-TC-028429.step1.auth-only.json, TD-TC-028429.step2.completion.json<br>TC-028432 → TD-TC-028432.step1.moto-auth-only.json, TD-TC-028432.step2.completion.json<br>TC-028433 → TD-TC-028433.step1.moto-auth-only.json, TD-TC-028433.step2.completion.json<br>TC-028438 → TD-TC-028438.step1.moto-auth-only.json, TD-TC-028438.step2.completion.json<br>TC-028440 → TD-TC-028440.json<br>TC-028441 → TD-TC-028441.json<br>TC-028442 → TD-TC-028442.json<br>TC-028443 → TD-TC-028443.json<br>TC-028445 → TD-TC-028445.step1.moto-auth-only.json, TD-TC-028445.step2.completion.json<br>TC-028446 → TD-TC-028446.step1.moto-auth-only.json, TD-TC-028446.step2.completion.json<br>TC-028450 → TD-TC-028450.step1.moto-auth-only.json, TD-TC-028450.step2.completion.json<br>TC-028454 → TD-TC-028454.step1.return.json, TD-TC-028454.step2.void-return.json<br>TC-028455 → TD-TC-028455.step1.return.json, TD-TC-028455.step2.void-return.json<br>TC-028457 → TD-TC-028457.step1.return.json, TD-TC-028457.step2.void-return.json, TD-TC-028457.step3.void-return.json<br>TC-028463 → TD-TC-028463.step1.return.json, TD-TC-028463.step2.void-return.json<br>TC-028464 → TD-TC-028464.step1.return.json, TD-TC-028464.step2.void-return.json<br>TC-028466 → TD-TC-028466.step1.return.json, TD-TC-028466.step2.void-return.json, TD-TC-028466.step3.void-return.json<br>TC-028472 → TD-TC-028472.step1.return.json, TD-TC-028472.step2.void-return.json<br>TC-028473 → TD-TC-028473.step1.return.json, TD-TC-028473.step2.void-return.json<br>TC-028475 → TD-TC-028475.step1.return.json, TD-TC-028475.step2.void-return.json, TD-TC-028475.step3.void-return.json<br>TC-028481 → TD-TC-028481.step1.return.json, TD-TC-028481.step2.void-return.json<br>TC-028482 → TD-TC-028482.step1.return.json, TD-TC-028482.step2.void-return.json<br>TC-028484 → TD-TC-028484.step1.return.json, TD-TC-028484.step2.void-return.json, TD-TC-028484.step3.void-return.json<br>TC-028490 → TD-TC-028490.step1.return.json, TD-TC-028490.step2.void-return.json<br>TC-028491 → TD-TC-028491.step1.return.json, TD-TC-028491.step2.void-return.json<br>TC-028493 → TD-TC-028493.step1.return.json, TD-TC-028493.step2.void-return.json, TD-TC-028493.step3.void-return.json<br>TC-028498 → TD-TC-028498.step1.return.json, TD-TC-028498.step2.void-return.json<br>TC-028499 → TD-TC-028499.step1.return.json, TD-TC-028499.step2.void-return.json<br>TC-028501 → TD-TC-028501.step1.return.json, TD-TC-028501.step2.void-return.json, TD-TC-028501.step3.void-return.json<br>TC-028535 → TD-TC-028535.step1.purchase.json, TD-TC-028535.step2.reversal.json, TD-TC-028535.step3.reversal.json<br>TC-028538 → TD-TC-028538.step1.purchase.json, TD-TC-028538.step2.reversal.json, TD-TC-028538.step3.reversal.json<br>TC-028541 → TD-TC-028541.step1.purchase.json, TD-TC-028541.step2.reversal.json, TD-TC-028541.step3.reversal.json<br>TC-028544 → TD-TC-028544.step1.purchase.json, TD-TC-028544.step2.reversal.json, TD-TC-028544.step3.reversal.json<br>TC-028547 → TD-TC-028547.step1.purchase.json, TD-TC-028547.step2.reversal.json, TD-TC-028547.step3.reversal.json<br>TC-028564 → TD-TC-028564.json<br>TC-028565 → TD-TC-028565.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-028151.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028152** (BR39_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-028152.step1.purchase.json`, `TD-TC-028152.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028152.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5568781920681093`**<br>• **Card Discretionary Block Data** = **`28041018109915622310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281521`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-028152.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5568781920681093`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281521`**<br>• **Approval Number** = **`AGLEFK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-028152.step1.purchase.json line 10](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028152.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-028273 → TD-TC-028273.step1.purchase.json, TD-TC-028273.step2.reversal.json<br>TC-028274 → TD-TC-028274.step1.purchase.json, TD-TC-028274.step2.reversal.json<br>TC-028275 → TD-TC-028275.step1.purchase.json, TD-TC-028275.step2.timeout-reversal.json<br>TC-028276 → TD-TC-028276.step1.purchase.json, TD-TC-028276.step2.timeout-reversal.json<br>TC-028281 → TD-TC-028281.step1.purchase.json, TD-TC-028281.step2.timeout-reversal.json, TD-TC-028281.step3.timeout-reversal.json<br>TC-028282 → TD-TC-028282.step1.purchase.json, TD-TC-028282.step2.timeout-reversal.json<br>TC-028340 → TD-TC-028340.step1.moto-purchase.json, TD-TC-028340.step2.moto-reversal.json<br>TC-028341 → TD-TC-028341.step1.moto-purchase.json, TD-TC-028341.step2.moto-reversal.json<br>TC-028342 → TD-TC-028342.step1.moto-purchase.json, TD-TC-028342.step2.timeout-reversal.json<br>TC-028343 → TD-TC-028343.step1.moto-purchase.json, TD-TC-028343.step2.timeout-reversal.json<br>TC-028347 → TD-TC-028347.step1.moto-purchase.json, TD-TC-028347.step2.moto-reversal.json, TD-TC-028347.step3.moto-reversal.json<br>TC-028348 → TD-TC-028348.step1.moto-purchase.json, TD-TC-028348.step2.timeout-reversal.json, TD-TC-028348.step3.timeout-reversal.json<br>TC-028407 → TD-TC-028407.step1.auth-only.json, TD-TC-028407.step2.completion.json<br>TC-028408 → TD-TC-028408.step1.auth-only.json, TD-TC-028408.step2.completion.json<br>TC-028416 → TD-TC-028416.step1.auth-only.json, TD-TC-028416.step2.completion.json<br>TC-028445 → TD-TC-028445.step1.moto-auth-only.json, TD-TC-028445.step2.completion.json<br>TC-028446 → TD-TC-028446.step1.moto-auth-only.json, TD-TC-028446.step2.completion.json<br>TC-028450 → TD-TC-028450.step1.moto-auth-only.json, TD-TC-028450.step2.completion.json<br>TC-028490 → TD-TC-028490.step1.return.json, TD-TC-028490.step2.void-return.json<br>TC-028491 → TD-TC-028491.step1.return.json, TD-TC-028491.step2.void-return.json<br>TC-028493 → TD-TC-028493.step1.return.json, TD-TC-028493.step2.void-return.json, TD-TC-028493.step3.void-return.json<br>TC-028564 → TD-TC-028564.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028273** (BR39_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028273.step1.purchase.json`, `TD-TC-028273.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028273.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532961980727423`**<br>• **Card Discretionary Block Data** = **`0531`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`282731`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-028273.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532961980727423`**<br>• **Card Discretionary Block Data** = **`0531`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`TNCLEC`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-028273.step1.purchase.json line 27](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028273.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-028564 → TD-TC-028564.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028564** (BR39_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-028564.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5568110831054754`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-028564.json line 27](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028564.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-028566 → TD-TC-028566.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028566** (BR39_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-028566.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5568332911236321`**<br>• **Card Discretionary Block Data** = **`30091019273706283710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`285661`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-028566.json line 24](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028566.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-028141 → TD-TC-028141.json<br>TC-028142 → TD-TC-028142.json<br>TC-028143 → TD-TC-028143.json<br>TC-028144 → TD-TC-028144.json<br>TC-028145 → TD-TC-028145.json<br>TC-028147 → TD-TC-028147.json<br>TC-028148 → TD-TC-028148.json<br>TC-028149 → TD-TC-028149.json<br>TC-028150 → TD-TC-028150.json<br>TC-028155 → TD-TC-028155.json<br>TC-028157 → TD-TC-028157.json<br>TC-028158 → TD-TC-028158.json<br>TC-028159 → TD-TC-028159.step1.purchase.json, TD-TC-028159.step2.reversal.json<br>TC-028160 → TD-TC-028160.step1.purchase.json, TD-TC-028160.step2.timeout-reversal.json<br>TC-028163 → TD-TC-028163.step1.purchase.json, TD-TC-028163.step2.timeout-reversal.json<br>TC-028164 → TD-TC-028164.step1.purchase.json, TD-TC-028164.step2.timeout-reversal.json<br>TC-028165 → TD-TC-028165.step1.purchase.json, TD-TC-028165.step2.timeout-reversal.json, TD-TC-028165.step3.timeout-reversal.json, TD-TC-028165.step4.timeout-reversal.json<br>TC-028166 → TD-TC-028166.step1.purchase.json, TD-TC-028166.step2.reversal.json, TD-TC-028166.step3.totals.json<br>TC-028167 → TD-TC-028167.step1.purchase.json, TD-TC-028167.step2.totals.json<br>TC-028168 → TD-TC-028168.json<br>TC-028169 → TD-TC-028169.json<br>TC-028171 → TD-TC-028171.json<br>TC-028173 → TD-TC-028173.json<br>TC-028174 → TD-TC-028174.json<br>TC-028175 → TD-TC-028175.json<br>TC-028176 → TD-TC-028176.json<br>TC-028177 → TD-TC-028177.json<br>TC-028179 → TD-TC-028179.json<br>TC-028180 → TD-TC-028180.json<br>TC-028181 → TD-TC-028181.json<br>TC-028182 → TD-TC-028182.json<br>TC-028187 → TD-TC-028187.json<br>TC-028189 → TD-TC-028189.json<br>TC-028190 → TD-TC-028190.json<br>TC-028191 → TD-TC-028191.step1.purchase.json, TD-TC-028191.step2.reversal.json<br>TC-028192 → TD-TC-028192.step1.purchase.json, TD-TC-028192.step2.timeout-reversal.json<br>TC-028195 → TD-TC-028195.step1.purchase.json, TD-TC-028195.step2.timeout-reversal.json<br>TC-028196 → TD-TC-028196.step1.purchase.json, TD-TC-028196.step2.timeout-reversal.json<br>TC-028197 → TD-TC-028197.step1.purchase.json, TD-TC-028197.step2.timeout-reversal.json, TD-TC-028197.step3.timeout-reversal.json, TD-TC-028197.step4.timeout-reversal.json<br>TC-028198 → TD-TC-028198.step1.purchase.json, TD-TC-028198.step2.reversal.json, TD-TC-028198.step3.totals.json<br>TC-028199 → TD-TC-028199.step1.purchase.json, TD-TC-028199.step2.totals.json<br>TC-028200 → TD-TC-028200.json<br>TC-028201 → TD-TC-028201.json<br>TC-028203 → TD-TC-028203.json<br>TC-028204 → TD-TC-028204.json<br>TC-028205 → TD-TC-028205.json<br>TC-028206 → TD-TC-028206.json<br>TC-028207 → TD-TC-028207.json<br>TC-028209 → TD-TC-028209.json<br>TC-028210 → TD-TC-028210.json<br>TC-028211 → TD-TC-028211.json<br>TC-028212 → TD-TC-028212.json<br>TC-028217 → TD-TC-028217.json<br>TC-028219 → TD-TC-028219.json<br>TC-028220 → TD-TC-028220.json<br>TC-028221 → TD-TC-028221.step1.purchase.json, TD-TC-028221.step2.reversal.json<br>TC-028222 → TD-TC-028222.step1.purchase.json, TD-TC-028222.step2.timeout-reversal.json<br>TC-028225 → TD-TC-028225.step1.purchase.json, TD-TC-028225.step2.timeout-reversal.json<br>TC-028226 → TD-TC-028226.step1.purchase.json, TD-TC-028226.step2.timeout-reversal.json<br>TC-028227 → TD-TC-028227.step1.purchase.json, TD-TC-028227.step2.timeout-reversal.json, TD-TC-028227.step3.timeout-reversal.json, TD-TC-028227.step4.timeout-reversal.json<br>TC-028228 → TD-TC-028228.step1.purchase.json, TD-TC-028228.step2.reversal.json, TD-TC-028228.step3.totals.json<br>TC-028229 → TD-TC-028229.step1.purchase.json, TD-TC-028229.step2.totals.json<br>TC-028230 → TD-TC-028230.json<br>TC-028231 → TD-TC-028231.json<br>TC-028233 → TD-TC-028233.json<br>TC-028234 → TD-TC-028234.json<br>TC-028235 → TD-TC-028235.json<br>TC-028236 → TD-TC-028236.json<br>TC-028237 → TD-TC-028237.json<br>TC-028239 → TD-TC-028239.json<br>TC-028240 → TD-TC-028240.json<br>TC-028241 → TD-TC-028241.json<br>TC-028242 → TD-TC-028242.json<br>TC-028247 → TD-TC-028247.json<br>TC-028249 → TD-TC-028249.json<br>TC-028250 → TD-TC-028250.json<br>TC-028251 → TD-TC-028251.step1.purchase.json, TD-TC-028251.step2.reversal.json<br>TC-028252 → TD-TC-028252.step1.purchase.json, TD-TC-028252.step2.timeout-reversal.json<br>TC-028255 → TD-TC-028255.step1.purchase.json, TD-TC-028255.step2.timeout-reversal.json<br>TC-028256 → TD-TC-028256.step1.purchase.json, TD-TC-028256.step2.timeout-reversal.json<br>TC-028257 → TD-TC-028257.step1.purchase.json, TD-TC-028257.step2.timeout-reversal.json, TD-TC-028257.step3.timeout-reversal.json, TD-TC-028257.step4.timeout-reversal.json<br>TC-028258 → TD-TC-028258.step1.purchase.json, TD-TC-028258.step2.reversal.json, TD-TC-028258.step3.totals.json<br>TC-028259 → TD-TC-028259.step1.purchase.json, TD-TC-028259.step2.totals.json<br>TC-028260 → TD-TC-028260.json<br>TC-028261 → TD-TC-028261.json<br>TC-028263 → TD-TC-028263.json<br>TC-028264 → TD-TC-028264.json<br>TC-028265 → TD-TC-028265.json<br>TC-028266 → TD-TC-028266.json<br>TC-028267 → TD-TC-028267.json<br>TC-028269 → TD-TC-028269.json<br>TC-028270 → TD-TC-028270.json<br>TC-028271 → TD-TC-028271.json<br>TC-028272 → TD-TC-028272.json<br>TC-028277 → TD-TC-028277.json<br>TC-028278 → TD-TC-028278.json<br>TC-028279 → TD-TC-028279.step1.purchase.json, TD-TC-028279.step2.reversal.json<br>TC-028280 → TD-TC-028280.step1.purchase.json, TD-TC-028280.step2.timeout-reversal.json<br>TC-028283 → TD-TC-028283.step1.purchase.json, TD-TC-028283.step2.timeout-reversal.json<br>TC-028284 → TD-TC-028284.step1.purchase.json, TD-TC-028284.step2.timeout-reversal.json<br>TC-028285 → TD-TC-028285.step1.purchase.json, TD-TC-028285.step2.timeout-reversal.json, TD-TC-028285.step3.timeout-reversal.json, TD-TC-028285.step4.timeout-reversal.json<br>TC-028286 → TD-TC-028286.step1.purchase.json, TD-TC-028286.step2.reversal.json, TD-TC-028286.step3.totals.json<br>TC-028287 → TD-TC-028287.step1.purchase.json, TD-TC-028287.step2.totals.json<br>TC-028288 → TD-TC-028288.json<br>TC-028289 → TD-TC-028289.json<br>TC-028292 → TD-TC-028292.json<br>TC-028293 → TD-TC-028293.json<br>TC-028294 → TD-TC-028294.json<br>TC-028295 → TD-TC-028295.json<br>TC-028296 → TD-TC-028296.json<br>TC-028297 → TD-TC-028297.json<br>TC-028299 → TD-TC-028299.json<br>TC-028300 → TD-TC-028300.json<br>TC-028301 → TD-TC-028301.json<br>TC-028302 → TD-TC-028302.json<br>TC-028307 → TD-TC-028307.json<br>TC-028309 → TD-TC-028309.json<br>TC-028310 → TD-TC-028310.json<br>TC-028311 → TD-TC-028311.step1.purchase.json, TD-TC-028311.step2.reversal.json<br>TC-028312 → TD-TC-028312.step1.purchase.json, TD-TC-028312.step2.timeout-reversal.json<br>TC-028315 → TD-TC-028315.step1.purchase.json, TD-TC-028315.step2.timeout-reversal.json<br>TC-028316 → TD-TC-028316.step1.purchase.json, TD-TC-028316.step2.timeout-reversal.json<br>TC-028317 → TD-TC-028317.step1.purchase.json, TD-TC-028317.step2.timeout-reversal.json, TD-TC-028317.step3.timeout-reversal.json, TD-TC-028317.step4.timeout-reversal.json<br>TC-028318 → TD-TC-028318.step1.purchase.json, TD-TC-028318.step2.reversal.json, TD-TC-028318.step3.totals.json<br>TC-028319 → TD-TC-028319.step1.purchase.json, TD-TC-028319.step2.totals.json<br>TC-028320 → TD-TC-028320.json<br>TC-028321 → TD-TC-028321.json<br>TC-028323 → TD-TC-028323.step1.moto-purchase.json, TD-TC-028323.step2.moto-reversal.json<br>TC-028324 → TD-TC-028324.json<br>TC-028329 → TD-TC-028329.json<br>TC-028330 → TD-TC-028330.step1.moto-purchase.json, TD-TC-028330.step2.moto-reversal.json<br>TC-028331 → TD-TC-028331.step1.moto-purchase.json, TD-TC-028331.step2.timeout-reversal.json<br>TC-028334 → TD-TC-028334.step1.moto-purchase.json, TD-TC-028334.step2.timeout-reversal.json<br>TC-028335 → TD-TC-028335.step1.moto-purchase.json, TD-TC-028335.step2.moto-reversal.json, TD-TC-028335.step3.totals.json<br>TC-028336 → TD-TC-028336.step1.moto-purchase.json, TD-TC-028336.step2.totals.json<br>TC-028339 → TD-TC-028339.json<br>TC-028344 → TD-TC-028344.json<br>TC-028345 → TD-TC-028345.step1.moto-purchase.json, TD-TC-028345.step2.moto-reversal.json<br>TC-028346 → TD-TC-028346.step1.moto-purchase.json, TD-TC-028346.step2.timeout-reversal.json<br>TC-028349 → TD-TC-028349.step1.moto-purchase.json, TD-TC-028349.step2.timeout-reversal.json<br>TC-028350 → TD-TC-028350.step1.moto-purchase.json, TD-TC-028350.step2.moto-reversal.json, TD-TC-028350.step3.totals.json<br>TC-028351 → TD-TC-028351.step1.moto-purchase.json, TD-TC-028351.step2.totals.json<br>TC-028353 → TD-TC-028353.step1.auth-only.json, TD-TC-028353.step2.completion.json<br>TC-028354 → TD-TC-028354.json<br>TC-028357 → TD-TC-028357.step1.auth-only.json, TD-TC-028357.step2.completion.json<br>TC-028358 → TD-TC-028358.step1.auth-only.json, TD-TC-028358.step2.completion.json, TD-TC-028358.step3.reversal.json<br>TC-028359 → TD-TC-028359.step1.auth-only.json, TD-TC-028359.step2.completion.json, TD-TC-028359.step3.timeout-reversal.json<br>TC-028360 → TD-TC-028360.step1.auth-only.json, TD-TC-028360.step2.completion.json<br>TC-028361 → TD-TC-028361.step1.auth-only.json, TD-TC-028361.step2.completion.json<br>TC-028362 → TD-TC-028362.step1.auth-only.json, TD-TC-028362.step2.completion.json, TD-TC-028362.step3.totals.json<br>TC-028363 → TD-TC-028363.step1.auth-only.json, TD-TC-028363.step2.totals.json<br>TC-028367 → TD-TC-028367.json<br>TC-028370 → TD-TC-028370.step1.auth-only.json, TD-TC-028370.step2.completion.json<br>TC-028371 → TD-TC-028371.step1.auth-only.json, TD-TC-028371.step2.completion.json, TD-TC-028371.step3.reversal.json<br>TC-028372 → TD-TC-028372.step1.auth-only.json, TD-TC-028372.step2.completion.json, TD-TC-028372.step3.timeout-reversal.json<br>TC-028373 → TD-TC-028373.step1.auth-only.json, TD-TC-028373.step2.completion.json<br>TC-028374 → TD-TC-028374.step1.auth-only.json, TD-TC-028374.step2.completion.json<br>TC-028375 → TD-TC-028375.step1.auth-only.json, TD-TC-028375.step2.completion.json, TD-TC-028375.step3.totals.json<br>TC-028376 → TD-TC-028376.step1.auth-only.json, TD-TC-028376.step2.totals.json<br>TC-028380 → TD-TC-028380.json<br>TC-028383 → TD-TC-028383.step1.auth-only.json, TD-TC-028383.step2.completion.json<br>TC-028384 → TD-TC-028384.step1.auth-only.json, TD-TC-028384.step2.completion.json, TD-TC-028384.step3.reversal.json<br>TC-028385 → TD-TC-028385.step1.auth-only.json, TD-TC-028385.step2.completion.json, TD-TC-028385.step3.timeout-reversal.json<br>TC-028386 → TD-TC-028386.step1.auth-only.json, TD-TC-028386.step2.completion.json<br>TC-028387 → TD-TC-028387.step1.auth-only.json, TD-TC-028387.step2.completion.json<br>TC-028388 → TD-TC-028388.step1.auth-only.json, TD-TC-028388.step2.completion.json, TD-TC-028388.step3.totals.json<br>TC-028389 → TD-TC-028389.step1.auth-only.json, TD-TC-028389.step2.totals.json<br>TC-028393 → TD-TC-028393.json<br>TC-028396 → TD-TC-028396.step1.auth-only.json, TD-TC-028396.step2.completion.json<br>TC-028397 → TD-TC-028397.step1.auth-only.json, TD-TC-028397.step2.completion.json, TD-TC-028397.step3.reversal.json<br>TC-028398 → TD-TC-028398.step1.auth-only.json, TD-TC-028398.step2.completion.json, TD-TC-028398.step3.timeout-reversal.json<br>TC-028399 → TD-TC-028399.step1.auth-only.json, TD-TC-028399.step2.completion.json<br>TC-028400 → TD-TC-028400.step1.auth-only.json, TD-TC-028400.step2.completion.json<br>TC-028401 → TD-TC-028401.step1.auth-only.json, TD-TC-028401.step2.completion.json, TD-TC-028401.step3.totals.json<br>TC-028402 → TD-TC-028402.step1.auth-only.json, TD-TC-028402.step2.totals.json<br>TC-028406 → TD-TC-028406.json<br>TC-028409 → TD-TC-028409.step1.auth-only.json, TD-TC-028409.step2.completion.json<br>TC-028410 → TD-TC-028410.step1.auth-only.json, TD-TC-028410.step2.completion.json, TD-TC-028410.step3.reversal.json<br>TC-028411 → TD-TC-028411.step1.auth-only.json, TD-TC-028411.step2.completion.json, TD-TC-028411.step3.timeout-reversal.json<br>TC-028412 → TD-TC-028412.step1.auth-only.json, TD-TC-028412.step2.completion.json<br>TC-028413 → TD-TC-028413.step1.auth-only.json, TD-TC-028413.step2.completion.json<br>TC-028414 → TD-TC-028414.step1.auth-only.json, TD-TC-028414.step2.completion.json, TD-TC-028414.step3.totals.json<br>TC-028415 → TD-TC-028415.step1.auth-only.json, TD-TC-028415.step2.totals.json<br>TC-028418 → TD-TC-028418.json<br>TC-028421 → TD-TC-028421.step1.auth-only.json, TD-TC-028421.step2.completion.json<br>TC-028422 → TD-TC-028422.step1.auth-only.json, TD-TC-028422.step2.completion.json, TD-TC-028422.step3.reversal.json<br>TC-028423 → TD-TC-028423.step1.auth-only.json, TD-TC-028423.step2.completion.json, TD-TC-028423.step3.timeout-reversal.json<br>TC-028424 → TD-TC-028424.step1.auth-only.json, TD-TC-028424.step2.completion.json<br>TC-028425 → TD-TC-028425.step1.auth-only.json, TD-TC-028425.step2.completion.json<br>TC-028426 → TD-TC-028426.step1.auth-only.json, TD-TC-028426.step2.completion.json, TD-TC-028426.step3.totals.json<br>TC-028427 → TD-TC-028427.step1.auth-only.json, TD-TC-028427.step2.totals.json<br>TC-028431 → TD-TC-028431.json<br>TC-028434 → TD-TC-028434.step1.moto-auth-only.json, TD-TC-028434.step2.completion.json<br>TC-028435 → TD-TC-028435.step1.moto-auth-only.json, TD-TC-028435.step2.completion.json, TD-TC-028435.step3.totals.json<br>TC-028436 → TD-TC-028436.step1.moto-auth-only.json, TD-TC-028436.step2.totals.json<br>TC-028444 → TD-TC-028444.json<br>TC-028447 → TD-TC-028447.step1.moto-auth-only.json, TD-TC-028447.step2.completion.json<br>TC-028448 → TD-TC-028448.step1.moto-auth-only.json, TD-TC-028448.step2.completion.json, TD-TC-028448.step3.totals.json<br>TC-028449 → TD-TC-028449.step1.moto-auth-only.json, TD-TC-028449.step2.totals.json<br>TC-028452 → TD-TC-028452.step1.return.json, TD-TC-028452.step2.void-return.json<br>TC-028453 → TD-TC-028453.json<br>TC-028456 → TD-TC-028456.step1.return.json, TD-TC-028456.step2.void-return.json<br>TC-028458 → TD-TC-028458.step1.return.json, TD-TC-028458.step2.void-return.json, TD-TC-028458.step3.totals.json<br>TC-028459 → TD-TC-028459.step1.return.json, TD-TC-028459.step2.totals.json<br>TC-028462 → TD-TC-028462.json<br>TC-028465 → TD-TC-028465.step1.return.json, TD-TC-028465.step2.void-return.json<br>TC-028467 → TD-TC-028467.step1.return.json, TD-TC-028467.step2.void-return.json, TD-TC-028467.step3.totals.json<br>TC-028468 → TD-TC-028468.step1.return.json, TD-TC-028468.step2.totals.json<br>TC-028471 → TD-TC-028471.json<br>TC-028474 → TD-TC-028474.step1.return.json, TD-TC-028474.step2.void-return.json<br>TC-028476 → TD-TC-028476.step1.return.json, TD-TC-028476.step2.void-return.json, TD-TC-028476.step3.totals.json<br>TC-028477 → TD-TC-028477.step1.return.json, TD-TC-028477.step2.totals.json<br>TC-028480 → TD-TC-028480.json<br>TC-028483 → TD-TC-028483.step1.return.json, TD-TC-028483.step2.void-return.json<br>TC-028485 → TD-TC-028485.step1.return.json, TD-TC-028485.step2.void-return.json, TD-TC-028485.step3.totals.json<br>TC-028486 → TD-TC-028486.step1.return.json, TD-TC-028486.step2.totals.json<br>TC-028489 → TD-TC-028489.json<br>TC-028492 → TD-TC-028492.step1.return.json, TD-TC-028492.step2.void-return.json<br>TC-028494 → TD-TC-028494.step1.return.json, TD-TC-028494.step2.void-return.json, TD-TC-028494.step3.totals.json<br>TC-028495 → TD-TC-028495.step1.return.json, TD-TC-028495.step2.totals.json<br>TC-028497 → TD-TC-028497.json<br>TC-028500 → TD-TC-028500.step1.return.json, TD-TC-028500.step2.void-return.json<br>TC-028502 → TD-TC-028502.step1.return.json, TD-TC-028502.step2.void-return.json, TD-TC-028502.step3.totals.json<br>TC-028503 → TD-TC-028503.step1.return.json, TD-TC-028503.step2.totals.json<br>TC-028506 → TD-TC-028506.json<br>TC-028507 → TD-TC-028507.step1.account-verification.json, TD-TC-028507.step2.totals.json<br>TC-028510 → TD-TC-028510.json<br>TC-028511 → TD-TC-028511.step1.account-verification.json, TD-TC-028511.step2.totals.json<br>TC-028514 → TD-TC-028514.json<br>TC-028515 → TD-TC-028515.step1.account-verification.json, TD-TC-028515.step2.totals.json<br>TC-028518 → TD-TC-028518.json<br>TC-028519 → TD-TC-028519.step1.account-verification.json, TD-TC-028519.step2.totals.json<br>TC-028522 → TD-TC-028522.json<br>TC-028523 → TD-TC-028523.step1.account-verification.json, TD-TC-028523.step2.totals.json<br>TC-028525 → TD-TC-028525.json<br>TC-028526 → TD-TC-028526.step1.account-verification.json, TD-TC-028526.step2.totals.json<br>TC-028529 → TD-TC-028529.json<br>TC-028530 → TD-TC-028530.json<br>TC-028531 → TD-TC-028531.json<br>TC-028532 → TD-TC-028532.json<br>TC-028533 → TD-TC-028533.json<br>TC-028534 → TD-TC-028534.json<br>TC-028537 → TD-TC-028537.json<br>TC-028540 → TD-TC-028540.json<br>TC-028543 → TD-TC-028543.json<br>TC-028546 → TD-TC-028546.json<br>TC-028549 → TD-TC-028549.json<br>TC-028551 → TD-TC-028551.json<br>TC-028553 → TD-TC-028553.json<br>TC-028555 → TD-TC-028555.json<br>TC-028557 → TD-TC-028557.json<br>TC-028559 → TD-TC-028559.json<br>TC-028560 → TD-TC-028560.json<br>TC-028561 → TD-TC-028561.json<br>TC-028562 → TD-TC-028562.json<br>TC-028563 → TD-TC-028563.json<br>TC-028570 → TD-TC-028570.json<br>TC-028571 → TD-TC-028571.json<br>TC-028572 → TD-TC-028572.json<br>TC-028573 → TD-TC-028573.json<br>TC-028574 → TD-TC-028574.json<br>TC-028575 → TD-TC-028575.json<br>TC-028576 → TD-TC-028576.json<br>TC-028577 → TD-TC-028577.json<br>TC-028578 → TD-TC-028578.json<br>TC-028579 → TD-TC-028579.json<br>TC-028580 → TD-TC-028580.json<br>TC-028581 → TD-TC-028581.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-028140.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028141** (BR39_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028141.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5560875636509370`**<br>• **Card Discretionary Block Data** = **`29101011149763033110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281411`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-028141.json line 10](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028141.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-028263 → TD-TC-028263.json<br>TC-028264 → TD-TC-028264.json<br>TC-028265 → TD-TC-028265.json<br>TC-028266 → TD-TC-028266.json<br>TC-028267 → TD-TC-028267.json<br>TC-028269 → TD-TC-028269.json<br>TC-028270 → TD-TC-028270.json<br>TC-028271 → TD-TC-028271.json<br>TC-028272 → TD-TC-028272.json<br>TC-028277 → TD-TC-028277.json<br>TC-028278 → TD-TC-028278.json<br>TC-028279 → TD-TC-028279.step1.purchase.json, TD-TC-028279.step2.reversal.json<br>TC-028280 → TD-TC-028280.step1.purchase.json, TD-TC-028280.step2.timeout-reversal.json<br>TC-028283 → TD-TC-028283.step1.purchase.json, TD-TC-028283.step2.timeout-reversal.json<br>TC-028284 → TD-TC-028284.step1.purchase.json, TD-TC-028284.step2.timeout-reversal.json<br>TC-028285 → TD-TC-028285.step1.purchase.json, TD-TC-028285.step2.timeout-reversal.json, TD-TC-028285.step3.timeout-reversal.json, TD-TC-028285.step4.timeout-reversal.json<br>TC-028286 → TD-TC-028286.step1.purchase.json, TD-TC-028286.step2.reversal.json, TD-TC-028286.step3.totals.json<br>TC-028287 → TD-TC-028287.step1.purchase.json, TD-TC-028287.step2.totals.json<br>TC-028288 → TD-TC-028288.json<br>TC-028289 → TD-TC-028289.json<br>TC-028292 → TD-TC-028292.json<br>TC-028339 → TD-TC-028339.json<br>TC-028344 → TD-TC-028344.json<br>TC-028345 → TD-TC-028345.step1.moto-purchase.json, TD-TC-028345.step2.moto-reversal.json<br>TC-028346 → TD-TC-028346.step1.moto-purchase.json, TD-TC-028346.step2.timeout-reversal.json<br>TC-028349 → TD-TC-028349.step1.moto-purchase.json, TD-TC-028349.step2.timeout-reversal.json<br>TC-028350 → TD-TC-028350.step1.moto-purchase.json, TD-TC-028350.step2.moto-reversal.json, TD-TC-028350.step3.totals.json<br>TC-028351 → TD-TC-028351.step1.moto-purchase.json, TD-TC-028351.step2.totals.json<br>TC-028406 → TD-TC-028406.json<br>TC-028409 → TD-TC-028409.step1.auth-only.json, TD-TC-028409.step2.completion.json<br>TC-028410 → TD-TC-028410.step1.auth-only.json, TD-TC-028410.step2.completion.json, TD-TC-028410.step3.reversal.json<br>TC-028411 → TD-TC-028411.step1.auth-only.json, TD-TC-028411.step2.completion.json, TD-TC-028411.step3.timeout-reversal.json<br>TC-028412 → TD-TC-028412.step1.auth-only.json, TD-TC-028412.step2.completion.json<br>TC-028413 → TD-TC-028413.step1.auth-only.json, TD-TC-028413.step2.completion.json<br>TC-028414 → TD-TC-028414.step1.auth-only.json, TD-TC-028414.step2.completion.json, TD-TC-028414.step3.totals.json<br>TC-028415 → TD-TC-028415.step1.auth-only.json, TD-TC-028415.step2.totals.json<br>TC-028444 → TD-TC-028444.json<br>TC-028447 → TD-TC-028447.step1.moto-auth-only.json, TD-TC-028447.step2.completion.json<br>TC-028448 → TD-TC-028448.step1.moto-auth-only.json, TD-TC-028448.step2.completion.json, TD-TC-028448.step3.totals.json<br>TC-028449 → TD-TC-028449.step1.moto-auth-only.json, TD-TC-028449.step2.totals.json<br>TC-028489 → TD-TC-028489.json<br>TC-028492 → TD-TC-028492.step1.return.json, TD-TC-028492.step2.void-return.json<br>TC-028494 → TD-TC-028494.step1.return.json, TD-TC-028494.step2.void-return.json, TD-TC-028494.step3.totals.json<br>TC-028495 → TD-TC-028495.step1.return.json, TD-TC-028495.step2.totals.json<br>TC-028522 → TD-TC-028522.json<br>TC-028523 → TD-TC-028523.step1.account-verification.json, TD-TC-028523.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532877001817748`**<br>• **Card Discretionary Block Data** = **`1127`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`282631`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-028263.json line 27](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028263.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-028167 → TD-TC-028167.step1.purchase.json, TD-TC-028167.step2.totals.json<br>TC-028199 → TD-TC-028199.step1.purchase.json, TD-TC-028199.step2.totals.json<br>TC-028229 → TD-TC-028229.step1.purchase.json, TD-TC-028229.step2.totals.json<br>TC-028259 → TD-TC-028259.step1.purchase.json, TD-TC-028259.step2.totals.json<br>TC-028287 → TD-TC-028287.step1.purchase.json, TD-TC-028287.step2.totals.json<br>TC-028319 → TD-TC-028319.step1.purchase.json, TD-TC-028319.step2.totals.json<br>TC-028336 → TD-TC-028336.step1.moto-purchase.json, TD-TC-028336.step2.totals.json<br>TC-028351 → TD-TC-028351.step1.moto-purchase.json, TD-TC-028351.step2.totals.json<br>TC-028362 → TD-TC-028362.step1.auth-only.json, TD-TC-028362.step2.completion.json, TD-TC-028362.step3.totals.json<br>TC-028363 → TD-TC-028363.step1.auth-only.json, TD-TC-028363.step2.totals.json<br>TC-028375 → TD-TC-028375.step1.auth-only.json, TD-TC-028375.step2.completion.json, TD-TC-028375.step3.totals.json<br>TC-028376 → TD-TC-028376.step1.auth-only.json, TD-TC-028376.step2.totals.json<br>TC-028388 → TD-TC-028388.step1.auth-only.json, TD-TC-028388.step2.completion.json, TD-TC-028388.step3.totals.json<br>TC-028389 → TD-TC-028389.step1.auth-only.json, TD-TC-028389.step2.totals.json<br>TC-028401 → TD-TC-028401.step1.auth-only.json, TD-TC-028401.step2.completion.json, TD-TC-028401.step3.totals.json<br>TC-028402 → TD-TC-028402.step1.auth-only.json, TD-TC-028402.step2.totals.json<br>TC-028414 → TD-TC-028414.step1.auth-only.json, TD-TC-028414.step2.completion.json, TD-TC-028414.step3.totals.json<br>TC-028415 → TD-TC-028415.step1.auth-only.json, TD-TC-028415.step2.totals.json<br>TC-028426 → TD-TC-028426.step1.auth-only.json, TD-TC-028426.step2.completion.json, TD-TC-028426.step3.totals.json<br>TC-028427 → TD-TC-028427.step1.auth-only.json, TD-TC-028427.step2.totals.json<br>TC-028435 → TD-TC-028435.step1.moto-auth-only.json, TD-TC-028435.step2.completion.json, TD-TC-028435.step3.totals.json<br>TC-028436 → TD-TC-028436.step1.moto-auth-only.json, TD-TC-028436.step2.totals.json<br>TC-028448 → TD-TC-028448.step1.moto-auth-only.json, TD-TC-028448.step2.completion.json, TD-TC-028448.step3.totals.json<br>TC-028449 → TD-TC-028449.step1.moto-auth-only.json, TD-TC-028449.step2.totals.json<br>TC-028458 → TD-TC-028458.step1.return.json, TD-TC-028458.step2.void-return.json, TD-TC-028458.step3.totals.json<br>TC-028459 → TD-TC-028459.step1.return.json, TD-TC-028459.step2.totals.json<br>TC-028467 → TD-TC-028467.step1.return.json, TD-TC-028467.step2.void-return.json, TD-TC-028467.step3.totals.json<br>TC-028468 → TD-TC-028468.step1.return.json, TD-TC-028468.step2.totals.json<br>TC-028476 → TD-TC-028476.step1.return.json, TD-TC-028476.step2.void-return.json, TD-TC-028476.step3.totals.json<br>TC-028477 → TD-TC-028477.step1.return.json, TD-TC-028477.step2.totals.json<br>TC-028485 → TD-TC-028485.step1.return.json, TD-TC-028485.step2.void-return.json, TD-TC-028485.step3.totals.json<br>TC-028486 → TD-TC-028486.step1.return.json, TD-TC-028486.step2.totals.json<br>TC-028494 → TD-TC-028494.step1.return.json, TD-TC-028494.step2.void-return.json, TD-TC-028494.step3.totals.json<br>TC-028495 → TD-TC-028495.step1.return.json, TD-TC-028495.step2.totals.json<br>TC-028502 → TD-TC-028502.step1.return.json, TD-TC-028502.step2.void-return.json, TD-TC-028502.step3.totals.json<br>TC-028503 → TD-TC-028503.step1.return.json, TD-TC-028503.step2.totals.json<br>TC-028507 → TD-TC-028507.step1.account-verification.json, TD-TC-028507.step2.totals.json<br>TC-028511 → TD-TC-028511.step1.account-verification.json, TD-TC-028511.step2.totals.json<br>TC-028515 → TD-TC-028515.step1.account-verification.json, TD-TC-028515.step2.totals.json<br>TC-028519 → TD-TC-028519.step1.account-verification.json, TD-TC-028519.step2.totals.json<br>TC-028523 → TD-TC-028523.step1.account-verification.json, TD-TC-028523.step2.totals.json<br>TC-028526 → TD-TC-028526.step1.account-verification.json, TD-TC-028526.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'PR  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028167** (BR39_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-028167.step1.purchase.json`, `TD-TC-028167.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028167.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560890225451223`**<br>• **Card Discretionary Block Data** = **`27041011789477854510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281671`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-028167.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`NC4Z7L72`**<br>• **Software Version** = **`209S906O`**<br>• **Firmware Version** = **`Q2J3VZ2M`**<br>• **Sequence Number** = **`281672`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-028167.step2.totals.json line 20](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028167.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-028171 → TD-TC-028171.json<br>TC-028571 → TD-TC-028571.json<br>TC-028577 → TD-TC-028577.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028171** (BR39_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-028171.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5532938168623319`**<br>• **Card Discretionary Block Data** = **`3002`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281711`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-028171.json line 23](<../../../../30_11_11_full_run/car_care_proprietary/test_data/TD-TC-028171.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-028159 → TD-TC-028159.step1.purchase.json, TD-TC-028159.step2.reversal.json<br>TC-028160 → TD-TC-028160.step1.purchase.json, TD-TC-028160.step2.timeout-reversal.json<br>TC-028161 → TD-TC-028161.step1.purchase.json, TD-TC-028161.step2.timeout-reversal.json, TD-TC-028161.step3.timeout-reversal.json<br>TC-028163 → TD-TC-028163.step1.purchase.json, TD-TC-028163.step2.timeout-reversal.json<br>TC-028164 → TD-TC-028164.step1.purchase.json, TD-TC-028164.step2.timeout-reversal.json<br>TC-028165 → TD-TC-028165.step1.purchase.json, TD-TC-028165.step2.timeout-reversal.json, TD-TC-028165.step3.timeout-reversal.json, TD-TC-028165.step4.timeout-reversal.json<br>TC-028166 → TD-TC-028166.step1.purchase.json, TD-TC-028166.step2.reversal.json, TD-TC-028166.step3.totals.json<br>TC-028171 → TD-TC-028171.json<br>TC-028191 → TD-TC-028191.step1.purchase.json, TD-TC-028191.step2.reversal.json<br>TC-028192 → TD-TC-028192.step1.purchase.json, TD-TC-028192.step2.timeout-reversal.json<br>TC-028193 → TD-TC-028193.step1.purchase.json, TD-TC-028193.step2.timeout-reversal.json, TD-TC-028193.step3.timeout-reversal.json<br>TC-028195 → TD-TC-028195.step1.purchase.json, TD-TC-028195.step2.timeout-reversal.json<br>TC-028196 → TD-TC-028196.step1.purchase.json, TD-TC-028196.step2.timeout-reversal.json<br>TC-028197 → TD-TC-028197.step1.purchase.json, TD-TC-028197.step2.timeout-reversal.json, TD-TC-028197.step3.timeout-reversal.json, TD-TC-028197.step4.timeout-reversal.json<br>TC-028198 → TD-TC-028198.step1.purchase.json, TD-TC-028198.step2.reversal.json, TD-TC-028198.step3.totals.json<br>TC-028221 → TD-TC-028221.step1.purchase.json, TD-TC-028221.step2.reversal.json<br>TC-028222 → TD-TC-028222.step1.purchase.json, TD-TC-028222.step2.timeout-reversal.json<br>TC-028223 → TD-TC-028223.step1.purchase.json, TD-TC-028223.step2.timeout-reversal.json, TD-TC-028223.step3.timeout-reversal.json<br>TC-028225 → TD-TC-028225.step1.purchase.json, TD-TC-028225.step2.timeout-reversal.json<br>TC-028226 → TD-TC-028226.step1.purchase.json, TD-TC-028226.step2.timeout-reversal.json<br>TC-028227 → TD-TC-028227.step1.purchase.json, TD-TC-028227.step2.timeout-reversal.json, TD-TC-028227.step3.timeout-reversal.json, TD-TC-028227.step4.timeout-reversal.json<br>TC-028228 → TD-TC-028228.step1.purchase.json, TD-TC-028228.step2.reversal.json, TD-TC-028228.step3.totals.json<br>TC-028251 → TD-TC-028251.step1.purchase.json, TD-TC-028251.step2.reversal.json<br>TC-028252 → TD-TC-028252.step1.purchase.json, TD-TC-028252.step2.timeout-reversal.json<br>TC-028253 → TD-TC-028253.step1.purchase.json, TD-TC-028253.step2.timeout-reversal.json, TD-TC-028253.step3.timeout-reversal.json<br>TC-028255 → TD-TC-028255.step1.purchase.json, TD-TC-028255.step2.timeout-reversal.json<br>TC-028256 → TD-TC-028256.step1.purchase.json, TD-TC-028256.step2.timeout-reversal.json<br>TC-028257 → TD-TC-028257.step1.purchase.json, TD-TC-028257.step2.timeout-reversal.json, TD-TC-028257.step3.timeout-reversal.json, TD-TC-028257.step4.timeout-reversal.json<br>TC-028258 → TD-TC-028258.step1.purchase.json, TD-TC-028258.step2.reversal.json, TD-TC-028258.step3.totals.json<br>TC-028279 → TD-TC-028279.step1.purchase.json, TD-TC-028279.step2.reversal.json<br>TC-028280 → TD-TC-028280.step1.purchase.json, TD-TC-028280.step2.timeout-reversal.json<br>TC-028281 → TD-TC-028281.step1.purchase.json, TD-TC-028281.step2.timeout-reversal.json, TD-TC-028281.step3.timeout-reversal.json<br>TC-028283 → TD-TC-028283.step1.purchase.json, TD-TC-028283.step2.timeout-reversal.json<br>TC-028284 → TD-TC-028284.step1.purchase.json, TD-TC-028284.step2.timeout-reversal.json<br>TC-028285 → TD-TC-028285.step1.purchase.json, TD-TC-028285.step2.timeout-reversal.json, TD-TC-028285.step3.timeout-reversal.json, TD-TC-028285.step4.timeout-reversal.json<br>TC-028286 → TD-TC-028286.step1.purchase.json, TD-TC-028286.step2.reversal.json, TD-TC-028286.step3.totals.json<br>TC-028311 → TD-TC-028311.step1.purchase.json, TD-TC-028311.step2.reversal.json<br>TC-028312 → TD-TC-028312.step1.purchase.json, TD-TC-028312.step2.timeout-reversal.json<br>TC-028313 → TD-TC-028313.step1.purchase.json, TD-TC-028313.step2.timeout-reversal.json, TD-TC-028313.step3.timeout-reversal.json<br>TC-028315 → TD-TC-028315.step1.purchase.json, TD-TC-028315.step2.timeout-reversal.json<br>TC-028316 → TD-TC-028316.step1.purchase.json, TD-TC-028316.step2.timeout-reversal.json<br>TC-028317 → TD-TC-028317.step1.purchase.json, TD-TC-028317.step2.timeout-reversal.json, TD-TC-028317.step3.timeout-reversal.json, TD-TC-028317.step4.timeout-reversal.json<br>TC-028318 → TD-TC-028318.step1.purchase.json, TD-TC-028318.step2.reversal.json, TD-TC-028318.step3.totals.json<br>TC-028323 → TD-TC-028323.step1.moto-purchase.json, TD-TC-028323.step2.moto-reversal.json<br>TC-028330 → TD-TC-028330.step1.moto-purchase.json, TD-TC-028330.step2.moto-reversal.json<br>TC-028331 → TD-TC-028331.step1.moto-purchase.json, TD-TC-028331.step2.timeout-reversal.json<br>TC-028332 → TD-TC-028332.step1.moto-purchase.json, TD-TC-028332.step2.moto-reversal.json, TD-TC-028332.step3.moto-reversal.json<br>TC-028333 → TD-TC-028333.step1.moto-purchase.json, TD-TC-028333.step2.timeout-reversal.json, TD-TC-028333.step3.timeout-reversal.json<br>TC-028334 → TD-TC-028334.step1.moto-purchase.json, TD-TC-028334.step2.timeout-reversal.json<br>TC-028335 → TD-TC-028335.step1.moto-purchase.json, TD-TC-028335.step2.moto-reversal.json, TD-TC-028335.step3.totals.json<br>TC-028345 → TD-TC-028345.step1.moto-purchase.json, TD-TC-028345.step2.moto-reversal.json<br>TC-028346 → TD-TC-028346.step1.moto-purchase.json, TD-TC-028346.step2.timeout-reversal.json<br>TC-028347 → TD-TC-028347.step1.moto-purchase.json, TD-TC-028347.step2.moto-reversal.json, TD-TC-028347.step3.moto-reversal.json<br>TC-028348 → TD-TC-028348.step1.moto-purchase.json, TD-TC-028348.step2.timeout-reversal.json, TD-TC-028348.step3.timeout-reversal.json<br>TC-028349 → TD-TC-028349.step1.moto-purchase.json, TD-TC-028349.step2.timeout-reversal.json<br>TC-028350 → TD-TC-028350.step1.moto-purchase.json, TD-TC-028350.step2.moto-reversal.json, TD-TC-028350.step3.totals.json<br>TC-028358 → TD-TC-028358.step1.auth-only.json, TD-TC-028358.step2.completion.json, TD-TC-028358.step3.reversal.json<br>TC-028359 → TD-TC-028359.step1.auth-only.json, TD-TC-028359.step2.completion.json, TD-TC-028359.step3.timeout-reversal.json<br>TC-028371 → TD-TC-028371.step1.auth-only.json, TD-TC-028371.step2.completion.json, TD-TC-028371.step3.reversal.json<br>TC-028372 → TD-TC-028372.step1.auth-only.json, TD-TC-028372.step2.completion.json, TD-TC-028372.step3.timeout-reversal.json<br>TC-028384 → TD-TC-028384.step1.auth-only.json, TD-TC-028384.step2.completion.json, TD-TC-028384.step3.reversal.json<br>TC-028385 → TD-TC-028385.step1.auth-only.json, TD-TC-028385.step2.completion.json, TD-TC-028385.step3.timeout-reversal.json<br>TC-028397 → TD-TC-028397.step1.auth-only.json, TD-TC-028397.step2.completion.json, TD-TC-028397.step3.reversal.json<br>TC-028398 → TD-TC-028398.step1.auth-only.json, TD-TC-028398.step2.completion.json, TD-TC-028398.step3.timeout-reversal.json<br>TC-028410 → TD-TC-028410.step1.auth-only.json, TD-TC-028410.step2.completion.json, TD-TC-028410.step3.reversal.json<br>TC-028411 → TD-TC-028411.step1.auth-only.json, TD-TC-028411.step2.completion.json, TD-TC-028411.step3.timeout-reversal.json<br>TC-028422 → TD-TC-028422.step1.auth-only.json, TD-TC-028422.step2.completion.json, TD-TC-028422.step3.reversal.json<br>TC-028423 → TD-TC-028423.step1.auth-only.json, TD-TC-028423.step2.completion.json, TD-TC-028423.step3.timeout-reversal.json<br>TC-028452 → TD-TC-028452.step1.return.json, TD-TC-028452.step2.void-return.json<br>TC-028453 → TD-TC-028453.json<br>TC-028454 → TD-TC-028454.step1.return.json, TD-TC-028454.step2.void-return.json<br>TC-028455 → TD-TC-028455.step1.return.json, TD-TC-028455.step2.void-return.json<br>TC-028456 → TD-TC-028456.step1.return.json, TD-TC-028456.step2.void-return.json<br>TC-028457 → TD-TC-028457.step1.return.json, TD-TC-028457.step2.void-return.json, TD-TC-028457.step3.void-return.json<br>TC-028458 → TD-TC-028458.step1.return.json, TD-TC-028458.step2.void-return.json, TD-TC-028458.step3.totals.json<br>TC-028459 → TD-TC-028459.step1.return.json, TD-TC-028459.step2.totals.json<br>TC-028462 → TD-TC-028462.json<br>TC-028463 → TD-TC-028463.step1.return.json, TD-TC-028463.step2.void-return.json<br>TC-028464 → TD-TC-028464.step1.return.json, TD-TC-028464.step2.void-return.json<br>TC-028465 → TD-TC-028465.step1.return.json, TD-TC-028465.step2.void-return.json<br>TC-028466 → TD-TC-028466.step1.return.json, TD-TC-028466.step2.void-return.json, TD-TC-028466.step3.void-return.json<br>TC-028467 → TD-TC-028467.step1.return.json, TD-TC-028467.step2.void-return.json, TD-TC-028467.step3.totals.json<br>TC-028468 → TD-TC-028468.step1.return.json, TD-TC-028468.step2.totals.json<br>TC-028471 → TD-TC-028471.json<br>TC-028472 → TD-TC-028472.step1.return.json, TD-TC-028472.step2.void-return.json<br>TC-028473 → TD-TC-028473.step1.return.json, TD-TC-028473.step2.void-return.json<br>TC-028474 → TD-TC-028474.step1.return.json, TD-TC-028474.step2.void-return.json<br>TC-028475 → TD-TC-028475.step1.return.json, TD-TC-028475.step2.void-return.json, TD-TC-028475.step3.void-return.json<br>TC-028476 → TD-TC-028476.step1.return.json, TD-TC-028476.step2.void-return.json, TD-TC-028476.step3.totals.json<br>TC-028477 → TD-TC-028477.step1.return.json, TD-TC-028477.step2.totals.json<br>TC-028480 → TD-TC-028480.json<br>TC-028481 → TD-TC-028481.step1.return.json, TD-TC-028481.step2.void-return.json<br>TC-028482 → TD-TC-028482.step1.return.json, TD-TC-028482.step2.void-return.json<br>TC-028483 → TD-TC-028483.step1.return.json, TD-TC-028483.step2.void-return.json<br>TC-028484 → TD-TC-028484.step1.return.json, TD-TC-028484.step2.void-return.json, TD-TC-028484.step3.void-return.json<br>TC-028485 → TD-TC-028485.step1.return.json, TD-TC-028485.step2.void-return.json, TD-TC-028485.step3.totals.json<br>TC-028486 → TD-TC-028486.step1.return.json, TD-TC-028486.step2.totals.json<br>TC-028489 → TD-TC-028489.json<br>TC-028490 → TD-TC-028490.step1.return.json, TD-TC-028490.step2.void-return.json<br>TC-028491 → TD-TC-028491.step1.return.json, TD-TC-028491.step2.void-return.json<br>TC-028492 → TD-TC-028492.step1.return.json, TD-TC-028492.step2.void-return.json<br>TC-028493 → TD-TC-028493.step1.return.json, TD-TC-028493.step2.void-return.json, TD-TC-028493.step3.void-return.json<br>TC-028494 → TD-TC-028494.step1.return.json, TD-TC-028494.step2.void-return.json, TD-TC-028494.step3.totals.json<br>TC-028495 → TD-TC-028495.step1.return.json, TD-TC-028495.step2.totals.json<br>TC-028497 → TD-TC-028497.json<br>TC-028498 → TD-TC-028498.step1.return.json, TD-TC-028498.step2.void-return.json<br>TC-028499 → TD-TC-028499.step1.return.json, TD-TC-028499.step2.void-return.json<br>TC-028500 → TD-TC-028500.step1.return.json, TD-TC-028500.step2.void-return.json<br>TC-028501 → TD-TC-028501.step1.return.json, TD-TC-028501.step2.void-return.json, TD-TC-028501.step3.void-return.json<br>TC-028502 → TD-TC-028502.step1.return.json, TD-TC-028502.step2.void-return.json, TD-TC-028502.step3.totals.json<br>TC-028503 → TD-TC-028503.step1.return.json, TD-TC-028503.step2.totals.json<br>TC-028506 → TD-TC-028506.json<br>TC-028507 → TD-TC-028507.step1.account-verification.json, TD-TC-028507.step2.totals.json<br>TC-028510 → TD-TC-028510.json<br>TC-028511 → TD-TC-028511.step1.account-verification.json, TD-TC-028511.step2.totals.json<br>TC-028514 → TD-TC-028514.json<br>TC-028515 → TD-TC-028515.step1.account-verification.json, TD-TC-028515.step2.totals.json<br>TC-028518 → TD-TC-028518.json<br>TC-028519 → TD-TC-028519.step1.account-verification.json, TD-TC-028519.step2.totals.json<br>TC-028522 → TD-TC-028522.json<br>TC-028523 → TD-TC-028523.step1.account-verification.json, TD-TC-028523.step2.totals.json<br>TC-028525 → TD-TC-028525.json<br>TC-028526 → TD-TC-028526.step1.account-verification.json, TD-TC-028526.step2.totals.json<br>TC-028535 → TD-TC-028535.step1.purchase.json, TD-TC-028535.step2.reversal.json, TD-TC-028535.step3.reversal.json<br>TC-028538 → TD-TC-028538.step1.purchase.json, TD-TC-028538.step2.reversal.json, TD-TC-028538.step3.reversal.json<br>TC-028541 → TD-TC-028541.step1.purchase.json, TD-TC-028541.step2.reversal.json, TD-TC-028541.step3.reversal.json<br>TC-028544 → TD-TC-028544.step1.purchase.json, TD-TC-028544.step2.reversal.json, TD-TC-028544.step3.reversal.json<br>TC-028547 → TD-TC-028547.step1.purchase.json, TD-TC-028547.step2.reversal.json, TD-TC-028547.step3.reversal.json<br>TC-028559 → TD-TC-028559.json<br>TC-028560 → TD-TC-028560.json<br>TC-028561 → TD-TC-028561.json<br>TC-028562 → TD-TC-028562.json<br>TC-028563 → TD-TC-028563.json<br>TC-028571 → TD-TC-028571.json<br>TC-028577 → TD-TC-028577.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-028140.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028159** (BR39_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-028159.step1.purchase.json`, `TD-TC-028159.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-028159.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568102594913334`**<br>• **Card Discretionary Block Data** = **`32051016319639261910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281591`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-028159.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5568102594913334`**<br>• **Card Discretionary Block Data** = **`3205`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281591`**<br>• **Approval Number** = **`FVU4T6`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/car_care_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-028141 → TD-TC-028141.json<br>TC-028147 → TD-TC-028147.json<br>TC-028155 → TD-TC-028155.json<br>TC-028173 → TD-TC-028173.json<br>TC-028179 → TD-TC-028179.json<br>TC-028187 → TD-TC-028187.json<br>TC-028203 → TD-TC-028203.json<br>TC-028209 → TD-TC-028209.json<br>TC-028217 → TD-TC-028217.json<br>TC-028233 → TD-TC-028233.json<br>TC-028239 → TD-TC-028239.json<br>TC-028247 → TD-TC-028247.json<br>TC-028263 → TD-TC-028263.json<br>TC-028269 → TD-TC-028269.json<br>TC-028277 → TD-TC-028277.json<br>TC-028293 → TD-TC-028293.json<br>TC-028299 → TD-TC-028299.json<br>TC-028307 → TD-TC-028307.json<br>TC-028564 → TD-TC-028564.json<br>TC-028565 → TD-TC-028565.json<br>TC-028566 → TD-TC-028566.json<br>TC-028567 → TD-TC-028567.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028141** (BR39_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028141.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560875636509370`**<br>• **Card Discretionary Block Data** = **`29101011149763033110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`281411`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/car_care_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-028263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 034.**<br><br>Worklist main A7 (30-11): opened TD-TC-028263/028264/028265; the rule is about data returned in the response (Table 034), which cannot be certified from the request.<br><br>**Action:** Table 034 returned per network/I-049/18<br><br>**Recorded review:** `15b8cd1a`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 034`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 only, no 18)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD-TC-028263/028264/028265; the rule is about data returned in the response (Table 034), which cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 034 returned per network/I-049/18

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-028263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 038.**<br><br>Worklist main A8 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 038 returned), cannot be certified from the request.<br><br>**Action:** Table 038 returned only with I-049/22 = Y<br><br>**Recorded review:** `1953e1c4`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 038`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 22)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 038 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 038 returned only with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-028263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 039.**<br><br>Worklist main A9 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 039 returned), cannot be certified from the request.<br><br>**Action:** Table 039 returned only with I-049/26<br><br>**Recorded review:** `56451ec2`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 039`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 26)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 039 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 returned only with I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-028263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 044.**<br><br>Worklist main A10 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 044 echoed), cannot be certified from the request.<br><br>**Action:** Table 044 echoed only with I-049/25 = Y<br><br>**Recorded review:** `ff9276cb`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 044`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 25)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 044 echoed), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only with I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-028263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 045.**<br><br>Worklist main A11 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 045 returned), cannot be certified from the request.<br><br>**Action:** Table 045 returned only with I-049/27 = Y<br><br>**Recorded review:** `52635406`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 045`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 27)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 045 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 returned only with I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-028263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 046.**<br><br>Worklist main A12 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 046 returned), cannot be certified from the request.<br><br>**Action:** Table 046 returned only with I-049/28 = Y<br><br>**Recorded review:** `5ac0683f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 046`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 28)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 046 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 046 returned only with I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-028263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 Table 049 / response Table 047.**<br><br>Worklist main A13 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 047 returned), cannot be certified from the request.<br><br>**Action:** Table 047 returned only for Visa with I-049/30<br><br>**Recorded review:** `07fc93cc`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 Table 049 / response Table 047`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (no sub-table 30), card type 050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TD-TC-028263/028264/028265; response-side rule (Table 047 returned), cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-028152`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened both steps; the test really targets a different terminal on the reversal, so the precedent REJECTED cases (Seg 100 omission / malformed TID) do not apply; the BA filter treats it as an environment value - BUYPASS to supply the second terminal.<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `d2bbb0ab`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028152** (BR39_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-028152.step1.purchase.json`, `TD-TC-028152.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-028152.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1: JX41894821001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened both steps; the test really targets a different terminal on the reversal, so the precedent REJECTED cases (Seg 100 omission / malformed TID) do not apply; the BA filter treats it as an environment value - BUYPASS to supply the second terminal. ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-028432`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened both steps; the test case itself records an SME_QUESTION that the spec does not state this completion or its transaction code - S-xx point, NEEDS_SME.<br><br>**Action:** BUYPASS to confirm Transaction Type 6 or 0 for the completion<br><br>**Recorded review:** `cf3fa4cd`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028432** (BR39_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028432.step1.moto-auth-only.json`, `TD-TC-028432.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-028432.step2.completion.json → Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050 after Mail/Phone Authorization Only B050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps; the test case itself records an SME_QUESTION that the spec does not state this completion or its transaction code - S-xx point, NEEDS_SME. ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm Transaction Type 6 or 0 for the completion

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-028140`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-028140 - several acceptable codes without a stated host setup; precedent G-14 C-04 → NEEDS_SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `1c1781a8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028140** (BR39_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-028140.step1.purchase.json`, `TD-TC-028140.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code (step 2)`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-028140 - several acceptable codes without a stated host setup; precedent G-14 C-04 → NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-028263`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-028263 (COF purchase, entry mode 10, expiry 1127); no rule decides the stored-credential expiry format - S-xx point, NEEDS_SME.<br><br>**Action:** expiry format for stored credentials to be stated by BUYPASS<br><br>**Recorded review:** `173c5e72`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028263** (BR39_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-028263.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1127 with Table 005 D=101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-028263 (COF purchase, entry mode 10, expiry 1127); no rule decides the stored-credential expiry format - S-xx point, NEEDS_SME. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials to be stated by BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-028362`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened all 3 steps; the rule only excludes AO from the grand total and does not say whether a completed AO still appears as a bucket - SME.<br><br>**Action:** BUYPASS to confirm whether the AO bucket is sent after the authorization is completed<br><br>**Recorded review:** `810a4101`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028362** (BR39_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-028362.step1.auth-only.json`, `TD-TC-028362.step2.completion.json`, `TD-TC-028362.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-028362.step3.totals.json → Totals Data Segment → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `PR bucket only, no AO bucket after AO 3050 + completion 0050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened all 3 steps; the rule only excludes AO from the grand total and does not say whether a completed AO still appears as a bucket - SME. ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm whether the AO bucket is sent after the authorization is completed

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-028459`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened both steps; the return gives a negative net amount and ATL105 defines no sign for the totals amount fields, so the correct sent value needs BUYPASS/SME.<br><br>**Action:** count +1, amount -1500 - sign representation not defined<br><br>**Recorded review:** `93cb6cf1`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028459** (BR39_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-028459.step1.return.json`, `TD-TC-028459.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-028459.step2.totals.json → Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after Merchandise Return 7050 of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both steps; the return gives a negative net amount and ATL105 defines no sign for the totals amount fields, so the correct sent value needs BUYPASS/SME. ⚠️<br><br>**Step 4: Action.** count +1, amount -1500 - sign representation not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-028151`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-028151 steps 1-2; 'code E-2b' lists 050 = 'Valero Energy Corporation Proprietary' and the BR's program domain includes 050, so the Prompt Code is valid for this proprietary BR - the validator wrongly required 020 (Credit).<br><br>**Conclusion:** validator expected card type 020 (Credit)<br><br>**Recorded review:** `de99258b`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028151** (BR39_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-028151.step1.purchase.json`, `TD-TC-028151.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-028151.step1.purchase.json → Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 (step 2: 8050), card type 050` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-028151 steps 1-2; 'code E-2b' lists 050 = 'Valero Energy Corporation Proprietary' and the BR's program domain includes 050, so the Prompt Code is valid for this proprietary BR - the validator wrongly required 020 (Credit).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expected card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-028140`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-028140 steps 1-2 and Result_MD reason ('not 020 (Credit)'); 050 is a valid Appendix E proprietary card type in this BR's program domain - false positive.<br><br>**Conclusion:** validator expected card type 020 (Credit)<br><br>**Recorded review:** `3f3b26f1`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/car_care_proprietary/Car_Care_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-028140** (BR39_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Car Care Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-028140.step1.purchase.json`, `TD-TC-028140.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-028140.step1.purchase.json → Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 (step 2: 8050), card type 050` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-028140 steps 1-2 and Result_MD reason ('not 020 (Credit)'); 050 is a valid Appendix E proprietary card type in this BR's program domain - false positive.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expected card type 020 (Credit)

</td>
</tr>
</tbody>
</table>
