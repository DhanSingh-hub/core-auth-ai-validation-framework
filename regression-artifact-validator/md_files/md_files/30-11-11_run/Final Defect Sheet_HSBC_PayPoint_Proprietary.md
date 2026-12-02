# Run Set 30-11-2026: Defect Sheet (HSBC PayPoint Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-9d98d0d3ee`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `hsbc_paypoint_proprietary:main:20261201-154059-12a7f5` (status `finalized`)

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

**Main:** [HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md>)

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

13-27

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

28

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (14 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

28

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

Generated from the finalized batch(es) `hsbc_paypoint_proprietary@20261201-154059-12a7f5`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-037351 → TD-TC-037351.step1.purchase.json, TD-TC-037351.step2.reversal.json<br>TC-037352 → TD-TC-037352.step1.purchase.json, TD-TC-037352.step2.reversal.json<br>TC-037353 → TD-TC-037353.step1.purchase.json, TD-TC-037353.step2.timeout-reversal.json<br>TC-037354 → TD-TC-037354.step1.purchase.json, TD-TC-037354.step2.timeout-reversal.json<br>TC-037359 → TD-TC-037359.step1.purchase.json, TD-TC-037359.step2.reversal.json<br>TC-037360 → TD-TC-037360.step1.purchase.json, TD-TC-037360.step2.timeout-reversal.json<br>TC-037361 → TD-TC-037361.step1.purchase.json, TD-TC-037361.step2.timeout-reversal.json, TD-TC-037361.step3.timeout-reversal.json<br>TC-037362 → TD-TC-037362.step1.purchase.json, TD-TC-037362.step2.timeout-reversal.json<br>TC-037363 → TD-TC-037363.step1.purchase.json, TD-TC-037363.step2.timeout-reversal.json<br>TC-037364 → TD-TC-037364.step1.purchase.json, TD-TC-037364.step2.timeout-reversal.json<br>TC-037365 → TD-TC-037365.step1.purchase.json, TD-TC-037365.step2.timeout-reversal.json, TD-TC-037365.step3.timeout-reversal.json, TD-TC-037365.step4.timeout-reversal.json<br>TC-037366 → TD-TC-037366.step1.purchase.json, TD-TC-037366.step2.reversal.json, TD-TC-037366.step3.totals.json<br>TC-037381 → TD-TC-037381.step1.purchase.json, TD-TC-037381.step2.reversal.json<br>TC-037382 → TD-TC-037382.step1.purchase.json, TD-TC-037382.step2.reversal.json<br>TC-037383 → TD-TC-037383.step1.purchase.json, TD-TC-037383.step2.timeout-reversal.json<br>TC-037384 → TD-TC-037384.step1.purchase.json, TD-TC-037384.step2.timeout-reversal.json<br>TC-037389 → TD-TC-037389.step1.purchase.json, TD-TC-037389.step2.reversal.json<br>TC-037390 → TD-TC-037390.step1.purchase.json, TD-TC-037390.step2.timeout-reversal.json<br>TC-037391 → TD-TC-037391.step1.purchase.json, TD-TC-037391.step2.timeout-reversal.json, TD-TC-037391.step3.timeout-reversal.json<br>TC-037392 → TD-TC-037392.step1.purchase.json, TD-TC-037392.step2.timeout-reversal.json<br>TC-037393 → TD-TC-037393.step1.purchase.json, TD-TC-037393.step2.timeout-reversal.json<br>TC-037394 → TD-TC-037394.step1.purchase.json, TD-TC-037394.step2.timeout-reversal.json<br>TC-037395 → TD-TC-037395.step1.purchase.json, TD-TC-037395.step2.timeout-reversal.json, TD-TC-037395.step3.timeout-reversal.json, TD-TC-037395.step4.timeout-reversal.json<br>TC-037396 → TD-TC-037396.step1.purchase.json, TD-TC-037396.step2.reversal.json, TD-TC-037396.step3.totals.json<br>TC-037411 → TD-TC-037411.step1.purchase.json, TD-TC-037411.step2.reversal.json<br>TC-037412 → TD-TC-037412.step1.purchase.json, TD-TC-037412.step2.reversal.json<br>TC-037413 → TD-TC-037413.step1.purchase.json, TD-TC-037413.step2.timeout-reversal.json<br>TC-037414 → TD-TC-037414.step1.purchase.json, TD-TC-037414.step2.timeout-reversal.json<br>TC-037417 → TD-TC-037417.step1.purchase.json, TD-TC-037417.step2.reversal.json<br>TC-037418 → TD-TC-037418.step1.purchase.json, TD-TC-037418.step2.timeout-reversal.json<br>TC-037419 → TD-TC-037419.step1.purchase.json, TD-TC-037419.step2.timeout-reversal.json, TD-TC-037419.step3.timeout-reversal.json<br>TC-037420 → TD-TC-037420.step1.purchase.json, TD-TC-037420.step2.timeout-reversal.json<br>TC-037421 → TD-TC-037421.step1.purchase.json, TD-TC-037421.step2.timeout-reversal.json<br>TC-037422 → TD-TC-037422.step1.purchase.json, TD-TC-037422.step2.timeout-reversal.json<br>TC-037423 → TD-TC-037423.step1.purchase.json, TD-TC-037423.step2.timeout-reversal.json, TD-TC-037423.step3.timeout-reversal.json, TD-TC-037423.step4.timeout-reversal.json<br>TC-037424 → TD-TC-037424.step1.purchase.json, TD-TC-037424.step2.reversal.json, TD-TC-037424.step3.totals.json<br>TC-037461 → TD-TC-037461.step1.moto-purchase.json, TD-TC-037461.step2.moto-reversal.json<br>TC-037463 → TD-TC-037463.step1.moto-purchase.json, TD-TC-037463.step2.moto-reversal.json<br>TC-037464 → TD-TC-037464.step1.moto-purchase.json, TD-TC-037464.step2.moto-reversal.json<br>TC-037465 → TD-TC-037465.step1.moto-purchase.json, TD-TC-037465.step2.timeout-reversal.json<br>TC-037466 → TD-TC-037466.step1.moto-purchase.json, TD-TC-037466.step2.timeout-reversal.json<br>TC-037468 → TD-TC-037468.step1.moto-purchase.json, TD-TC-037468.step2.moto-reversal.json<br>TC-037469 → TD-TC-037469.step1.moto-purchase.json, TD-TC-037469.step2.timeout-reversal.json<br>TC-037470 → TD-TC-037470.step1.moto-purchase.json, TD-TC-037470.step2.moto-reversal.json, TD-TC-037470.step3.moto-reversal.json<br>TC-037471 → TD-TC-037471.step1.moto-purchase.json, TD-TC-037471.step2.timeout-reversal.json, TD-TC-037471.step3.timeout-reversal.json<br>TC-037472 → TD-TC-037472.step1.moto-purchase.json, TD-TC-037472.step2.timeout-reversal.json<br>TC-037473 → TD-TC-037473.step1.moto-purchase.json, TD-TC-037473.step2.moto-reversal.json, TD-TC-037473.step3.totals.json<br>TC-037478 → TD-TC-037478.step1.moto-purchase.json, TD-TC-037478.step2.moto-reversal.json<br>TC-037479 → TD-TC-037479.step1.moto-purchase.json, TD-TC-037479.step2.moto-reversal.json<br>TC-037480 → TD-TC-037480.step1.moto-purchase.json, TD-TC-037480.step2.timeout-reversal.json<br>TC-037481 → TD-TC-037481.step1.moto-purchase.json, TD-TC-037481.step2.timeout-reversal.json<br>TC-037483 → TD-TC-037483.step1.moto-purchase.json, TD-TC-037483.step2.moto-reversal.json<br>TC-037484 → TD-TC-037484.step1.moto-purchase.json, TD-TC-037484.step2.timeout-reversal.json<br>TC-037485 → TD-TC-037485.step1.moto-purchase.json, TD-TC-037485.step2.moto-reversal.json, TD-TC-037485.step3.moto-reversal.json<br>TC-037486 → TD-TC-037486.step1.moto-purchase.json, TD-TC-037486.step2.timeout-reversal.json, TD-TC-037486.step3.timeout-reversal.json<br>TC-037487 → TD-TC-037487.step1.moto-purchase.json, TD-TC-037487.step2.timeout-reversal.json<br>TC-037488 → TD-TC-037488.step1.moto-purchase.json, TD-TC-037488.step2.moto-reversal.json, TD-TC-037488.step3.totals.json<br>TC-037522 → TD-TC-037522.step1.auth-only.json, TD-TC-037522.step2.completion.json, TD-TC-037522.step3.reversal.json<br>TC-037523 → TD-TC-037523.step1.auth-only.json, TD-TC-037523.step2.completion.json, TD-TC-037523.step3.timeout-reversal.json<br>TC-037535 → TD-TC-037535.step1.auth-only.json, TD-TC-037535.step2.completion.json, TD-TC-037535.step3.reversal.json<br>TC-037536 → TD-TC-037536.step1.auth-only.json, TD-TC-037536.step2.completion.json, TD-TC-037536.step3.timeout-reversal.json<br>TC-037548 → TD-TC-037548.step1.auth-only.json, TD-TC-037548.step2.completion.json, TD-TC-037548.step3.reversal.json<br>TC-037549 → TD-TC-037549.step1.auth-only.json, TD-TC-037549.step2.completion.json, TD-TC-037549.step3.timeout-reversal.json<br>TC-037610 → TD-TC-037610.step1.return.json, TD-TC-037610.step2.void-return.json<br>TC-037611 → TD-TC-037611.step1.return.json, TD-TC-037611.step2.void-return.json<br>TC-037612 → TD-TC-037612.step1.return.json, TD-TC-037612.step2.void-return.json<br>TC-037613 → TD-TC-037613.step1.return.json, TD-TC-037613.step2.void-return.json, TD-TC-037613.step3.void-return.json<br>TC-037614 → TD-TC-037614.step1.return.json, TD-TC-037614.step2.void-return.json, TD-TC-037614.step3.totals.json<br>TC-037619 → TD-TC-037619.step1.return.json, TD-TC-037619.step2.void-return.json<br>TC-037620 → TD-TC-037620.step1.return.json, TD-TC-037620.step2.void-return.json<br>TC-037621 → TD-TC-037621.step1.return.json, TD-TC-037621.step2.void-return.json<br>TC-037622 → TD-TC-037622.step1.return.json, TD-TC-037622.step2.void-return.json, TD-TC-037622.step3.void-return.json<br>TC-037623 → TD-TC-037623.step1.return.json, TD-TC-037623.step2.void-return.json, TD-TC-037623.step3.totals.json<br>TC-037628 → TD-TC-037628.step1.return.json, TD-TC-037628.step2.void-return.json<br>TC-037629 → TD-TC-037629.step1.return.json, TD-TC-037629.step2.void-return.json<br>TC-037630 → TD-TC-037630.step1.return.json, TD-TC-037630.step2.void-return.json<br>TC-037631 → TD-TC-037631.step1.return.json, TD-TC-037631.step2.void-return.json, TD-TC-037631.step3.void-return.json<br>TC-037632 → TD-TC-037632.step1.return.json, TD-TC-037632.step2.void-return.json, TD-TC-037632.step3.totals.json<br>TC-037679 → TD-TC-037679.step1.purchase.json, TD-TC-037679.step2.reversal.json, TD-TC-037679.step3.reversal.json<br>TC-037682 → TD-TC-037682.step1.purchase.json, TD-TC-037682.step2.reversal.json, TD-TC-037682.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-037351.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0132' (January 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3201'; the file repeats '0132', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3201 (YYMM of the keyed MMYY 0132)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037351** (BR62_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-037351.step1.purchase.json`, `TD-TC-037351.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037351.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567796680090518`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`373511`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037351.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567796680090518`**<br>• **Card Discretionary Block Data** = **`0132`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`BR5EM5`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-037351.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0132' (January 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3201'; the file repeats '0132', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0132` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3201` - the expiry as YYMM (the original's MMYY `0132` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3201 (YYMM of the keyed MMYY 0132)<br><br>**Check by hand:** step 2, [TD-TC-037351.step2.reversal.json line 15](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037351.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-037500 → TD-TC-037500.step1.auth-only.json, TD-TC-037500.step2.completion.json, TD-TC-037500.step3.totals.json<br>TC-037501 → TD-TC-037501.step1.auth-only.json, TD-TC-037501.step2.totals.json<br>TC-037513 → TD-TC-037513.step1.auth-only.json, TD-TC-037513.step2.completion.json, TD-TC-037513.step3.totals.json<br>TC-037514 → TD-TC-037514.step1.auth-only.json, TD-TC-037514.step2.totals.json<br>TC-037526 → TD-TC-037526.step1.auth-only.json, TD-TC-037526.step2.completion.json, TD-TC-037526.step3.totals.json<br>TC-037527 → TD-TC-037527.step1.auth-only.json, TD-TC-037527.step2.totals.json<br>TC-037539 → TD-TC-037539.step1.auth-only.json, TD-TC-037539.step2.completion.json, TD-TC-037539.step3.totals.json<br>TC-037540 → TD-TC-037540.step1.auth-only.json, TD-TC-037540.step2.totals.json<br>TC-037552 → TD-TC-037552.step1.auth-only.json, TD-TC-037552.step2.completion.json, TD-TC-037552.step3.totals.json<br>TC-037553 → TD-TC-037553.step1.auth-only.json, TD-TC-037553.step2.totals.json<br>TC-037564 → TD-TC-037564.step1.auth-only.json, TD-TC-037564.step2.completion.json, TD-TC-037564.step3.totals.json<br>TC-037565 → TD-TC-037565.step1.auth-only.json, TD-TC-037565.step2.totals.json<br>TC-037573 → TD-TC-037573.step1.moto-auth-only.json, TD-TC-037573.step2.completion.json, TD-TC-037573.step3.totals.json<br>TC-037574 → TD-TC-037574.step1.moto-auth-only.json, TD-TC-037574.step2.totals.json<br>TC-037586 → TD-TC-037586.step1.moto-auth-only.json, TD-TC-037586.step2.completion.json, TD-TC-037586.step3.totals.json<br>TC-037587 → TD-TC-037587.step1.moto-auth-only.json, TD-TC-037587.step2.totals.json<br>TC-037596 → TD-TC-037596.step1.return.json, TD-TC-037596.step2.void-return.json, TD-TC-037596.step3.totals.json<br>TC-037605 → TD-TC-037605.step1.return.json, TD-TC-037605.step2.void-return.json, TD-TC-037605.step3.totals.json<br>TC-037614 → TD-TC-037614.step1.return.json, TD-TC-037614.step2.void-return.json, TD-TC-037614.step3.totals.json<br>TC-037623 → TD-TC-037623.step1.return.json, TD-TC-037623.step2.void-return.json, TD-TC-037623.step3.totals.json<br>TC-037632 → TD-TC-037632.step1.return.json, TD-TC-037632.step2.void-return.json, TD-TC-037632.step3.totals.json<br>TC-037640 → TD-TC-037640.step1.return.json, TD-TC-037640.step2.void-return.json, TD-TC-037640.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** PR count 00001 with amount 00001500 for the 1500 Purchase/Capture completion<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037500** (BR62_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-037500.step1.auth-only.json`, `TD-TC-037500.step2.completion.json`, `TD-TC-037500.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037500.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5533741343724245`**<br>• **Card Discretionary Block Data** = **`30061018342688503410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`375001`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037500.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533741343724245`**<br>• **Card Discretionary Block Data** = **`3006`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`375001`**<br>• **Approval Number** = **`18HMZ4`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-037500.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`8V5IOS9P`**<br>• **Software Version** = **`YI6Y8J2E`**<br>• **Firmware Version** = **`2FI2MDYE`**<br>• **Sequence Number** = **`375002`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** PR count 00001 with amount 00001500 for the 1500 Purchase/Capture completion<br><br>**Check by hand:** step 3, [TD-TC-037500.step3.totals.json line 5](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037500.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-037290 → TD-TC-037290.step1.purchase.json, TD-TC-037290.step2.reversal.json<br>TC-037291 → TD-TC-037291.step1.purchase.json, TD-TC-037291.step2.timeout-reversal.json<br>TC-037292 → TD-TC-037292.step1.purchase.json, TD-TC-037292.step2.timeout-reversal.json<br>TC-037299 → TD-TC-037299.step1.purchase.json, TD-TC-037299.step2.timeout-reversal.json, TD-TC-037299.step3.timeout-reversal.json<br>TC-037300 → TD-TC-037300.step1.purchase.json, TD-TC-037300.step2.timeout-reversal.json<br>TC-037310 → TD-TC-037310.json<br>TC-037321 → TD-TC-037321.step1.purchase.json, TD-TC-037321.step2.reversal.json<br>TC-037322 → TD-TC-037322.step1.purchase.json, TD-TC-037322.step2.reversal.json<br>TC-037323 → TD-TC-037323.step1.purchase.json, TD-TC-037323.step2.timeout-reversal.json<br>TC-037324 → TD-TC-037324.step1.purchase.json, TD-TC-037324.step2.timeout-reversal.json<br>TC-037331 → TD-TC-037331.step1.purchase.json, TD-TC-037331.step2.timeout-reversal.json, TD-TC-037331.step3.timeout-reversal.json<br>TC-037332 → TD-TC-037332.step1.purchase.json, TD-TC-037332.step2.timeout-reversal.json<br>TC-037351 → TD-TC-037351.step1.purchase.json, TD-TC-037351.step2.reversal.json<br>TC-037352 → TD-TC-037352.step1.purchase.json, TD-TC-037352.step2.reversal.json<br>TC-037353 → TD-TC-037353.step1.purchase.json, TD-TC-037353.step2.timeout-reversal.json<br>TC-037354 → TD-TC-037354.step1.purchase.json, TD-TC-037354.step2.timeout-reversal.json<br>TC-037361 → TD-TC-037361.step1.purchase.json, TD-TC-037361.step2.timeout-reversal.json, TD-TC-037361.step3.timeout-reversal.json<br>TC-037362 → TD-TC-037362.step1.purchase.json, TD-TC-037362.step2.timeout-reversal.json<br>TC-037381 → TD-TC-037381.step1.purchase.json, TD-TC-037381.step2.reversal.json<br>TC-037382 → TD-TC-037382.step1.purchase.json, TD-TC-037382.step2.reversal.json<br>TC-037383 → TD-TC-037383.step1.purchase.json, TD-TC-037383.step2.timeout-reversal.json<br>TC-037384 → TD-TC-037384.step1.purchase.json, TD-TC-037384.step2.timeout-reversal.json<br>TC-037391 → TD-TC-037391.step1.purchase.json, TD-TC-037391.step2.timeout-reversal.json, TD-TC-037391.step3.timeout-reversal.json<br>TC-037392 → TD-TC-037392.step1.purchase.json, TD-TC-037392.step2.timeout-reversal.json<br>TC-037411 → TD-TC-037411.step1.purchase.json, TD-TC-037411.step2.reversal.json<br>TC-037412 → TD-TC-037412.step1.purchase.json, TD-TC-037412.step2.reversal.json<br>TC-037413 → TD-TC-037413.step1.purchase.json, TD-TC-037413.step2.timeout-reversal.json<br>TC-037414 → TD-TC-037414.step1.purchase.json, TD-TC-037414.step2.timeout-reversal.json<br>TC-037419 → TD-TC-037419.step1.purchase.json, TD-TC-037419.step2.timeout-reversal.json, TD-TC-037419.step3.timeout-reversal.json<br>TC-037420 → TD-TC-037420.step1.purchase.json, TD-TC-037420.step2.timeout-reversal.json<br>TC-037441 → TD-TC-037441.step1.purchase.json, TD-TC-037441.step2.reversal.json<br>TC-037442 → TD-TC-037442.step1.purchase.json, TD-TC-037442.step2.reversal.json<br>TC-037443 → TD-TC-037443.step1.purchase.json, TD-TC-037443.step2.timeout-reversal.json<br>TC-037444 → TD-TC-037444.step1.purchase.json, TD-TC-037444.step2.timeout-reversal.json<br>TC-037451 → TD-TC-037451.step1.purchase.json, TD-TC-037451.step2.timeout-reversal.json, TD-TC-037451.step3.timeout-reversal.json<br>TC-037452 → TD-TC-037452.step1.purchase.json, TD-TC-037452.step2.timeout-reversal.json<br>TC-037463 → TD-TC-037463.step1.moto-purchase.json, TD-TC-037463.step2.moto-reversal.json<br>TC-037464 → TD-TC-037464.step1.moto-purchase.json, TD-TC-037464.step2.moto-reversal.json<br>TC-037465 → TD-TC-037465.step1.moto-purchase.json, TD-TC-037465.step2.timeout-reversal.json<br>TC-037466 → TD-TC-037466.step1.moto-purchase.json, TD-TC-037466.step2.timeout-reversal.json<br>TC-037470 → TD-TC-037470.step1.moto-purchase.json, TD-TC-037470.step2.moto-reversal.json, TD-TC-037470.step3.moto-reversal.json<br>TC-037471 → TD-TC-037471.step1.moto-purchase.json, TD-TC-037471.step2.timeout-reversal.json, TD-TC-037471.step3.timeout-reversal.json<br>TC-037478 → TD-TC-037478.step1.moto-purchase.json, TD-TC-037478.step2.moto-reversal.json<br>TC-037479 → TD-TC-037479.step1.moto-purchase.json, TD-TC-037479.step2.moto-reversal.json<br>TC-037480 → TD-TC-037480.step1.moto-purchase.json, TD-TC-037480.step2.timeout-reversal.json<br>TC-037481 → TD-TC-037481.step1.moto-purchase.json, TD-TC-037481.step2.timeout-reversal.json<br>TC-037485 → TD-TC-037485.step1.moto-purchase.json, TD-TC-037485.step2.moto-reversal.json, TD-TC-037485.step3.moto-reversal.json<br>TC-037486 → TD-TC-037486.step1.moto-purchase.json, TD-TC-037486.step2.timeout-reversal.json, TD-TC-037486.step3.timeout-reversal.json<br>TC-037493 → TD-TC-037493.step1.auth-only.json, TD-TC-037493.step2.completion.json<br>TC-037494 → TD-TC-037494.step1.auth-only.json, TD-TC-037494.step2.completion.json<br>TC-037503 → TD-TC-037503.step1.auth-only.json, TD-TC-037503.step2.completion.json<br>TC-037506 → TD-TC-037506.step1.auth-only.json, TD-TC-037506.step2.completion.json<br>TC-037507 → TD-TC-037507.step1.auth-only.json, TD-TC-037507.step2.completion.json<br>TC-037516 → TD-TC-037516.step1.auth-only.json, TD-TC-037516.step2.completion.json<br>TC-037519 → TD-TC-037519.step1.auth-only.json, TD-TC-037519.step2.completion.json<br>TC-037520 → TD-TC-037520.step1.auth-only.json, TD-TC-037520.step2.completion.json<br>TC-037529 → TD-TC-037529.step1.auth-only.json, TD-TC-037529.step2.completion.json<br>TC-037532 → TD-TC-037532.step1.auth-only.json, TD-TC-037532.step2.completion.json<br>TC-037533 → TD-TC-037533.step1.auth-only.json, TD-TC-037533.step2.completion.json<br>TC-037542 → TD-TC-037542.step1.auth-only.json, TD-TC-037542.step2.completion.json<br>TC-037545 → TD-TC-037545.step1.auth-only.json, TD-TC-037545.step2.completion.json<br>TC-037546 → TD-TC-037546.step1.auth-only.json, TD-TC-037546.step2.completion.json<br>TC-037554 → TD-TC-037554.step1.auth-only.json, TD-TC-037554.step2.completion.json<br>TC-037557 → TD-TC-037557.step1.auth-only.json, TD-TC-037557.step2.completion.json<br>TC-037558 → TD-TC-037558.step1.auth-only.json, TD-TC-037558.step2.completion.json<br>TC-037567 → TD-TC-037567.step1.auth-only.json, TD-TC-037567.step2.completion.json<br>TC-037570 → TD-TC-037570.step1.moto-auth-only.json, TD-TC-037570.step2.completion.json<br>TC-037571 → TD-TC-037571.step1.moto-auth-only.json, TD-TC-037571.step2.completion.json<br>TC-037576 → TD-TC-037576.step1.moto-auth-only.json, TD-TC-037576.step2.completion.json<br>TC-037578 → TD-TC-037578.json<br>TC-037579 → TD-TC-037579.json<br>TC-037580 → TD-TC-037580.json<br>TC-037581 → TD-TC-037581.json<br>TC-037583 → TD-TC-037583.step1.moto-auth-only.json, TD-TC-037583.step2.completion.json<br>TC-037584 → TD-TC-037584.step1.moto-auth-only.json, TD-TC-037584.step2.completion.json<br>TC-037588 → TD-TC-037588.step1.moto-auth-only.json, TD-TC-037588.step2.completion.json<br>TC-037592 → TD-TC-037592.step1.return.json, TD-TC-037592.step2.void-return.json<br>TC-037593 → TD-TC-037593.step1.return.json, TD-TC-037593.step2.void-return.json<br>TC-037595 → TD-TC-037595.step1.return.json, TD-TC-037595.step2.void-return.json, TD-TC-037595.step3.void-return.json<br>TC-037601 → TD-TC-037601.step1.return.json, TD-TC-037601.step2.void-return.json<br>TC-037602 → TD-TC-037602.step1.return.json, TD-TC-037602.step2.void-return.json<br>TC-037604 → TD-TC-037604.step1.return.json, TD-TC-037604.step2.void-return.json, TD-TC-037604.step3.void-return.json<br>TC-037610 → TD-TC-037610.step1.return.json, TD-TC-037610.step2.void-return.json<br>TC-037611 → TD-TC-037611.step1.return.json, TD-TC-037611.step2.void-return.json<br>TC-037613 → TD-TC-037613.step1.return.json, TD-TC-037613.step2.void-return.json, TD-TC-037613.step3.void-return.json<br>TC-037619 → TD-TC-037619.step1.return.json, TD-TC-037619.step2.void-return.json<br>TC-037620 → TD-TC-037620.step1.return.json, TD-TC-037620.step2.void-return.json<br>TC-037622 → TD-TC-037622.step1.return.json, TD-TC-037622.step2.void-return.json, TD-TC-037622.step3.void-return.json<br>TC-037628 → TD-TC-037628.step1.return.json, TD-TC-037628.step2.void-return.json<br>TC-037629 → TD-TC-037629.step1.return.json, TD-TC-037629.step2.void-return.json<br>TC-037631 → TD-TC-037631.step1.return.json, TD-TC-037631.step2.void-return.json, TD-TC-037631.step3.void-return.json<br>TC-037636 → TD-TC-037636.step1.return.json, TD-TC-037636.step2.void-return.json<br>TC-037637 → TD-TC-037637.step1.return.json, TD-TC-037637.step2.void-return.json<br>TC-037639 → TD-TC-037639.step1.return.json, TD-TC-037639.step2.void-return.json, TD-TC-037639.step3.void-return.json<br>TC-037673 → TD-TC-037673.step1.purchase.json, TD-TC-037673.step2.reversal.json, TD-TC-037673.step3.reversal.json<br>TC-037676 → TD-TC-037676.step1.purchase.json, TD-TC-037676.step2.reversal.json, TD-TC-037676.step3.reversal.json<br>TC-037679 → TD-TC-037679.step1.purchase.json, TD-TC-037679.step2.reversal.json, TD-TC-037679.step3.reversal.json<br>TC-037682 → TD-TC-037682.step1.purchase.json, TD-TC-037682.step2.reversal.json, TD-TC-037682.step3.reversal.json<br>TC-037685 → TD-TC-037685.step1.purchase.json, TD-TC-037685.step2.reversal.json, TD-TC-037685.step3.reversal.json<br>TC-037702 → TD-TC-037702.json<br>TC-037703 → TD-TC-037703.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-037289.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037290** (BR62_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-037290.step1.purchase.json`, `TD-TC-037290.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037290.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5560847132455085`**<br>• **Card Discretionary Block Data** = **`27061011444262457110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`372901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037290.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560847132455085`**<br>• **Card Discretionary Block Data** = **`2706`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`372901`**<br>• **Approval Number** = **`9RSOES`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-037290.step1.purchase.json line 10](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037290.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-037411 → TD-TC-037411.step1.purchase.json, TD-TC-037411.step2.reversal.json<br>TC-037412 → TD-TC-037412.step1.purchase.json, TD-TC-037412.step2.reversal.json<br>TC-037413 → TD-TC-037413.step1.purchase.json, TD-TC-037413.step2.timeout-reversal.json<br>TC-037414 → TD-TC-037414.step1.purchase.json, TD-TC-037414.step2.timeout-reversal.json<br>TC-037419 → TD-TC-037419.step1.purchase.json, TD-TC-037419.step2.timeout-reversal.json, TD-TC-037419.step3.timeout-reversal.json<br>TC-037420 → TD-TC-037420.step1.purchase.json, TD-TC-037420.step2.timeout-reversal.json<br>TC-037478 → TD-TC-037478.step1.moto-purchase.json, TD-TC-037478.step2.moto-reversal.json<br>TC-037479 → TD-TC-037479.step1.moto-purchase.json, TD-TC-037479.step2.moto-reversal.json<br>TC-037480 → TD-TC-037480.step1.moto-purchase.json, TD-TC-037480.step2.timeout-reversal.json<br>TC-037481 → TD-TC-037481.step1.moto-purchase.json, TD-TC-037481.step2.timeout-reversal.json<br>TC-037485 → TD-TC-037485.step1.moto-purchase.json, TD-TC-037485.step2.moto-reversal.json, TD-TC-037485.step3.moto-reversal.json<br>TC-037486 → TD-TC-037486.step1.moto-purchase.json, TD-TC-037486.step2.timeout-reversal.json, TD-TC-037486.step3.timeout-reversal.json<br>TC-037545 → TD-TC-037545.step1.auth-only.json, TD-TC-037545.step2.completion.json<br>TC-037546 → TD-TC-037546.step1.auth-only.json, TD-TC-037546.step2.completion.json<br>TC-037554 → TD-TC-037554.step1.auth-only.json, TD-TC-037554.step2.completion.json<br>TC-037583 → TD-TC-037583.step1.moto-auth-only.json, TD-TC-037583.step2.completion.json<br>TC-037584 → TD-TC-037584.step1.moto-auth-only.json, TD-TC-037584.step2.completion.json<br>TC-037588 → TD-TC-037588.step1.moto-auth-only.json, TD-TC-037588.step2.completion.json<br>TC-037628 → TD-TC-037628.step1.return.json, TD-TC-037628.step2.void-return.json<br>TC-037629 → TD-TC-037629.step1.return.json, TD-TC-037629.step2.void-return.json<br>TC-037631 → TD-TC-037631.step1.return.json, TD-TC-037631.step2.void-return.json, TD-TC-037631.step3.void-return.json<br>TC-037702 → TD-TC-037702.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037411** (BR62_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-037411.step1.purchase.json`, `TD-TC-037411.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037411.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5562937323554875`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`374111`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-037411.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5562937323554875`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`1RW6YM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-037411.step1.purchase.json line 27](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037411.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-037702 → TD-TC-037702.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037702** (BR62_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-037702.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5561692085573305`**<br>• **Card Discretionary Block Data** = **`0432`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-037702.json line 27](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037702.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-037704 → TD-TC-037704.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037704** (BR62_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-037704.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5568864356620601`**<br>• **Card Discretionary Block Data** = **`32121016623944332410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377041`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-037704.json line 24](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037704.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-037279 → TD-TC-037279.json<br>TC-037280 → TD-TC-037280.json<br>TC-037281 → TD-TC-037281.json<br>TC-037282 → TD-TC-037282.json<br>TC-037283 → TD-TC-037283.json<br>TC-037285 → TD-TC-037285.json<br>TC-037286 → TD-TC-037286.json<br>TC-037287 → TD-TC-037287.json<br>TC-037288 → TD-TC-037288.json<br>TC-037293 → TD-TC-037293.json<br>TC-037295 → TD-TC-037295.json<br>TC-037296 → TD-TC-037296.json<br>TC-037297 → TD-TC-037297.step1.purchase.json, TD-TC-037297.step2.reversal.json<br>TC-037298 → TD-TC-037298.step1.purchase.json, TD-TC-037298.step2.timeout-reversal.json<br>TC-037301 → TD-TC-037301.step1.purchase.json, TD-TC-037301.step2.timeout-reversal.json<br>TC-037302 → TD-TC-037302.step1.purchase.json, TD-TC-037302.step2.timeout-reversal.json<br>TC-037303 → TD-TC-037303.step1.purchase.json, TD-TC-037303.step2.timeout-reversal.json, TD-TC-037303.step3.timeout-reversal.json, TD-TC-037303.step4.timeout-reversal.json<br>TC-037304 → TD-TC-037304.step1.purchase.json, TD-TC-037304.step2.reversal.json, TD-TC-037304.step3.totals.json<br>TC-037305 → TD-TC-037305.step1.purchase.json, TD-TC-037305.step2.totals.json<br>TC-037306 → TD-TC-037306.json<br>TC-037307 → TD-TC-037307.json<br>TC-037309 → TD-TC-037309.json<br>TC-037311 → TD-TC-037311.json<br>TC-037312 → TD-TC-037312.json<br>TC-037313 → TD-TC-037313.json<br>TC-037314 → TD-TC-037314.json<br>TC-037315 → TD-TC-037315.json<br>TC-037317 → TD-TC-037317.json<br>TC-037318 → TD-TC-037318.json<br>TC-037319 → TD-TC-037319.json<br>TC-037320 → TD-TC-037320.json<br>TC-037325 → TD-TC-037325.json<br>TC-037327 → TD-TC-037327.json<br>TC-037328 → TD-TC-037328.json<br>TC-037329 → TD-TC-037329.step1.purchase.json, TD-TC-037329.step2.reversal.json<br>TC-037330 → TD-TC-037330.step1.purchase.json, TD-TC-037330.step2.timeout-reversal.json<br>TC-037333 → TD-TC-037333.step1.purchase.json, TD-TC-037333.step2.timeout-reversal.json<br>TC-037334 → TD-TC-037334.step1.purchase.json, TD-TC-037334.step2.timeout-reversal.json<br>TC-037335 → TD-TC-037335.step1.purchase.json, TD-TC-037335.step2.timeout-reversal.json, TD-TC-037335.step3.timeout-reversal.json, TD-TC-037335.step4.timeout-reversal.json<br>TC-037336 → TD-TC-037336.step1.purchase.json, TD-TC-037336.step2.reversal.json, TD-TC-037336.step3.totals.json<br>TC-037337 → TD-TC-037337.step1.purchase.json, TD-TC-037337.step2.totals.json<br>TC-037338 → TD-TC-037338.json<br>TC-037339 → TD-TC-037339.json<br>TC-037341 → TD-TC-037341.json<br>TC-037342 → TD-TC-037342.json<br>TC-037343 → TD-TC-037343.json<br>TC-037344 → TD-TC-037344.json<br>TC-037345 → TD-TC-037345.json<br>TC-037347 → TD-TC-037347.json<br>TC-037348 → TD-TC-037348.json<br>TC-037349 → TD-TC-037349.json<br>TC-037350 → TD-TC-037350.json<br>TC-037355 → TD-TC-037355.json<br>TC-037357 → TD-TC-037357.json<br>TC-037358 → TD-TC-037358.json<br>TC-037359 → TD-TC-037359.step1.purchase.json, TD-TC-037359.step2.reversal.json<br>TC-037360 → TD-TC-037360.step1.purchase.json, TD-TC-037360.step2.timeout-reversal.json<br>TC-037363 → TD-TC-037363.step1.purchase.json, TD-TC-037363.step2.timeout-reversal.json<br>TC-037364 → TD-TC-037364.step1.purchase.json, TD-TC-037364.step2.timeout-reversal.json<br>TC-037365 → TD-TC-037365.step1.purchase.json, TD-TC-037365.step2.timeout-reversal.json, TD-TC-037365.step3.timeout-reversal.json, TD-TC-037365.step4.timeout-reversal.json<br>TC-037366 → TD-TC-037366.step1.purchase.json, TD-TC-037366.step2.reversal.json, TD-TC-037366.step3.totals.json<br>TC-037367 → TD-TC-037367.step1.purchase.json, TD-TC-037367.step2.totals.json<br>TC-037368 → TD-TC-037368.json<br>TC-037369 → TD-TC-037369.json<br>TC-037371 → TD-TC-037371.json<br>TC-037372 → TD-TC-037372.json<br>TC-037373 → TD-TC-037373.json<br>TC-037374 → TD-TC-037374.json<br>TC-037375 → TD-TC-037375.json<br>TC-037377 → TD-TC-037377.json<br>TC-037378 → TD-TC-037378.json<br>TC-037379 → TD-TC-037379.json<br>TC-037380 → TD-TC-037380.json<br>TC-037385 → TD-TC-037385.json<br>TC-037387 → TD-TC-037387.json<br>TC-037388 → TD-TC-037388.json<br>TC-037389 → TD-TC-037389.step1.purchase.json, TD-TC-037389.step2.reversal.json<br>TC-037390 → TD-TC-037390.step1.purchase.json, TD-TC-037390.step2.timeout-reversal.json<br>TC-037393 → TD-TC-037393.step1.purchase.json, TD-TC-037393.step2.timeout-reversal.json<br>TC-037394 → TD-TC-037394.step1.purchase.json, TD-TC-037394.step2.timeout-reversal.json<br>TC-037395 → TD-TC-037395.step1.purchase.json, TD-TC-037395.step2.timeout-reversal.json, TD-TC-037395.step3.timeout-reversal.json, TD-TC-037395.step4.timeout-reversal.json<br>TC-037396 → TD-TC-037396.step1.purchase.json, TD-TC-037396.step2.reversal.json, TD-TC-037396.step3.totals.json<br>TC-037397 → TD-TC-037397.step1.purchase.json, TD-TC-037397.step2.totals.json<br>TC-037398 → TD-TC-037398.json<br>TC-037399 → TD-TC-037399.json<br>TC-037401 → TD-TC-037401.json<br>TC-037402 → TD-TC-037402.json<br>TC-037403 → TD-TC-037403.json<br>TC-037404 → TD-TC-037404.json<br>TC-037405 → TD-TC-037405.json<br>TC-037407 → TD-TC-037407.json<br>TC-037408 → TD-TC-037408.json<br>TC-037409 → TD-TC-037409.json<br>TC-037410 → TD-TC-037410.json<br>TC-037415 → TD-TC-037415.json<br>TC-037416 → TD-TC-037416.json<br>TC-037417 → TD-TC-037417.step1.purchase.json, TD-TC-037417.step2.reversal.json<br>TC-037418 → TD-TC-037418.step1.purchase.json, TD-TC-037418.step2.timeout-reversal.json<br>TC-037421 → TD-TC-037421.step1.purchase.json, TD-TC-037421.step2.timeout-reversal.json<br>TC-037422 → TD-TC-037422.step1.purchase.json, TD-TC-037422.step2.timeout-reversal.json<br>TC-037423 → TD-TC-037423.step1.purchase.json, TD-TC-037423.step2.timeout-reversal.json, TD-TC-037423.step3.timeout-reversal.json, TD-TC-037423.step4.timeout-reversal.json<br>TC-037424 → TD-TC-037424.step1.purchase.json, TD-TC-037424.step2.reversal.json, TD-TC-037424.step3.totals.json<br>TC-037425 → TD-TC-037425.step1.purchase.json, TD-TC-037425.step2.totals.json<br>TC-037426 → TD-TC-037426.json<br>TC-037427 → TD-TC-037427.json<br>TC-037430 → TD-TC-037430.json<br>TC-037431 → TD-TC-037431.json<br>TC-037432 → TD-TC-037432.json<br>TC-037433 → TD-TC-037433.json<br>TC-037434 → TD-TC-037434.json<br>TC-037435 → TD-TC-037435.json<br>TC-037437 → TD-TC-037437.json<br>TC-037438 → TD-TC-037438.json<br>TC-037439 → TD-TC-037439.json<br>TC-037440 → TD-TC-037440.json<br>TC-037445 → TD-TC-037445.json<br>TC-037447 → TD-TC-037447.json<br>TC-037448 → TD-TC-037448.json<br>TC-037449 → TD-TC-037449.step1.purchase.json, TD-TC-037449.step2.reversal.json<br>TC-037450 → TD-TC-037450.step1.purchase.json, TD-TC-037450.step2.timeout-reversal.json<br>TC-037453 → TD-TC-037453.step1.purchase.json, TD-TC-037453.step2.timeout-reversal.json<br>TC-037454 → TD-TC-037454.step1.purchase.json, TD-TC-037454.step2.timeout-reversal.json<br>TC-037455 → TD-TC-037455.step1.purchase.json, TD-TC-037455.step2.timeout-reversal.json, TD-TC-037455.step3.timeout-reversal.json, TD-TC-037455.step4.timeout-reversal.json<br>TC-037456 → TD-TC-037456.step1.purchase.json, TD-TC-037456.step2.reversal.json, TD-TC-037456.step3.totals.json<br>TC-037457 → TD-TC-037457.step1.purchase.json, TD-TC-037457.step2.totals.json<br>TC-037458 → TD-TC-037458.json<br>TC-037459 → TD-TC-037459.json<br>TC-037461 → TD-TC-037461.step1.moto-purchase.json, TD-TC-037461.step2.moto-reversal.json<br>TC-037462 → TD-TC-037462.json<br>TC-037467 → TD-TC-037467.json<br>TC-037468 → TD-TC-037468.step1.moto-purchase.json, TD-TC-037468.step2.moto-reversal.json<br>TC-037469 → TD-TC-037469.step1.moto-purchase.json, TD-TC-037469.step2.timeout-reversal.json<br>TC-037472 → TD-TC-037472.step1.moto-purchase.json, TD-TC-037472.step2.timeout-reversal.json<br>TC-037473 → TD-TC-037473.step1.moto-purchase.json, TD-TC-037473.step2.moto-reversal.json, TD-TC-037473.step3.totals.json<br>TC-037474 → TD-TC-037474.step1.moto-purchase.json, TD-TC-037474.step2.totals.json<br>TC-037477 → TD-TC-037477.json<br>TC-037482 → TD-TC-037482.json<br>TC-037483 → TD-TC-037483.step1.moto-purchase.json, TD-TC-037483.step2.moto-reversal.json<br>TC-037484 → TD-TC-037484.step1.moto-purchase.json, TD-TC-037484.step2.timeout-reversal.json<br>TC-037487 → TD-TC-037487.step1.moto-purchase.json, TD-TC-037487.step2.timeout-reversal.json<br>TC-037488 → TD-TC-037488.step1.moto-purchase.json, TD-TC-037488.step2.moto-reversal.json, TD-TC-037488.step3.totals.json<br>TC-037489 → TD-TC-037489.step1.moto-purchase.json, TD-TC-037489.step2.totals.json<br>TC-037491 → TD-TC-037491.step1.auth-only.json, TD-TC-037491.step2.completion.json<br>TC-037492 → TD-TC-037492.json<br>TC-037495 → TD-TC-037495.step1.auth-only.json, TD-TC-037495.step2.completion.json<br>TC-037496 → TD-TC-037496.step1.auth-only.json, TD-TC-037496.step2.completion.json, TD-TC-037496.step3.reversal.json<br>TC-037497 → TD-TC-037497.step1.auth-only.json, TD-TC-037497.step2.completion.json, TD-TC-037497.step3.timeout-reversal.json<br>TC-037498 → TD-TC-037498.step1.auth-only.json, TD-TC-037498.step2.completion.json<br>TC-037499 → TD-TC-037499.step1.auth-only.json, TD-TC-037499.step2.completion.json<br>TC-037500 → TD-TC-037500.step1.auth-only.json, TD-TC-037500.step2.completion.json, TD-TC-037500.step3.totals.json<br>TC-037501 → TD-TC-037501.step1.auth-only.json, TD-TC-037501.step2.totals.json<br>TC-037505 → TD-TC-037505.json<br>TC-037508 → TD-TC-037508.step1.auth-only.json, TD-TC-037508.step2.completion.json<br>TC-037509 → TD-TC-037509.step1.auth-only.json, TD-TC-037509.step2.completion.json, TD-TC-037509.step3.reversal.json<br>TC-037510 → TD-TC-037510.step1.auth-only.json, TD-TC-037510.step2.completion.json, TD-TC-037510.step3.timeout-reversal.json<br>TC-037511 → TD-TC-037511.step1.auth-only.json, TD-TC-037511.step2.completion.json<br>TC-037512 → TD-TC-037512.step1.auth-only.json, TD-TC-037512.step2.completion.json<br>TC-037513 → TD-TC-037513.step1.auth-only.json, TD-TC-037513.step2.completion.json, TD-TC-037513.step3.totals.json<br>TC-037514 → TD-TC-037514.step1.auth-only.json, TD-TC-037514.step2.totals.json<br>TC-037518 → TD-TC-037518.json<br>TC-037521 → TD-TC-037521.step1.auth-only.json, TD-TC-037521.step2.completion.json<br>TC-037522 → TD-TC-037522.step1.auth-only.json, TD-TC-037522.step2.completion.json, TD-TC-037522.step3.reversal.json<br>TC-037523 → TD-TC-037523.step1.auth-only.json, TD-TC-037523.step2.completion.json, TD-TC-037523.step3.timeout-reversal.json<br>TC-037524 → TD-TC-037524.step1.auth-only.json, TD-TC-037524.step2.completion.json<br>TC-037525 → TD-TC-037525.step1.auth-only.json, TD-TC-037525.step2.completion.json<br>TC-037526 → TD-TC-037526.step1.auth-only.json, TD-TC-037526.step2.completion.json, TD-TC-037526.step3.totals.json<br>TC-037527 → TD-TC-037527.step1.auth-only.json, TD-TC-037527.step2.totals.json<br>TC-037531 → TD-TC-037531.json<br>TC-037534 → TD-TC-037534.step1.auth-only.json, TD-TC-037534.step2.completion.json<br>TC-037535 → TD-TC-037535.step1.auth-only.json, TD-TC-037535.step2.completion.json, TD-TC-037535.step3.reversal.json<br>TC-037536 → TD-TC-037536.step1.auth-only.json, TD-TC-037536.step2.completion.json, TD-TC-037536.step3.timeout-reversal.json<br>TC-037537 → TD-TC-037537.step1.auth-only.json, TD-TC-037537.step2.completion.json<br>TC-037538 → TD-TC-037538.step1.auth-only.json, TD-TC-037538.step2.completion.json<br>TC-037539 → TD-TC-037539.step1.auth-only.json, TD-TC-037539.step2.completion.json, TD-TC-037539.step3.totals.json<br>TC-037540 → TD-TC-037540.step1.auth-only.json, TD-TC-037540.step2.totals.json<br>TC-037544 → TD-TC-037544.json<br>TC-037547 → TD-TC-037547.step1.auth-only.json, TD-TC-037547.step2.completion.json<br>TC-037548 → TD-TC-037548.step1.auth-only.json, TD-TC-037548.step2.completion.json, TD-TC-037548.step3.reversal.json<br>TC-037549 → TD-TC-037549.step1.auth-only.json, TD-TC-037549.step2.completion.json, TD-TC-037549.step3.timeout-reversal.json<br>TC-037550 → TD-TC-037550.step1.auth-only.json, TD-TC-037550.step2.completion.json<br>TC-037551 → TD-TC-037551.step1.auth-only.json, TD-TC-037551.step2.completion.json<br>TC-037552 → TD-TC-037552.step1.auth-only.json, TD-TC-037552.step2.completion.json, TD-TC-037552.step3.totals.json<br>TC-037553 → TD-TC-037553.step1.auth-only.json, TD-TC-037553.step2.totals.json<br>TC-037556 → TD-TC-037556.json<br>TC-037559 → TD-TC-037559.step1.auth-only.json, TD-TC-037559.step2.completion.json<br>TC-037560 → TD-TC-037560.step1.auth-only.json, TD-TC-037560.step2.completion.json, TD-TC-037560.step3.reversal.json<br>TC-037561 → TD-TC-037561.step1.auth-only.json, TD-TC-037561.step2.completion.json, TD-TC-037561.step3.timeout-reversal.json<br>TC-037562 → TD-TC-037562.step1.auth-only.json, TD-TC-037562.step2.completion.json<br>TC-037563 → TD-TC-037563.step1.auth-only.json, TD-TC-037563.step2.completion.json<br>TC-037564 → TD-TC-037564.step1.auth-only.json, TD-TC-037564.step2.completion.json, TD-TC-037564.step3.totals.json<br>TC-037565 → TD-TC-037565.step1.auth-only.json, TD-TC-037565.step2.totals.json<br>TC-037569 → TD-TC-037569.json<br>TC-037572 → TD-TC-037572.step1.moto-auth-only.json, TD-TC-037572.step2.completion.json<br>TC-037573 → TD-TC-037573.step1.moto-auth-only.json, TD-TC-037573.step2.completion.json, TD-TC-037573.step3.totals.json<br>TC-037574 → TD-TC-037574.step1.moto-auth-only.json, TD-TC-037574.step2.totals.json<br>TC-037582 → TD-TC-037582.json<br>TC-037585 → TD-TC-037585.step1.moto-auth-only.json, TD-TC-037585.step2.completion.json<br>TC-037586 → TD-TC-037586.step1.moto-auth-only.json, TD-TC-037586.step2.completion.json, TD-TC-037586.step3.totals.json<br>TC-037587 → TD-TC-037587.step1.moto-auth-only.json, TD-TC-037587.step2.totals.json<br>TC-037590 → TD-TC-037590.step1.return.json, TD-TC-037590.step2.void-return.json<br>TC-037591 → TD-TC-037591.json<br>TC-037594 → TD-TC-037594.step1.return.json, TD-TC-037594.step2.void-return.json<br>TC-037596 → TD-TC-037596.step1.return.json, TD-TC-037596.step2.void-return.json, TD-TC-037596.step3.totals.json<br>TC-037597 → TD-TC-037597.step1.return.json, TD-TC-037597.step2.totals.json<br>TC-037600 → TD-TC-037600.json<br>TC-037603 → TD-TC-037603.step1.return.json, TD-TC-037603.step2.void-return.json<br>TC-037605 → TD-TC-037605.step1.return.json, TD-TC-037605.step2.void-return.json, TD-TC-037605.step3.totals.json<br>TC-037606 → TD-TC-037606.step1.return.json, TD-TC-037606.step2.totals.json<br>TC-037609 → TD-TC-037609.json<br>TC-037612 → TD-TC-037612.step1.return.json, TD-TC-037612.step2.void-return.json<br>TC-037614 → TD-TC-037614.step1.return.json, TD-TC-037614.step2.void-return.json, TD-TC-037614.step3.totals.json<br>TC-037615 → TD-TC-037615.step1.return.json, TD-TC-037615.step2.totals.json<br>TC-037618 → TD-TC-037618.json<br>TC-037621 → TD-TC-037621.step1.return.json, TD-TC-037621.step2.void-return.json<br>TC-037623 → TD-TC-037623.step1.return.json, TD-TC-037623.step2.void-return.json, TD-TC-037623.step3.totals.json<br>TC-037624 → TD-TC-037624.step1.return.json, TD-TC-037624.step2.totals.json<br>TC-037627 → TD-TC-037627.json<br>TC-037630 → TD-TC-037630.step1.return.json, TD-TC-037630.step2.void-return.json<br>TC-037632 → TD-TC-037632.step1.return.json, TD-TC-037632.step2.void-return.json, TD-TC-037632.step3.totals.json<br>TC-037633 → TD-TC-037633.step1.return.json, TD-TC-037633.step2.totals.json<br>TC-037635 → TD-TC-037635.json<br>TC-037638 → TD-TC-037638.step1.return.json, TD-TC-037638.step2.void-return.json<br>TC-037640 → TD-TC-037640.step1.return.json, TD-TC-037640.step2.void-return.json, TD-TC-037640.step3.totals.json<br>TC-037641 → TD-TC-037641.step1.return.json, TD-TC-037641.step2.totals.json<br>TC-037644 → TD-TC-037644.json<br>TC-037645 → TD-TC-037645.step1.account-verification.json, TD-TC-037645.step2.totals.json<br>TC-037648 → TD-TC-037648.json<br>TC-037649 → TD-TC-037649.step1.account-verification.json, TD-TC-037649.step2.totals.json<br>TC-037652 → TD-TC-037652.json<br>TC-037653 → TD-TC-037653.step1.account-verification.json, TD-TC-037653.step2.totals.json<br>TC-037656 → TD-TC-037656.json<br>TC-037657 → TD-TC-037657.step1.account-verification.json, TD-TC-037657.step2.totals.json<br>TC-037660 → TD-TC-037660.json<br>TC-037661 → TD-TC-037661.step1.account-verification.json, TD-TC-037661.step2.totals.json<br>TC-037663 → TD-TC-037663.json<br>TC-037664 → TD-TC-037664.step1.account-verification.json, TD-TC-037664.step2.totals.json<br>TC-037667 → TD-TC-037667.json<br>TC-037668 → TD-TC-037668.json<br>TC-037669 → TD-TC-037669.json<br>TC-037670 → TD-TC-037670.json<br>TC-037671 → TD-TC-037671.json<br>TC-037672 → TD-TC-037672.json<br>TC-037675 → TD-TC-037675.json<br>TC-037678 → TD-TC-037678.json<br>TC-037681 → TD-TC-037681.json<br>TC-037684 → TD-TC-037684.json<br>TC-037687 → TD-TC-037687.json<br>TC-037689 → TD-TC-037689.json<br>TC-037691 → TD-TC-037691.json<br>TC-037693 → TD-TC-037693.json<br>TC-037695 → TD-TC-037695.json<br>TC-037697 → TD-TC-037697.json<br>TC-037698 → TD-TC-037698.json<br>TC-037699 → TD-TC-037699.json<br>TC-037700 → TD-TC-037700.json<br>TC-037701 → TD-TC-037701.json<br>TC-037708 → TD-TC-037708.json<br>TC-037709 → TD-TC-037709.json<br>TC-037710 → TD-TC-037710.json<br>TC-037711 → TD-TC-037711.json<br>TC-037712 → TD-TC-037712.json<br>TC-037713 → TD-TC-037713.json<br>TC-037714 → TD-TC-037714.json<br>TC-037715 → TD-TC-037715.json<br>TC-037716 → TD-TC-037716.json<br>TC-037717 → TD-TC-037717.json<br>TC-037718 → TD-TC-037718.json<br>TC-037719 → TD-TC-037719.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-037278.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037279** (BR62_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037279.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5532734192149805`**<br>• **Card Discretionary Block Data** = **`32021017341631829810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`372791`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-037279.json line 10](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037279.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-037401 → TD-TC-037401.json<br>TC-037402 → TD-TC-037402.json<br>TC-037403 → TD-TC-037403.json<br>TC-037404 → TD-TC-037404.json<br>TC-037405 → TD-TC-037405.json<br>TC-037407 → TD-TC-037407.json<br>TC-037408 → TD-TC-037408.json<br>TC-037409 → TD-TC-037409.json<br>TC-037410 → TD-TC-037410.json<br>TC-037415 → TD-TC-037415.json<br>TC-037416 → TD-TC-037416.json<br>TC-037417 → TD-TC-037417.step1.purchase.json, TD-TC-037417.step2.reversal.json<br>TC-037418 → TD-TC-037418.step1.purchase.json, TD-TC-037418.step2.timeout-reversal.json<br>TC-037421 → TD-TC-037421.step1.purchase.json, TD-TC-037421.step2.timeout-reversal.json<br>TC-037422 → TD-TC-037422.step1.purchase.json, TD-TC-037422.step2.timeout-reversal.json<br>TC-037423 → TD-TC-037423.step1.purchase.json, TD-TC-037423.step2.timeout-reversal.json, TD-TC-037423.step3.timeout-reversal.json, TD-TC-037423.step4.timeout-reversal.json<br>TC-037424 → TD-TC-037424.step1.purchase.json, TD-TC-037424.step2.reversal.json, TD-TC-037424.step3.totals.json<br>TC-037425 → TD-TC-037425.step1.purchase.json, TD-TC-037425.step2.totals.json<br>TC-037426 → TD-TC-037426.json<br>TC-037427 → TD-TC-037427.json<br>TC-037430 → TD-TC-037430.json<br>TC-037477 → TD-TC-037477.json<br>TC-037482 → TD-TC-037482.json<br>TC-037483 → TD-TC-037483.step1.moto-purchase.json, TD-TC-037483.step2.moto-reversal.json<br>TC-037484 → TD-TC-037484.step1.moto-purchase.json, TD-TC-037484.step2.timeout-reversal.json<br>TC-037487 → TD-TC-037487.step1.moto-purchase.json, TD-TC-037487.step2.timeout-reversal.json<br>TC-037488 → TD-TC-037488.step1.moto-purchase.json, TD-TC-037488.step2.moto-reversal.json, TD-TC-037488.step3.totals.json<br>TC-037489 → TD-TC-037489.step1.moto-purchase.json, TD-TC-037489.step2.totals.json<br>TC-037544 → TD-TC-037544.json<br>TC-037547 → TD-TC-037547.step1.auth-only.json, TD-TC-037547.step2.completion.json<br>TC-037548 → TD-TC-037548.step1.auth-only.json, TD-TC-037548.step2.completion.json, TD-TC-037548.step3.reversal.json<br>TC-037549 → TD-TC-037549.step1.auth-only.json, TD-TC-037549.step2.completion.json, TD-TC-037549.step3.timeout-reversal.json<br>TC-037550 → TD-TC-037550.step1.auth-only.json, TD-TC-037550.step2.completion.json<br>TC-037551 → TD-TC-037551.step1.auth-only.json, TD-TC-037551.step2.completion.json<br>TC-037552 → TD-TC-037552.step1.auth-only.json, TD-TC-037552.step2.completion.json, TD-TC-037552.step3.totals.json<br>TC-037553 → TD-TC-037553.step1.auth-only.json, TD-TC-037553.step2.totals.json<br>TC-037582 → TD-TC-037582.json<br>TC-037585 → TD-TC-037585.step1.moto-auth-only.json, TD-TC-037585.step2.completion.json<br>TC-037586 → TD-TC-037586.step1.moto-auth-only.json, TD-TC-037586.step2.completion.json, TD-TC-037586.step3.totals.json<br>TC-037587 → TD-TC-037587.step1.moto-auth-only.json, TD-TC-037587.step2.totals.json<br>TC-037627 → TD-TC-037627.json<br>TC-037630 → TD-TC-037630.step1.return.json, TD-TC-037630.step2.void-return.json<br>TC-037632 → TD-TC-037632.step1.return.json, TD-TC-037632.step2.void-return.json, TD-TC-037632.step3.totals.json<br>TC-037633 → TD-TC-037633.step1.return.json, TD-TC-037633.step2.totals.json<br>TC-037660 → TD-TC-037660.json<br>TC-037661 → TD-TC-037661.step1.account-verification.json, TD-TC-037661.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532628340319478`**<br>• **Card Discretionary Block Data** = **`1028`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`374011`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-037401.json line 27](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037401.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-037305 → TD-TC-037305.step1.purchase.json, TD-TC-037305.step2.totals.json<br>TC-037337 → TD-TC-037337.step1.purchase.json, TD-TC-037337.step2.totals.json<br>TC-037367 → TD-TC-037367.step1.purchase.json, TD-TC-037367.step2.totals.json<br>TC-037397 → TD-TC-037397.step1.purchase.json, TD-TC-037397.step2.totals.json<br>TC-037425 → TD-TC-037425.step1.purchase.json, TD-TC-037425.step2.totals.json<br>TC-037457 → TD-TC-037457.step1.purchase.json, TD-TC-037457.step2.totals.json<br>TC-037474 → TD-TC-037474.step1.moto-purchase.json, TD-TC-037474.step2.totals.json<br>TC-037489 → TD-TC-037489.step1.moto-purchase.json, TD-TC-037489.step2.totals.json<br>TC-037500 → TD-TC-037500.step1.auth-only.json, TD-TC-037500.step2.completion.json, TD-TC-037500.step3.totals.json<br>TC-037501 → TD-TC-037501.step1.auth-only.json, TD-TC-037501.step2.totals.json<br>TC-037513 → TD-TC-037513.step1.auth-only.json, TD-TC-037513.step2.completion.json, TD-TC-037513.step3.totals.json<br>TC-037514 → TD-TC-037514.step1.auth-only.json, TD-TC-037514.step2.totals.json<br>TC-037526 → TD-TC-037526.step1.auth-only.json, TD-TC-037526.step2.completion.json, TD-TC-037526.step3.totals.json<br>TC-037527 → TD-TC-037527.step1.auth-only.json, TD-TC-037527.step2.totals.json<br>TC-037539 → TD-TC-037539.step1.auth-only.json, TD-TC-037539.step2.completion.json, TD-TC-037539.step3.totals.json<br>TC-037540 → TD-TC-037540.step1.auth-only.json, TD-TC-037540.step2.totals.json<br>TC-037552 → TD-TC-037552.step1.auth-only.json, TD-TC-037552.step2.completion.json, TD-TC-037552.step3.totals.json<br>TC-037553 → TD-TC-037553.step1.auth-only.json, TD-TC-037553.step2.totals.json<br>TC-037564 → TD-TC-037564.step1.auth-only.json, TD-TC-037564.step2.completion.json, TD-TC-037564.step3.totals.json<br>TC-037565 → TD-TC-037565.step1.auth-only.json, TD-TC-037565.step2.totals.json<br>TC-037573 → TD-TC-037573.step1.moto-auth-only.json, TD-TC-037573.step2.completion.json, TD-TC-037573.step3.totals.json<br>TC-037574 → TD-TC-037574.step1.moto-auth-only.json, TD-TC-037574.step2.totals.json<br>TC-037586 → TD-TC-037586.step1.moto-auth-only.json, TD-TC-037586.step2.completion.json, TD-TC-037586.step3.totals.json<br>TC-037587 → TD-TC-037587.step1.moto-auth-only.json, TD-TC-037587.step2.totals.json<br>TC-037596 → TD-TC-037596.step1.return.json, TD-TC-037596.step2.void-return.json, TD-TC-037596.step3.totals.json<br>TC-037597 → TD-TC-037597.step1.return.json, TD-TC-037597.step2.totals.json<br>TC-037605 → TD-TC-037605.step1.return.json, TD-TC-037605.step2.void-return.json, TD-TC-037605.step3.totals.json<br>TC-037606 → TD-TC-037606.step1.return.json, TD-TC-037606.step2.totals.json<br>TC-037614 → TD-TC-037614.step1.return.json, TD-TC-037614.step2.void-return.json, TD-TC-037614.step3.totals.json<br>TC-037615 → TD-TC-037615.step1.return.json, TD-TC-037615.step2.totals.json<br>TC-037623 → TD-TC-037623.step1.return.json, TD-TC-037623.step2.void-return.json, TD-TC-037623.step3.totals.json<br>TC-037624 → TD-TC-037624.step1.return.json, TD-TC-037624.step2.totals.json<br>TC-037632 → TD-TC-037632.step1.return.json, TD-TC-037632.step2.void-return.json, TD-TC-037632.step3.totals.json<br>TC-037633 → TD-TC-037633.step1.return.json, TD-TC-037633.step2.totals.json<br>TC-037640 → TD-TC-037640.step1.return.json, TD-TC-037640.step2.void-return.json, TD-TC-037640.step3.totals.json<br>TC-037641 → TD-TC-037641.step1.return.json, TD-TC-037641.step2.totals.json<br>TC-037645 → TD-TC-037645.step1.account-verification.json, TD-TC-037645.step2.totals.json<br>TC-037649 → TD-TC-037649.step1.account-verification.json, TD-TC-037649.step2.totals.json<br>TC-037653 → TD-TC-037653.step1.account-verification.json, TD-TC-037653.step2.totals.json<br>TC-037657 → TD-TC-037657.step1.account-verification.json, TD-TC-037657.step2.totals.json<br>TC-037661 → TD-TC-037661.step1.account-verification.json, TD-TC-037661.step2.totals.json<br>TC-037664 → TD-TC-037664.step1.account-verification.json, TD-TC-037664.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037305** (BR62_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-037305.step1.purchase.json`, `TD-TC-037305.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037305.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569264509850784`**<br>• **Card Discretionary Block Data** = **`29111017530313443910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`373051`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037305.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`DTIHT0YJ`**<br>• **Software Version** = **`WOW5DTTV`**<br>• **Firmware Version** = **`CAUGPTEU`**<br>• **Sequence Number** = **`373052`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-037305.step2.totals.json line 20](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037305.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-037309 → TD-TC-037309.json<br>TC-037709 → TD-TC-037709.json<br>TC-037715 → TD-TC-037715.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037309** (BR62_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-037309.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5567244998724544`**<br>• **Card Discretionary Block Data** = **`2802`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`373091`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-037309.json line 23](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_data/TD-TC-037309.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-037297 → TD-TC-037297.step1.purchase.json, TD-TC-037297.step2.reversal.json<br>TC-037298 → TD-TC-037298.step1.purchase.json, TD-TC-037298.step2.timeout-reversal.json<br>TC-037299 → TD-TC-037299.step1.purchase.json, TD-TC-037299.step2.timeout-reversal.json, TD-TC-037299.step3.timeout-reversal.json<br>TC-037301 → TD-TC-037301.step1.purchase.json, TD-TC-037301.step2.timeout-reversal.json<br>TC-037302 → TD-TC-037302.step1.purchase.json, TD-TC-037302.step2.timeout-reversal.json<br>TC-037303 → TD-TC-037303.step1.purchase.json, TD-TC-037303.step2.timeout-reversal.json, TD-TC-037303.step3.timeout-reversal.json, TD-TC-037303.step4.timeout-reversal.json<br>TC-037304 → TD-TC-037304.step1.purchase.json, TD-TC-037304.step2.reversal.json, TD-TC-037304.step3.totals.json<br>TC-037309 → TD-TC-037309.json<br>TC-037329 → TD-TC-037329.step1.purchase.json, TD-TC-037329.step2.reversal.json<br>TC-037330 → TD-TC-037330.step1.purchase.json, TD-TC-037330.step2.timeout-reversal.json<br>TC-037331 → TD-TC-037331.step1.purchase.json, TD-TC-037331.step2.timeout-reversal.json, TD-TC-037331.step3.timeout-reversal.json<br>TC-037333 → TD-TC-037333.step1.purchase.json, TD-TC-037333.step2.timeout-reversal.json<br>TC-037334 → TD-TC-037334.step1.purchase.json, TD-TC-037334.step2.timeout-reversal.json<br>TC-037335 → TD-TC-037335.step1.purchase.json, TD-TC-037335.step2.timeout-reversal.json, TD-TC-037335.step3.timeout-reversal.json, TD-TC-037335.step4.timeout-reversal.json<br>TC-037336 → TD-TC-037336.step1.purchase.json, TD-TC-037336.step2.reversal.json, TD-TC-037336.step3.totals.json<br>TC-037359 → TD-TC-037359.step1.purchase.json, TD-TC-037359.step2.reversal.json<br>TC-037360 → TD-TC-037360.step1.purchase.json, TD-TC-037360.step2.timeout-reversal.json<br>TC-037361 → TD-TC-037361.step1.purchase.json, TD-TC-037361.step2.timeout-reversal.json, TD-TC-037361.step3.timeout-reversal.json<br>TC-037363 → TD-TC-037363.step1.purchase.json, TD-TC-037363.step2.timeout-reversal.json<br>TC-037364 → TD-TC-037364.step1.purchase.json, TD-TC-037364.step2.timeout-reversal.json<br>TC-037365 → TD-TC-037365.step1.purchase.json, TD-TC-037365.step2.timeout-reversal.json, TD-TC-037365.step3.timeout-reversal.json, TD-TC-037365.step4.timeout-reversal.json<br>TC-037366 → TD-TC-037366.step1.purchase.json, TD-TC-037366.step2.reversal.json, TD-TC-037366.step3.totals.json<br>TC-037389 → TD-TC-037389.step1.purchase.json, TD-TC-037389.step2.reversal.json<br>TC-037390 → TD-TC-037390.step1.purchase.json, TD-TC-037390.step2.timeout-reversal.json<br>TC-037391 → TD-TC-037391.step1.purchase.json, TD-TC-037391.step2.timeout-reversal.json, TD-TC-037391.step3.timeout-reversal.json<br>TC-037393 → TD-TC-037393.step1.purchase.json, TD-TC-037393.step2.timeout-reversal.json<br>TC-037394 → TD-TC-037394.step1.purchase.json, TD-TC-037394.step2.timeout-reversal.json<br>TC-037395 → TD-TC-037395.step1.purchase.json, TD-TC-037395.step2.timeout-reversal.json, TD-TC-037395.step3.timeout-reversal.json, TD-TC-037395.step4.timeout-reversal.json<br>TC-037396 → TD-TC-037396.step1.purchase.json, TD-TC-037396.step2.reversal.json, TD-TC-037396.step3.totals.json<br>TC-037417 → TD-TC-037417.step1.purchase.json, TD-TC-037417.step2.reversal.json<br>TC-037418 → TD-TC-037418.step1.purchase.json, TD-TC-037418.step2.timeout-reversal.json<br>TC-037419 → TD-TC-037419.step1.purchase.json, TD-TC-037419.step2.timeout-reversal.json, TD-TC-037419.step3.timeout-reversal.json<br>TC-037421 → TD-TC-037421.step1.purchase.json, TD-TC-037421.step2.timeout-reversal.json<br>TC-037422 → TD-TC-037422.step1.purchase.json, TD-TC-037422.step2.timeout-reversal.json<br>TC-037423 → TD-TC-037423.step1.purchase.json, TD-TC-037423.step2.timeout-reversal.json, TD-TC-037423.step3.timeout-reversal.json, TD-TC-037423.step4.timeout-reversal.json<br>TC-037424 → TD-TC-037424.step1.purchase.json, TD-TC-037424.step2.reversal.json, TD-TC-037424.step3.totals.json<br>TC-037449 → TD-TC-037449.step1.purchase.json, TD-TC-037449.step2.reversal.json<br>TC-037450 → TD-TC-037450.step1.purchase.json, TD-TC-037450.step2.timeout-reversal.json<br>TC-037451 → TD-TC-037451.step1.purchase.json, TD-TC-037451.step2.timeout-reversal.json, TD-TC-037451.step3.timeout-reversal.json<br>TC-037453 → TD-TC-037453.step1.purchase.json, TD-TC-037453.step2.timeout-reversal.json<br>TC-037454 → TD-TC-037454.step1.purchase.json, TD-TC-037454.step2.timeout-reversal.json<br>TC-037455 → TD-TC-037455.step1.purchase.json, TD-TC-037455.step2.timeout-reversal.json, TD-TC-037455.step3.timeout-reversal.json, TD-TC-037455.step4.timeout-reversal.json<br>TC-037456 → TD-TC-037456.step1.purchase.json, TD-TC-037456.step2.reversal.json, TD-TC-037456.step3.totals.json<br>TC-037461 → TD-TC-037461.step1.moto-purchase.json, TD-TC-037461.step2.moto-reversal.json<br>TC-037468 → TD-TC-037468.step1.moto-purchase.json, TD-TC-037468.step2.moto-reversal.json<br>TC-037469 → TD-TC-037469.step1.moto-purchase.json, TD-TC-037469.step2.timeout-reversal.json<br>TC-037470 → TD-TC-037470.step1.moto-purchase.json, TD-TC-037470.step2.moto-reversal.json, TD-TC-037470.step3.moto-reversal.json<br>TC-037471 → TD-TC-037471.step1.moto-purchase.json, TD-TC-037471.step2.timeout-reversal.json, TD-TC-037471.step3.timeout-reversal.json<br>TC-037472 → TD-TC-037472.step1.moto-purchase.json, TD-TC-037472.step2.timeout-reversal.json<br>TC-037473 → TD-TC-037473.step1.moto-purchase.json, TD-TC-037473.step2.moto-reversal.json, TD-TC-037473.step3.totals.json<br>TC-037483 → TD-TC-037483.step1.moto-purchase.json, TD-TC-037483.step2.moto-reversal.json<br>TC-037484 → TD-TC-037484.step1.moto-purchase.json, TD-TC-037484.step2.timeout-reversal.json<br>TC-037485 → TD-TC-037485.step1.moto-purchase.json, TD-TC-037485.step2.moto-reversal.json, TD-TC-037485.step3.moto-reversal.json<br>TC-037486 → TD-TC-037486.step1.moto-purchase.json, TD-TC-037486.step2.timeout-reversal.json, TD-TC-037486.step3.timeout-reversal.json<br>TC-037487 → TD-TC-037487.step1.moto-purchase.json, TD-TC-037487.step2.timeout-reversal.json<br>TC-037488 → TD-TC-037488.step1.moto-purchase.json, TD-TC-037488.step2.moto-reversal.json, TD-TC-037488.step3.totals.json<br>TC-037496 → TD-TC-037496.step1.auth-only.json, TD-TC-037496.step2.completion.json, TD-TC-037496.step3.reversal.json<br>TC-037497 → TD-TC-037497.step1.auth-only.json, TD-TC-037497.step2.completion.json, TD-TC-037497.step3.timeout-reversal.json<br>TC-037509 → TD-TC-037509.step1.auth-only.json, TD-TC-037509.step2.completion.json, TD-TC-037509.step3.reversal.json<br>TC-037510 → TD-TC-037510.step1.auth-only.json, TD-TC-037510.step2.completion.json, TD-TC-037510.step3.timeout-reversal.json<br>TC-037522 → TD-TC-037522.step1.auth-only.json, TD-TC-037522.step2.completion.json, TD-TC-037522.step3.reversal.json<br>TC-037523 → TD-TC-037523.step1.auth-only.json, TD-TC-037523.step2.completion.json, TD-TC-037523.step3.timeout-reversal.json<br>TC-037535 → TD-TC-037535.step1.auth-only.json, TD-TC-037535.step2.completion.json, TD-TC-037535.step3.reversal.json<br>TC-037536 → TD-TC-037536.step1.auth-only.json, TD-TC-037536.step2.completion.json, TD-TC-037536.step3.timeout-reversal.json<br>TC-037548 → TD-TC-037548.step1.auth-only.json, TD-TC-037548.step2.completion.json, TD-TC-037548.step3.reversal.json<br>TC-037549 → TD-TC-037549.step1.auth-only.json, TD-TC-037549.step2.completion.json, TD-TC-037549.step3.timeout-reversal.json<br>TC-037560 → TD-TC-037560.step1.auth-only.json, TD-TC-037560.step2.completion.json, TD-TC-037560.step3.reversal.json<br>TC-037561 → TD-TC-037561.step1.auth-only.json, TD-TC-037561.step2.completion.json, TD-TC-037561.step3.timeout-reversal.json<br>TC-037590 → TD-TC-037590.step1.return.json, TD-TC-037590.step2.void-return.json<br>TC-037591 → TD-TC-037591.json<br>TC-037592 → TD-TC-037592.step1.return.json, TD-TC-037592.step2.void-return.json<br>TC-037593 → TD-TC-037593.step1.return.json, TD-TC-037593.step2.void-return.json<br>TC-037594 → TD-TC-037594.step1.return.json, TD-TC-037594.step2.void-return.json<br>TC-037595 → TD-TC-037595.step1.return.json, TD-TC-037595.step2.void-return.json, TD-TC-037595.step3.void-return.json<br>TC-037596 → TD-TC-037596.step1.return.json, TD-TC-037596.step2.void-return.json, TD-TC-037596.step3.totals.json<br>TC-037597 → TD-TC-037597.step1.return.json, TD-TC-037597.step2.totals.json<br>TC-037600 → TD-TC-037600.json<br>TC-037601 → TD-TC-037601.step1.return.json, TD-TC-037601.step2.void-return.json<br>TC-037602 → TD-TC-037602.step1.return.json, TD-TC-037602.step2.void-return.json<br>TC-037603 → TD-TC-037603.step1.return.json, TD-TC-037603.step2.void-return.json<br>TC-037604 → TD-TC-037604.step1.return.json, TD-TC-037604.step2.void-return.json, TD-TC-037604.step3.void-return.json<br>TC-037605 → TD-TC-037605.step1.return.json, TD-TC-037605.step2.void-return.json, TD-TC-037605.step3.totals.json<br>TC-037606 → TD-TC-037606.step1.return.json, TD-TC-037606.step2.totals.json<br>TC-037609 → TD-TC-037609.json<br>TC-037610 → TD-TC-037610.step1.return.json, TD-TC-037610.step2.void-return.json<br>TC-037611 → TD-TC-037611.step1.return.json, TD-TC-037611.step2.void-return.json<br>TC-037612 → TD-TC-037612.step1.return.json, TD-TC-037612.step2.void-return.json<br>TC-037613 → TD-TC-037613.step1.return.json, TD-TC-037613.step2.void-return.json, TD-TC-037613.step3.void-return.json<br>TC-037614 → TD-TC-037614.step1.return.json, TD-TC-037614.step2.void-return.json, TD-TC-037614.step3.totals.json<br>TC-037615 → TD-TC-037615.step1.return.json, TD-TC-037615.step2.totals.json<br>TC-037618 → TD-TC-037618.json<br>TC-037619 → TD-TC-037619.step1.return.json, TD-TC-037619.step2.void-return.json<br>TC-037620 → TD-TC-037620.step1.return.json, TD-TC-037620.step2.void-return.json<br>TC-037621 → TD-TC-037621.step1.return.json, TD-TC-037621.step2.void-return.json<br>TC-037622 → TD-TC-037622.step1.return.json, TD-TC-037622.step2.void-return.json, TD-TC-037622.step3.void-return.json<br>TC-037623 → TD-TC-037623.step1.return.json, TD-TC-037623.step2.void-return.json, TD-TC-037623.step3.totals.json<br>TC-037624 → TD-TC-037624.step1.return.json, TD-TC-037624.step2.totals.json<br>TC-037627 → TD-TC-037627.json<br>TC-037628 → TD-TC-037628.step1.return.json, TD-TC-037628.step2.void-return.json<br>TC-037629 → TD-TC-037629.step1.return.json, TD-TC-037629.step2.void-return.json<br>TC-037630 → TD-TC-037630.step1.return.json, TD-TC-037630.step2.void-return.json<br>TC-037631 → TD-TC-037631.step1.return.json, TD-TC-037631.step2.void-return.json, TD-TC-037631.step3.void-return.json<br>TC-037632 → TD-TC-037632.step1.return.json, TD-TC-037632.step2.void-return.json, TD-TC-037632.step3.totals.json<br>TC-037633 → TD-TC-037633.step1.return.json, TD-TC-037633.step2.totals.json<br>TC-037635 → TD-TC-037635.json<br>TC-037636 → TD-TC-037636.step1.return.json, TD-TC-037636.step2.void-return.json<br>TC-037637 → TD-TC-037637.step1.return.json, TD-TC-037637.step2.void-return.json<br>TC-037638 → TD-TC-037638.step1.return.json, TD-TC-037638.step2.void-return.json<br>TC-037639 → TD-TC-037639.step1.return.json, TD-TC-037639.step2.void-return.json, TD-TC-037639.step3.void-return.json<br>TC-037640 → TD-TC-037640.step1.return.json, TD-TC-037640.step2.void-return.json, TD-TC-037640.step3.totals.json<br>TC-037641 → TD-TC-037641.step1.return.json, TD-TC-037641.step2.totals.json<br>TC-037644 → TD-TC-037644.json<br>TC-037645 → TD-TC-037645.step1.account-verification.json, TD-TC-037645.step2.totals.json<br>TC-037648 → TD-TC-037648.json<br>TC-037649 → TD-TC-037649.step1.account-verification.json, TD-TC-037649.step2.totals.json<br>TC-037652 → TD-TC-037652.json<br>TC-037653 → TD-TC-037653.step1.account-verification.json, TD-TC-037653.step2.totals.json<br>TC-037656 → TD-TC-037656.json<br>TC-037657 → TD-TC-037657.step1.account-verification.json, TD-TC-037657.step2.totals.json<br>TC-037660 → TD-TC-037660.json<br>TC-037661 → TD-TC-037661.step1.account-verification.json, TD-TC-037661.step2.totals.json<br>TC-037663 → TD-TC-037663.json<br>TC-037664 → TD-TC-037664.step1.account-verification.json, TD-TC-037664.step2.totals.json<br>TC-037673 → TD-TC-037673.step1.purchase.json, TD-TC-037673.step2.reversal.json, TD-TC-037673.step3.reversal.json<br>TC-037676 → TD-TC-037676.step1.purchase.json, TD-TC-037676.step2.reversal.json, TD-TC-037676.step3.reversal.json<br>TC-037679 → TD-TC-037679.step1.purchase.json, TD-TC-037679.step2.reversal.json, TD-TC-037679.step3.reversal.json<br>TC-037682 → TD-TC-037682.step1.purchase.json, TD-TC-037682.step2.reversal.json, TD-TC-037682.step3.reversal.json<br>TC-037685 → TD-TC-037685.step1.purchase.json, TD-TC-037685.step2.reversal.json, TD-TC-037685.step3.reversal.json<br>TC-037697 → TD-TC-037697.json<br>TC-037698 → TD-TC-037698.json<br>TC-037699 → TD-TC-037699.json<br>TC-037700 → TD-TC-037700.json<br>TC-037701 → TD-TC-037701.json<br>TC-037709 → TD-TC-037709.json<br>TC-037715 → TD-TC-037715.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-037278.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037297** (BR62_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-037297.step1.purchase.json`, `TD-TC-037297.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037297.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560870448422367`**<br>• **Card Discretionary Block Data** = **`27051018426347885610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`372971`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037297.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560870448422367`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`372971`**<br>• **Approval Number** = **`UZYYQH`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-037279 → TD-TC-037279.json<br>TC-037285 → TD-TC-037285.json<br>TC-037293 → TD-TC-037293.json<br>TC-037311 → TD-TC-037311.json<br>TC-037317 → TD-TC-037317.json<br>TC-037325 → TD-TC-037325.json<br>TC-037341 → TD-TC-037341.json<br>TC-037347 → TD-TC-037347.json<br>TC-037355 → TD-TC-037355.json<br>TC-037371 → TD-TC-037371.json<br>TC-037377 → TD-TC-037377.json<br>TC-037385 → TD-TC-037385.json<br>TC-037401 → TD-TC-037401.json<br>TC-037407 → TD-TC-037407.json<br>TC-037415 → TD-TC-037415.json<br>TC-037431 → TD-TC-037431.json<br>TC-037437 → TD-TC-037437.json<br>TC-037445 → TD-TC-037445.json<br>TC-037702 → TD-TC-037702.json<br>TC-037703 → TD-TC-037703.json<br>TC-037704 → TD-TC-037704.json<br>TC-037705 → TD-TC-037705.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037279** (BR62_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037279.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532734192149805`**<br>• **Card Discretionary Block Data** = **`32021017341631829810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`372791`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/hsbc_paypoint_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-037401`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 18; response K-034.**<br><br>Worklist main A7 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-034 returned only under the rule's request gate<br><br>**Recorded review:** `81b0c70b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-034 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-037401`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 22; response K-038.**<br><br>Worklist main A8 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-038 returned only under the rule's request gate<br><br>**Recorded review:** `6d441192`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-038 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-037401`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 26; response K-039.**<br><br>Worklist main A9 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-039 returned only under the rule's request gate<br><br>**Recorded review:** `54e4e07c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-039 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-037401`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 25; response K-044.**<br><br>Worklist main A10 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-044 returned only under the rule's request gate<br><br>**Recorded review:** `8e1ca81c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-044 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-037401`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 27; response K-045.**<br><br>Worklist main A11 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-045 returned only under the rule's request gate<br><br>**Recorded review:** `5b102f96`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-045 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-037401`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 28; response K-046.**<br><br>Worklist main A12 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-046 returned only under the rule's request gate<br><br>**Recorded review:** `04a0c57e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-046 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-037401`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 30; response K-047.**<br><br>Worklist main A13 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-047 returned only under the rule's request gate<br><br>**Recorded review:** `b787281b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-037401, TC-037402, TC-037403: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-047 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-037289`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened both legs of TC-037289: Prompt Code 0050 = Card Type 050, which 'code E-2b 050' gives as 'Valero Energy Corporation Proprietary' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit HSBC PayPoint Proprietary, but whether 050 is the right card type for it is not decided by the compendium.<br><br>**Action:** BUYPASS-confirmed card type for HSBC PayPoint Proprietary<br><br>**Recorded review:** `ef8d8084`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037289** (BR62_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-037289.step1.purchase.json`, `TD-TC-037289.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened both legs of TC-037289: Prompt Code 0050 = Card Type 050, which 'code E-2b 050' gives as 'Valero Energy Corporation Proprietary' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit HSBC PayPoint Proprietary, but whether 050 is the right card type for it is not decided by the compendium. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for HSBC PayPoint Proprietary

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-037278`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened both legs of TC-037278: Prompt Code 0050 = Card Type 050, which 'code E-2b 050' gives as 'Valero Energy Corporation Proprietary' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit HSBC PayPoint Proprietary, but whether 050 is the right card type for it is not decided by the compendium.<br><br>**Action:** BUYPASS-confirmed card type for HSBC PayPoint Proprietary<br><br>**Recorded review:** `9c43ad9a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037278** (BR62_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-037278.step1.purchase.json`, `TD-TC-037278.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened both legs of TC-037278: Prompt Code 0050 = Card Type 050, which 'code E-2b 050' gives as 'Valero Energy Corporation Proprietary' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit HSBC PayPoint Proprietary, but whether 050 is the right card type for it is not decided by the compendium. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for HSBC PayPoint Proprietary

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-037570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened both legs of TC-037570: step 1 Transaction Type B (Mail/Phone Authorization Only), step 2 Transaction Type 6 ('code G 6' = Mail/Phone Purchase, compendium p.276) with the Approval Number; the test case's own SME_QUESTION says the spec does not state this completion or its code.<br><br>**Action:** BUYPASS-confirmed transaction code for completing a Mail/Phone Authorization Only<br><br>**Recorded review:** `0bbd1ed3`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037570** (BR62_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-037570.step1.moto-auth-only.json`, `TD-TC-037570.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050 after Mail/Phone Authorization Only B050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both legs of TC-037570: step 1 Transaction Type B (Mail/Phone Authorization Only), step 2 Transaction Type 6 ('code G 6' = Mail/Phone Purchase, compendium p.276) with the Approval Number; the test case's own SME_QUESTION says the spec does not state this completion or its code. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed transaction code for completing a Mail/Phone Authorization Only

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-037278`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened the test case record of TC-037278: response_code tier INFER, value null, acceptable_values ['0','2'], note 'the spec names no single code for this transaction'. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** one BUYPASS-confirmed Response Code<br><br>**Recorded review:** `58581880`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037278** (BR62_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-037278.step1.purchase.json`, `TD-TC-037278.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable_values 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened the test case record of TC-037278: response_code tier INFER, value null, acceptable_values ['0','2'], note 'the spec names no single code for this transaction'. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** one BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-037401`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-037401: Table 005 = 101 (credential on file) with a 4-digit expiry 1028; the MMYY rule is conditional on manually keyed cards and does not decide the stored-credential layout.<br><br>**Action:** BUYPASS-confirmed expiry format for stored credentials<br><br>**Recorded review:** `cf6d1e2e`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037401** (BR62_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037401.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1028; Table 005 = 101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-037401: Table 005 = 101 (credential on file) with a 4-digit expiry 1028; the MMYY rule is conditional on manually keyed cards and does not decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-037500`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened the three legs of TC-037500: the totals send only a PR bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** BUYPASS to confirm AO bucket treatment after the completion<br><br>**Recorded review:** `3712f318`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037500** (BR62_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-037500.step1.auth-only.json`, `TD-TC-037500.step2.completion.json`, `TD-TC-037500.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only the PR bucket (count 00001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened the three legs of TC-037500: the totals send only a PR bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm AO bucket treatment after the completion

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-037597`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened both legs of TC-037597: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `0e1115b5`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037597** (BR62_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-037597.step1.return.json`, `TD-TC-037597.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `PR count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both legs of TC-037597: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-037292 → TD-TC-037292.step1.purchase.json, TD-TC-037292.step2.timeout-reversal.json<br>TC-037322 → TD-TC-037322.step1.purchase.json, TD-TC-037322.step2.reversal.json<br>TC-037324 → TD-TC-037324.step1.purchase.json, TD-TC-037324.step2.timeout-reversal.json<br>TC-037352 → TD-TC-037352.step1.purchase.json, TD-TC-037352.step2.reversal.json<br>TC-037354 → TD-TC-037354.step1.purchase.json, TD-TC-037354.step2.timeout-reversal.json<br>TC-037382 → TD-TC-037382.step1.purchase.json, TD-TC-037382.step2.reversal.json<br>TC-037384 → TD-TC-037384.step1.purchase.json, TD-TC-037384.step2.timeout-reversal.json<br>TC-037412 → TD-TC-037412.step1.purchase.json, TD-TC-037412.step2.reversal.json<br>TC-037414 → TD-TC-037414.step1.purchase.json, TD-TC-037414.step2.timeout-reversal.json<br>TC-037442 → TD-TC-037442.step1.purchase.json, TD-TC-037442.step2.reversal.json<br>TC-037444 → TD-TC-037444.step1.purchase.json, TD-TC-037444.step2.timeout-reversal.json<br>TC-037464 → TD-TC-037464.step1.moto-purchase.json, TD-TC-037464.step2.moto-reversal.json<br>TC-037466 → TD-TC-037466.step1.moto-purchase.json, TD-TC-037466.step2.timeout-reversal.json<br>TC-037479 → TD-TC-037479.step1.moto-purchase.json, TD-TC-037479.step2.moto-reversal.json<br>TC-037481 → TD-TC-037481.step1.moto-purchase.json, TD-TC-037481.step2.timeout-reversal.json<br>TC-037494 → TD-TC-037494.step1.auth-only.json, TD-TC-037494.step2.completion.json<br>TC-037507 → TD-TC-037507.step1.auth-only.json, TD-TC-037507.step2.completion.json<br>TC-037520 → TD-TC-037520.step1.auth-only.json, TD-TC-037520.step2.completion.json<br>TC-037533 → TD-TC-037533.step1.auth-only.json, TD-TC-037533.step2.completion.json<br>TC-037546 → TD-TC-037546.step1.auth-only.json, TD-TC-037546.step2.completion.json<br>TC-037558 → TD-TC-037558.step1.auth-only.json, TD-TC-037558.step2.completion.json<br>TC-037571 → TD-TC-037571.step1.moto-auth-only.json, TD-TC-037571.step2.completion.json<br>TC-037584 → TD-TC-037584.step1.moto-auth-only.json, TD-TC-037584.step2.completion.json<br>TC-037593 → TD-TC-037593.step1.return.json, TD-TC-037593.step2.void-return.json<br>TC-037602 → TD-TC-037602.step1.return.json, TD-TC-037602.step2.void-return.json<br>TC-037611 → TD-TC-037611.step1.return.json, TD-TC-037611.step2.void-return.json<br>TC-037620 → TD-TC-037620.step1.return.json, TD-TC-037620.step2.void-return.json<br>TC-037629 → TD-TC-037629.step1.return.json, TD-TC-037629.step2.void-return.json<br>TC-037637 → TD-TC-037637.step1.return.json, TD-TC-037637.step2.void-return.json<br>TC-037703 → TD-TC-037703.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037292** (BR62_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-037292.step1.purchase.json`, `TD-TC-037292.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-037292.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-037290`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened both legs of TC-037290: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `065a7a4f`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hsbc_paypoint_proprietary/HSBC_PayPoint_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037290** (BR62_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 HSBC PayPoint Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-037290.step1.purchase.json`, `TD-TC-037290.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened both legs of TC-037290: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
