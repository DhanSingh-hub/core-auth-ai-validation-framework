# Run Set 30-11-2026: Defect Sheet (ECA/TeleCheck Debit Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-10babe84cd`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `eca_telecheck_debit_proprietary:main:20261201-153414-5fb6f7` (status `finalized`)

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

**Main:** [ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md>)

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

13-26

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

27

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

13-26

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

27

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

Generated from the finalized batch(es) `eca_telecheck_debit_proprietary@20261201-153414-5fb6f7`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-026290 → TD-TC-026290.step1.purchase.json, TD-TC-026290.step2.reversal.json<br>TC-026291 → TD-TC-026291.step1.purchase.json, TD-TC-026291.step2.reversal.json<br>TC-026292 → TD-TC-026292.step1.purchase.json, TD-TC-026292.step2.timeout-reversal.json<br>TC-026293 → TD-TC-026293.step1.purchase.json, TD-TC-026293.step2.timeout-reversal.json<br>TC-026298 → TD-TC-026298.step1.purchase.json, TD-TC-026298.step2.reversal.json<br>TC-026299 → TD-TC-026299.step1.purchase.json, TD-TC-026299.step2.timeout-reversal.json<br>TC-026300 → TD-TC-026300.step1.purchase.json, TD-TC-026300.step2.timeout-reversal.json, TD-TC-026300.step3.timeout-reversal.json<br>TC-026301 → TD-TC-026301.step1.purchase.json, TD-TC-026301.step2.timeout-reversal.json<br>TC-026302 → TD-TC-026302.step1.purchase.json, TD-TC-026302.step2.timeout-reversal.json<br>TC-026303 → TD-TC-026303.step1.purchase.json, TD-TC-026303.step2.timeout-reversal.json<br>TC-026304 → TD-TC-026304.step1.purchase.json, TD-TC-026304.step2.timeout-reversal.json, TD-TC-026304.step3.timeout-reversal.json, TD-TC-026304.step4.timeout-reversal.json<br>TC-026305 → TD-TC-026305.step1.purchase.json, TD-TC-026305.step2.reversal.json, TD-TC-026305.step3.totals.json<br>TC-026320 → TD-TC-026320.step1.purchase.json, TD-TC-026320.step2.reversal.json<br>TC-026321 → TD-TC-026321.step1.purchase.json, TD-TC-026321.step2.reversal.json<br>TC-026322 → TD-TC-026322.step1.purchase.json, TD-TC-026322.step2.timeout-reversal.json<br>TC-026323 → TD-TC-026323.step1.purchase.json, TD-TC-026323.step2.timeout-reversal.json<br>TC-026328 → TD-TC-026328.step1.purchase.json, TD-TC-026328.step2.reversal.json<br>TC-026329 → TD-TC-026329.step1.purchase.json, TD-TC-026329.step2.timeout-reversal.json<br>TC-026330 → TD-TC-026330.step1.purchase.json, TD-TC-026330.step2.timeout-reversal.json, TD-TC-026330.step3.timeout-reversal.json<br>TC-026331 → TD-TC-026331.step1.purchase.json, TD-TC-026331.step2.timeout-reversal.json<br>TC-026332 → TD-TC-026332.step1.purchase.json, TD-TC-026332.step2.timeout-reversal.json<br>TC-026333 → TD-TC-026333.step1.purchase.json, TD-TC-026333.step2.timeout-reversal.json<br>TC-026334 → TD-TC-026334.step1.purchase.json, TD-TC-026334.step2.timeout-reversal.json, TD-TC-026334.step3.timeout-reversal.json, TD-TC-026334.step4.timeout-reversal.json<br>TC-026335 → TD-TC-026335.step1.purchase.json, TD-TC-026335.step2.reversal.json, TD-TC-026335.step3.totals.json<br>TC-026350 → TD-TC-026350.step1.purchase.json, TD-TC-026350.step2.reversal.json<br>TC-026351 → TD-TC-026351.step1.purchase.json, TD-TC-026351.step2.reversal.json<br>TC-026352 → TD-TC-026352.step1.purchase.json, TD-TC-026352.step2.timeout-reversal.json<br>TC-026353 → TD-TC-026353.step1.purchase.json, TD-TC-026353.step2.timeout-reversal.json<br>TC-026356 → TD-TC-026356.step1.purchase.json, TD-TC-026356.step2.reversal.json<br>TC-026357 → TD-TC-026357.step1.purchase.json, TD-TC-026357.step2.timeout-reversal.json<br>TC-026358 → TD-TC-026358.step1.purchase.json, TD-TC-026358.step2.timeout-reversal.json, TD-TC-026358.step3.timeout-reversal.json<br>TC-026359 → TD-TC-026359.step1.purchase.json, TD-TC-026359.step2.timeout-reversal.json<br>TC-026360 → TD-TC-026360.step1.purchase.json, TD-TC-026360.step2.timeout-reversal.json<br>TC-026361 → TD-TC-026361.step1.purchase.json, TD-TC-026361.step2.timeout-reversal.json<br>TC-026362 → TD-TC-026362.step1.purchase.json, TD-TC-026362.step2.timeout-reversal.json, TD-TC-026362.step3.timeout-reversal.json, TD-TC-026362.step4.timeout-reversal.json<br>TC-026363 → TD-TC-026363.step1.purchase.json, TD-TC-026363.step2.reversal.json, TD-TC-026363.step3.totals.json<br>TC-026400 → TD-TC-026400.step1.moto-purchase.json, TD-TC-026400.step2.moto-reversal.json<br>TC-026402 → TD-TC-026402.step1.moto-purchase.json, TD-TC-026402.step2.moto-reversal.json<br>TC-026403 → TD-TC-026403.step1.moto-purchase.json, TD-TC-026403.step2.moto-reversal.json<br>TC-026404 → TD-TC-026404.step1.moto-purchase.json, TD-TC-026404.step2.timeout-reversal.json<br>TC-026405 → TD-TC-026405.step1.moto-purchase.json, TD-TC-026405.step2.timeout-reversal.json<br>TC-026407 → TD-TC-026407.step1.moto-purchase.json, TD-TC-026407.step2.moto-reversal.json<br>TC-026408 → TD-TC-026408.step1.moto-purchase.json, TD-TC-026408.step2.timeout-reversal.json<br>TC-026409 → TD-TC-026409.step1.moto-purchase.json, TD-TC-026409.step2.moto-reversal.json, TD-TC-026409.step3.moto-reversal.json<br>TC-026410 → TD-TC-026410.step1.moto-purchase.json, TD-TC-026410.step2.timeout-reversal.json, TD-TC-026410.step3.timeout-reversal.json<br>TC-026411 → TD-TC-026411.step1.moto-purchase.json, TD-TC-026411.step2.timeout-reversal.json<br>TC-026412 → TD-TC-026412.step1.moto-purchase.json, TD-TC-026412.step2.moto-reversal.json, TD-TC-026412.step3.totals.json<br>TC-026417 → TD-TC-026417.step1.moto-purchase.json, TD-TC-026417.step2.moto-reversal.json<br>TC-026418 → TD-TC-026418.step1.moto-purchase.json, TD-TC-026418.step2.moto-reversal.json<br>TC-026419 → TD-TC-026419.step1.moto-purchase.json, TD-TC-026419.step2.timeout-reversal.json<br>TC-026420 → TD-TC-026420.step1.moto-purchase.json, TD-TC-026420.step2.timeout-reversal.json<br>TC-026422 → TD-TC-026422.step1.moto-purchase.json, TD-TC-026422.step2.moto-reversal.json<br>TC-026423 → TD-TC-026423.step1.moto-purchase.json, TD-TC-026423.step2.timeout-reversal.json<br>TC-026424 → TD-TC-026424.step1.moto-purchase.json, TD-TC-026424.step2.moto-reversal.json, TD-TC-026424.step3.moto-reversal.json<br>TC-026425 → TD-TC-026425.step1.moto-purchase.json, TD-TC-026425.step2.timeout-reversal.json, TD-TC-026425.step3.timeout-reversal.json<br>TC-026426 → TD-TC-026426.step1.moto-purchase.json, TD-TC-026426.step2.timeout-reversal.json<br>TC-026427 → TD-TC-026427.step1.moto-purchase.json, TD-TC-026427.step2.moto-reversal.json, TD-TC-026427.step3.totals.json<br>TC-026461 → TD-TC-026461.step1.auth-only.json, TD-TC-026461.step2.completion.json, TD-TC-026461.step3.reversal.json<br>TC-026462 → TD-TC-026462.step1.auth-only.json, TD-TC-026462.step2.completion.json, TD-TC-026462.step3.timeout-reversal.json<br>TC-026474 → TD-TC-026474.step1.auth-only.json, TD-TC-026474.step2.completion.json, TD-TC-026474.step3.reversal.json<br>TC-026475 → TD-TC-026475.step1.auth-only.json, TD-TC-026475.step2.completion.json, TD-TC-026475.step3.timeout-reversal.json<br>TC-026487 → TD-TC-026487.step1.auth-only.json, TD-TC-026487.step2.completion.json, TD-TC-026487.step3.reversal.json<br>TC-026488 → TD-TC-026488.step1.auth-only.json, TD-TC-026488.step2.completion.json, TD-TC-026488.step3.timeout-reversal.json<br>TC-026549 → TD-TC-026549.step1.return.json, TD-TC-026549.step2.void-return.json<br>TC-026550 → TD-TC-026550.step1.return.json, TD-TC-026550.step2.void-return.json<br>TC-026551 → TD-TC-026551.step1.return.json, TD-TC-026551.step2.void-return.json<br>TC-026552 → TD-TC-026552.step1.return.json, TD-TC-026552.step2.void-return.json, TD-TC-026552.step3.void-return.json<br>TC-026553 → TD-TC-026553.step1.return.json, TD-TC-026553.step2.void-return.json, TD-TC-026553.step3.totals.json<br>TC-026558 → TD-TC-026558.step1.return.json, TD-TC-026558.step2.void-return.json<br>TC-026559 → TD-TC-026559.step1.return.json, TD-TC-026559.step2.void-return.json<br>TC-026560 → TD-TC-026560.step1.return.json, TD-TC-026560.step2.void-return.json<br>TC-026561 → TD-TC-026561.step1.return.json, TD-TC-026561.step2.void-return.json, TD-TC-026561.step3.void-return.json<br>TC-026562 → TD-TC-026562.step1.return.json, TD-TC-026562.step2.void-return.json, TD-TC-026562.step3.totals.json<br>TC-026567 → TD-TC-026567.step1.return.json, TD-TC-026567.step2.void-return.json<br>TC-026568 → TD-TC-026568.step1.return.json, TD-TC-026568.step2.void-return.json<br>TC-026569 → TD-TC-026569.step1.return.json, TD-TC-026569.step2.void-return.json<br>TC-026570 → TD-TC-026570.step1.return.json, TD-TC-026570.step2.void-return.json, TD-TC-026570.step3.void-return.json<br>TC-026571 → TD-TC-026571.step1.return.json, TD-TC-026571.step2.void-return.json, TD-TC-026571.step3.totals.json<br>TC-026618 → TD-TC-026618.step1.purchase.json, TD-TC-026618.step2.reversal.json, TD-TC-026618.step3.reversal.json<br>TC-026621 → TD-TC-026621.step1.purchase.json, TD-TC-026621.step2.reversal.json, TD-TC-026621.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-026290.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1027' (October 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2710'; the file repeats '1027', which read as YYMM is month '27' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (2710)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026290** (BR34_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-026290.step1.purchase.json`, `TD-TC-026290.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026290.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5560839525250686`**<br>• **Card Discretionary Block Data** = **`1027`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026290.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5560839525250686`**<br>• **Card Discretionary Block Data** = **`1027`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`O4ECUO`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-026290.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1027' (October 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2710'; the file repeats '1027', which read as YYMM is month '27' - not a valid month. ❌<br>• **Actual** = `1027` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2710` - the expiry as YYMM (the original's MMYY `1027` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (2710)<br><br>**Check by hand:** step 2, [TD-TC-026290.step2.reversal.json line 15](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026290.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-026439 → TD-TC-026439.step1.auth-only.json, TD-TC-026439.step2.completion.json, TD-TC-026439.step3.totals.json<br>TC-026440 → TD-TC-026440.step1.auth-only.json, TD-TC-026440.step2.totals.json<br>TC-026452 → TD-TC-026452.step1.auth-only.json, TD-TC-026452.step2.completion.json, TD-TC-026452.step3.totals.json<br>TC-026453 → TD-TC-026453.step1.auth-only.json, TD-TC-026453.step2.totals.json<br>TC-026465 → TD-TC-026465.step1.auth-only.json, TD-TC-026465.step2.completion.json, TD-TC-026465.step3.totals.json<br>TC-026466 → TD-TC-026466.step1.auth-only.json, TD-TC-026466.step2.totals.json<br>TC-026478 → TD-TC-026478.step1.auth-only.json, TD-TC-026478.step2.completion.json, TD-TC-026478.step3.totals.json<br>TC-026479 → TD-TC-026479.step1.auth-only.json, TD-TC-026479.step2.totals.json<br>TC-026491 → TD-TC-026491.step1.auth-only.json, TD-TC-026491.step2.completion.json, TD-TC-026491.step3.totals.json<br>TC-026492 → TD-TC-026492.step1.auth-only.json, TD-TC-026492.step2.totals.json<br>TC-026503 → TD-TC-026503.step1.auth-only.json, TD-TC-026503.step2.completion.json, TD-TC-026503.step3.totals.json<br>TC-026504 → TD-TC-026504.step1.auth-only.json, TD-TC-026504.step2.totals.json<br>TC-026512 → TD-TC-026512.step1.moto-auth-only.json, TD-TC-026512.step2.completion.json, TD-TC-026512.step3.totals.json<br>TC-026513 → TD-TC-026513.step1.moto-auth-only.json, TD-TC-026513.step2.totals.json<br>TC-026525 → TD-TC-026525.step1.moto-auth-only.json, TD-TC-026525.step2.completion.json, TD-TC-026525.step3.totals.json<br>TC-026526 → TD-TC-026526.step1.moto-auth-only.json, TD-TC-026526.step2.totals.json<br>TC-026535 → TD-TC-026535.step1.return.json, TD-TC-026535.step2.void-return.json, TD-TC-026535.step3.totals.json<br>TC-026544 → TD-TC-026544.step1.return.json, TD-TC-026544.step2.void-return.json, TD-TC-026544.step3.totals.json<br>TC-026553 → TD-TC-026553.step1.return.json, TD-TC-026553.step2.void-return.json, TD-TC-026553.step3.totals.json<br>TC-026562 → TD-TC-026562.step1.return.json, TD-TC-026562.step2.void-return.json, TD-TC-026562.step3.totals.json<br>TC-026571 → TD-TC-026571.step1.return.json, TD-TC-026571.step2.void-return.json, TD-TC-026571.step3.totals.json<br>TC-026579 → TD-TC-026579.step1.return.json, TD-TC-026579.step2.void-return.json, TD-TC-026579.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026439** (BR34_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-026439.step1.auth-only.json`, `TD-TC-026439.step2.completion.json`, `TD-TC-026439.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026439.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5532859739456361`**<br>• **Card Discretionary Block Data** = **`29081012883129940510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`264391`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026439.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532859739456361`**<br>• **Card Discretionary Block Data** = **`2908`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`264391`**<br>• **Approval Number** = **`OB4NF9`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-026439.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`F7UHCUCU`**<br>• **Software Version** = **`LT3D6CA7`**<br>• **Firmware Version** = **`2FVBPBSS`**<br>• **Sequence Number** = **`264392`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-026439.step3.totals.json line 5](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026439.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-026229 → TD-TC-026229.step1.purchase.json, TD-TC-026229.step2.reversal.json<br>TC-026230 → TD-TC-026230.step1.purchase.json, TD-TC-026230.step2.timeout-reversal.json<br>TC-026231 → TD-TC-026231.step1.purchase.json, TD-TC-026231.step2.timeout-reversal.json<br>TC-026238 → TD-TC-026238.step1.purchase.json, TD-TC-026238.step2.timeout-reversal.json, TD-TC-026238.step3.timeout-reversal.json<br>TC-026239 → TD-TC-026239.step1.purchase.json, TD-TC-026239.step2.timeout-reversal.json<br>TC-026249 → TD-TC-026249.json<br>TC-026260 → TD-TC-026260.step1.purchase.json, TD-TC-026260.step2.reversal.json<br>TC-026261 → TD-TC-026261.step1.purchase.json, TD-TC-026261.step2.reversal.json<br>TC-026262 → TD-TC-026262.step1.purchase.json, TD-TC-026262.step2.timeout-reversal.json<br>TC-026263 → TD-TC-026263.step1.purchase.json, TD-TC-026263.step2.timeout-reversal.json<br>TC-026270 → TD-TC-026270.step1.purchase.json, TD-TC-026270.step2.timeout-reversal.json, TD-TC-026270.step3.timeout-reversal.json<br>TC-026271 → TD-TC-026271.step1.purchase.json, TD-TC-026271.step2.timeout-reversal.json<br>TC-026290 → TD-TC-026290.step1.purchase.json, TD-TC-026290.step2.reversal.json<br>TC-026291 → TD-TC-026291.step1.purchase.json, TD-TC-026291.step2.reversal.json<br>TC-026292 → TD-TC-026292.step1.purchase.json, TD-TC-026292.step2.timeout-reversal.json<br>TC-026293 → TD-TC-026293.step1.purchase.json, TD-TC-026293.step2.timeout-reversal.json<br>TC-026300 → TD-TC-026300.step1.purchase.json, TD-TC-026300.step2.timeout-reversal.json, TD-TC-026300.step3.timeout-reversal.json<br>TC-026301 → TD-TC-026301.step1.purchase.json, TD-TC-026301.step2.timeout-reversal.json<br>TC-026320 → TD-TC-026320.step1.purchase.json, TD-TC-026320.step2.reversal.json<br>TC-026321 → TD-TC-026321.step1.purchase.json, TD-TC-026321.step2.reversal.json<br>TC-026322 → TD-TC-026322.step1.purchase.json, TD-TC-026322.step2.timeout-reversal.json<br>TC-026323 → TD-TC-026323.step1.purchase.json, TD-TC-026323.step2.timeout-reversal.json<br>TC-026330 → TD-TC-026330.step1.purchase.json, TD-TC-026330.step2.timeout-reversal.json, TD-TC-026330.step3.timeout-reversal.json<br>TC-026331 → TD-TC-026331.step1.purchase.json, TD-TC-026331.step2.timeout-reversal.json<br>TC-026350 → TD-TC-026350.step1.purchase.json, TD-TC-026350.step2.reversal.json<br>TC-026351 → TD-TC-026351.step1.purchase.json, TD-TC-026351.step2.reversal.json<br>TC-026352 → TD-TC-026352.step1.purchase.json, TD-TC-026352.step2.timeout-reversal.json<br>TC-026353 → TD-TC-026353.step1.purchase.json, TD-TC-026353.step2.timeout-reversal.json<br>TC-026358 → TD-TC-026358.step1.purchase.json, TD-TC-026358.step2.timeout-reversal.json, TD-TC-026358.step3.timeout-reversal.json<br>TC-026359 → TD-TC-026359.step1.purchase.json, TD-TC-026359.step2.timeout-reversal.json<br>TC-026380 → TD-TC-026380.step1.purchase.json, TD-TC-026380.step2.reversal.json<br>TC-026381 → TD-TC-026381.step1.purchase.json, TD-TC-026381.step2.reversal.json<br>TC-026382 → TD-TC-026382.step1.purchase.json, TD-TC-026382.step2.timeout-reversal.json<br>TC-026383 → TD-TC-026383.step1.purchase.json, TD-TC-026383.step2.timeout-reversal.json<br>TC-026390 → TD-TC-026390.step1.purchase.json, TD-TC-026390.step2.timeout-reversal.json, TD-TC-026390.step3.timeout-reversal.json<br>TC-026391 → TD-TC-026391.step1.purchase.json, TD-TC-026391.step2.timeout-reversal.json<br>TC-026402 → TD-TC-026402.step1.moto-purchase.json, TD-TC-026402.step2.moto-reversal.json<br>TC-026403 → TD-TC-026403.step1.moto-purchase.json, TD-TC-026403.step2.moto-reversal.json<br>TC-026404 → TD-TC-026404.step1.moto-purchase.json, TD-TC-026404.step2.timeout-reversal.json<br>TC-026405 → TD-TC-026405.step1.moto-purchase.json, TD-TC-026405.step2.timeout-reversal.json<br>TC-026409 → TD-TC-026409.step1.moto-purchase.json, TD-TC-026409.step2.moto-reversal.json, TD-TC-026409.step3.moto-reversal.json<br>TC-026410 → TD-TC-026410.step1.moto-purchase.json, TD-TC-026410.step2.timeout-reversal.json, TD-TC-026410.step3.timeout-reversal.json<br>TC-026417 → TD-TC-026417.step1.moto-purchase.json, TD-TC-026417.step2.moto-reversal.json<br>TC-026418 → TD-TC-026418.step1.moto-purchase.json, TD-TC-026418.step2.moto-reversal.json<br>TC-026419 → TD-TC-026419.step1.moto-purchase.json, TD-TC-026419.step2.timeout-reversal.json<br>TC-026420 → TD-TC-026420.step1.moto-purchase.json, TD-TC-026420.step2.timeout-reversal.json<br>TC-026424 → TD-TC-026424.step1.moto-purchase.json, TD-TC-026424.step2.moto-reversal.json, TD-TC-026424.step3.moto-reversal.json<br>TC-026425 → TD-TC-026425.step1.moto-purchase.json, TD-TC-026425.step2.timeout-reversal.json, TD-TC-026425.step3.timeout-reversal.json<br>TC-026432 → TD-TC-026432.step1.auth-only.json, TD-TC-026432.step2.completion.json<br>TC-026433 → TD-TC-026433.step1.auth-only.json, TD-TC-026433.step2.completion.json<br>TC-026442 → TD-TC-026442.step1.auth-only.json, TD-TC-026442.step2.completion.json<br>TC-026445 → TD-TC-026445.step1.auth-only.json, TD-TC-026445.step2.completion.json<br>TC-026446 → TD-TC-026446.step1.auth-only.json, TD-TC-026446.step2.completion.json<br>TC-026455 → TD-TC-026455.step1.auth-only.json, TD-TC-026455.step2.completion.json<br>TC-026458 → TD-TC-026458.step1.auth-only.json, TD-TC-026458.step2.completion.json<br>TC-026459 → TD-TC-026459.step1.auth-only.json, TD-TC-026459.step2.completion.json<br>TC-026468 → TD-TC-026468.step1.auth-only.json, TD-TC-026468.step2.completion.json<br>TC-026471 → TD-TC-026471.step1.auth-only.json, TD-TC-026471.step2.completion.json<br>TC-026472 → TD-TC-026472.step1.auth-only.json, TD-TC-026472.step2.completion.json<br>TC-026481 → TD-TC-026481.step1.auth-only.json, TD-TC-026481.step2.completion.json<br>TC-026484 → TD-TC-026484.step1.auth-only.json, TD-TC-026484.step2.completion.json<br>TC-026485 → TD-TC-026485.step1.auth-only.json, TD-TC-026485.step2.completion.json<br>TC-026493 → TD-TC-026493.step1.auth-only.json, TD-TC-026493.step2.completion.json<br>TC-026496 → TD-TC-026496.step1.auth-only.json, TD-TC-026496.step2.completion.json<br>TC-026497 → TD-TC-026497.step1.auth-only.json, TD-TC-026497.step2.completion.json<br>TC-026506 → TD-TC-026506.step1.auth-only.json, TD-TC-026506.step2.completion.json<br>TC-026509 → TD-TC-026509.step1.moto-auth-only.json, TD-TC-026509.step2.completion.json<br>TC-026510 → TD-TC-026510.step1.moto-auth-only.json, TD-TC-026510.step2.completion.json<br>TC-026515 → TD-TC-026515.step1.moto-auth-only.json, TD-TC-026515.step2.completion.json<br>TC-026517 → TD-TC-026517.json<br>TC-026518 → TD-TC-026518.json<br>TC-026519 → TD-TC-026519.json<br>TC-026520 → TD-TC-026520.json<br>TC-026522 → TD-TC-026522.step1.moto-auth-only.json, TD-TC-026522.step2.completion.json<br>TC-026523 → TD-TC-026523.step1.moto-auth-only.json, TD-TC-026523.step2.completion.json<br>TC-026527 → TD-TC-026527.step1.moto-auth-only.json, TD-TC-026527.step2.completion.json<br>TC-026531 → TD-TC-026531.step1.return.json, TD-TC-026531.step2.void-return.json<br>TC-026532 → TD-TC-026532.step1.return.json, TD-TC-026532.step2.void-return.json<br>TC-026534 → TD-TC-026534.step1.return.json, TD-TC-026534.step2.void-return.json, TD-TC-026534.step3.void-return.json<br>TC-026540 → TD-TC-026540.step1.return.json, TD-TC-026540.step2.void-return.json<br>TC-026541 → TD-TC-026541.step1.return.json, TD-TC-026541.step2.void-return.json<br>TC-026543 → TD-TC-026543.step1.return.json, TD-TC-026543.step2.void-return.json, TD-TC-026543.step3.void-return.json<br>TC-026549 → TD-TC-026549.step1.return.json, TD-TC-026549.step2.void-return.json<br>TC-026550 → TD-TC-026550.step1.return.json, TD-TC-026550.step2.void-return.json<br>TC-026552 → TD-TC-026552.step1.return.json, TD-TC-026552.step2.void-return.json, TD-TC-026552.step3.void-return.json<br>TC-026558 → TD-TC-026558.step1.return.json, TD-TC-026558.step2.void-return.json<br>TC-026559 → TD-TC-026559.step1.return.json, TD-TC-026559.step2.void-return.json<br>TC-026561 → TD-TC-026561.step1.return.json, TD-TC-026561.step2.void-return.json, TD-TC-026561.step3.void-return.json<br>TC-026567 → TD-TC-026567.step1.return.json, TD-TC-026567.step2.void-return.json<br>TC-026568 → TD-TC-026568.step1.return.json, TD-TC-026568.step2.void-return.json<br>TC-026570 → TD-TC-026570.step1.return.json, TD-TC-026570.step2.void-return.json, TD-TC-026570.step3.void-return.json<br>TC-026575 → TD-TC-026575.step1.return.json, TD-TC-026575.step2.void-return.json<br>TC-026576 → TD-TC-026576.step1.return.json, TD-TC-026576.step2.void-return.json<br>TC-026578 → TD-TC-026578.step1.return.json, TD-TC-026578.step2.void-return.json, TD-TC-026578.step3.void-return.json<br>TC-026612 → TD-TC-026612.step1.purchase.json, TD-TC-026612.step2.reversal.json, TD-TC-026612.step3.reversal.json<br>TC-026615 → TD-TC-026615.step1.purchase.json, TD-TC-026615.step2.reversal.json, TD-TC-026615.step3.reversal.json<br>TC-026618 → TD-TC-026618.step1.purchase.json, TD-TC-026618.step2.reversal.json, TD-TC-026618.step3.reversal.json<br>TC-026621 → TD-TC-026621.step1.purchase.json, TD-TC-026621.step2.reversal.json, TD-TC-026621.step3.reversal.json<br>TC-026624 → TD-TC-026624.step1.purchase.json, TD-TC-026624.step2.reversal.json, TD-TC-026624.step3.reversal.json<br>TC-026641 → TD-TC-026641.json<br>TC-026642 → TD-TC-026642.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-026228.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026229** (BR34_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-026229.step1.purchase.json`, `TD-TC-026229.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026229.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5533391964684250`**<br>• **Card Discretionary Block Data** = **`28071016120135396610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026229.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533391964684250`**<br>• **Card Discretionary Block Data** = **`2807`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262291`**<br>• **Approval Number** = **`RE6WPS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-026229.step1.purchase.json line 10](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026229.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-026350 → TD-TC-026350.step1.purchase.json, TD-TC-026350.step2.reversal.json<br>TC-026351 → TD-TC-026351.step1.purchase.json, TD-TC-026351.step2.reversal.json<br>TC-026352 → TD-TC-026352.step1.purchase.json, TD-TC-026352.step2.timeout-reversal.json<br>TC-026353 → TD-TC-026353.step1.purchase.json, TD-TC-026353.step2.timeout-reversal.json<br>TC-026358 → TD-TC-026358.step1.purchase.json, TD-TC-026358.step2.timeout-reversal.json, TD-TC-026358.step3.timeout-reversal.json<br>TC-026359 → TD-TC-026359.step1.purchase.json, TD-TC-026359.step2.timeout-reversal.json<br>TC-026417 → TD-TC-026417.step1.moto-purchase.json, TD-TC-026417.step2.moto-reversal.json<br>TC-026418 → TD-TC-026418.step1.moto-purchase.json, TD-TC-026418.step2.moto-reversal.json<br>TC-026419 → TD-TC-026419.step1.moto-purchase.json, TD-TC-026419.step2.timeout-reversal.json<br>TC-026420 → TD-TC-026420.step1.moto-purchase.json, TD-TC-026420.step2.timeout-reversal.json<br>TC-026424 → TD-TC-026424.step1.moto-purchase.json, TD-TC-026424.step2.moto-reversal.json, TD-TC-026424.step3.moto-reversal.json<br>TC-026425 → TD-TC-026425.step1.moto-purchase.json, TD-TC-026425.step2.timeout-reversal.json, TD-TC-026425.step3.timeout-reversal.json<br>TC-026484 → TD-TC-026484.step1.auth-only.json, TD-TC-026484.step2.completion.json<br>TC-026485 → TD-TC-026485.step1.auth-only.json, TD-TC-026485.step2.completion.json<br>TC-026493 → TD-TC-026493.step1.auth-only.json, TD-TC-026493.step2.completion.json<br>TC-026522 → TD-TC-026522.step1.moto-auth-only.json, TD-TC-026522.step2.completion.json<br>TC-026523 → TD-TC-026523.step1.moto-auth-only.json, TD-TC-026523.step2.completion.json<br>TC-026527 → TD-TC-026527.step1.moto-auth-only.json, TD-TC-026527.step2.completion.json<br>TC-026567 → TD-TC-026567.step1.return.json, TD-TC-026567.step2.void-return.json<br>TC-026568 → TD-TC-026568.step1.return.json, TD-TC-026568.step2.void-return.json<br>TC-026570 → TD-TC-026570.step1.return.json, TD-TC-026570.step2.void-return.json, TD-TC-026570.step3.void-return.json<br>TC-026641 → TD-TC-026641.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026350** (BR34_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-026350.step1.purchase.json`, `TD-TC-026350.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026350.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532646284818206`**<br>• **Card Discretionary Block Data** = **`0129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`263501`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-026350.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532646284818206`**<br>• **Card Discretionary Block Data** = **`0129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`BCMVB8`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-026350.step1.purchase.json line 27](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026350.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-026641 → TD-TC-026641.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026641** (BR34_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-026641.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5532524287055243`**<br>• **Card Discretionary Block Data** = **`0727`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-026641.json line 27](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026641.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-026643 → TD-TC-026643.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026643** (BR34_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-026643.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5532746879094955`**<br>• **Card Discretionary Block Data** = **`27061010087468125310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`266431`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-026643.json line 24](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026643.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-026218 → TD-TC-026218.json<br>TC-026219 → TD-TC-026219.json<br>TC-026220 → TD-TC-026220.json<br>TC-026221 → TD-TC-026221.json<br>TC-026222 → TD-TC-026222.json<br>TC-026224 → TD-TC-026224.json<br>TC-026225 → TD-TC-026225.json<br>TC-026226 → TD-TC-026226.json<br>TC-026227 → TD-TC-026227.json<br>TC-026232 → TD-TC-026232.json<br>TC-026234 → TD-TC-026234.json<br>TC-026235 → TD-TC-026235.json<br>TC-026236 → TD-TC-026236.step1.purchase.json, TD-TC-026236.step2.reversal.json<br>TC-026237 → TD-TC-026237.step1.purchase.json, TD-TC-026237.step2.timeout-reversal.json<br>TC-026240 → TD-TC-026240.step1.purchase.json, TD-TC-026240.step2.timeout-reversal.json<br>TC-026241 → TD-TC-026241.step1.purchase.json, TD-TC-026241.step2.timeout-reversal.json<br>TC-026242 → TD-TC-026242.step1.purchase.json, TD-TC-026242.step2.timeout-reversal.json, TD-TC-026242.step3.timeout-reversal.json, TD-TC-026242.step4.timeout-reversal.json<br>TC-026243 → TD-TC-026243.step1.purchase.json, TD-TC-026243.step2.reversal.json, TD-TC-026243.step3.totals.json<br>TC-026244 → TD-TC-026244.step1.purchase.json, TD-TC-026244.step2.totals.json<br>TC-026245 → TD-TC-026245.json<br>TC-026246 → TD-TC-026246.json<br>TC-026248 → TD-TC-026248.json<br>TC-026250 → TD-TC-026250.json<br>TC-026251 → TD-TC-026251.json<br>TC-026252 → TD-TC-026252.json<br>TC-026253 → TD-TC-026253.json<br>TC-026254 → TD-TC-026254.json<br>TC-026256 → TD-TC-026256.json<br>TC-026257 → TD-TC-026257.json<br>TC-026258 → TD-TC-026258.json<br>TC-026259 → TD-TC-026259.json<br>TC-026264 → TD-TC-026264.json<br>TC-026266 → TD-TC-026266.json<br>TC-026267 → TD-TC-026267.json<br>TC-026268 → TD-TC-026268.step1.purchase.json, TD-TC-026268.step2.reversal.json<br>TC-026269 → TD-TC-026269.step1.purchase.json, TD-TC-026269.step2.timeout-reversal.json<br>TC-026272 → TD-TC-026272.step1.purchase.json, TD-TC-026272.step2.timeout-reversal.json<br>TC-026273 → TD-TC-026273.step1.purchase.json, TD-TC-026273.step2.timeout-reversal.json<br>TC-026274 → TD-TC-026274.step1.purchase.json, TD-TC-026274.step2.timeout-reversal.json, TD-TC-026274.step3.timeout-reversal.json, TD-TC-026274.step4.timeout-reversal.json<br>TC-026275 → TD-TC-026275.step1.purchase.json, TD-TC-026275.step2.reversal.json, TD-TC-026275.step3.totals.json<br>TC-026276 → TD-TC-026276.step1.purchase.json, TD-TC-026276.step2.totals.json<br>TC-026277 → TD-TC-026277.json<br>TC-026278 → TD-TC-026278.json<br>TC-026280 → TD-TC-026280.json<br>TC-026281 → TD-TC-026281.json<br>TC-026282 → TD-TC-026282.json<br>TC-026283 → TD-TC-026283.json<br>TC-026284 → TD-TC-026284.json<br>TC-026286 → TD-TC-026286.json<br>TC-026287 → TD-TC-026287.json<br>TC-026288 → TD-TC-026288.json<br>TC-026289 → TD-TC-026289.json<br>TC-026294 → TD-TC-026294.json<br>TC-026296 → TD-TC-026296.json<br>TC-026297 → TD-TC-026297.json<br>TC-026298 → TD-TC-026298.step1.purchase.json, TD-TC-026298.step2.reversal.json<br>TC-026299 → TD-TC-026299.step1.purchase.json, TD-TC-026299.step2.timeout-reversal.json<br>TC-026302 → TD-TC-026302.step1.purchase.json, TD-TC-026302.step2.timeout-reversal.json<br>TC-026303 → TD-TC-026303.step1.purchase.json, TD-TC-026303.step2.timeout-reversal.json<br>TC-026304 → TD-TC-026304.step1.purchase.json, TD-TC-026304.step2.timeout-reversal.json, TD-TC-026304.step3.timeout-reversal.json, TD-TC-026304.step4.timeout-reversal.json<br>TC-026305 → TD-TC-026305.step1.purchase.json, TD-TC-026305.step2.reversal.json, TD-TC-026305.step3.totals.json<br>TC-026306 → TD-TC-026306.step1.purchase.json, TD-TC-026306.step2.totals.json<br>TC-026307 → TD-TC-026307.json<br>TC-026308 → TD-TC-026308.json<br>TC-026310 → TD-TC-026310.json<br>TC-026311 → TD-TC-026311.json<br>TC-026312 → TD-TC-026312.json<br>TC-026313 → TD-TC-026313.json<br>TC-026314 → TD-TC-026314.json<br>TC-026316 → TD-TC-026316.json<br>TC-026317 → TD-TC-026317.json<br>TC-026318 → TD-TC-026318.json<br>TC-026319 → TD-TC-026319.json<br>TC-026324 → TD-TC-026324.json<br>TC-026326 → TD-TC-026326.json<br>TC-026327 → TD-TC-026327.json<br>TC-026328 → TD-TC-026328.step1.purchase.json, TD-TC-026328.step2.reversal.json<br>TC-026329 → TD-TC-026329.step1.purchase.json, TD-TC-026329.step2.timeout-reversal.json<br>TC-026332 → TD-TC-026332.step1.purchase.json, TD-TC-026332.step2.timeout-reversal.json<br>TC-026333 → TD-TC-026333.step1.purchase.json, TD-TC-026333.step2.timeout-reversal.json<br>TC-026334 → TD-TC-026334.step1.purchase.json, TD-TC-026334.step2.timeout-reversal.json, TD-TC-026334.step3.timeout-reversal.json, TD-TC-026334.step4.timeout-reversal.json<br>TC-026335 → TD-TC-026335.step1.purchase.json, TD-TC-026335.step2.reversal.json, TD-TC-026335.step3.totals.json<br>TC-026336 → TD-TC-026336.step1.purchase.json, TD-TC-026336.step2.totals.json<br>TC-026337 → TD-TC-026337.json<br>TC-026338 → TD-TC-026338.json<br>TC-026340 → TD-TC-026340.json<br>TC-026341 → TD-TC-026341.json<br>TC-026342 → TD-TC-026342.json<br>TC-026343 → TD-TC-026343.json<br>TC-026344 → TD-TC-026344.json<br>TC-026346 → TD-TC-026346.json<br>TC-026347 → TD-TC-026347.json<br>TC-026348 → TD-TC-026348.json<br>TC-026349 → TD-TC-026349.json<br>TC-026354 → TD-TC-026354.json<br>TC-026355 → TD-TC-026355.json<br>TC-026356 → TD-TC-026356.step1.purchase.json, TD-TC-026356.step2.reversal.json<br>TC-026357 → TD-TC-026357.step1.purchase.json, TD-TC-026357.step2.timeout-reversal.json<br>TC-026360 → TD-TC-026360.step1.purchase.json, TD-TC-026360.step2.timeout-reversal.json<br>TC-026361 → TD-TC-026361.step1.purchase.json, TD-TC-026361.step2.timeout-reversal.json<br>TC-026362 → TD-TC-026362.step1.purchase.json, TD-TC-026362.step2.timeout-reversal.json, TD-TC-026362.step3.timeout-reversal.json, TD-TC-026362.step4.timeout-reversal.json<br>TC-026363 → TD-TC-026363.step1.purchase.json, TD-TC-026363.step2.reversal.json, TD-TC-026363.step3.totals.json<br>TC-026364 → TD-TC-026364.step1.purchase.json, TD-TC-026364.step2.totals.json<br>TC-026365 → TD-TC-026365.json<br>TC-026366 → TD-TC-026366.json<br>TC-026369 → TD-TC-026369.json<br>TC-026370 → TD-TC-026370.json<br>TC-026371 → TD-TC-026371.json<br>TC-026372 → TD-TC-026372.json<br>TC-026373 → TD-TC-026373.json<br>TC-026374 → TD-TC-026374.json<br>TC-026376 → TD-TC-026376.json<br>TC-026377 → TD-TC-026377.json<br>TC-026378 → TD-TC-026378.json<br>TC-026379 → TD-TC-026379.json<br>TC-026384 → TD-TC-026384.json<br>TC-026386 → TD-TC-026386.json<br>TC-026387 → TD-TC-026387.json<br>TC-026388 → TD-TC-026388.step1.purchase.json, TD-TC-026388.step2.reversal.json<br>TC-026389 → TD-TC-026389.step1.purchase.json, TD-TC-026389.step2.timeout-reversal.json<br>TC-026392 → TD-TC-026392.step1.purchase.json, TD-TC-026392.step2.timeout-reversal.json<br>TC-026393 → TD-TC-026393.step1.purchase.json, TD-TC-026393.step2.timeout-reversal.json<br>TC-026394 → TD-TC-026394.step1.purchase.json, TD-TC-026394.step2.timeout-reversal.json, TD-TC-026394.step3.timeout-reversal.json, TD-TC-026394.step4.timeout-reversal.json<br>TC-026395 → TD-TC-026395.step1.purchase.json, TD-TC-026395.step2.reversal.json, TD-TC-026395.step3.totals.json<br>TC-026396 → TD-TC-026396.step1.purchase.json, TD-TC-026396.step2.totals.json<br>TC-026397 → TD-TC-026397.json<br>TC-026398 → TD-TC-026398.json<br>TC-026400 → TD-TC-026400.step1.moto-purchase.json, TD-TC-026400.step2.moto-reversal.json<br>TC-026401 → TD-TC-026401.json<br>TC-026406 → TD-TC-026406.json<br>TC-026407 → TD-TC-026407.step1.moto-purchase.json, TD-TC-026407.step2.moto-reversal.json<br>TC-026408 → TD-TC-026408.step1.moto-purchase.json, TD-TC-026408.step2.timeout-reversal.json<br>TC-026411 → TD-TC-026411.step1.moto-purchase.json, TD-TC-026411.step2.timeout-reversal.json<br>TC-026412 → TD-TC-026412.step1.moto-purchase.json, TD-TC-026412.step2.moto-reversal.json, TD-TC-026412.step3.totals.json<br>TC-026413 → TD-TC-026413.step1.moto-purchase.json, TD-TC-026413.step2.totals.json<br>TC-026416 → TD-TC-026416.json<br>TC-026421 → TD-TC-026421.json<br>TC-026422 → TD-TC-026422.step1.moto-purchase.json, TD-TC-026422.step2.moto-reversal.json<br>TC-026423 → TD-TC-026423.step1.moto-purchase.json, TD-TC-026423.step2.timeout-reversal.json<br>TC-026426 → TD-TC-026426.step1.moto-purchase.json, TD-TC-026426.step2.timeout-reversal.json<br>TC-026427 → TD-TC-026427.step1.moto-purchase.json, TD-TC-026427.step2.moto-reversal.json, TD-TC-026427.step3.totals.json<br>TC-026428 → TD-TC-026428.step1.moto-purchase.json, TD-TC-026428.step2.totals.json<br>TC-026430 → TD-TC-026430.step1.auth-only.json, TD-TC-026430.step2.completion.json<br>TC-026431 → TD-TC-026431.json<br>TC-026434 → TD-TC-026434.step1.auth-only.json, TD-TC-026434.step2.completion.json<br>TC-026435 → TD-TC-026435.step1.auth-only.json, TD-TC-026435.step2.completion.json, TD-TC-026435.step3.reversal.json<br>TC-026436 → TD-TC-026436.step1.auth-only.json, TD-TC-026436.step2.completion.json, TD-TC-026436.step3.timeout-reversal.json<br>TC-026437 → TD-TC-026437.step1.auth-only.json, TD-TC-026437.step2.completion.json<br>TC-026438 → TD-TC-026438.step1.auth-only.json, TD-TC-026438.step2.completion.json<br>TC-026439 → TD-TC-026439.step1.auth-only.json, TD-TC-026439.step2.completion.json, TD-TC-026439.step3.totals.json<br>TC-026440 → TD-TC-026440.step1.auth-only.json, TD-TC-026440.step2.totals.json<br>TC-026444 → TD-TC-026444.json<br>TC-026447 → TD-TC-026447.step1.auth-only.json, TD-TC-026447.step2.completion.json<br>TC-026448 → TD-TC-026448.step1.auth-only.json, TD-TC-026448.step2.completion.json, TD-TC-026448.step3.reversal.json<br>TC-026449 → TD-TC-026449.step1.auth-only.json, TD-TC-026449.step2.completion.json, TD-TC-026449.step3.timeout-reversal.json<br>TC-026450 → TD-TC-026450.step1.auth-only.json, TD-TC-026450.step2.completion.json<br>TC-026451 → TD-TC-026451.step1.auth-only.json, TD-TC-026451.step2.completion.json<br>TC-026452 → TD-TC-026452.step1.auth-only.json, TD-TC-026452.step2.completion.json, TD-TC-026452.step3.totals.json<br>TC-026453 → TD-TC-026453.step1.auth-only.json, TD-TC-026453.step2.totals.json<br>TC-026457 → TD-TC-026457.json<br>TC-026460 → TD-TC-026460.step1.auth-only.json, TD-TC-026460.step2.completion.json<br>TC-026461 → TD-TC-026461.step1.auth-only.json, TD-TC-026461.step2.completion.json, TD-TC-026461.step3.reversal.json<br>TC-026462 → TD-TC-026462.step1.auth-only.json, TD-TC-026462.step2.completion.json, TD-TC-026462.step3.timeout-reversal.json<br>TC-026463 → TD-TC-026463.step1.auth-only.json, TD-TC-026463.step2.completion.json<br>TC-026464 → TD-TC-026464.step1.auth-only.json, TD-TC-026464.step2.completion.json<br>TC-026465 → TD-TC-026465.step1.auth-only.json, TD-TC-026465.step2.completion.json, TD-TC-026465.step3.totals.json<br>TC-026466 → TD-TC-026466.step1.auth-only.json, TD-TC-026466.step2.totals.json<br>TC-026470 → TD-TC-026470.json<br>TC-026473 → TD-TC-026473.step1.auth-only.json, TD-TC-026473.step2.completion.json<br>TC-026474 → TD-TC-026474.step1.auth-only.json, TD-TC-026474.step2.completion.json, TD-TC-026474.step3.reversal.json<br>TC-026475 → TD-TC-026475.step1.auth-only.json, TD-TC-026475.step2.completion.json, TD-TC-026475.step3.timeout-reversal.json<br>TC-026476 → TD-TC-026476.step1.auth-only.json, TD-TC-026476.step2.completion.json<br>TC-026477 → TD-TC-026477.step1.auth-only.json, TD-TC-026477.step2.completion.json<br>TC-026478 → TD-TC-026478.step1.auth-only.json, TD-TC-026478.step2.completion.json, TD-TC-026478.step3.totals.json<br>TC-026479 → TD-TC-026479.step1.auth-only.json, TD-TC-026479.step2.totals.json<br>TC-026483 → TD-TC-026483.json<br>TC-026486 → TD-TC-026486.step1.auth-only.json, TD-TC-026486.step2.completion.json<br>TC-026487 → TD-TC-026487.step1.auth-only.json, TD-TC-026487.step2.completion.json, TD-TC-026487.step3.reversal.json<br>TC-026488 → TD-TC-026488.step1.auth-only.json, TD-TC-026488.step2.completion.json, TD-TC-026488.step3.timeout-reversal.json<br>TC-026489 → TD-TC-026489.step1.auth-only.json, TD-TC-026489.step2.completion.json<br>TC-026490 → TD-TC-026490.step1.auth-only.json, TD-TC-026490.step2.completion.json<br>TC-026491 → TD-TC-026491.step1.auth-only.json, TD-TC-026491.step2.completion.json, TD-TC-026491.step3.totals.json<br>TC-026492 → TD-TC-026492.step1.auth-only.json, TD-TC-026492.step2.totals.json<br>TC-026495 → TD-TC-026495.json<br>TC-026498 → TD-TC-026498.step1.auth-only.json, TD-TC-026498.step2.completion.json<br>TC-026499 → TD-TC-026499.step1.auth-only.json, TD-TC-026499.step2.completion.json, TD-TC-026499.step3.reversal.json<br>TC-026500 → TD-TC-026500.step1.auth-only.json, TD-TC-026500.step2.completion.json, TD-TC-026500.step3.timeout-reversal.json<br>TC-026501 → TD-TC-026501.step1.auth-only.json, TD-TC-026501.step2.completion.json<br>TC-026502 → TD-TC-026502.step1.auth-only.json, TD-TC-026502.step2.completion.json<br>TC-026503 → TD-TC-026503.step1.auth-only.json, TD-TC-026503.step2.completion.json, TD-TC-026503.step3.totals.json<br>TC-026504 → TD-TC-026504.step1.auth-only.json, TD-TC-026504.step2.totals.json<br>TC-026508 → TD-TC-026508.json<br>TC-026511 → TD-TC-026511.step1.moto-auth-only.json, TD-TC-026511.step2.completion.json<br>TC-026512 → TD-TC-026512.step1.moto-auth-only.json, TD-TC-026512.step2.completion.json, TD-TC-026512.step3.totals.json<br>TC-026513 → TD-TC-026513.step1.moto-auth-only.json, TD-TC-026513.step2.totals.json<br>TC-026521 → TD-TC-026521.json<br>TC-026524 → TD-TC-026524.step1.moto-auth-only.json, TD-TC-026524.step2.completion.json<br>TC-026525 → TD-TC-026525.step1.moto-auth-only.json, TD-TC-026525.step2.completion.json, TD-TC-026525.step3.totals.json<br>TC-026526 → TD-TC-026526.step1.moto-auth-only.json, TD-TC-026526.step2.totals.json<br>TC-026529 → TD-TC-026529.step1.return.json, TD-TC-026529.step2.void-return.json<br>TC-026530 → TD-TC-026530.json<br>TC-026533 → TD-TC-026533.step1.return.json, TD-TC-026533.step2.void-return.json<br>TC-026535 → TD-TC-026535.step1.return.json, TD-TC-026535.step2.void-return.json, TD-TC-026535.step3.totals.json<br>TC-026536 → TD-TC-026536.step1.return.json, TD-TC-026536.step2.totals.json<br>TC-026539 → TD-TC-026539.json<br>TC-026542 → TD-TC-026542.step1.return.json, TD-TC-026542.step2.void-return.json<br>TC-026544 → TD-TC-026544.step1.return.json, TD-TC-026544.step2.void-return.json, TD-TC-026544.step3.totals.json<br>TC-026545 → TD-TC-026545.step1.return.json, TD-TC-026545.step2.totals.json<br>TC-026548 → TD-TC-026548.json<br>TC-026551 → TD-TC-026551.step1.return.json, TD-TC-026551.step2.void-return.json<br>TC-026553 → TD-TC-026553.step1.return.json, TD-TC-026553.step2.void-return.json, TD-TC-026553.step3.totals.json<br>TC-026554 → TD-TC-026554.step1.return.json, TD-TC-026554.step2.totals.json<br>TC-026557 → TD-TC-026557.json<br>TC-026560 → TD-TC-026560.step1.return.json, TD-TC-026560.step2.void-return.json<br>TC-026562 → TD-TC-026562.step1.return.json, TD-TC-026562.step2.void-return.json, TD-TC-026562.step3.totals.json<br>TC-026563 → TD-TC-026563.step1.return.json, TD-TC-026563.step2.totals.json<br>TC-026566 → TD-TC-026566.json<br>TC-026569 → TD-TC-026569.step1.return.json, TD-TC-026569.step2.void-return.json<br>TC-026571 → TD-TC-026571.step1.return.json, TD-TC-026571.step2.void-return.json, TD-TC-026571.step3.totals.json<br>TC-026572 → TD-TC-026572.step1.return.json, TD-TC-026572.step2.totals.json<br>TC-026574 → TD-TC-026574.json<br>TC-026577 → TD-TC-026577.step1.return.json, TD-TC-026577.step2.void-return.json<br>TC-026579 → TD-TC-026579.step1.return.json, TD-TC-026579.step2.void-return.json, TD-TC-026579.step3.totals.json<br>TC-026580 → TD-TC-026580.step1.return.json, TD-TC-026580.step2.totals.json<br>TC-026583 → TD-TC-026583.json<br>TC-026584 → TD-TC-026584.step1.account-verification.json, TD-TC-026584.step2.totals.json<br>TC-026587 → TD-TC-026587.json<br>TC-026588 → TD-TC-026588.step1.account-verification.json, TD-TC-026588.step2.totals.json<br>TC-026591 → TD-TC-026591.json<br>TC-026592 → TD-TC-026592.step1.account-verification.json, TD-TC-026592.step2.totals.json<br>TC-026595 → TD-TC-026595.json<br>TC-026596 → TD-TC-026596.step1.account-verification.json, TD-TC-026596.step2.totals.json<br>TC-026599 → TD-TC-026599.json<br>TC-026600 → TD-TC-026600.step1.account-verification.json, TD-TC-026600.step2.totals.json<br>TC-026602 → TD-TC-026602.json<br>TC-026603 → TD-TC-026603.step1.account-verification.json, TD-TC-026603.step2.totals.json<br>TC-026606 → TD-TC-026606.json<br>TC-026607 → TD-TC-026607.json<br>TC-026608 → TD-TC-026608.json<br>TC-026609 → TD-TC-026609.json<br>TC-026610 → TD-TC-026610.json<br>TC-026611 → TD-TC-026611.json<br>TC-026614 → TD-TC-026614.json<br>TC-026617 → TD-TC-026617.json<br>TC-026620 → TD-TC-026620.json<br>TC-026623 → TD-TC-026623.json<br>TC-026626 → TD-TC-026626.json<br>TC-026628 → TD-TC-026628.json<br>TC-026630 → TD-TC-026630.json<br>TC-026632 → TD-TC-026632.json<br>TC-026634 → TD-TC-026634.json<br>TC-026636 → TD-TC-026636.json<br>TC-026637 → TD-TC-026637.json<br>TC-026638 → TD-TC-026638.json<br>TC-026639 → TD-TC-026639.json<br>TC-026640 → TD-TC-026640.json<br>TC-026647 → TD-TC-026647.json<br>TC-026648 → TD-TC-026648.json<br>TC-026649 → TD-TC-026649.json<br>TC-026650 → TD-TC-026650.json<br>TC-026651 → TD-TC-026651.json<br>TC-026652 → TD-TC-026652.json<br>TC-026653 → TD-TC-026653.json<br>TC-026654 → TD-TC-026654.json<br>TC-026655 → TD-TC-026655.json<br>TC-026656 → TD-TC-026656.json<br>TC-026657 → TD-TC-026657.json<br>TC-026658 → TD-TC-026658.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-026217.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026218** (BR34_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026218.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5569573123230763`**<br>• **Card Discretionary Block Data** = **`32091016680106247110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-026218.json line 10](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026218.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-026340 → TD-TC-026340.json<br>TC-026341 → TD-TC-026341.json<br>TC-026342 → TD-TC-026342.json<br>TC-026343 → TD-TC-026343.json<br>TC-026344 → TD-TC-026344.json<br>TC-026346 → TD-TC-026346.json<br>TC-026347 → TD-TC-026347.json<br>TC-026348 → TD-TC-026348.json<br>TC-026349 → TD-TC-026349.json<br>TC-026354 → TD-TC-026354.json<br>TC-026355 → TD-TC-026355.json<br>TC-026356 → TD-TC-026356.step1.purchase.json, TD-TC-026356.step2.reversal.json<br>TC-026357 → TD-TC-026357.step1.purchase.json, TD-TC-026357.step2.timeout-reversal.json<br>TC-026360 → TD-TC-026360.step1.purchase.json, TD-TC-026360.step2.timeout-reversal.json<br>TC-026361 → TD-TC-026361.step1.purchase.json, TD-TC-026361.step2.timeout-reversal.json<br>TC-026362 → TD-TC-026362.step1.purchase.json, TD-TC-026362.step2.timeout-reversal.json, TD-TC-026362.step3.timeout-reversal.json, TD-TC-026362.step4.timeout-reversal.json<br>TC-026363 → TD-TC-026363.step1.purchase.json, TD-TC-026363.step2.reversal.json, TD-TC-026363.step3.totals.json<br>TC-026364 → TD-TC-026364.step1.purchase.json, TD-TC-026364.step2.totals.json<br>TC-026365 → TD-TC-026365.json<br>TC-026366 → TD-TC-026366.json<br>TC-026369 → TD-TC-026369.json<br>TC-026416 → TD-TC-026416.json<br>TC-026421 → TD-TC-026421.json<br>TC-026422 → TD-TC-026422.step1.moto-purchase.json, TD-TC-026422.step2.moto-reversal.json<br>TC-026423 → TD-TC-026423.step1.moto-purchase.json, TD-TC-026423.step2.timeout-reversal.json<br>TC-026426 → TD-TC-026426.step1.moto-purchase.json, TD-TC-026426.step2.timeout-reversal.json<br>TC-026427 → TD-TC-026427.step1.moto-purchase.json, TD-TC-026427.step2.moto-reversal.json, TD-TC-026427.step3.totals.json<br>TC-026428 → TD-TC-026428.step1.moto-purchase.json, TD-TC-026428.step2.totals.json<br>TC-026483 → TD-TC-026483.json<br>TC-026486 → TD-TC-026486.step1.auth-only.json, TD-TC-026486.step2.completion.json<br>TC-026487 → TD-TC-026487.step1.auth-only.json, TD-TC-026487.step2.completion.json, TD-TC-026487.step3.reversal.json<br>TC-026488 → TD-TC-026488.step1.auth-only.json, TD-TC-026488.step2.completion.json, TD-TC-026488.step3.timeout-reversal.json<br>TC-026489 → TD-TC-026489.step1.auth-only.json, TD-TC-026489.step2.completion.json<br>TC-026490 → TD-TC-026490.step1.auth-only.json, TD-TC-026490.step2.completion.json<br>TC-026491 → TD-TC-026491.step1.auth-only.json, TD-TC-026491.step2.completion.json, TD-TC-026491.step3.totals.json<br>TC-026492 → TD-TC-026492.step1.auth-only.json, TD-TC-026492.step2.totals.json<br>TC-026521 → TD-TC-026521.json<br>TC-026524 → TD-TC-026524.step1.moto-auth-only.json, TD-TC-026524.step2.completion.json<br>TC-026525 → TD-TC-026525.step1.moto-auth-only.json, TD-TC-026525.step2.completion.json, TD-TC-026525.step3.totals.json<br>TC-026526 → TD-TC-026526.step1.moto-auth-only.json, TD-TC-026526.step2.totals.json<br>TC-026566 → TD-TC-026566.json<br>TC-026569 → TD-TC-026569.step1.return.json, TD-TC-026569.step2.void-return.json<br>TC-026571 → TD-TC-026571.step1.return.json, TD-TC-026571.step2.void-return.json, TD-TC-026571.step3.totals.json<br>TC-026572 → TD-TC-026572.step1.return.json, TD-TC-026572.step2.totals.json<br>TC-026599 → TD-TC-026599.json<br>TC-026600 → TD-TC-026600.step1.account-verification.json, TD-TC-026600.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026340** (BR34_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026340.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532573609724937`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`263401`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-026340.json line 27](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026340.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-026244 → TD-TC-026244.step1.purchase.json, TD-TC-026244.step2.totals.json<br>TC-026276 → TD-TC-026276.step1.purchase.json, TD-TC-026276.step2.totals.json<br>TC-026306 → TD-TC-026306.step1.purchase.json, TD-TC-026306.step2.totals.json<br>TC-026336 → TD-TC-026336.step1.purchase.json, TD-TC-026336.step2.totals.json<br>TC-026364 → TD-TC-026364.step1.purchase.json, TD-TC-026364.step2.totals.json<br>TC-026396 → TD-TC-026396.step1.purchase.json, TD-TC-026396.step2.totals.json<br>TC-026413 → TD-TC-026413.step1.moto-purchase.json, TD-TC-026413.step2.totals.json<br>TC-026428 → TD-TC-026428.step1.moto-purchase.json, TD-TC-026428.step2.totals.json<br>TC-026439 → TD-TC-026439.step1.auth-only.json, TD-TC-026439.step2.completion.json, TD-TC-026439.step3.totals.json<br>TC-026440 → TD-TC-026440.step1.auth-only.json, TD-TC-026440.step2.totals.json<br>TC-026452 → TD-TC-026452.step1.auth-only.json, TD-TC-026452.step2.completion.json, TD-TC-026452.step3.totals.json<br>TC-026453 → TD-TC-026453.step1.auth-only.json, TD-TC-026453.step2.totals.json<br>TC-026465 → TD-TC-026465.step1.auth-only.json, TD-TC-026465.step2.completion.json, TD-TC-026465.step3.totals.json<br>TC-026466 → TD-TC-026466.step1.auth-only.json, TD-TC-026466.step2.totals.json<br>TC-026478 → TD-TC-026478.step1.auth-only.json, TD-TC-026478.step2.completion.json, TD-TC-026478.step3.totals.json<br>TC-026479 → TD-TC-026479.step1.auth-only.json, TD-TC-026479.step2.totals.json<br>TC-026491 → TD-TC-026491.step1.auth-only.json, TD-TC-026491.step2.completion.json, TD-TC-026491.step3.totals.json<br>TC-026492 → TD-TC-026492.step1.auth-only.json, TD-TC-026492.step2.totals.json<br>TC-026503 → TD-TC-026503.step1.auth-only.json, TD-TC-026503.step2.completion.json, TD-TC-026503.step3.totals.json<br>TC-026504 → TD-TC-026504.step1.auth-only.json, TD-TC-026504.step2.totals.json<br>TC-026512 → TD-TC-026512.step1.moto-auth-only.json, TD-TC-026512.step2.completion.json, TD-TC-026512.step3.totals.json<br>TC-026513 → TD-TC-026513.step1.moto-auth-only.json, TD-TC-026513.step2.totals.json<br>TC-026525 → TD-TC-026525.step1.moto-auth-only.json, TD-TC-026525.step2.completion.json, TD-TC-026525.step3.totals.json<br>TC-026526 → TD-TC-026526.step1.moto-auth-only.json, TD-TC-026526.step2.totals.json<br>TC-026535 → TD-TC-026535.step1.return.json, TD-TC-026535.step2.void-return.json, TD-TC-026535.step3.totals.json<br>TC-026536 → TD-TC-026536.step1.return.json, TD-TC-026536.step2.totals.json<br>TC-026544 → TD-TC-026544.step1.return.json, TD-TC-026544.step2.void-return.json, TD-TC-026544.step3.totals.json<br>TC-026545 → TD-TC-026545.step1.return.json, TD-TC-026545.step2.totals.json<br>TC-026553 → TD-TC-026553.step1.return.json, TD-TC-026553.step2.void-return.json, TD-TC-026553.step3.totals.json<br>TC-026554 → TD-TC-026554.step1.return.json, TD-TC-026554.step2.totals.json<br>TC-026562 → TD-TC-026562.step1.return.json, TD-TC-026562.step2.void-return.json, TD-TC-026562.step3.totals.json<br>TC-026563 → TD-TC-026563.step1.return.json, TD-TC-026563.step2.totals.json<br>TC-026571 → TD-TC-026571.step1.return.json, TD-TC-026571.step2.void-return.json, TD-TC-026571.step3.totals.json<br>TC-026572 → TD-TC-026572.step1.return.json, TD-TC-026572.step2.totals.json<br>TC-026579 → TD-TC-026579.step1.return.json, TD-TC-026579.step2.void-return.json, TD-TC-026579.step3.totals.json<br>TC-026580 → TD-TC-026580.step1.return.json, TD-TC-026580.step2.totals.json<br>TC-026584 → TD-TC-026584.step1.account-verification.json, TD-TC-026584.step2.totals.json<br>TC-026588 → TD-TC-026588.step1.account-verification.json, TD-TC-026588.step2.totals.json<br>TC-026592 → TD-TC-026592.step1.account-verification.json, TD-TC-026592.step2.totals.json<br>TC-026596 → TD-TC-026596.step1.account-verification.json, TD-TC-026596.step2.totals.json<br>TC-026600 → TD-TC-026600.step1.account-verification.json, TD-TC-026600.step2.totals.json<br>TC-026603 → TD-TC-026603.step1.account-verification.json, TD-TC-026603.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026244** (BR34_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-026244.step1.purchase.json`, `TD-TC-026244.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026244.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5563880279134475`**<br>• **Card Discretionary Block Data** = **`30091010261924919410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262441`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026244.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ACLLEVOG`**<br>• **Software Version** = **`Z5N6B7JZ`**<br>• **Firmware Version** = **`15R9AQ4V`**<br>• **Sequence Number** = **`262442`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-026244.step2.totals.json line 20](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026244.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-026248 → TD-TC-026248.json<br>TC-026648 → TD-TC-026648.json<br>TC-026654 → TD-TC-026654.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026248** (BR34_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-026248.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5560915594721516`**<br>• **Card Discretionary Block Data** = **`2911`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262481`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-026248.json line 23](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_data/TD-TC-026248.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-026236 → TD-TC-026236.step1.purchase.json, TD-TC-026236.step2.reversal.json<br>TC-026237 → TD-TC-026237.step1.purchase.json, TD-TC-026237.step2.timeout-reversal.json<br>TC-026238 → TD-TC-026238.step1.purchase.json, TD-TC-026238.step2.timeout-reversal.json, TD-TC-026238.step3.timeout-reversal.json<br>TC-026240 → TD-TC-026240.step1.purchase.json, TD-TC-026240.step2.timeout-reversal.json<br>TC-026241 → TD-TC-026241.step1.purchase.json, TD-TC-026241.step2.timeout-reversal.json<br>TC-026242 → TD-TC-026242.step1.purchase.json, TD-TC-026242.step2.timeout-reversal.json, TD-TC-026242.step3.timeout-reversal.json, TD-TC-026242.step4.timeout-reversal.json<br>TC-026243 → TD-TC-026243.step1.purchase.json, TD-TC-026243.step2.reversal.json, TD-TC-026243.step3.totals.json<br>TC-026248 → TD-TC-026248.json<br>TC-026268 → TD-TC-026268.step1.purchase.json, TD-TC-026268.step2.reversal.json<br>TC-026269 → TD-TC-026269.step1.purchase.json, TD-TC-026269.step2.timeout-reversal.json<br>TC-026270 → TD-TC-026270.step1.purchase.json, TD-TC-026270.step2.timeout-reversal.json, TD-TC-026270.step3.timeout-reversal.json<br>TC-026272 → TD-TC-026272.step1.purchase.json, TD-TC-026272.step2.timeout-reversal.json<br>TC-026273 → TD-TC-026273.step1.purchase.json, TD-TC-026273.step2.timeout-reversal.json<br>TC-026274 → TD-TC-026274.step1.purchase.json, TD-TC-026274.step2.timeout-reversal.json, TD-TC-026274.step3.timeout-reversal.json, TD-TC-026274.step4.timeout-reversal.json<br>TC-026275 → TD-TC-026275.step1.purchase.json, TD-TC-026275.step2.reversal.json, TD-TC-026275.step3.totals.json<br>TC-026298 → TD-TC-026298.step1.purchase.json, TD-TC-026298.step2.reversal.json<br>TC-026299 → TD-TC-026299.step1.purchase.json, TD-TC-026299.step2.timeout-reversal.json<br>TC-026300 → TD-TC-026300.step1.purchase.json, TD-TC-026300.step2.timeout-reversal.json, TD-TC-026300.step3.timeout-reversal.json<br>TC-026302 → TD-TC-026302.step1.purchase.json, TD-TC-026302.step2.timeout-reversal.json<br>TC-026303 → TD-TC-026303.step1.purchase.json, TD-TC-026303.step2.timeout-reversal.json<br>TC-026304 → TD-TC-026304.step1.purchase.json, TD-TC-026304.step2.timeout-reversal.json, TD-TC-026304.step3.timeout-reversal.json, TD-TC-026304.step4.timeout-reversal.json<br>TC-026305 → TD-TC-026305.step1.purchase.json, TD-TC-026305.step2.reversal.json, TD-TC-026305.step3.totals.json<br>TC-026328 → TD-TC-026328.step1.purchase.json, TD-TC-026328.step2.reversal.json<br>TC-026329 → TD-TC-026329.step1.purchase.json, TD-TC-026329.step2.timeout-reversal.json<br>TC-026330 → TD-TC-026330.step1.purchase.json, TD-TC-026330.step2.timeout-reversal.json, TD-TC-026330.step3.timeout-reversal.json<br>TC-026332 → TD-TC-026332.step1.purchase.json, TD-TC-026332.step2.timeout-reversal.json<br>TC-026333 → TD-TC-026333.step1.purchase.json, TD-TC-026333.step2.timeout-reversal.json<br>TC-026334 → TD-TC-026334.step1.purchase.json, TD-TC-026334.step2.timeout-reversal.json, TD-TC-026334.step3.timeout-reversal.json, TD-TC-026334.step4.timeout-reversal.json<br>TC-026335 → TD-TC-026335.step1.purchase.json, TD-TC-026335.step2.reversal.json, TD-TC-026335.step3.totals.json<br>TC-026356 → TD-TC-026356.step1.purchase.json, TD-TC-026356.step2.reversal.json<br>TC-026357 → TD-TC-026357.step1.purchase.json, TD-TC-026357.step2.timeout-reversal.json<br>TC-026358 → TD-TC-026358.step1.purchase.json, TD-TC-026358.step2.timeout-reversal.json, TD-TC-026358.step3.timeout-reversal.json<br>TC-026360 → TD-TC-026360.step1.purchase.json, TD-TC-026360.step2.timeout-reversal.json<br>TC-026361 → TD-TC-026361.step1.purchase.json, TD-TC-026361.step2.timeout-reversal.json<br>TC-026362 → TD-TC-026362.step1.purchase.json, TD-TC-026362.step2.timeout-reversal.json, TD-TC-026362.step3.timeout-reversal.json, TD-TC-026362.step4.timeout-reversal.json<br>TC-026363 → TD-TC-026363.step1.purchase.json, TD-TC-026363.step2.reversal.json, TD-TC-026363.step3.totals.json<br>TC-026388 → TD-TC-026388.step1.purchase.json, TD-TC-026388.step2.reversal.json<br>TC-026389 → TD-TC-026389.step1.purchase.json, TD-TC-026389.step2.timeout-reversal.json<br>TC-026390 → TD-TC-026390.step1.purchase.json, TD-TC-026390.step2.timeout-reversal.json, TD-TC-026390.step3.timeout-reversal.json<br>TC-026392 → TD-TC-026392.step1.purchase.json, TD-TC-026392.step2.timeout-reversal.json<br>TC-026393 → TD-TC-026393.step1.purchase.json, TD-TC-026393.step2.timeout-reversal.json<br>TC-026394 → TD-TC-026394.step1.purchase.json, TD-TC-026394.step2.timeout-reversal.json, TD-TC-026394.step3.timeout-reversal.json, TD-TC-026394.step4.timeout-reversal.json<br>TC-026395 → TD-TC-026395.step1.purchase.json, TD-TC-026395.step2.reversal.json, TD-TC-026395.step3.totals.json<br>TC-026400 → TD-TC-026400.step1.moto-purchase.json, TD-TC-026400.step2.moto-reversal.json<br>TC-026407 → TD-TC-026407.step1.moto-purchase.json, TD-TC-026407.step2.moto-reversal.json<br>TC-026408 → TD-TC-026408.step1.moto-purchase.json, TD-TC-026408.step2.timeout-reversal.json<br>TC-026409 → TD-TC-026409.step1.moto-purchase.json, TD-TC-026409.step2.moto-reversal.json, TD-TC-026409.step3.moto-reversal.json<br>TC-026410 → TD-TC-026410.step1.moto-purchase.json, TD-TC-026410.step2.timeout-reversal.json, TD-TC-026410.step3.timeout-reversal.json<br>TC-026411 → TD-TC-026411.step1.moto-purchase.json, TD-TC-026411.step2.timeout-reversal.json<br>TC-026412 → TD-TC-026412.step1.moto-purchase.json, TD-TC-026412.step2.moto-reversal.json, TD-TC-026412.step3.totals.json<br>TC-026422 → TD-TC-026422.step1.moto-purchase.json, TD-TC-026422.step2.moto-reversal.json<br>TC-026423 → TD-TC-026423.step1.moto-purchase.json, TD-TC-026423.step2.timeout-reversal.json<br>TC-026424 → TD-TC-026424.step1.moto-purchase.json, TD-TC-026424.step2.moto-reversal.json, TD-TC-026424.step3.moto-reversal.json<br>TC-026425 → TD-TC-026425.step1.moto-purchase.json, TD-TC-026425.step2.timeout-reversal.json, TD-TC-026425.step3.timeout-reversal.json<br>TC-026426 → TD-TC-026426.step1.moto-purchase.json, TD-TC-026426.step2.timeout-reversal.json<br>TC-026427 → TD-TC-026427.step1.moto-purchase.json, TD-TC-026427.step2.moto-reversal.json, TD-TC-026427.step3.totals.json<br>TC-026435 → TD-TC-026435.step1.auth-only.json, TD-TC-026435.step2.completion.json, TD-TC-026435.step3.reversal.json<br>TC-026436 → TD-TC-026436.step1.auth-only.json, TD-TC-026436.step2.completion.json, TD-TC-026436.step3.timeout-reversal.json<br>TC-026448 → TD-TC-026448.step1.auth-only.json, TD-TC-026448.step2.completion.json, TD-TC-026448.step3.reversal.json<br>TC-026449 → TD-TC-026449.step1.auth-only.json, TD-TC-026449.step2.completion.json, TD-TC-026449.step3.timeout-reversal.json<br>TC-026461 → TD-TC-026461.step1.auth-only.json, TD-TC-026461.step2.completion.json, TD-TC-026461.step3.reversal.json<br>TC-026462 → TD-TC-026462.step1.auth-only.json, TD-TC-026462.step2.completion.json, TD-TC-026462.step3.timeout-reversal.json<br>TC-026474 → TD-TC-026474.step1.auth-only.json, TD-TC-026474.step2.completion.json, TD-TC-026474.step3.reversal.json<br>TC-026475 → TD-TC-026475.step1.auth-only.json, TD-TC-026475.step2.completion.json, TD-TC-026475.step3.timeout-reversal.json<br>TC-026487 → TD-TC-026487.step1.auth-only.json, TD-TC-026487.step2.completion.json, TD-TC-026487.step3.reversal.json<br>TC-026488 → TD-TC-026488.step1.auth-only.json, TD-TC-026488.step2.completion.json, TD-TC-026488.step3.timeout-reversal.json<br>TC-026499 → TD-TC-026499.step1.auth-only.json, TD-TC-026499.step2.completion.json, TD-TC-026499.step3.reversal.json<br>TC-026500 → TD-TC-026500.step1.auth-only.json, TD-TC-026500.step2.completion.json, TD-TC-026500.step3.timeout-reversal.json<br>TC-026529 → TD-TC-026529.step1.return.json, TD-TC-026529.step2.void-return.json<br>TC-026530 → TD-TC-026530.json<br>TC-026531 → TD-TC-026531.step1.return.json, TD-TC-026531.step2.void-return.json<br>TC-026532 → TD-TC-026532.step1.return.json, TD-TC-026532.step2.void-return.json<br>TC-026533 → TD-TC-026533.step1.return.json, TD-TC-026533.step2.void-return.json<br>TC-026534 → TD-TC-026534.step1.return.json, TD-TC-026534.step2.void-return.json, TD-TC-026534.step3.void-return.json<br>TC-026535 → TD-TC-026535.step1.return.json, TD-TC-026535.step2.void-return.json, TD-TC-026535.step3.totals.json<br>TC-026536 → TD-TC-026536.step1.return.json, TD-TC-026536.step2.totals.json<br>TC-026539 → TD-TC-026539.json<br>TC-026540 → TD-TC-026540.step1.return.json, TD-TC-026540.step2.void-return.json<br>TC-026541 → TD-TC-026541.step1.return.json, TD-TC-026541.step2.void-return.json<br>TC-026542 → TD-TC-026542.step1.return.json, TD-TC-026542.step2.void-return.json<br>TC-026543 → TD-TC-026543.step1.return.json, TD-TC-026543.step2.void-return.json, TD-TC-026543.step3.void-return.json<br>TC-026544 → TD-TC-026544.step1.return.json, TD-TC-026544.step2.void-return.json, TD-TC-026544.step3.totals.json<br>TC-026545 → TD-TC-026545.step1.return.json, TD-TC-026545.step2.totals.json<br>TC-026548 → TD-TC-026548.json<br>TC-026549 → TD-TC-026549.step1.return.json, TD-TC-026549.step2.void-return.json<br>TC-026550 → TD-TC-026550.step1.return.json, TD-TC-026550.step2.void-return.json<br>TC-026551 → TD-TC-026551.step1.return.json, TD-TC-026551.step2.void-return.json<br>TC-026552 → TD-TC-026552.step1.return.json, TD-TC-026552.step2.void-return.json, TD-TC-026552.step3.void-return.json<br>TC-026553 → TD-TC-026553.step1.return.json, TD-TC-026553.step2.void-return.json, TD-TC-026553.step3.totals.json<br>TC-026554 → TD-TC-026554.step1.return.json, TD-TC-026554.step2.totals.json<br>TC-026557 → TD-TC-026557.json<br>TC-026558 → TD-TC-026558.step1.return.json, TD-TC-026558.step2.void-return.json<br>TC-026559 → TD-TC-026559.step1.return.json, TD-TC-026559.step2.void-return.json<br>TC-026560 → TD-TC-026560.step1.return.json, TD-TC-026560.step2.void-return.json<br>TC-026561 → TD-TC-026561.step1.return.json, TD-TC-026561.step2.void-return.json, TD-TC-026561.step3.void-return.json<br>TC-026562 → TD-TC-026562.step1.return.json, TD-TC-026562.step2.void-return.json, TD-TC-026562.step3.totals.json<br>TC-026563 → TD-TC-026563.step1.return.json, TD-TC-026563.step2.totals.json<br>TC-026566 → TD-TC-026566.json<br>TC-026567 → TD-TC-026567.step1.return.json, TD-TC-026567.step2.void-return.json<br>TC-026568 → TD-TC-026568.step1.return.json, TD-TC-026568.step2.void-return.json<br>TC-026569 → TD-TC-026569.step1.return.json, TD-TC-026569.step2.void-return.json<br>TC-026570 → TD-TC-026570.step1.return.json, TD-TC-026570.step2.void-return.json, TD-TC-026570.step3.void-return.json<br>TC-026571 → TD-TC-026571.step1.return.json, TD-TC-026571.step2.void-return.json, TD-TC-026571.step3.totals.json<br>TC-026572 → TD-TC-026572.step1.return.json, TD-TC-026572.step2.totals.json<br>TC-026574 → TD-TC-026574.json<br>TC-026575 → TD-TC-026575.step1.return.json, TD-TC-026575.step2.void-return.json<br>TC-026576 → TD-TC-026576.step1.return.json, TD-TC-026576.step2.void-return.json<br>TC-026577 → TD-TC-026577.step1.return.json, TD-TC-026577.step2.void-return.json<br>TC-026578 → TD-TC-026578.step1.return.json, TD-TC-026578.step2.void-return.json, TD-TC-026578.step3.void-return.json<br>TC-026579 → TD-TC-026579.step1.return.json, TD-TC-026579.step2.void-return.json, TD-TC-026579.step3.totals.json<br>TC-026580 → TD-TC-026580.step1.return.json, TD-TC-026580.step2.totals.json<br>TC-026583 → TD-TC-026583.json<br>TC-026584 → TD-TC-026584.step1.account-verification.json, TD-TC-026584.step2.totals.json<br>TC-026587 → TD-TC-026587.json<br>TC-026588 → TD-TC-026588.step1.account-verification.json, TD-TC-026588.step2.totals.json<br>TC-026591 → TD-TC-026591.json<br>TC-026592 → TD-TC-026592.step1.account-verification.json, TD-TC-026592.step2.totals.json<br>TC-026595 → TD-TC-026595.json<br>TC-026596 → TD-TC-026596.step1.account-verification.json, TD-TC-026596.step2.totals.json<br>TC-026599 → TD-TC-026599.json<br>TC-026600 → TD-TC-026600.step1.account-verification.json, TD-TC-026600.step2.totals.json<br>TC-026602 → TD-TC-026602.json<br>TC-026603 → TD-TC-026603.step1.account-verification.json, TD-TC-026603.step2.totals.json<br>TC-026612 → TD-TC-026612.step1.purchase.json, TD-TC-026612.step2.reversal.json, TD-TC-026612.step3.reversal.json<br>TC-026615 → TD-TC-026615.step1.purchase.json, TD-TC-026615.step2.reversal.json, TD-TC-026615.step3.reversal.json<br>TC-026618 → TD-TC-026618.step1.purchase.json, TD-TC-026618.step2.reversal.json, TD-TC-026618.step3.reversal.json<br>TC-026621 → TD-TC-026621.step1.purchase.json, TD-TC-026621.step2.reversal.json, TD-TC-026621.step3.reversal.json<br>TC-026624 → TD-TC-026624.step1.purchase.json, TD-TC-026624.step2.reversal.json, TD-TC-026624.step3.reversal.json<br>TC-026636 → TD-TC-026636.json<br>TC-026637 → TD-TC-026637.json<br>TC-026638 → TD-TC-026638.json<br>TC-026639 → TD-TC-026639.json<br>TC-026640 → TD-TC-026640.json<br>TC-026648 → TD-TC-026648.json<br>TC-026654 → TD-TC-026654.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-026217.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026236** (BR34_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-026236.step1.purchase.json`, `TD-TC-026236.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-026236.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5567604128644195`**<br>• **Card Discretionary Block Data** = **`27011015672451601210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262361`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-026236.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5567604128644195`**<br>• **Card Discretionary Block Data** = **`2701`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262361`**<br>• **Approval Number** = **`K1KURV`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-026218 → TD-TC-026218.json<br>TC-026224 → TD-TC-026224.json<br>TC-026232 → TD-TC-026232.json<br>TC-026250 → TD-TC-026250.json<br>TC-026256 → TD-TC-026256.json<br>TC-026264 → TD-TC-026264.json<br>TC-026280 → TD-TC-026280.json<br>TC-026286 → TD-TC-026286.json<br>TC-026294 → TD-TC-026294.json<br>TC-026310 → TD-TC-026310.json<br>TC-026316 → TD-TC-026316.json<br>TC-026324 → TD-TC-026324.json<br>TC-026340 → TD-TC-026340.json<br>TC-026346 → TD-TC-026346.json<br>TC-026354 → TD-TC-026354.json<br>TC-026370 → TD-TC-026370.json<br>TC-026376 → TD-TC-026376.json<br>TC-026384 → TD-TC-026384.json<br>TC-026641 → TD-TC-026641.json<br>TC-026642 → TD-TC-026642.json<br>TC-026643 → TD-TC-026643.json<br>TC-026644 → TD-TC-026644.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026218** (BR34_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026218.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569573123230763`**<br>• **Card Discretionary Block Data** = **`32091016680106247110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`262181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/eca_telecheck_debit_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-026340`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A3 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `8d76be05`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026340** (BR34_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026340.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A3 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-026341`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026340: Worklist main A3 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `e9b98b0a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026341** (BR34_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026341.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026340: Worklist main A3 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-026342`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026340: Worklist main A3 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `3dfbb5b7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026342** (BR34_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026342.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026340: Worklist main A3 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-026340`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A4 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `9d514256`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026340** (BR34_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026340.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-026341`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026340: Worklist main A4 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `4d6f1e28`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026341** (BR34_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-026341.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026340: Worklist main A4 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-026342`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-026340: Worklist main A4 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `ac405e4d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026342** (BR34_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 012 Market-Specific Data Indicator Information<br>**File:** `TD-TC-026342.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-026340: Worklist main A4 (30-11): opened TD-TC-026340/341/342 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-026228`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-026228 steps 1-2 and `code E-2b` (compendium p.274): the Credit code the validator expects does not fit a proprietary program, but 050 is the Valero proprietary code and Appendix E names no ECA/TeleCheck debit proprietary code - BUYPASS to confirm the card type<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `4de10780`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026228** (BR34_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-026228.step1.purchase.json`, `TD-TC-026228.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0050 / 8050 (card type 050 = Valero Energy Corporation Proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-026228 steps 1-2 and `code E-2b` (compendium p.274): the Credit code the validator expects does not fit a proprietary program, but 050 is the Valero proprietary code and Appendix E names no ECA/TeleCheck debit proprietary code - BUYPASS to confirm the card type ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-026217`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened TD-TC-026217 steps 1-2 and `code E-2b` (compendium p.274): Credit does not fit a proprietary program, but 050 is the Valero proprietary code and Appendix E names no ECA/TeleCheck debit proprietary code - BUYPASS to confirm the card type<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `58e7a4fa`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026217** (BR34_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-026217.step1.purchase.json`, `TD-TC-026217.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0050 / 8050 (card type 050 = Valero Energy Corporation Proprietary)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-026217 steps 1-2 and `code E-2b` (compendium p.274): Credit does not fit a proprietary program, but 050 is the Valero proprietary code and Appendix E names no ECA/TeleCheck debit proprietary code - BUYPASS to confirm the card type ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-026509`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened TD-TC-026509 steps 1-2: step 1 TT B Mail/Phone Auth Only, step 2 TT 6 with Approval Number; the test case itself raises an SME question that the spec does not state this completion code (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `91989b2c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026509** (BR34_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-026509.step1.moto-auth-only.json`, `TD-TC-026509.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Prompt Code Transaction Type`<br><br>**Step 2: What the test data sends / setup.** `6 (completion of Mail/Phone Auth Only, TT B)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-026509 steps 1-2: step 1 TT B Mail/Phone Auth Only, step 2 TT 6 with Approval Number; the test case itself raises an SME question that the spec does not state this completion code (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-026217`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-026217 and its test data (Purchase then Purchase Reversal with Table 029); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `33d34d1d`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026217** (BR34_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-026217.step1.purchase.json`, `TD-TC-026217.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-026217 and its test data (Purchase then Purchase Reversal with Table 029); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-026340`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-026340.json (Table 005 = 101, T032 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent)<br><br>**Action:** BUYPASS to confirm expiry format for stored credentials<br><br>**Recorded review:** `e501306a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026340** (BR34_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-026340.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0132` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-026340.json (Table 005 = 101, T032 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-026439`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened TD-TC-026439.step3.totals.json; CODE-RULE-053 only says the grand total excludes AO, it does not say whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `7a74f30f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026439** (BR34_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-026439.step1.auth-only.json`, `TD-TC-026439.step2.completion.json`, `TD-TC-026439.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only PR bucket after Auth Only + Purchase/Capture` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-026439.step3.totals.json; CODE-RULE-053 only says the grand total excludes AO, it does not say whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-026536`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened TD-TC-026536 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign of a negative net<br><br>**Recorded review:** `e28ba5c2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026536** (BR34_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-026536.step1.return.json`, `TD-TC-026536.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `PR count 00001, amount 00000000, grand total 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-026536 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign of a negative net

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-026231 → TD-TC-026231.step1.purchase.json, TD-TC-026231.step2.timeout-reversal.json<br>TC-026261 → TD-TC-026261.step1.purchase.json, TD-TC-026261.step2.reversal.json<br>TC-026263 → TD-TC-026263.step1.purchase.json, TD-TC-026263.step2.timeout-reversal.json<br>TC-026291 → TD-TC-026291.step1.purchase.json, TD-TC-026291.step2.reversal.json<br>TC-026293 → TD-TC-026293.step1.purchase.json, TD-TC-026293.step2.timeout-reversal.json<br>TC-026321 → TD-TC-026321.step1.purchase.json, TD-TC-026321.step2.reversal.json<br>TC-026323 → TD-TC-026323.step1.purchase.json, TD-TC-026323.step2.timeout-reversal.json<br>TC-026351 → TD-TC-026351.step1.purchase.json, TD-TC-026351.step2.reversal.json<br>TC-026353 → TD-TC-026353.step1.purchase.json, TD-TC-026353.step2.timeout-reversal.json<br>TC-026381 → TD-TC-026381.step1.purchase.json, TD-TC-026381.step2.reversal.json<br>TC-026383 → TD-TC-026383.step1.purchase.json, TD-TC-026383.step2.timeout-reversal.json<br>TC-026403 → TD-TC-026403.step1.moto-purchase.json, TD-TC-026403.step2.moto-reversal.json<br>TC-026405 → TD-TC-026405.step1.moto-purchase.json, TD-TC-026405.step2.timeout-reversal.json<br>TC-026418 → TD-TC-026418.step1.moto-purchase.json, TD-TC-026418.step2.moto-reversal.json<br>TC-026420 → TD-TC-026420.step1.moto-purchase.json, TD-TC-026420.step2.timeout-reversal.json<br>TC-026433 → TD-TC-026433.step1.auth-only.json, TD-TC-026433.step2.completion.json<br>TC-026446 → TD-TC-026446.step1.auth-only.json, TD-TC-026446.step2.completion.json<br>TC-026459 → TD-TC-026459.step1.auth-only.json, TD-TC-026459.step2.completion.json<br>TC-026472 → TD-TC-026472.step1.auth-only.json, TD-TC-026472.step2.completion.json<br>TC-026485 → TD-TC-026485.step1.auth-only.json, TD-TC-026485.step2.completion.json<br>TC-026497 → TD-TC-026497.step1.auth-only.json, TD-TC-026497.step2.completion.json<br>TC-026510 → TD-TC-026510.step1.moto-auth-only.json, TD-TC-026510.step2.completion.json<br>TC-026523 → TD-TC-026523.step1.moto-auth-only.json, TD-TC-026523.step2.completion.json<br>TC-026532 → TD-TC-026532.step1.return.json, TD-TC-026532.step2.void-return.json<br>TC-026541 → TD-TC-026541.step1.return.json, TD-TC-026541.step2.void-return.json<br>TC-026550 → TD-TC-026550.step1.return.json, TD-TC-026550.step2.void-return.json<br>TC-026559 → TD-TC-026559.step1.return.json, TD-TC-026559.step2.void-return.json<br>TC-026568 → TD-TC-026568.step1.return.json, TD-TC-026568.step2.void-return.json<br>TC-026576 → TD-TC-026576.step1.return.json, TD-TC-026576.step2.void-return.json<br>TC-026642 → TD-TC-026642.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026231** (BR34_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-026231.step1.purchase.json`, `TD-TC-026231.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-026231.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-026229`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened TD-TC-026229 steps 1-2: the 'different terminal' of the reversal is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br><br>**Conclusion:** second real terminal (environment value)<br><br>**Recorded review:** `f834b769`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/eca_telecheck_debit_proprietary/ECA_TeleCheck_Debit_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-026229** (BR34_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 ECA/TeleCheck Debit Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-026229.step1.purchase.json`, `TD-TC-026229.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-026229 steps 1-2: the 'different terminal' of the reversal is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal (environment value)

</td>
</tr>
</tbody>
</table>
