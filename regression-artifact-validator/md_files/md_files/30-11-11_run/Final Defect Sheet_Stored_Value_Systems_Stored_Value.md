# Run Set 30-11-2026: Defect Sheet (Stored Value Systems Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-43848ed3ac`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `stored_value_systems_stored_value:main:20261201-155609-206782` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 541 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md>)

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
<tr>
<td align="left" valign="top">

30-31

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (15 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-29

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

30-31

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 7 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `stored_value_systems_stored_value@20261201-155609-206782`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-043156 → TD-TC-043156.step1.purchase.json, TD-TC-043156.step2.reversal.json<br>TC-043157 → TD-TC-043157.step1.purchase.json, TD-TC-043157.step2.reversal.json<br>TC-043158 → TD-TC-043158.step1.purchase.json, TD-TC-043158.step2.timeout-reversal.json<br>TC-043159 → TD-TC-043159.step1.purchase.json, TD-TC-043159.step2.timeout-reversal.json<br>TC-043161 → TD-TC-043161.step1.purchase.json, TD-TC-043161.step2.reversal.json<br>TC-043162 → TD-TC-043162.step1.purchase.json, TD-TC-043162.step2.timeout-reversal.json<br>TC-043163 → TD-TC-043163.step1.purchase.json, TD-TC-043163.step2.timeout-reversal.json, TD-TC-043163.step3.timeout-reversal.json<br>TC-043164 → TD-TC-043164.step1.purchase.json, TD-TC-043164.step2.timeout-reversal.json<br>TC-043165 → TD-TC-043165.step1.purchase.json, TD-TC-043165.step2.timeout-reversal.json<br>TC-043166 → TD-TC-043166.step1.purchase.json, TD-TC-043166.step2.timeout-reversal.json<br>TC-043167 → TD-TC-043167.step1.purchase.json, TD-TC-043167.step2.timeout-reversal.json, TD-TC-043167.step3.timeout-reversal.json, TD-TC-043167.step4.timeout-reversal.json<br>TC-043168 → TD-TC-043168.step1.purchase.json, TD-TC-043168.step2.reversal.json, TD-TC-043168.step3.totals.json<br>TC-043172 → TD-TC-043172.step1.purchase.json, TD-TC-043172.step2.reversal.json<br>TC-043173 → TD-TC-043173.step1.purchase.json, TD-TC-043173.step2.reversal.json<br>TC-043174 → TD-TC-043174.step1.purchase.json, TD-TC-043174.step2.timeout-reversal.json<br>TC-043175 → TD-TC-043175.step1.purchase.json, TD-TC-043175.step2.timeout-reversal.json<br>TC-043177 → TD-TC-043177.step1.purchase.json, TD-TC-043177.step2.reversal.json<br>TC-043178 → TD-TC-043178.step1.purchase.json, TD-TC-043178.step2.timeout-reversal.json<br>TC-043179 → TD-TC-043179.step1.purchase.json, TD-TC-043179.step2.timeout-reversal.json, TD-TC-043179.step3.timeout-reversal.json<br>TC-043180 → TD-TC-043180.step1.purchase.json, TD-TC-043180.step2.timeout-reversal.json<br>TC-043181 → TD-TC-043181.step1.purchase.json, TD-TC-043181.step2.timeout-reversal.json<br>TC-043182 → TD-TC-043182.step1.purchase.json, TD-TC-043182.step2.timeout-reversal.json<br>TC-043183 → TD-TC-043183.step1.purchase.json, TD-TC-043183.step2.timeout-reversal.json, TD-TC-043183.step3.timeout-reversal.json, TD-TC-043183.step4.timeout-reversal.json<br>TC-043184 → TD-TC-043184.step1.purchase.json, TD-TC-043184.step2.reversal.json, TD-TC-043184.step3.totals.json<br>TC-043188 → TD-TC-043188.step1.purchase.json, TD-TC-043188.step2.reversal.json<br>TC-043189 → TD-TC-043189.step1.purchase.json, TD-TC-043189.step2.reversal.json<br>TC-043190 → TD-TC-043190.step1.purchase.json, TD-TC-043190.step2.timeout-reversal.json<br>TC-043191 → TD-TC-043191.step1.purchase.json, TD-TC-043191.step2.timeout-reversal.json<br>TC-043193 → TD-TC-043193.step1.purchase.json, TD-TC-043193.step2.reversal.json<br>TC-043194 → TD-TC-043194.step1.purchase.json, TD-TC-043194.step2.timeout-reversal.json<br>TC-043195 → TD-TC-043195.step1.purchase.json, TD-TC-043195.step2.timeout-reversal.json, TD-TC-043195.step3.timeout-reversal.json<br>TC-043196 → TD-TC-043196.step1.purchase.json, TD-TC-043196.step2.timeout-reversal.json<br>TC-043197 → TD-TC-043197.step1.purchase.json, TD-TC-043197.step2.timeout-reversal.json<br>TC-043198 → TD-TC-043198.step1.purchase.json, TD-TC-043198.step2.timeout-reversal.json<br>TC-043199 → TD-TC-043199.step1.purchase.json, TD-TC-043199.step2.timeout-reversal.json, TD-TC-043199.step3.timeout-reversal.json, TD-TC-043199.step4.timeout-reversal.json<br>TC-043200 → TD-TC-043200.step1.purchase.json, TD-TC-043200.step2.reversal.json, TD-TC-043200.step3.totals.json<br>TC-043380 → TD-TC-043380.step1.auth-only.json, TD-TC-043380.step2.cancellation.json<br>TC-043381 → TD-TC-043381.step1.auth-only.json, TD-TC-043381.step2.cancellation.json<br>TC-043386 → TD-TC-043386.step1.auth-only.json, TD-TC-043386.step2.cancellation.json<br>TC-043388 → TD-TC-043388.step1.auth-only.json, TD-TC-043388.step2.completion.json, TD-TC-043388.step3.reversal.json<br>TC-043389 → TD-TC-043389.step1.auth-only.json, TD-TC-043389.step2.completion.json, TD-TC-043389.step3.timeout-reversal.json<br>TC-043392 → TD-TC-043392.step1.auth-only.json, TD-TC-043392.step2.cancellation.json, TD-TC-043392.step3.cancellation.json<br>TC-043393 → TD-TC-043393.step1.auth-only.json, TD-TC-043393.step2.cancellation.json, TD-TC-043393.step3.totals.json<br>TC-043413 → TD-TC-043413.step1.auth-only.json, TD-TC-043413.step2.cancellation.json<br>TC-043414 → TD-TC-043414.step1.auth-only.json, TD-TC-043414.step2.cancellation.json<br>TC-043419 → TD-TC-043419.step1.auth-only.json, TD-TC-043419.step2.cancellation.json<br>TC-043421 → TD-TC-043421.step1.auth-only.json, TD-TC-043421.step2.completion.json, TD-TC-043421.step3.reversal.json<br>TC-043422 → TD-TC-043422.step1.auth-only.json, TD-TC-043422.step2.completion.json, TD-TC-043422.step3.timeout-reversal.json<br>TC-043425 → TD-TC-043425.step1.auth-only.json, TD-TC-043425.step2.cancellation.json, TD-TC-043425.step3.cancellation.json<br>TC-043426 → TD-TC-043426.step1.auth-only.json, TD-TC-043426.step2.cancellation.json, TD-TC-043426.step3.totals.json<br>TC-043446 → TD-TC-043446.step1.auth-only.json, TD-TC-043446.step2.cancellation.json<br>TC-043447 → TD-TC-043447.step1.auth-only.json, TD-TC-043447.step2.cancellation.json<br>TC-043451 → TD-TC-043451.step1.auth-only.json, TD-TC-043451.step2.cancellation.json<br>TC-043453 → TD-TC-043453.step1.auth-only.json, TD-TC-043453.step2.completion.json, TD-TC-043453.step3.reversal.json<br>TC-043454 → TD-TC-043454.step1.auth-only.json, TD-TC-043454.step2.completion.json, TD-TC-043454.step3.timeout-reversal.json<br>TC-043457 → TD-TC-043457.step1.auth-only.json, TD-TC-043457.step2.cancellation.json, TD-TC-043457.step3.cancellation.json<br>TC-043458 → TD-TC-043458.step1.auth-only.json, TD-TC-043458.step2.cancellation.json, TD-TC-043458.step3.totals.json<br>TC-043676 → TD-TC-043676.step1.purchase.json, TD-TC-043676.step2.reversal.json, TD-TC-043676.step3.reversal.json<br>TC-043678 → TD-TC-043678.step1.purchase.json, TD-TC-043678.step2.reversal.json, TD-TC-043678.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-043156.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0532' (May 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3205'; the file repeats '0532', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3205 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043156** (BR77_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-043156.step1.purchase.json`, `TD-TC-043156.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043156.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5532532574776025`**<br>• **Card Discretionary Block Data** = **`0532`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`431561`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-043156.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5532532574776025`**<br>• **Card Discretionary Block Data** = **`0532`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`MBFY6V`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-043156.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0532' (May 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3205'; the file repeats '0532', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0532` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3205` - the expiry as YYMM (the original's MMYY `0532` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3205 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-043156.step2.reversal.json line 15](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043156.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-043101 → TD-TC-043101.step1.purchase.json, TD-TC-043101.step2.reversal.json, TD-TC-043101.step3.totals.json<br>TC-043102 → TD-TC-043102.step1.purchase.json, TD-TC-043102.step2.totals.json<br>TC-043118 → TD-TC-043118.step1.purchase.json, TD-TC-043118.step2.reversal.json, TD-TC-043118.step3.totals.json<br>TC-043119 → TD-TC-043119.step1.purchase.json, TD-TC-043119.step2.totals.json<br>TC-043136 → TD-TC-043136.step1.purchase.json, TD-TC-043136.step2.reversal.json, TD-TC-043136.step3.totals.json<br>TC-043137 → TD-TC-043137.step1.purchase.json, TD-TC-043137.step2.totals.json<br>TC-043152 → TD-TC-043152.step1.purchase.json, TD-TC-043152.step2.reversal.json, TD-TC-043152.step3.totals.json<br>TC-043153 → TD-TC-043153.step1.purchase.json, TD-TC-043153.step2.totals.json<br>TC-043168 → TD-TC-043168.step1.purchase.json, TD-TC-043168.step2.reversal.json, TD-TC-043168.step3.totals.json<br>TC-043169 → TD-TC-043169.step1.purchase.json, TD-TC-043169.step2.totals.json<br>TC-043184 → TD-TC-043184.step1.purchase.json, TD-TC-043184.step2.reversal.json, TD-TC-043184.step3.totals.json<br>TC-043185 → TD-TC-043185.step1.purchase.json, TD-TC-043185.step2.totals.json<br>TC-043200 → TD-TC-043200.step1.purchase.json, TD-TC-043200.step2.reversal.json, TD-TC-043200.step3.totals.json<br>TC-043201 → TD-TC-043201.step1.purchase.json, TD-TC-043201.step2.totals.json<br>TC-043216 → TD-TC-043216.step1.purchase.json, TD-TC-043216.step2.reversal.json, TD-TC-043216.step3.totals.json<br>TC-043217 → TD-TC-043217.step1.purchase.json, TD-TC-043217.step2.totals.json<br>TC-043247 → TD-TC-043247.step1.auth-only.json, TD-TC-043247.step2.completion.json, TD-TC-043247.step3.totals.json<br>TC-043248 → TD-TC-043248.step1.auth-only.json, TD-TC-043248.step2.totals.json<br>TC-043287 → TD-TC-043287.step1.auth-only.json, TD-TC-043287.step2.completion.json, TD-TC-043287.step3.totals.json<br>TC-043288 → TD-TC-043288.step1.auth-only.json, TD-TC-043288.step2.totals.json<br>TC-043323 → TD-TC-043323.step1.auth-only.json, TD-TC-043323.step2.completion.json, TD-TC-043323.step3.totals.json<br>TC-043324 → TD-TC-043324.step1.auth-only.json, TD-TC-043324.step2.totals.json<br>TC-043361 → TD-TC-043361.step1.auth-only.json, TD-TC-043361.step2.completion.json, TD-TC-043361.step3.totals.json<br>TC-043362 → TD-TC-043362.step1.auth-only.json, TD-TC-043362.step2.totals.json<br>TC-043394 → TD-TC-043394.step1.auth-only.json, TD-TC-043394.step2.completion.json, TD-TC-043394.step3.totals.json<br>TC-043395 → TD-TC-043395.step1.auth-only.json, TD-TC-043395.step2.totals.json<br>TC-043427 → TD-TC-043427.step1.auth-only.json, TD-TC-043427.step2.completion.json, TD-TC-043427.step3.totals.json<br>TC-043428 → TD-TC-043428.step1.auth-only.json, TD-TC-043428.step2.totals.json<br>TC-043459 → TD-TC-043459.step1.auth-only.json, TD-TC-043459.step2.completion.json, TD-TC-043459.step3.totals.json<br>TC-043460 → TD-TC-043460.step1.auth-only.json, TD-TC-043460.step2.totals.json<br>TC-043493 → TD-TC-043493.step1.auth-only.json, TD-TC-043493.step2.completion.json, TD-TC-043493.step3.totals.json<br>TC-043494 → TD-TC-043494.step1.auth-only.json, TD-TC-043494.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Bucket nets to count 0 / amount 0 and is not sent; grand total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Reversal −count/−amount" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043101** (BR77_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-043101.step1.purchase.json`, `TD-TC-043101.step2.reversal.json`, `TD-TC-043101.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043101.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564018974856089`**<br>• **Card Discretionary Block Data** = **`32112019386874680310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`431011`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-043101.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5564018974856089`**<br>• **Card Discretionary Block Data** = **`3211`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`431011`**<br>• **Approval Number** = **`ZP81GL`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-043101.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`441DQ3J7`**<br>• **Software Version** = **`D9CJYVCX`**<br>• **Firmware Version** = **`JQPLNRKK`**<br>• **Sequence Number** = **`431012`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** Bucket nets to count 0 / amount 0 and is not sent; grand total 00000000<br><br>**Check by hand:** step 3, [TD-TC-043101.step3.totals.json line 5](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043101.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-043723 → TD-TC-043723.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-043723.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5565837355392466' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** 24-character Account Number<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043723** (BR77_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-043723.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565837355392466`** ❌<br>• **Card Discretionary Block Data** = **`30052010810759775110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437231`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-043723.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5565837355392466' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5565837355392466` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** 24-character Account Number<br><br>**Check by hand:** step 1, [TD-TC-043723.json line 14](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043723.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-043090 → TD-TC-043090.step1.purchase.json, TD-TC-043090.step2.reversal.json<br>TC-043091 → TD-TC-043091.step1.purchase.json, TD-TC-043091.step2.timeout-reversal.json<br>TC-043092 → TD-TC-043092.step1.purchase.json, TD-TC-043092.step2.timeout-reversal.json<br>TC-043096 → TD-TC-043096.step1.purchase.json, TD-TC-043096.step2.timeout-reversal.json, TD-TC-043096.step3.timeout-reversal.json<br>TC-043097 → TD-TC-043097.step1.purchase.json, TD-TC-043097.step2.timeout-reversal.json<br>TC-043106 → TD-TC-043106.step1.purchase.json, TD-TC-043106.step2.reversal.json<br>TC-043107 → TD-TC-043107.step1.purchase.json, TD-TC-043107.step2.reversal.json<br>TC-043108 → TD-TC-043108.step1.purchase.json, TD-TC-043108.step2.timeout-reversal.json<br>TC-043109 → TD-TC-043109.step1.purchase.json, TD-TC-043109.step2.timeout-reversal.json<br>TC-043113 → TD-TC-043113.step1.purchase.json, TD-TC-043113.step2.timeout-reversal.json, TD-TC-043113.step3.timeout-reversal.json<br>TC-043114 → TD-TC-043114.step1.purchase.json, TD-TC-043114.step2.timeout-reversal.json<br>TC-043124 → TD-TC-043124.step1.purchase.json, TD-TC-043124.step2.reversal.json<br>TC-043125 → TD-TC-043125.step1.purchase.json, TD-TC-043125.step2.reversal.json<br>TC-043126 → TD-TC-043126.step1.purchase.json, TD-TC-043126.step2.timeout-reversal.json<br>TC-043127 → TD-TC-043127.step1.purchase.json, TD-TC-043127.step2.timeout-reversal.json<br>TC-043131 → TD-TC-043131.step1.purchase.json, TD-TC-043131.step2.timeout-reversal.json, TD-TC-043131.step3.timeout-reversal.json<br>TC-043132 → TD-TC-043132.step1.purchase.json, TD-TC-043132.step2.timeout-reversal.json<br>TC-043140 → TD-TC-043140.step1.purchase.json, TD-TC-043140.step2.reversal.json<br>TC-043141 → TD-TC-043141.step1.purchase.json, TD-TC-043141.step2.reversal.json<br>TC-043142 → TD-TC-043142.step1.purchase.json, TD-TC-043142.step2.timeout-reversal.json<br>TC-043143 → TD-TC-043143.step1.purchase.json, TD-TC-043143.step2.timeout-reversal.json<br>TC-043147 → TD-TC-043147.step1.purchase.json, TD-TC-043147.step2.timeout-reversal.json, TD-TC-043147.step3.timeout-reversal.json<br>TC-043148 → TD-TC-043148.step1.purchase.json, TD-TC-043148.step2.timeout-reversal.json<br>TC-043156 → TD-TC-043156.step1.purchase.json, TD-TC-043156.step2.reversal.json<br>TC-043157 → TD-TC-043157.step1.purchase.json, TD-TC-043157.step2.reversal.json<br>TC-043158 → TD-TC-043158.step1.purchase.json, TD-TC-043158.step2.timeout-reversal.json<br>TC-043159 → TD-TC-043159.step1.purchase.json, TD-TC-043159.step2.timeout-reversal.json<br>TC-043163 → TD-TC-043163.step1.purchase.json, TD-TC-043163.step2.timeout-reversal.json, TD-TC-043163.step3.timeout-reversal.json<br>TC-043164 → TD-TC-043164.step1.purchase.json, TD-TC-043164.step2.timeout-reversal.json<br>TC-043172 → TD-TC-043172.step1.purchase.json, TD-TC-043172.step2.reversal.json<br>TC-043173 → TD-TC-043173.step1.purchase.json, TD-TC-043173.step2.reversal.json<br>TC-043174 → TD-TC-043174.step1.purchase.json, TD-TC-043174.step2.timeout-reversal.json<br>TC-043175 → TD-TC-043175.step1.purchase.json, TD-TC-043175.step2.timeout-reversal.json<br>TC-043179 → TD-TC-043179.step1.purchase.json, TD-TC-043179.step2.timeout-reversal.json, TD-TC-043179.step3.timeout-reversal.json<br>TC-043180 → TD-TC-043180.step1.purchase.json, TD-TC-043180.step2.timeout-reversal.json<br>TC-043188 → TD-TC-043188.step1.purchase.json, TD-TC-043188.step2.reversal.json<br>TC-043189 → TD-TC-043189.step1.purchase.json, TD-TC-043189.step2.reversal.json<br>TC-043190 → TD-TC-043190.step1.purchase.json, TD-TC-043190.step2.timeout-reversal.json<br>TC-043191 → TD-TC-043191.step1.purchase.json, TD-TC-043191.step2.timeout-reversal.json<br>TC-043195 → TD-TC-043195.step1.purchase.json, TD-TC-043195.step2.timeout-reversal.json, TD-TC-043195.step3.timeout-reversal.json<br>TC-043196 → TD-TC-043196.step1.purchase.json, TD-TC-043196.step2.timeout-reversal.json<br>TC-043204 → TD-TC-043204.step1.purchase.json, TD-TC-043204.step2.reversal.json<br>TC-043205 → TD-TC-043205.step1.purchase.json, TD-TC-043205.step2.reversal.json<br>TC-043206 → TD-TC-043206.step1.purchase.json, TD-TC-043206.step2.timeout-reversal.json<br>TC-043207 → TD-TC-043207.step1.purchase.json, TD-TC-043207.step2.timeout-reversal.json<br>TC-043211 → TD-TC-043211.step1.purchase.json, TD-TC-043211.step2.timeout-reversal.json, TD-TC-043211.step3.timeout-reversal.json<br>TC-043212 → TD-TC-043212.step1.purchase.json, TD-TC-043212.step2.timeout-reversal.json<br>TC-043231 → TD-TC-043231.step1.auth-only.json, TD-TC-043231.step2.cancellation.json<br>TC-043232 → TD-TC-043232.step1.auth-only.json, TD-TC-043232.step2.cancellation.json<br>TC-043233 → TD-TC-043233.step1.auth-only.json, TD-TC-043233.step2.completion.json<br>TC-043234 → TD-TC-043234.step1.auth-only.json, TD-TC-043234.step2.completion.json<br>TC-043245 → TD-TC-043245.step1.auth-only.json, TD-TC-043245.step2.cancellation.json, TD-TC-043245.step3.cancellation.json<br>TC-043253 → TD-TC-043253.step1.auth-only.json, TD-TC-043253.step2.completion.json<br>TC-043270 → TD-TC-043270.step1.auth-only.json, TD-TC-043270.step2.cancellation.json<br>TC-043271 → TD-TC-043271.step1.auth-only.json, TD-TC-043271.step2.cancellation.json<br>TC-043272 → TD-TC-043272.step1.auth-only.json, TD-TC-043272.step2.completion.json<br>TC-043273 → TD-TC-043273.step1.auth-only.json, TD-TC-043273.step2.completion.json<br>TC-043285 → TD-TC-043285.step1.auth-only.json, TD-TC-043285.step2.cancellation.json, TD-TC-043285.step3.cancellation.json<br>TC-043291 → TD-TC-043291.step1.auth-only.json, TD-TC-043291.step2.completion.json<br>TC-043309 → TD-TC-043309.step1.auth-only.json, TD-TC-043309.step2.cancellation.json<br>TC-043310 → TD-TC-043310.step1.auth-only.json, TD-TC-043310.step2.cancellation.json<br>TC-043311 → TD-TC-043311.step1.auth-only.json, TD-TC-043311.step2.completion.json<br>TC-043312 → TD-TC-043312.step1.auth-only.json, TD-TC-043312.step2.completion.json<br>TC-043321 → TD-TC-043321.step1.auth-only.json, TD-TC-043321.step2.cancellation.json, TD-TC-043321.step3.cancellation.json<br>TC-043326 → TD-TC-043326.step1.auth-only.json, TD-TC-043326.step2.completion.json<br>TC-043333 → TD-TC-043333.json<br>TC-043334 → TD-TC-043334.json<br>TC-043347 → TD-TC-043347.step1.auth-only.json, TD-TC-043347.step2.cancellation.json<br>TC-043348 → TD-TC-043348.step1.auth-only.json, TD-TC-043348.step2.cancellation.json<br>TC-043349 → TD-TC-043349.step1.auth-only.json, TD-TC-043349.step2.completion.json<br>TC-043350 → TD-TC-043350.step1.auth-only.json, TD-TC-043350.step2.completion.json<br>TC-043359 → TD-TC-043359.step1.auth-only.json, TD-TC-043359.step2.cancellation.json, TD-TC-043359.step3.cancellation.json<br>TC-043364 → TD-TC-043364.step1.auth-only.json, TD-TC-043364.step2.completion.json<br>TC-043380 → TD-TC-043380.step1.auth-only.json, TD-TC-043380.step2.cancellation.json<br>TC-043381 → TD-TC-043381.step1.auth-only.json, TD-TC-043381.step2.cancellation.json<br>TC-043382 → TD-TC-043382.step1.auth-only.json, TD-TC-043382.step2.completion.json<br>TC-043383 → TD-TC-043383.step1.auth-only.json, TD-TC-043383.step2.completion.json<br>TC-043392 → TD-TC-043392.step1.auth-only.json, TD-TC-043392.step2.cancellation.json, TD-TC-043392.step3.cancellation.json<br>TC-043397 → TD-TC-043397.step1.auth-only.json, TD-TC-043397.step2.completion.json<br>TC-043413 → TD-TC-043413.step1.auth-only.json, TD-TC-043413.step2.cancellation.json<br>TC-043414 → TD-TC-043414.step1.auth-only.json, TD-TC-043414.step2.cancellation.json<br>TC-043415 → TD-TC-043415.step1.auth-only.json, TD-TC-043415.step2.completion.json<br>TC-043416 → TD-TC-043416.step1.auth-only.json, TD-TC-043416.step2.completion.json<br>TC-043425 → TD-TC-043425.step1.auth-only.json, TD-TC-043425.step2.cancellation.json, TD-TC-043425.step3.cancellation.json<br>TC-043430 → TD-TC-043430.step1.auth-only.json, TD-TC-043430.step2.completion.json<br>TC-043446 → TD-TC-043446.step1.auth-only.json, TD-TC-043446.step2.cancellation.json<br>TC-043447 → TD-TC-043447.step1.auth-only.json, TD-TC-043447.step2.cancellation.json<br>TC-043448 → TD-TC-043448.step1.auth-only.json, TD-TC-043448.step2.completion.json<br>TC-043449 → TD-TC-043449.step1.auth-only.json, TD-TC-043449.step2.completion.json<br>TC-043457 → TD-TC-043457.step1.auth-only.json, TD-TC-043457.step2.cancellation.json, TD-TC-043457.step3.cancellation.json<br>TC-043461 → TD-TC-043461.step1.auth-only.json, TD-TC-043461.step2.completion.json<br>TC-043479 → TD-TC-043479.step1.auth-only.json, TD-TC-043479.step2.cancellation.json<br>TC-043480 → TD-TC-043480.step1.auth-only.json, TD-TC-043480.step2.cancellation.json<br>TC-043481 → TD-TC-043481.step1.auth-only.json, TD-TC-043481.step2.completion.json<br>TC-043482 → TD-TC-043482.step1.auth-only.json, TD-TC-043482.step2.completion.json<br>TC-043491 → TD-TC-043491.step1.auth-only.json, TD-TC-043491.step2.cancellation.json, TD-TC-043491.step3.cancellation.json<br>TC-043496 → TD-TC-043496.step1.auth-only.json, TD-TC-043496.step2.completion.json<br>TC-043556 → TD-TC-043556.json<br>TC-043557 → TD-TC-043557.json<br>TC-043576 → TD-TC-043576.json<br>TC-043577 → TD-TC-043577.json<br>TC-043596 → TD-TC-043596.json<br>TC-043597 → TD-TC-043597.json<br>TC-043616 → TD-TC-043616.json<br>TC-043617 → TD-TC-043617.json<br>TC-043636 → TD-TC-043636.json<br>TC-043637 → TD-TC-043637.json<br>TC-043668 → TD-TC-043668.step1.purchase.json, TD-TC-043668.step2.reversal.json, TD-TC-043668.step3.reversal.json<br>TC-043670 → TD-TC-043670.step1.purchase.json, TD-TC-043670.step2.reversal.json, TD-TC-043670.step3.reversal.json<br>TC-043672 → TD-TC-043672.step1.purchase.json, TD-TC-043672.step2.reversal.json, TD-TC-043672.step3.reversal.json<br>TC-043674 → TD-TC-043674.step1.purchase.json, TD-TC-043674.step2.reversal.json, TD-TC-043674.step3.reversal.json<br>TC-043676 → TD-TC-043676.step1.purchase.json, TD-TC-043676.step2.reversal.json, TD-TC-043676.step3.reversal.json<br>TC-043678 → TD-TC-043678.step1.purchase.json, TD-TC-043678.step2.reversal.json, TD-TC-043678.step3.reversal.json<br>TC-043680 → TD-TC-043680.step1.purchase.json, TD-TC-043680.step2.reversal.json, TD-TC-043680.step3.reversal.json<br>TC-043711 → TD-TC-043711.json<br>TC-043712 → TD-TC-043712.json<br>TC-043713 → TD-TC-043713.json<br>TC-043714 → TD-TC-043714.json<br>TC-043715 → TD-TC-043715.json<br>TC-043716 → TD-TC-043716.json<br>TC-043718 → TD-TC-043718.json<br>TC-043719 → TD-TC-043719.json<br>TC-043721 → TD-TC-043721.json<br>TC-043722 → TD-TC-043722.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-043089.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043090** (BR77_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-043090.step1.purchase.json`, `TD-TC-043090.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043090.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5569711626044956`**<br>• **Card Discretionary Block Data** = **`27122012374958589810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`430901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-043090.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5569711626044956`**<br>• **Card Discretionary Block Data** = **`2712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`430901`**<br>• **Approval Number** = **`G45MDS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-043090.step1.purchase.json line 10](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043090.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-043188 → TD-TC-043188.step1.purchase.json, TD-TC-043188.step2.reversal.json<br>TC-043189 → TD-TC-043189.step1.purchase.json, TD-TC-043189.step2.reversal.json<br>TC-043190 → TD-TC-043190.step1.purchase.json, TD-TC-043190.step2.timeout-reversal.json<br>TC-043191 → TD-TC-043191.step1.purchase.json, TD-TC-043191.step2.timeout-reversal.json<br>TC-043195 → TD-TC-043195.step1.purchase.json, TD-TC-043195.step2.timeout-reversal.json, TD-TC-043195.step3.timeout-reversal.json<br>TC-043196 → TD-TC-043196.step1.purchase.json, TD-TC-043196.step2.timeout-reversal.json<br>TC-043446 → TD-TC-043446.step1.auth-only.json, TD-TC-043446.step2.cancellation.json<br>TC-043447 → TD-TC-043447.step1.auth-only.json, TD-TC-043447.step2.cancellation.json<br>TC-043448 → TD-TC-043448.step1.auth-only.json, TD-TC-043448.step2.completion.json<br>TC-043449 → TD-TC-043449.step1.auth-only.json, TD-TC-043449.step2.completion.json<br>TC-043457 → TD-TC-043457.step1.auth-only.json, TD-TC-043457.step2.cancellation.json, TD-TC-043457.step3.cancellation.json<br>TC-043461 → TD-TC-043461.step1.auth-only.json, TD-TC-043461.step2.completion.json<br>TC-043713 → TD-TC-043713.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043188** (BR77_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-043188.step1.purchase.json`, `TD-TC-043188.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043188.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533430228070888`**<br>• **Card Discretionary Block Data** = **`0227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`431881`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-043188.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5533430228070888`**<br>• **Card Discretionary Block Data** = **`0227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`OOA4A0`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-043188.step1.purchase.json line 27](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043188.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-043713 → TD-TC-043713.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043713** (BR77_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-043713.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5569515187475156`**<br>• **Card Discretionary Block Data** = **`0531`**<br>• **Sequence Number** = **`437131`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-043713.json line 27](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043713.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-043722 → TD-TC-043722.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The card data is empty (Card Discretionary Block Data) (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "If the Account Number is obtained from a Track 2 card reader, instead of being manually keyed, the Account Number and Card Discretionary Block Data should consist of all data read from the card between, but not including, the Start Sentinel and End Sentinel." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043722** (BR77_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-043722.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`437221`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-043722.json line 15](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043722.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-043093 → TD-TC-043093.json<br>TC-043094 → TD-TC-043094.step1.purchase.json, TD-TC-043094.step2.reversal.json<br>TC-043095 → TD-TC-043095.step1.purchase.json, TD-TC-043095.step2.timeout-reversal.json<br>TC-043098 → TD-TC-043098.step1.purchase.json, TD-TC-043098.step2.timeout-reversal.json<br>TC-043099 → TD-TC-043099.step1.purchase.json, TD-TC-043099.step2.timeout-reversal.json<br>TC-043100 → TD-TC-043100.step1.purchase.json, TD-TC-043100.step2.timeout-reversal.json, TD-TC-043100.step3.timeout-reversal.json, TD-TC-043100.step4.timeout-reversal.json<br>TC-043101 → TD-TC-043101.step1.purchase.json, TD-TC-043101.step2.reversal.json, TD-TC-043101.step3.totals.json<br>TC-043102 → TD-TC-043102.step1.purchase.json, TD-TC-043102.step2.totals.json<br>TC-043103 → TD-TC-043103.json<br>TC-043105 → TD-TC-043105.json<br>TC-043110 → TD-TC-043110.json<br>TC-043111 → TD-TC-043111.step1.purchase.json, TD-TC-043111.step2.reversal.json<br>TC-043112 → TD-TC-043112.step1.purchase.json, TD-TC-043112.step2.timeout-reversal.json<br>TC-043115 → TD-TC-043115.step1.purchase.json, TD-TC-043115.step2.timeout-reversal.json<br>TC-043116 → TD-TC-043116.step1.purchase.json, TD-TC-043116.step2.timeout-reversal.json<br>TC-043117 → TD-TC-043117.step1.purchase.json, TD-TC-043117.step2.timeout-reversal.json, TD-TC-043117.step3.timeout-reversal.json, TD-TC-043117.step4.timeout-reversal.json<br>TC-043118 → TD-TC-043118.step1.purchase.json, TD-TC-043118.step2.reversal.json, TD-TC-043118.step3.totals.json<br>TC-043119 → TD-TC-043119.step1.purchase.json, TD-TC-043119.step2.totals.json<br>TC-043120 → TD-TC-043120.json<br>TC-043122 → TD-TC-043122.step1.purchase.json, TD-TC-043122.step2.reversal.json<br>TC-043123 → TD-TC-043123.json<br>TC-043128 → TD-TC-043128.json<br>TC-043129 → TD-TC-043129.step1.purchase.json, TD-TC-043129.step2.reversal.json<br>TC-043130 → TD-TC-043130.step1.purchase.json, TD-TC-043130.step2.timeout-reversal.json<br>TC-043133 → TD-TC-043133.step1.purchase.json, TD-TC-043133.step2.timeout-reversal.json<br>TC-043134 → TD-TC-043134.step1.purchase.json, TD-TC-043134.step2.timeout-reversal.json<br>TC-043135 → TD-TC-043135.step1.purchase.json, TD-TC-043135.step2.timeout-reversal.json, TD-TC-043135.step3.timeout-reversal.json, TD-TC-043135.step4.timeout-reversal.json<br>TC-043136 → TD-TC-043136.step1.purchase.json, TD-TC-043136.step2.reversal.json, TD-TC-043136.step3.totals.json<br>TC-043137 → TD-TC-043137.step1.purchase.json, TD-TC-043137.step2.totals.json<br>TC-043139 → TD-TC-043139.json<br>TC-043144 → TD-TC-043144.json<br>TC-043145 → TD-TC-043145.step1.purchase.json, TD-TC-043145.step2.reversal.json<br>TC-043146 → TD-TC-043146.step1.purchase.json, TD-TC-043146.step2.timeout-reversal.json<br>TC-043149 → TD-TC-043149.step1.purchase.json, TD-TC-043149.step2.timeout-reversal.json<br>TC-043150 → TD-TC-043150.step1.purchase.json, TD-TC-043150.step2.timeout-reversal.json<br>TC-043151 → TD-TC-043151.step1.purchase.json, TD-TC-043151.step2.timeout-reversal.json, TD-TC-043151.step3.timeout-reversal.json, TD-TC-043151.step4.timeout-reversal.json<br>TC-043152 → TD-TC-043152.step1.purchase.json, TD-TC-043152.step2.reversal.json, TD-TC-043152.step3.totals.json<br>TC-043153 → TD-TC-043153.step1.purchase.json, TD-TC-043153.step2.totals.json<br>TC-043155 → TD-TC-043155.json<br>TC-043160 → TD-TC-043160.json<br>TC-043161 → TD-TC-043161.step1.purchase.json, TD-TC-043161.step2.reversal.json<br>TC-043162 → TD-TC-043162.step1.purchase.json, TD-TC-043162.step2.timeout-reversal.json<br>TC-043165 → TD-TC-043165.step1.purchase.json, TD-TC-043165.step2.timeout-reversal.json<br>TC-043166 → TD-TC-043166.step1.purchase.json, TD-TC-043166.step2.timeout-reversal.json<br>TC-043167 → TD-TC-043167.step1.purchase.json, TD-TC-043167.step2.timeout-reversal.json, TD-TC-043167.step3.timeout-reversal.json, TD-TC-043167.step4.timeout-reversal.json<br>TC-043168 → TD-TC-043168.step1.purchase.json, TD-TC-043168.step2.reversal.json, TD-TC-043168.step3.totals.json<br>TC-043169 → TD-TC-043169.step1.purchase.json, TD-TC-043169.step2.totals.json<br>TC-043171 → TD-TC-043171.json<br>TC-043176 → TD-TC-043176.json<br>TC-043177 → TD-TC-043177.step1.purchase.json, TD-TC-043177.step2.reversal.json<br>TC-043178 → TD-TC-043178.step1.purchase.json, TD-TC-043178.step2.timeout-reversal.json<br>TC-043181 → TD-TC-043181.step1.purchase.json, TD-TC-043181.step2.timeout-reversal.json<br>TC-043182 → TD-TC-043182.step1.purchase.json, TD-TC-043182.step2.timeout-reversal.json<br>TC-043183 → TD-TC-043183.step1.purchase.json, TD-TC-043183.step2.timeout-reversal.json, TD-TC-043183.step3.timeout-reversal.json, TD-TC-043183.step4.timeout-reversal.json<br>TC-043184 → TD-TC-043184.step1.purchase.json, TD-TC-043184.step2.reversal.json, TD-TC-043184.step3.totals.json<br>TC-043185 → TD-TC-043185.step1.purchase.json, TD-TC-043185.step2.totals.json<br>TC-043187 → TD-TC-043187.json<br>TC-043192 → TD-TC-043192.json<br>TC-043193 → TD-TC-043193.step1.purchase.json, TD-TC-043193.step2.reversal.json<br>TC-043194 → TD-TC-043194.step1.purchase.json, TD-TC-043194.step2.timeout-reversal.json<br>TC-043197 → TD-TC-043197.step1.purchase.json, TD-TC-043197.step2.timeout-reversal.json<br>TC-043198 → TD-TC-043198.step1.purchase.json, TD-TC-043198.step2.timeout-reversal.json<br>TC-043199 → TD-TC-043199.step1.purchase.json, TD-TC-043199.step2.timeout-reversal.json, TD-TC-043199.step3.timeout-reversal.json, TD-TC-043199.step4.timeout-reversal.json<br>TC-043200 → TD-TC-043200.step1.purchase.json, TD-TC-043200.step2.reversal.json, TD-TC-043200.step3.totals.json<br>TC-043201 → TD-TC-043201.step1.purchase.json, TD-TC-043201.step2.totals.json<br>TC-043203 → TD-TC-043203.json<br>TC-043208 → TD-TC-043208.json<br>TC-043209 → TD-TC-043209.step1.purchase.json, TD-TC-043209.step2.reversal.json<br>TC-043210 → TD-TC-043210.step1.purchase.json, TD-TC-043210.step2.timeout-reversal.json<br>TC-043213 → TD-TC-043213.step1.purchase.json, TD-TC-043213.step2.timeout-reversal.json<br>TC-043214 → TD-TC-043214.step1.purchase.json, TD-TC-043214.step2.timeout-reversal.json<br>TC-043215 → TD-TC-043215.step1.purchase.json, TD-TC-043215.step2.timeout-reversal.json, TD-TC-043215.step3.timeout-reversal.json, TD-TC-043215.step4.timeout-reversal.json<br>TC-043216 → TD-TC-043216.step1.purchase.json, TD-TC-043216.step2.reversal.json, TD-TC-043216.step3.totals.json<br>TC-043217 → TD-TC-043217.step1.purchase.json, TD-TC-043217.step2.totals.json<br>TC-043219 → TD-TC-043219.json<br>TC-043220 → TD-TC-043220.json<br>TC-043221 → TD-TC-043221.json<br>TC-043222 → TD-TC-043222.json<br>TC-043223 → TD-TC-043223.json<br>TC-043224 → TD-TC-043224.json<br>TC-043225 → TD-TC-043225.json<br>TC-043226 → TD-TC-043226.json<br>TC-043227 → TD-TC-043227.json<br>TC-043228 → TD-TC-043228.json<br>TC-043229 → TD-TC-043229.json<br>TC-043230 → TD-TC-043230.json<br>TC-043235 → TD-TC-043235.json<br>TC-043236 → TD-TC-043236.json<br>TC-043237 → TD-TC-043237.step1.auth-only.json, TD-TC-043237.step2.cancellation.json<br>TC-043238 → TD-TC-043238.step1.auth-only.json, TD-TC-043238.step2.completion.json<br>TC-043239 → TD-TC-043239.step1.auth-only.json, TD-TC-043239.step2.completion.json, TD-TC-043239.step3.reversal.json<br>TC-043240 → TD-TC-043240.step1.auth-only.json, TD-TC-043240.step2.completion.json, TD-TC-043240.step3.timeout-reversal.json<br>TC-043241 → TD-TC-043241.step1.auth-only.json, TD-TC-043241.step2.completion.json<br>TC-043242 → TD-TC-043242.step1.auth-only.json, TD-TC-043242.step2.completion.json<br>TC-043243 → TD-TC-043243.step1.auth-only.json, TD-TC-043243.step2.completion.json<br>TC-043244 → TD-TC-043244.step1.auth-only.json, TD-TC-043244.step2.completion.json<br>TC-043246 → TD-TC-043246.step1.auth-only.json, TD-TC-043246.step2.cancellation.json, TD-TC-043246.step3.totals.json<br>TC-043247 → TD-TC-043247.step1.auth-only.json, TD-TC-043247.step2.completion.json, TD-TC-043247.step3.totals.json<br>TC-043248 → TD-TC-043248.step1.auth-only.json, TD-TC-043248.step2.totals.json<br>TC-043249 → TD-TC-043249.json<br>TC-043250 → TD-TC-043250.json<br>TC-043251 → TD-TC-043251.json<br>TC-043252 → TD-TC-043252.json<br>TC-043254 → TD-TC-043254.json<br>TC-043255 → TD-TC-043255.json<br>TC-043257 → TD-TC-043257.json<br>TC-043258 → TD-TC-043258.json<br>TC-043259 → TD-TC-043259.json<br>TC-043260 → TD-TC-043260.json<br>TC-043261 → TD-TC-043261.json<br>TC-043262 → TD-TC-043262.json<br>TC-043263 → TD-TC-043263.json<br>TC-043264 → TD-TC-043264.json<br>TC-043265 → TD-TC-043265.json<br>TC-043266 → TD-TC-043266.json<br>TC-043267 → TD-TC-043267.json<br>TC-043268 → TD-TC-043268.json<br>TC-043269 → TD-TC-043269.json<br>TC-043274 → TD-TC-043274.json<br>TC-043275 → TD-TC-043275.json<br>TC-043276 → TD-TC-043276.json<br>TC-043277 → TD-TC-043277.step1.auth-only.json, TD-TC-043277.step2.cancellation.json<br>TC-043278 → TD-TC-043278.step1.auth-only.json, TD-TC-043278.step2.completion.json<br>TC-043279 → TD-TC-043279.step1.auth-only.json, TD-TC-043279.step2.completion.json, TD-TC-043279.step3.reversal.json<br>TC-043280 → TD-TC-043280.step1.auth-only.json, TD-TC-043280.step2.completion.json, TD-TC-043280.step3.timeout-reversal.json<br>TC-043281 → TD-TC-043281.step1.auth-only.json, TD-TC-043281.step2.completion.json<br>TC-043282 → TD-TC-043282.step1.auth-only.json, TD-TC-043282.step2.completion.json<br>TC-043283 → TD-TC-043283.step1.auth-only.json, TD-TC-043283.step2.completion.json<br>TC-043284 → TD-TC-043284.step1.auth-only.json, TD-TC-043284.step2.completion.json<br>TC-043286 → TD-TC-043286.step1.auth-only.json, TD-TC-043286.step2.cancellation.json, TD-TC-043286.step3.totals.json<br>TC-043287 → TD-TC-043287.step1.auth-only.json, TD-TC-043287.step2.completion.json, TD-TC-043287.step3.totals.json<br>TC-043288 → TD-TC-043288.step1.auth-only.json, TD-TC-043288.step2.totals.json<br>TC-043289 → TD-TC-043289.json<br>TC-043290 → TD-TC-043290.json<br>TC-043292 → TD-TC-043292.json<br>TC-043293 → TD-TC-043293.json<br>TC-043295 → TD-TC-043295.json<br>TC-043296 → TD-TC-043296.step1.auth-only.json, TD-TC-043296.step2.cancellation.json<br>TC-043297 → TD-TC-043297.step1.auth-only.json, TD-TC-043297.step2.completion.json<br>TC-043298 → TD-TC-043298.json<br>TC-043300 → TD-TC-043300.json<br>TC-043301 → TD-TC-043301.json<br>TC-043302 → TD-TC-043302.json<br>TC-043303 → TD-TC-043303.json<br>TC-043305 → TD-TC-043305.json<br>TC-043306 → TD-TC-043306.json<br>TC-043307 → TD-TC-043307.json<br>TC-043308 → TD-TC-043308.json<br>TC-043313 → TD-TC-043313.json<br>TC-043315 → TD-TC-043315.step1.auth-only.json, TD-TC-043315.step2.cancellation.json<br>TC-043316 → TD-TC-043316.step1.auth-only.json, TD-TC-043316.step2.completion.json<br>TC-043317 → TD-TC-043317.step1.auth-only.json, TD-TC-043317.step2.completion.json, TD-TC-043317.step3.reversal.json<br>TC-043318 → TD-TC-043318.step1.auth-only.json, TD-TC-043318.step2.completion.json, TD-TC-043318.step3.timeout-reversal.json<br>TC-043319 → TD-TC-043319.step1.auth-only.json, TD-TC-043319.step2.completion.json<br>TC-043320 → TD-TC-043320.step1.auth-only.json, TD-TC-043320.step2.completion.json<br>TC-043322 → TD-TC-043322.step1.auth-only.json, TD-TC-043322.step2.cancellation.json, TD-TC-043322.step3.totals.json<br>TC-043323 → TD-TC-043323.step1.auth-only.json, TD-TC-043323.step2.completion.json, TD-TC-043323.step3.totals.json<br>TC-043324 → TD-TC-043324.step1.auth-only.json, TD-TC-043324.step2.totals.json<br>TC-043325 → TD-TC-043325.json<br>TC-043327 → TD-TC-043327.json<br>TC-043328 → TD-TC-043328.json<br>TC-043331 → TD-TC-043331.json<br>TC-043332 → TD-TC-043332.json<br>TC-043335 → TD-TC-043335.json<br>TC-043336 → TD-TC-043336.json<br>TC-043338 → TD-TC-043338.json<br>TC-043339 → TD-TC-043339.json<br>TC-043340 → TD-TC-043340.json<br>TC-043341 → TD-TC-043341.json<br>TC-043343 → TD-TC-043343.json<br>TC-043344 → TD-TC-043344.json<br>TC-043345 → TD-TC-043345.json<br>TC-043346 → TD-TC-043346.json<br>TC-043351 → TD-TC-043351.json<br>TC-043353 → TD-TC-043353.step1.auth-only.json, TD-TC-043353.step2.cancellation.json<br>TC-043354 → TD-TC-043354.step1.auth-only.json, TD-TC-043354.step2.completion.json<br>TC-043355 → TD-TC-043355.step1.auth-only.json, TD-TC-043355.step2.completion.json, TD-TC-043355.step3.reversal.json<br>TC-043356 → TD-TC-043356.step1.auth-only.json, TD-TC-043356.step2.completion.json, TD-TC-043356.step3.timeout-reversal.json<br>TC-043357 → TD-TC-043357.step1.auth-only.json, TD-TC-043357.step2.completion.json<br>TC-043358 → TD-TC-043358.step1.auth-only.json, TD-TC-043358.step2.completion.json<br>TC-043360 → TD-TC-043360.step1.auth-only.json, TD-TC-043360.step2.cancellation.json, TD-TC-043360.step3.totals.json<br>TC-043361 → TD-TC-043361.step1.auth-only.json, TD-TC-043361.step2.completion.json, TD-TC-043361.step3.totals.json<br>TC-043362 → TD-TC-043362.step1.auth-only.json, TD-TC-043362.step2.totals.json<br>TC-043363 → TD-TC-043363.json<br>TC-043365 → TD-TC-043365.json<br>TC-043366 → TD-TC-043366.json<br>TC-043369 → TD-TC-043369.json<br>TC-043371 → TD-TC-043371.json<br>TC-043372 → TD-TC-043372.json<br>TC-043373 → TD-TC-043373.json<br>TC-043374 → TD-TC-043374.json<br>TC-043376 → TD-TC-043376.json<br>TC-043377 → TD-TC-043377.json<br>TC-043378 → TD-TC-043378.json<br>TC-043379 → TD-TC-043379.json<br>TC-043384 → TD-TC-043384.json<br>TC-043386 → TD-TC-043386.step1.auth-only.json, TD-TC-043386.step2.cancellation.json<br>TC-043387 → TD-TC-043387.step1.auth-only.json, TD-TC-043387.step2.completion.json<br>TC-043388 → TD-TC-043388.step1.auth-only.json, TD-TC-043388.step2.completion.json, TD-TC-043388.step3.reversal.json<br>TC-043389 → TD-TC-043389.step1.auth-only.json, TD-TC-043389.step2.completion.json, TD-TC-043389.step3.timeout-reversal.json<br>TC-043390 → TD-TC-043390.step1.auth-only.json, TD-TC-043390.step2.completion.json<br>TC-043391 → TD-TC-043391.step1.auth-only.json, TD-TC-043391.step2.completion.json<br>TC-043393 → TD-TC-043393.step1.auth-only.json, TD-TC-043393.step2.cancellation.json, TD-TC-043393.step3.totals.json<br>TC-043394 → TD-TC-043394.step1.auth-only.json, TD-TC-043394.step2.completion.json, TD-TC-043394.step3.totals.json<br>TC-043395 → TD-TC-043395.step1.auth-only.json, TD-TC-043395.step2.totals.json<br>TC-043396 → TD-TC-043396.json<br>TC-043398 → TD-TC-043398.json<br>TC-043399 → TD-TC-043399.json<br>TC-043402 → TD-TC-043402.json<br>TC-043404 → TD-TC-043404.json<br>TC-043405 → TD-TC-043405.json<br>TC-043406 → TD-TC-043406.json<br>TC-043407 → TD-TC-043407.json<br>TC-043409 → TD-TC-043409.json<br>TC-043410 → TD-TC-043410.json<br>TC-043411 → TD-TC-043411.json<br>TC-043412 → TD-TC-043412.json<br>TC-043417 → TD-TC-043417.json<br>TC-043419 → TD-TC-043419.step1.auth-only.json, TD-TC-043419.step2.cancellation.json<br>TC-043420 → TD-TC-043420.step1.auth-only.json, TD-TC-043420.step2.completion.json<br>TC-043421 → TD-TC-043421.step1.auth-only.json, TD-TC-043421.step2.completion.json, TD-TC-043421.step3.reversal.json<br>TC-043422 → TD-TC-043422.step1.auth-only.json, TD-TC-043422.step2.completion.json, TD-TC-043422.step3.timeout-reversal.json<br>TC-043423 → TD-TC-043423.step1.auth-only.json, TD-TC-043423.step2.completion.json<br>TC-043424 → TD-TC-043424.step1.auth-only.json, TD-TC-043424.step2.completion.json<br>TC-043426 → TD-TC-043426.step1.auth-only.json, TD-TC-043426.step2.cancellation.json, TD-TC-043426.step3.totals.json<br>TC-043427 → TD-TC-043427.step1.auth-only.json, TD-TC-043427.step2.completion.json, TD-TC-043427.step3.totals.json<br>TC-043428 → TD-TC-043428.step1.auth-only.json, TD-TC-043428.step2.totals.json<br>TC-043429 → TD-TC-043429.json<br>TC-043431 → TD-TC-043431.json<br>TC-043432 → TD-TC-043432.json<br>TC-043435 → TD-TC-043435.json<br>TC-043437 → TD-TC-043437.json<br>TC-043438 → TD-TC-043438.json<br>TC-043439 → TD-TC-043439.json<br>TC-043440 → TD-TC-043440.json<br>TC-043442 → TD-TC-043442.json<br>TC-043443 → TD-TC-043443.json<br>TC-043444 → TD-TC-043444.json<br>TC-043445 → TD-TC-043445.json<br>TC-043450 → TD-TC-043450.json<br>TC-043451 → TD-TC-043451.step1.auth-only.json, TD-TC-043451.step2.cancellation.json<br>TC-043452 → TD-TC-043452.step1.auth-only.json, TD-TC-043452.step2.completion.json<br>TC-043453 → TD-TC-043453.step1.auth-only.json, TD-TC-043453.step2.completion.json, TD-TC-043453.step3.reversal.json<br>TC-043454 → TD-TC-043454.step1.auth-only.json, TD-TC-043454.step2.completion.json, TD-TC-043454.step3.timeout-reversal.json<br>TC-043455 → TD-TC-043455.step1.auth-only.json, TD-TC-043455.step2.completion.json<br>TC-043456 → TD-TC-043456.step1.auth-only.json, TD-TC-043456.step2.completion.json<br>TC-043458 → TD-TC-043458.step1.auth-only.json, TD-TC-043458.step2.cancellation.json, TD-TC-043458.step3.totals.json<br>TC-043459 → TD-TC-043459.step1.auth-only.json, TD-TC-043459.step2.completion.json, TD-TC-043459.step3.totals.json<br>TC-043460 → TD-TC-043460.step1.auth-only.json, TD-TC-043460.step2.totals.json<br>TC-043462 → TD-TC-043462.json<br>TC-043463 → TD-TC-043463.json<br>TC-043467 → TD-TC-043467.json<br>TC-043468 → TD-TC-043468.json<br>TC-043470 → TD-TC-043470.json<br>TC-043471 → TD-TC-043471.json<br>TC-043472 → TD-TC-043472.json<br>TC-043473 → TD-TC-043473.json<br>TC-043475 → TD-TC-043475.json<br>TC-043476 → TD-TC-043476.json<br>TC-043477 → TD-TC-043477.json<br>TC-043478 → TD-TC-043478.json<br>TC-043483 → TD-TC-043483.json<br>TC-043485 → TD-TC-043485.step1.auth-only.json, TD-TC-043485.step2.cancellation.json<br>TC-043486 → TD-TC-043486.step1.auth-only.json, TD-TC-043486.step2.completion.json<br>TC-043487 → TD-TC-043487.step1.auth-only.json, TD-TC-043487.step2.completion.json, TD-TC-043487.step3.reversal.json<br>TC-043488 → TD-TC-043488.step1.auth-only.json, TD-TC-043488.step2.completion.json, TD-TC-043488.step3.timeout-reversal.json<br>TC-043489 → TD-TC-043489.step1.auth-only.json, TD-TC-043489.step2.completion.json<br>TC-043490 → TD-TC-043490.step1.auth-only.json, TD-TC-043490.step2.completion.json<br>TC-043492 → TD-TC-043492.step1.auth-only.json, TD-TC-043492.step2.cancellation.json, TD-TC-043492.step3.totals.json<br>TC-043493 → TD-TC-043493.step1.auth-only.json, TD-TC-043493.step2.completion.json, TD-TC-043493.step3.totals.json<br>TC-043494 → TD-TC-043494.step1.auth-only.json, TD-TC-043494.step2.totals.json<br>TC-043495 → TD-TC-043495.json<br>TC-043497 → TD-TC-043497.json<br>TC-043498 → TD-TC-043498.json<br>TC-043501 → TD-TC-043501.json<br>TC-043502 → TD-TC-043502.step1.return.json, TD-TC-043502.step2.totals.json<br>TC-043503 → TD-TC-043503.json<br>TC-043505 → TD-TC-043505.json<br>TC-043506 → TD-TC-043506.step1.return.json, TD-TC-043506.step2.totals.json<br>TC-043507 → TD-TC-043507.json<br>TC-043509 → TD-TC-043509.json<br>TC-043510 → TD-TC-043510.step1.return.json, TD-TC-043510.step2.totals.json<br>TC-043512 → TD-TC-043512.json<br>TC-043513 → TD-TC-043513.step1.return.json, TD-TC-043513.step2.totals.json<br>TC-043515 → TD-TC-043515.json<br>TC-043516 → TD-TC-043516.step1.return.json, TD-TC-043516.step2.totals.json<br>TC-043518 → TD-TC-043518.json<br>TC-043519 → TD-TC-043519.step1.return.json, TD-TC-043519.step2.totals.json<br>TC-043521 → TD-TC-043521.json<br>TC-043522 → TD-TC-043522.step1.return.json, TD-TC-043522.step2.totals.json<br>TC-043524 → TD-TC-043524.json<br>TC-043525 → TD-TC-043525.step1.return.json, TD-TC-043525.step2.totals.json<br>TC-043527 → TD-TC-043527.json<br>TC-043528 → TD-TC-043528.step1.balance-inquiry.json, TD-TC-043528.step2.totals.json<br>TC-043529 → TD-TC-043529.json<br>TC-043531 → TD-TC-043531.json<br>TC-043532 → TD-TC-043532.step1.balance-inquiry.json, TD-TC-043532.step2.totals.json<br>TC-043533 → TD-TC-043533.json<br>TC-043535 → TD-TC-043535.json<br>TC-043536 → TD-TC-043536.step1.balance-inquiry.json, TD-TC-043536.step2.totals.json<br>TC-043538 → TD-TC-043538.json<br>TC-043539 → TD-TC-043539.step1.balance-inquiry.json, TD-TC-043539.step2.totals.json<br>TC-043541 → TD-TC-043541.json<br>TC-043542 → TD-TC-043542.step1.balance-inquiry.json, TD-TC-043542.step2.totals.json<br>TC-043544 → TD-TC-043544.json<br>TC-043545 → TD-TC-043545.step1.balance-inquiry.json, TD-TC-043545.step2.totals.json<br>TC-043547 → TD-TC-043547.json<br>TC-043548 → TD-TC-043548.step1.balance-inquiry.json, TD-TC-043548.step2.totals.json<br>TC-043550 → TD-TC-043550.json<br>TC-043551 → TD-TC-043551.step1.balance-inquiry.json, TD-TC-043551.step2.totals.json<br>TC-043553 → TD-TC-043553.json<br>TC-043554 → TD-TC-043554.step1.sv-activation.json, TD-TC-043554.step2.totals.json<br>TC-043558 → TD-TC-043558.json<br>TC-043559 → TD-TC-043559.step1.sv-activation.json, TD-TC-043559.step2.totals.json<br>TC-043561 → TD-TC-043561.json<br>TC-043562 → TD-TC-043562.step1.sv-activation.json, TD-TC-043562.step2.totals.json<br>TC-043564 → TD-TC-043564.json<br>TC-043565 → TD-TC-043565.step1.sv-activation.json, TD-TC-043565.step2.totals.json<br>TC-043567 → TD-TC-043567.json<br>TC-043568 → TD-TC-043568.step1.sv-activation.json, TD-TC-043568.step2.totals.json<br>TC-043570 → TD-TC-043570.json<br>TC-043571 → TD-TC-043571.step1.sv-activation.json, TD-TC-043571.step2.totals.json<br>TC-043573 → TD-TC-043573.json<br>TC-043574 → TD-TC-043574.step1.sv-deactivation.json, TD-TC-043574.step2.totals.json<br>TC-043578 → TD-TC-043578.json<br>TC-043579 → TD-TC-043579.step1.sv-deactivation.json, TD-TC-043579.step2.totals.json<br>TC-043581 → TD-TC-043581.json<br>TC-043582 → TD-TC-043582.step1.sv-deactivation.json, TD-TC-043582.step2.totals.json<br>TC-043584 → TD-TC-043584.json<br>TC-043585 → TD-TC-043585.step1.sv-deactivation.json, TD-TC-043585.step2.totals.json<br>TC-043587 → TD-TC-043587.json<br>TC-043588 → TD-TC-043588.step1.sv-deactivation.json, TD-TC-043588.step2.totals.json<br>TC-043590 → TD-TC-043590.json<br>TC-043591 → TD-TC-043591.step1.sv-deactivation.json, TD-TC-043591.step2.totals.json<br>TC-043593 → TD-TC-043593.json<br>TC-043594 → TD-TC-043594.step1.sv-balance-merge.json, TD-TC-043594.step2.totals.json<br>TC-043598 → TD-TC-043598.json<br>TC-043599 → TD-TC-043599.step1.sv-balance-merge.json, TD-TC-043599.step2.totals.json<br>TC-043601 → TD-TC-043601.json<br>TC-043602 → TD-TC-043602.step1.sv-balance-merge.json, TD-TC-043602.step2.totals.json<br>TC-043604 → TD-TC-043604.json<br>TC-043605 → TD-TC-043605.step1.sv-balance-merge.json, TD-TC-043605.step2.totals.json<br>TC-043607 → TD-TC-043607.json<br>TC-043608 → TD-TC-043608.step1.sv-balance-merge.json, TD-TC-043608.step2.totals.json<br>TC-043610 → TD-TC-043610.json<br>TC-043611 → TD-TC-043611.step1.sv-balance-merge.json, TD-TC-043611.step2.totals.json<br>TC-043613 → TD-TC-043613.json<br>TC-043614 → TD-TC-043614.step1.sv-replace-card.json, TD-TC-043614.step2.totals.json<br>TC-043618 → TD-TC-043618.json<br>TC-043619 → TD-TC-043619.step1.sv-replace-card.json, TD-TC-043619.step2.totals.json<br>TC-043621 → TD-TC-043621.json<br>TC-043622 → TD-TC-043622.step1.sv-replace-card.json, TD-TC-043622.step2.totals.json<br>TC-043624 → TD-TC-043624.json<br>TC-043625 → TD-TC-043625.step1.sv-replace-card.json, TD-TC-043625.step2.totals.json<br>TC-043627 → TD-TC-043627.json<br>TC-043628 → TD-TC-043628.step1.sv-replace-card.json, TD-TC-043628.step2.totals.json<br>TC-043630 → TD-TC-043630.json<br>TC-043631 → TD-TC-043631.step1.sv-replace-card.json, TD-TC-043631.step2.totals.json<br>TC-043633 → TD-TC-043633.json<br>TC-043634 → TD-TC-043634.step1.sv-recharge.json, TD-TC-043634.step2.totals.json<br>TC-043638 → TD-TC-043638.json<br>TC-043639 → TD-TC-043639.step1.sv-recharge.json, TD-TC-043639.step2.totals.json<br>TC-043641 → TD-TC-043641.json<br>TC-043642 → TD-TC-043642.step1.sv-recharge.json, TD-TC-043642.step2.totals.json<br>TC-043644 → TD-TC-043644.json<br>TC-043645 → TD-TC-043645.step1.sv-recharge.json, TD-TC-043645.step2.totals.json<br>TC-043647 → TD-TC-043647.json<br>TC-043648 → TD-TC-043648.step1.sv-recharge.json, TD-TC-043648.step2.totals.json<br>TC-043650 → TD-TC-043650.json<br>TC-043651 → TD-TC-043651.step1.sv-recharge.json, TD-TC-043651.step2.totals.json<br>TC-043653 → TD-TC-043653.json<br>TC-043654 → TD-TC-043654.json<br>TC-043655 → TD-TC-043655.json<br>TC-043656 → TD-TC-043656.json<br>TC-043657 → TD-TC-043657.json<br>TC-043658 → TD-TC-043658.json<br>TC-043659 → TD-TC-043659.json<br>TC-043660 → TD-TC-043660.json<br>TC-043661 → TD-TC-043661.json<br>TC-043662 → TD-TC-043662.json<br>TC-043663 → TD-TC-043663.json<br>TC-043664 → TD-TC-043664.json<br>TC-043665 → TD-TC-043665.json<br>TC-043666 → TD-TC-043666.json<br>TC-043667 → TD-TC-043667.json<br>TC-043669 → TD-TC-043669.json<br>TC-043671 → TD-TC-043671.json<br>TC-043673 → TD-TC-043673.json<br>TC-043675 → TD-TC-043675.json<br>TC-043677 → TD-TC-043677.json<br>TC-043679 → TD-TC-043679.json<br>TC-043681 → TD-TC-043681.json<br>TC-043682 → TD-TC-043682.json<br>TC-043684 → TD-TC-043684.json<br>TC-043685 → TD-TC-043685.json<br>TC-043687 → TD-TC-043687.json<br>TC-043689 → TD-TC-043689.json<br>TC-043691 → TD-TC-043691.json<br>TC-043693 → TD-TC-043693.json<br>TC-043695 → TD-TC-043695.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-043088.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043093** (BR77_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-043093.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5532763874744112`**<br>• **Card Discretionary Block Data** = **`32102011776651712010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`430931`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`8440`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-043093.json line 10](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043093.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-043187 → TD-TC-043187.json<br>TC-043192 → TD-TC-043192.json<br>TC-043193 → TD-TC-043193.step1.purchase.json, TD-TC-043193.step2.reversal.json<br>TC-043194 → TD-TC-043194.step1.purchase.json, TD-TC-043194.step2.timeout-reversal.json<br>TC-043197 → TD-TC-043197.step1.purchase.json, TD-TC-043197.step2.timeout-reversal.json<br>TC-043198 → TD-TC-043198.step1.purchase.json, TD-TC-043198.step2.timeout-reversal.json<br>TC-043199 → TD-TC-043199.step1.purchase.json, TD-TC-043199.step2.timeout-reversal.json, TD-TC-043199.step3.timeout-reversal.json, TD-TC-043199.step4.timeout-reversal.json<br>TC-043200 → TD-TC-043200.step1.purchase.json, TD-TC-043200.step2.reversal.json, TD-TC-043200.step3.totals.json<br>TC-043201 → TD-TC-043201.step1.purchase.json, TD-TC-043201.step2.totals.json<br>TC-043435 → TD-TC-043435.json<br>TC-043437 → TD-TC-043437.json<br>TC-043438 → TD-TC-043438.json<br>TC-043439 → TD-TC-043439.json<br>TC-043440 → TD-TC-043440.json<br>TC-043442 → TD-TC-043442.json<br>TC-043443 → TD-TC-043443.json<br>TC-043444 → TD-TC-043444.json<br>TC-043445 → TD-TC-043445.json<br>TC-043450 → TD-TC-043450.json<br>TC-043451 → TD-TC-043451.step1.auth-only.json, TD-TC-043451.step2.cancellation.json<br>TC-043452 → TD-TC-043452.step1.auth-only.json, TD-TC-043452.step2.completion.json<br>TC-043453 → TD-TC-043453.step1.auth-only.json, TD-TC-043453.step2.completion.json, TD-TC-043453.step3.reversal.json<br>TC-043454 → TD-TC-043454.step1.auth-only.json, TD-TC-043454.step2.completion.json, TD-TC-043454.step3.timeout-reversal.json<br>TC-043455 → TD-TC-043455.step1.auth-only.json, TD-TC-043455.step2.completion.json<br>TC-043456 → TD-TC-043456.step1.auth-only.json, TD-TC-043456.step2.completion.json<br>TC-043458 → TD-TC-043458.step1.auth-only.json, TD-TC-043458.step2.cancellation.json, TD-TC-043458.step3.totals.json<br>TC-043459 → TD-TC-043459.step1.auth-only.json, TD-TC-043459.step2.completion.json, TD-TC-043459.step3.totals.json<br>TC-043460 → TD-TC-043460.step1.auth-only.json, TD-TC-043460.step2.totals.json<br>TC-043462 → TD-TC-043462.json<br>TC-043463 → TD-TC-043463.json<br>TC-043467 → TD-TC-043467.json<br>TC-043521 → TD-TC-043521.json<br>TC-043522 → TD-TC-043522.step1.return.json, TD-TC-043522.step2.totals.json<br>TC-043547 → TD-TC-043547.json<br>TC-043548 → TD-TC-043548.step1.balance-inquiry.json, TD-TC-043548.step2.totals.json<br>TC-043567 → TD-TC-043567.json<br>TC-043568 → TD-TC-043568.step1.sv-activation.json, TD-TC-043568.step2.totals.json<br>TC-043587 → TD-TC-043587.json<br>TC-043588 → TD-TC-043588.step1.sv-deactivation.json, TD-TC-043588.step2.totals.json<br>TC-043607 → TD-TC-043607.json<br>TC-043608 → TD-TC-043608.step1.sv-balance-merge.json, TD-TC-043608.step2.totals.json<br>TC-043627 → TD-TC-043627.json<br>TC-043628 → TD-TC-043628.step1.sv-replace-card.json, TD-TC-043628.step2.totals.json<br>TC-043647 → TD-TC-043647.json<br>TC-043648 → TD-TC-043648.step1.sv-recharge.json, TD-TC-043648.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5568293395519444`**<br>• **Card Discretionary Block Data** = **`1029`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`431871`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-043187.json line 27](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043187.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-043248 → TD-TC-043248.step1.auth-only.json, TD-TC-043248.step2.totals.json<br>TC-043288 → TD-TC-043288.step1.auth-only.json, TD-TC-043288.step2.totals.json<br>TC-043324 → TD-TC-043324.step1.auth-only.json, TD-TC-043324.step2.totals.json<br>TC-043362 → TD-TC-043362.step1.auth-only.json, TD-TC-043362.step2.totals.json<br>TC-043395 → TD-TC-043395.step1.auth-only.json, TD-TC-043395.step2.totals.json<br>TC-043428 → TD-TC-043428.step1.auth-only.json, TD-TC-043428.step2.totals.json<br>TC-043460 → TD-TC-043460.step1.auth-only.json, TD-TC-043460.step2.totals.json<br>TC-043494 → TD-TC-043494.step1.auth-only.json, TD-TC-043494.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'AO  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043248** (BR77_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-043248.step1.auth-only.json`, `TD-TC-043248.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043248.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5569558850980524`**<br>• **Card Discretionary Block Data** = **`27122011373952227910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`432481`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-043248.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`5UOGEZK6`**<br>• **Software Version** = **`V6ZLFE39`**<br>• **Firmware Version** = **`DLK2QUJG`**<br>• **Sequence Number** = **`432482`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-043248.step2.totals.json line 20](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_data/TD-TC-043248.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**208 TCs** (Main)<br>TC-043094 → TD-TC-043094.step1.purchase.json, TD-TC-043094.step2.reversal.json<br>TC-043095 → TD-TC-043095.step1.purchase.json, TD-TC-043095.step2.timeout-reversal.json<br>TC-043096 → TD-TC-043096.step1.purchase.json, TD-TC-043096.step2.timeout-reversal.json, TD-TC-043096.step3.timeout-reversal.json<br>TC-043098 → TD-TC-043098.step1.purchase.json, TD-TC-043098.step2.timeout-reversal.json<br>TC-043099 → TD-TC-043099.step1.purchase.json, TD-TC-043099.step2.timeout-reversal.json<br>TC-043100 → TD-TC-043100.step1.purchase.json, TD-TC-043100.step2.timeout-reversal.json, TD-TC-043100.step3.timeout-reversal.json, TD-TC-043100.step4.timeout-reversal.json<br>TC-043111 → TD-TC-043111.step1.purchase.json, TD-TC-043111.step2.reversal.json<br>TC-043112 → TD-TC-043112.step1.purchase.json, TD-TC-043112.step2.timeout-reversal.json<br>TC-043113 → TD-TC-043113.step1.purchase.json, TD-TC-043113.step2.timeout-reversal.json, TD-TC-043113.step3.timeout-reversal.json<br>TC-043115 → TD-TC-043115.step1.purchase.json, TD-TC-043115.step2.timeout-reversal.json<br>TC-043116 → TD-TC-043116.step1.purchase.json, TD-TC-043116.step2.timeout-reversal.json<br>TC-043117 → TD-TC-043117.step1.purchase.json, TD-TC-043117.step2.timeout-reversal.json, TD-TC-043117.step3.timeout-reversal.json, TD-TC-043117.step4.timeout-reversal.json<br>TC-043118 → TD-TC-043118.step1.purchase.json, TD-TC-043118.step2.reversal.json, TD-TC-043118.step3.totals.json<br>TC-043122 → TD-TC-043122.step1.purchase.json, TD-TC-043122.step2.reversal.json<br>TC-043129 → TD-TC-043129.step1.purchase.json, TD-TC-043129.step2.reversal.json<br>TC-043130 → TD-TC-043130.step1.purchase.json, TD-TC-043130.step2.timeout-reversal.json<br>TC-043131 → TD-TC-043131.step1.purchase.json, TD-TC-043131.step2.timeout-reversal.json, TD-TC-043131.step3.timeout-reversal.json<br>TC-043133 → TD-TC-043133.step1.purchase.json, TD-TC-043133.step2.timeout-reversal.json<br>TC-043134 → TD-TC-043134.step1.purchase.json, TD-TC-043134.step2.timeout-reversal.json<br>TC-043135 → TD-TC-043135.step1.purchase.json, TD-TC-043135.step2.timeout-reversal.json, TD-TC-043135.step3.timeout-reversal.json, TD-TC-043135.step4.timeout-reversal.json<br>TC-043136 → TD-TC-043136.step1.purchase.json, TD-TC-043136.step2.reversal.json, TD-TC-043136.step3.totals.json<br>TC-043145 → TD-TC-043145.step1.purchase.json, TD-TC-043145.step2.reversal.json<br>TC-043146 → TD-TC-043146.step1.purchase.json, TD-TC-043146.step2.timeout-reversal.json<br>TC-043147 → TD-TC-043147.step1.purchase.json, TD-TC-043147.step2.timeout-reversal.json, TD-TC-043147.step3.timeout-reversal.json<br>TC-043149 → TD-TC-043149.step1.purchase.json, TD-TC-043149.step2.timeout-reversal.json<br>TC-043150 → TD-TC-043150.step1.purchase.json, TD-TC-043150.step2.timeout-reversal.json<br>TC-043151 → TD-TC-043151.step1.purchase.json, TD-TC-043151.step2.timeout-reversal.json, TD-TC-043151.step3.timeout-reversal.json, TD-TC-043151.step4.timeout-reversal.json<br>TC-043152 → TD-TC-043152.step1.purchase.json, TD-TC-043152.step2.reversal.json, TD-TC-043152.step3.totals.json<br>TC-043161 → TD-TC-043161.step1.purchase.json, TD-TC-043161.step2.reversal.json<br>TC-043162 → TD-TC-043162.step1.purchase.json, TD-TC-043162.step2.timeout-reversal.json<br>TC-043163 → TD-TC-043163.step1.purchase.json, TD-TC-043163.step2.timeout-reversal.json, TD-TC-043163.step3.timeout-reversal.json<br>TC-043165 → TD-TC-043165.step1.purchase.json, TD-TC-043165.step2.timeout-reversal.json<br>TC-043166 → TD-TC-043166.step1.purchase.json, TD-TC-043166.step2.timeout-reversal.json<br>TC-043167 → TD-TC-043167.step1.purchase.json, TD-TC-043167.step2.timeout-reversal.json, TD-TC-043167.step3.timeout-reversal.json, TD-TC-043167.step4.timeout-reversal.json<br>TC-043168 → TD-TC-043168.step1.purchase.json, TD-TC-043168.step2.reversal.json, TD-TC-043168.step3.totals.json<br>TC-043177 → TD-TC-043177.step1.purchase.json, TD-TC-043177.step2.reversal.json<br>TC-043178 → TD-TC-043178.step1.purchase.json, TD-TC-043178.step2.timeout-reversal.json<br>TC-043179 → TD-TC-043179.step1.purchase.json, TD-TC-043179.step2.timeout-reversal.json, TD-TC-043179.step3.timeout-reversal.json<br>TC-043181 → TD-TC-043181.step1.purchase.json, TD-TC-043181.step2.timeout-reversal.json<br>TC-043182 → TD-TC-043182.step1.purchase.json, TD-TC-043182.step2.timeout-reversal.json<br>TC-043183 → TD-TC-043183.step1.purchase.json, TD-TC-043183.step2.timeout-reversal.json, TD-TC-043183.step3.timeout-reversal.json, TD-TC-043183.step4.timeout-reversal.json<br>TC-043184 → TD-TC-043184.step1.purchase.json, TD-TC-043184.step2.reversal.json, TD-TC-043184.step3.totals.json<br>TC-043193 → TD-TC-043193.step1.purchase.json, TD-TC-043193.step2.reversal.json<br>TC-043194 → TD-TC-043194.step1.purchase.json, TD-TC-043194.step2.timeout-reversal.json<br>TC-043195 → TD-TC-043195.step1.purchase.json, TD-TC-043195.step2.timeout-reversal.json, TD-TC-043195.step3.timeout-reversal.json<br>TC-043197 → TD-TC-043197.step1.purchase.json, TD-TC-043197.step2.timeout-reversal.json<br>TC-043198 → TD-TC-043198.step1.purchase.json, TD-TC-043198.step2.timeout-reversal.json<br>TC-043199 → TD-TC-043199.step1.purchase.json, TD-TC-043199.step2.timeout-reversal.json, TD-TC-043199.step3.timeout-reversal.json, TD-TC-043199.step4.timeout-reversal.json<br>TC-043200 → TD-TC-043200.step1.purchase.json, TD-TC-043200.step2.reversal.json, TD-TC-043200.step3.totals.json<br>TC-043209 → TD-TC-043209.step1.purchase.json, TD-TC-043209.step2.reversal.json<br>TC-043210 → TD-TC-043210.step1.purchase.json, TD-TC-043210.step2.timeout-reversal.json<br>TC-043211 → TD-TC-043211.step1.purchase.json, TD-TC-043211.step2.timeout-reversal.json, TD-TC-043211.step3.timeout-reversal.json<br>TC-043213 → TD-TC-043213.step1.purchase.json, TD-TC-043213.step2.timeout-reversal.json<br>TC-043214 → TD-TC-043214.step1.purchase.json, TD-TC-043214.step2.timeout-reversal.json<br>TC-043215 → TD-TC-043215.step1.purchase.json, TD-TC-043215.step2.timeout-reversal.json, TD-TC-043215.step3.timeout-reversal.json, TD-TC-043215.step4.timeout-reversal.json<br>TC-043216 → TD-TC-043216.step1.purchase.json, TD-TC-043216.step2.reversal.json, TD-TC-043216.step3.totals.json<br>TC-043237 → TD-TC-043237.step1.auth-only.json, TD-TC-043237.step2.cancellation.json<br>TC-043239 → TD-TC-043239.step1.auth-only.json, TD-TC-043239.step2.completion.json, TD-TC-043239.step3.reversal.json<br>TC-043240 → TD-TC-043240.step1.auth-only.json, TD-TC-043240.step2.completion.json, TD-TC-043240.step3.timeout-reversal.json<br>TC-043245 → TD-TC-043245.step1.auth-only.json, TD-TC-043245.step2.cancellation.json, TD-TC-043245.step3.cancellation.json<br>TC-043246 → TD-TC-043246.step1.auth-only.json, TD-TC-043246.step2.cancellation.json, TD-TC-043246.step3.totals.json<br>TC-043277 → TD-TC-043277.step1.auth-only.json, TD-TC-043277.step2.cancellation.json<br>TC-043279 → TD-TC-043279.step1.auth-only.json, TD-TC-043279.step2.completion.json, TD-TC-043279.step3.reversal.json<br>TC-043280 → TD-TC-043280.step1.auth-only.json, TD-TC-043280.step2.completion.json, TD-TC-043280.step3.timeout-reversal.json<br>TC-043285 → TD-TC-043285.step1.auth-only.json, TD-TC-043285.step2.cancellation.json, TD-TC-043285.step3.cancellation.json<br>TC-043286 → TD-TC-043286.step1.auth-only.json, TD-TC-043286.step2.cancellation.json, TD-TC-043286.step3.totals.json<br>TC-043296 → TD-TC-043296.step1.auth-only.json, TD-TC-043296.step2.cancellation.json<br>TC-043315 → TD-TC-043315.step1.auth-only.json, TD-TC-043315.step2.cancellation.json<br>TC-043317 → TD-TC-043317.step1.auth-only.json, TD-TC-043317.step2.completion.json, TD-TC-043317.step3.reversal.json<br>TC-043318 → TD-TC-043318.step1.auth-only.json, TD-TC-043318.step2.completion.json, TD-TC-043318.step3.timeout-reversal.json<br>TC-043321 → TD-TC-043321.step1.auth-only.json, TD-TC-043321.step2.cancellation.json, TD-TC-043321.step3.cancellation.json<br>TC-043322 → TD-TC-043322.step1.auth-only.json, TD-TC-043322.step2.cancellation.json, TD-TC-043322.step3.totals.json<br>TC-043335 → TD-TC-043335.json<br>TC-043353 → TD-TC-043353.step1.auth-only.json, TD-TC-043353.step2.cancellation.json<br>TC-043355 → TD-TC-043355.step1.auth-only.json, TD-TC-043355.step2.completion.json, TD-TC-043355.step3.reversal.json<br>TC-043356 → TD-TC-043356.step1.auth-only.json, TD-TC-043356.step2.completion.json, TD-TC-043356.step3.timeout-reversal.json<br>TC-043359 → TD-TC-043359.step1.auth-only.json, TD-TC-043359.step2.cancellation.json, TD-TC-043359.step3.cancellation.json<br>TC-043360 → TD-TC-043360.step1.auth-only.json, TD-TC-043360.step2.cancellation.json, TD-TC-043360.step3.totals.json<br>TC-043386 → TD-TC-043386.step1.auth-only.json, TD-TC-043386.step2.cancellation.json<br>TC-043388 → TD-TC-043388.step1.auth-only.json, TD-TC-043388.step2.completion.json, TD-TC-043388.step3.reversal.json<br>TC-043389 → TD-TC-043389.step1.auth-only.json, TD-TC-043389.step2.completion.json, TD-TC-043389.step3.timeout-reversal.json<br>TC-043392 → TD-TC-043392.step1.auth-only.json, TD-TC-043392.step2.cancellation.json, TD-TC-043392.step3.cancellation.json<br>TC-043393 → TD-TC-043393.step1.auth-only.json, TD-TC-043393.step2.cancellation.json, TD-TC-043393.step3.totals.json<br>TC-043419 → TD-TC-043419.step1.auth-only.json, TD-TC-043419.step2.cancellation.json<br>TC-043421 → TD-TC-043421.step1.auth-only.json, TD-TC-043421.step2.completion.json, TD-TC-043421.step3.reversal.json<br>TC-043422 → TD-TC-043422.step1.auth-only.json, TD-TC-043422.step2.completion.json, TD-TC-043422.step3.timeout-reversal.json<br>TC-043425 → TD-TC-043425.step1.auth-only.json, TD-TC-043425.step2.cancellation.json, TD-TC-043425.step3.cancellation.json<br>TC-043426 → TD-TC-043426.step1.auth-only.json, TD-TC-043426.step2.cancellation.json, TD-TC-043426.step3.totals.json<br>TC-043451 → TD-TC-043451.step1.auth-only.json, TD-TC-043451.step2.cancellation.json<br>TC-043453 → TD-TC-043453.step1.auth-only.json, TD-TC-043453.step2.completion.json, TD-TC-043453.step3.reversal.json<br>TC-043454 → TD-TC-043454.step1.auth-only.json, TD-TC-043454.step2.completion.json, TD-TC-043454.step3.timeout-reversal.json<br>TC-043457 → TD-TC-043457.step1.auth-only.json, TD-TC-043457.step2.cancellation.json, TD-TC-043457.step3.cancellation.json<br>TC-043458 → TD-TC-043458.step1.auth-only.json, TD-TC-043458.step2.cancellation.json, TD-TC-043458.step3.totals.json<br>TC-043485 → TD-TC-043485.step1.auth-only.json, TD-TC-043485.step2.cancellation.json<br>TC-043487 → TD-TC-043487.step1.auth-only.json, TD-TC-043487.step2.completion.json, TD-TC-043487.step3.reversal.json<br>TC-043488 → TD-TC-043488.step1.auth-only.json, TD-TC-043488.step2.completion.json, TD-TC-043488.step3.timeout-reversal.json<br>TC-043491 → TD-TC-043491.step1.auth-only.json, TD-TC-043491.step2.cancellation.json, TD-TC-043491.step3.cancellation.json<br>TC-043492 → TD-TC-043492.step1.auth-only.json, TD-TC-043492.step2.cancellation.json, TD-TC-043492.step3.totals.json<br>TC-043501 → TD-TC-043501.json<br>TC-043502 → TD-TC-043502.step1.return.json, TD-TC-043502.step2.totals.json<br>TC-043503 → TD-TC-043503.json<br>TC-043505 → TD-TC-043505.json<br>TC-043506 → TD-TC-043506.step1.return.json, TD-TC-043506.step2.totals.json<br>TC-043507 → TD-TC-043507.json<br>TC-043509 → TD-TC-043509.json<br>TC-043510 → TD-TC-043510.step1.return.json, TD-TC-043510.step2.totals.json<br>TC-043512 → TD-TC-043512.json<br>TC-043513 → TD-TC-043513.step1.return.json, TD-TC-043513.step2.totals.json<br>TC-043515 → TD-TC-043515.json<br>TC-043516 → TD-TC-043516.step1.return.json, TD-TC-043516.step2.totals.json<br>TC-043518 → TD-TC-043518.json<br>TC-043519 → TD-TC-043519.step1.return.json, TD-TC-043519.step2.totals.json<br>TC-043521 → TD-TC-043521.json<br>TC-043522 → TD-TC-043522.step1.return.json, TD-TC-043522.step2.totals.json<br>TC-043524 → TD-TC-043524.json<br>TC-043525 → TD-TC-043525.step1.return.json, TD-TC-043525.step2.totals.json<br>TC-043527 → TD-TC-043527.json<br>TC-043528 → TD-TC-043528.step1.balance-inquiry.json, TD-TC-043528.step2.totals.json<br>TC-043529 → TD-TC-043529.json<br>TC-043531 → TD-TC-043531.json<br>TC-043532 → TD-TC-043532.step1.balance-inquiry.json, TD-TC-043532.step2.totals.json<br>TC-043533 → TD-TC-043533.json<br>TC-043535 → TD-TC-043535.json<br>TC-043536 → TD-TC-043536.step1.balance-inquiry.json, TD-TC-043536.step2.totals.json<br>TC-043538 → TD-TC-043538.json<br>TC-043539 → TD-TC-043539.step1.balance-inquiry.json, TD-TC-043539.step2.totals.json<br>TC-043541 → TD-TC-043541.json<br>TC-043542 → TD-TC-043542.step1.balance-inquiry.json, TD-TC-043542.step2.totals.json<br>TC-043544 → TD-TC-043544.json<br>TC-043545 → TD-TC-043545.step1.balance-inquiry.json, TD-TC-043545.step2.totals.json<br>TC-043547 → TD-TC-043547.json<br>TC-043548 → TD-TC-043548.step1.balance-inquiry.json, TD-TC-043548.step2.totals.json<br>TC-043550 → TD-TC-043550.json<br>TC-043551 → TD-TC-043551.step1.balance-inquiry.json, TD-TC-043551.step2.totals.json<br>TC-043553 → TD-TC-043553.json<br>TC-043554 → TD-TC-043554.step1.sv-activation.json, TD-TC-043554.step2.totals.json<br>TC-043558 → TD-TC-043558.json<br>TC-043559 → TD-TC-043559.step1.sv-activation.json, TD-TC-043559.step2.totals.json<br>TC-043561 → TD-TC-043561.json<br>TC-043562 → TD-TC-043562.step1.sv-activation.json, TD-TC-043562.step2.totals.json<br>TC-043564 → TD-TC-043564.json<br>TC-043565 → TD-TC-043565.step1.sv-activation.json, TD-TC-043565.step2.totals.json<br>TC-043567 → TD-TC-043567.json<br>TC-043568 → TD-TC-043568.step1.sv-activation.json, TD-TC-043568.step2.totals.json<br>TC-043570 → TD-TC-043570.json<br>TC-043571 → TD-TC-043571.step1.sv-activation.json, TD-TC-043571.step2.totals.json<br>TC-043573 → TD-TC-043573.json<br>TC-043574 → TD-TC-043574.step1.sv-deactivation.json, TD-TC-043574.step2.totals.json<br>TC-043578 → TD-TC-043578.json<br>TC-043579 → TD-TC-043579.step1.sv-deactivation.json, TD-TC-043579.step2.totals.json<br>TC-043581 → TD-TC-043581.json<br>TC-043582 → TD-TC-043582.step1.sv-deactivation.json, TD-TC-043582.step2.totals.json<br>TC-043584 → TD-TC-043584.json<br>TC-043585 → TD-TC-043585.step1.sv-deactivation.json, TD-TC-043585.step2.totals.json<br>TC-043587 → TD-TC-043587.json<br>TC-043588 → TD-TC-043588.step1.sv-deactivation.json, TD-TC-043588.step2.totals.json<br>TC-043590 → TD-TC-043590.json<br>TC-043591 → TD-TC-043591.step1.sv-deactivation.json, TD-TC-043591.step2.totals.json<br>TC-043593 → TD-TC-043593.json<br>TC-043594 → TD-TC-043594.step1.sv-balance-merge.json, TD-TC-043594.step2.totals.json<br>TC-043598 → TD-TC-043598.json<br>TC-043599 → TD-TC-043599.step1.sv-balance-merge.json, TD-TC-043599.step2.totals.json<br>TC-043601 → TD-TC-043601.json<br>TC-043602 → TD-TC-043602.step1.sv-balance-merge.json, TD-TC-043602.step2.totals.json<br>TC-043604 → TD-TC-043604.json<br>TC-043605 → TD-TC-043605.step1.sv-balance-merge.json, TD-TC-043605.step2.totals.json<br>TC-043607 → TD-TC-043607.json<br>TC-043608 → TD-TC-043608.step1.sv-balance-merge.json, TD-TC-043608.step2.totals.json<br>TC-043610 → TD-TC-043610.json<br>TC-043611 → TD-TC-043611.step1.sv-balance-merge.json, TD-TC-043611.step2.totals.json<br>TC-043613 → TD-TC-043613.json<br>TC-043614 → TD-TC-043614.step1.sv-replace-card.json, TD-TC-043614.step2.totals.json<br>TC-043618 → TD-TC-043618.json<br>TC-043619 → TD-TC-043619.step1.sv-replace-card.json, TD-TC-043619.step2.totals.json<br>TC-043621 → TD-TC-043621.json<br>TC-043622 → TD-TC-043622.step1.sv-replace-card.json, TD-TC-043622.step2.totals.json<br>TC-043624 → TD-TC-043624.json<br>TC-043625 → TD-TC-043625.step1.sv-replace-card.json, TD-TC-043625.step2.totals.json<br>TC-043627 → TD-TC-043627.json<br>TC-043628 → TD-TC-043628.step1.sv-replace-card.json, TD-TC-043628.step2.totals.json<br>TC-043630 → TD-TC-043630.json<br>TC-043631 → TD-TC-043631.step1.sv-replace-card.json, TD-TC-043631.step2.totals.json<br>TC-043633 → TD-TC-043633.json<br>TC-043634 → TD-TC-043634.step1.sv-recharge.json, TD-TC-043634.step2.totals.json<br>TC-043638 → TD-TC-043638.json<br>TC-043639 → TD-TC-043639.step1.sv-recharge.json, TD-TC-043639.step2.totals.json<br>TC-043641 → TD-TC-043641.json<br>TC-043642 → TD-TC-043642.step1.sv-recharge.json, TD-TC-043642.step2.totals.json<br>TC-043644 → TD-TC-043644.json<br>TC-043645 → TD-TC-043645.step1.sv-recharge.json, TD-TC-043645.step2.totals.json<br>TC-043647 → TD-TC-043647.json<br>TC-043648 → TD-TC-043648.step1.sv-recharge.json, TD-TC-043648.step2.totals.json<br>TC-043650 → TD-TC-043650.json<br>TC-043651 → TD-TC-043651.step1.sv-recharge.json, TD-TC-043651.step2.totals.json<br>TC-043668 → TD-TC-043668.step1.purchase.json, TD-TC-043668.step2.reversal.json, TD-TC-043668.step3.reversal.json<br>TC-043670 → TD-TC-043670.step1.purchase.json, TD-TC-043670.step2.reversal.json, TD-TC-043670.step3.reversal.json<br>TC-043672 → TD-TC-043672.step1.purchase.json, TD-TC-043672.step2.reversal.json, TD-TC-043672.step3.reversal.json<br>TC-043674 → TD-TC-043674.step1.purchase.json, TD-TC-043674.step2.reversal.json, TD-TC-043674.step3.reversal.json<br>TC-043676 → TD-TC-043676.step1.purchase.json, TD-TC-043676.step2.reversal.json, TD-TC-043676.step3.reversal.json<br>TC-043678 → TD-TC-043678.step1.purchase.json, TD-TC-043678.step2.reversal.json, TD-TC-043678.step3.reversal.json<br>TC-043680 → TD-TC-043680.step1.purchase.json, TD-TC-043680.step2.reversal.json, TD-TC-043680.step3.reversal.json<br>TC-043697 → TD-TC-043697.json<br>TC-043698 → TD-TC-043698.json<br>TC-043699 → TD-TC-043699.json<br>TC-043700 → TD-TC-043700.json<br>TC-043701 → TD-TC-043701.json<br>TC-043702 → TD-TC-043702.json<br>TC-043703 → TD-TC-043703.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-043101.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043094** (BR77_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-043094.step1.purchase.json`, `TD-TC-043094.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-043094.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560902963345515`**<br>• **Card Discretionary Block Data** = **`27112013234508483110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`430941`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-043094.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560902963345515`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`430941`**<br>• **Approval Number** = **`N47LSW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 7](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_cases/test_cases.jsonl#L7>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-043220 → TD-TC-043220.json<br>TC-043226 → TD-TC-043226.json<br>TC-043227 → TD-TC-043227.json<br>TC-043235 → TD-TC-043235.json<br>TC-043259 → TD-TC-043259.json<br>TC-043265 → TD-TC-043265.json<br>TC-043266 → TD-TC-043266.json<br>TC-043274 → TD-TC-043274.json<br>TC-043298 → TD-TC-043298.json<br>TC-043305 → TD-TC-043305.json<br>TC-043313 → TD-TC-043313.json<br>TC-043336 → TD-TC-043336.json<br>TC-043343 → TD-TC-043343.json<br>TC-043351 → TD-TC-043351.json<br>TC-043369 → TD-TC-043369.json<br>TC-043376 → TD-TC-043376.json<br>TC-043384 → TD-TC-043384.json<br>TC-043402 → TD-TC-043402.json<br>TC-043409 → TD-TC-043409.json<br>TC-043417 → TD-TC-043417.json<br>TC-043435 → TD-TC-043435.json<br>TC-043442 → TD-TC-043442.json<br>TC-043450 → TD-TC-043450.json<br>TC-043468 → TD-TC-043468.json<br>TC-043475 → TD-TC-043475.json<br>TC-043483 → TD-TC-043483.json<br>TC-043711 → TD-TC-043711.json<br>TC-043712 → TD-TC-043712.json<br>TC-043713 → TD-TC-043713.json<br>TC-043714 → TD-TC-043714.json<br>TC-043715 → TD-TC-043715.json<br>TC-043716 → TD-TC-043716.json<br>TC-043718 → TD-TC-043718.json<br>TC-043719 → TD-TC-043719.json<br>TC-043722 → TD-TC-043722.json<br>TC-043723 → TD-TC-043723.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043220** (BR77_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-043220.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5560895936486129`**<br>• **Card Discretionary Block Data** = **`29062017327329731010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`432201`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-043721 → TD-TC-043721.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043721** (BR77_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-043721.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561660175076604`**<br>• **Card Discretionary Block Data** = **`32062012476870092210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`437211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/stored_value_systems_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-043093`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A4 (30-11): Opened TD-TC-043093.json and its sidecar: Table 082 is declared awaiting_client_value and the test is a single original request, so terminal-wide uniqueness and retention across an IA series cannot be shown (same as the 30-11 MasterCard decision).<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `2ef2c915`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043093** (BR77_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-043093.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `8440; declared awaiting_client_value in the sidecar` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-043093.json and its sidecar: Table 082 is declared awaiting_client_value and the test is a single original request, so terminal-wide uniqueness and retention across an IA series cannot be shown (same as the 30-11 MasterCard decision). ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-043187`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; returned Appendix K table.**<br><br>Worklist main A7 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 18. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `e0ae61a7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 18. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-043187`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; returned Appendix K table.**<br><br>Worklist main A8 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 22. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `0270c8cd`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/22; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 22. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-043187`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; returned Appendix K table.**<br><br>Worklist main A9 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 26. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `dfc52fb1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 26. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-043187`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/25; returned Appendix K table.**<br><br>Worklist main A10 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 25. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `ae856ed1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/25; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 25. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-043187`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; returned Appendix K table.**<br><br>Worklist main A11 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 27. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `048c6731`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 27. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-043187`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/28; returned Appendix K table.**<br><br>Worklist main A12 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 28. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `54ae9a50`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/28; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 28. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-043187`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/30; returned Appendix K table.**<br><br>Worklist main A13 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 30. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `e7a5e829`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/30; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-043187.json (Stored Value Systems Credential on File): Table 049 carries only sub-table 02, not sub-table 30. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-043089`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened TD-TC-043089 legs and Appendix E 2b (compendium p.274-275): the validator expects 020 (Credit), which does not fit a stored value card; 078 (Phone, Stored value) and 079 (Stored value) are both listed, so which one SVS uses needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed stored value card type (078 or 079)<br><br>**Recorded review:** `f44f1a95`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043089** (BR77_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-043089.step1.purchase.json`, `TD-TC-043089.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078 = Phone / Stored value)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened TD-TC-043089 legs and Appendix E 2b (compendium p.274-275): the validator expects 020 (Credit), which does not fit a stored value card; 078 (Phone, Stored value) and 079 (Stored value) are both listed, so which one SVS uses needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed stored value card type (078 or 079)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-043088`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened TD-TC-043088.json and Appendix E 2b (compendium p.274-275): 020 (Credit), the validator's expectation, does not fit a stored value card; 078 and 079 are both stored value codes, so the right one needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed stored value card type (078 or 079)<br><br>**Recorded review:** `494f7378`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043088** (BR77_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043088.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078 = Phone / Stored value)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-043088.json and Appendix E 2b (compendium p.274-275): 020 (Credit), the validator's expectation, does not fit a stored value card; 078 and 079 are both stored value codes, so the right one needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed stored value card type (078 or 079)

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-043101`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): Opened the test case and its three legs: no Response Code is asserted for the running-total flow; choosing one needs a verified oracle that the run does not supply.<br><br>**Action:** One BUYPASS-confirmed Response Code per step<br><br>**Recorded review:** `280e9571`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043101** (BR77_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-043101.step1.purchase.json`, `TD-TC-043101.step2.reversal.json`, `TD-TC-043101.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `response_code value null (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the test case and its three legs: no Response Code is asserted for the running-total flow; choosing one needs a verified oracle that the run does not supply. ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-043187`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): Opened TD-TC-043187.json: entry mode 10, not manual entry; no compendium rule in the worklist decides the COF expiry layout.<br><br>**Action:** BUYPASS-confirmed expiry format for stored credentials<br><br>**Recorded review:** `1772b6a5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043187** (BR77_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-043187.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1029; Table 005 = 101 (stored credential)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened TD-TC-043187.json: entry mode 10, not manual entry; no compendium rule in the worklist decides the COF expiry layout. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-043233`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): Opened both legs: the EMV Authorization Only carries Segment 130, the completion does not; nothing in the worklist decides whether chip data is required.<br><br>**Action:** BUYPASS-confirmed chip-data requirement for the EMV completion<br><br>**Recorded review:** `bf447eb4`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043233** (BR77_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-043233.step1.auth-only.json`, `TD-TC-043233.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened both legs: the EMV Authorization Only carries Segment 130, the completion does not; nothing in the worklist decides whether chip data is required. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirement for the EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-043247`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): Opened the three legs: only a CC bucket is sent after Authorization Only + completion; ATL105 excludes AO from the grand total but does not settle whether the AO bucket remains.<br><br>**Action:** Clarify AO bucket treatment after completion<br><br>**Recorded review:** `d314afed`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043247** (BR77_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-043247.step1.auth-only.json`, `TD-TC-043247.step2.completion.json`, `TD-TC-043247.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only CC bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): Opened the three legs: only a CC bucket is sent after Authorization Only + completion; ATL105 excludes AO from the grand total but does not settle whether the AO bucket remains. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-043502`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return lowers the amount, but ATL105 defines no sign for totals amounts.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `d0e552b0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043502** (BR77_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-043502.step1.return.json`, `TD-TC-043502.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `Count 00001; amount/grand total 00000000; sidecar awaits the device totals` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return lowers the amount, but ATL105 defines no sign for totals amounts. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-043090 → TD-TC-043090.step1.purchase.json, TD-TC-043090.step2.reversal.json<br>TC-043092 → TD-TC-043092.step1.purchase.json, TD-TC-043092.step2.timeout-reversal.json<br>TC-043107 → TD-TC-043107.step1.purchase.json, TD-TC-043107.step2.reversal.json<br>TC-043109 → TD-TC-043109.step1.purchase.json, TD-TC-043109.step2.timeout-reversal.json<br>TC-043125 → TD-TC-043125.step1.purchase.json, TD-TC-043125.step2.reversal.json<br>TC-043127 → TD-TC-043127.step1.purchase.json, TD-TC-043127.step2.timeout-reversal.json<br>TC-043141 → TD-TC-043141.step1.purchase.json, TD-TC-043141.step2.reversal.json<br>TC-043143 → TD-TC-043143.step1.purchase.json, TD-TC-043143.step2.timeout-reversal.json<br>TC-043157 → TD-TC-043157.step1.purchase.json, TD-TC-043157.step2.reversal.json<br>TC-043159 → TD-TC-043159.step1.purchase.json, TD-TC-043159.step2.timeout-reversal.json<br>TC-043173 → TD-TC-043173.step1.purchase.json, TD-TC-043173.step2.reversal.json<br>TC-043175 → TD-TC-043175.step1.purchase.json, TD-TC-043175.step2.timeout-reversal.json<br>TC-043189 → TD-TC-043189.step1.purchase.json, TD-TC-043189.step2.reversal.json<br>TC-043191 → TD-TC-043191.step1.purchase.json, TD-TC-043191.step2.timeout-reversal.json<br>TC-043205 → TD-TC-043205.step1.purchase.json, TD-TC-043205.step2.reversal.json<br>TC-043207 → TD-TC-043207.step1.purchase.json, TD-TC-043207.step2.timeout-reversal.json<br>TC-043232 → TD-TC-043232.step1.auth-only.json, TD-TC-043232.step2.cancellation.json<br>TC-043234 → TD-TC-043234.step1.auth-only.json, TD-TC-043234.step2.completion.json<br>TC-043271 → TD-TC-043271.step1.auth-only.json, TD-TC-043271.step2.cancellation.json<br>TC-043273 → TD-TC-043273.step1.auth-only.json, TD-TC-043273.step2.completion.json<br>TC-043310 → TD-TC-043310.step1.auth-only.json, TD-TC-043310.step2.cancellation.json<br>TC-043312 → TD-TC-043312.step1.auth-only.json, TD-TC-043312.step2.completion.json<br>TC-043348 → TD-TC-043348.step1.auth-only.json, TD-TC-043348.step2.cancellation.json<br>TC-043350 → TD-TC-043350.step1.auth-only.json, TD-TC-043350.step2.completion.json<br>TC-043381 → TD-TC-043381.step1.auth-only.json, TD-TC-043381.step2.cancellation.json<br>TC-043383 → TD-TC-043383.step1.auth-only.json, TD-TC-043383.step2.completion.json<br>TC-043414 → TD-TC-043414.step1.auth-only.json, TD-TC-043414.step2.cancellation.json<br>TC-043416 → TD-TC-043416.step1.auth-only.json, TD-TC-043416.step2.completion.json<br>TC-043447 → TD-TC-043447.step1.auth-only.json, TD-TC-043447.step2.cancellation.json<br>TC-043449 → TD-TC-043449.step1.auth-only.json, TD-TC-043449.step2.completion.json<br>TC-043480 → TD-TC-043480.step1.auth-only.json, TD-TC-043480.step2.cancellation.json<br>TC-043482 → TD-TC-043482.step1.auth-only.json, TD-TC-043482.step2.completion.json<br>TC-043714 → TD-TC-043714.json<br>TC-043720 → TD-TC-043720.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043090** (BR77_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-043090.step1.purchase.json`, `TD-TC-043090.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-043090.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-043334`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened TD-TC-043334.json and spec-find: the validator cites the credit card list (10.1.2), but the SVC list in 10.7.3 (PDF p.126) has no Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis.<br><br>**Conclusion:** Premise stated in ATL105<br><br>**Recorded review:** `3a021e66`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043334** (BR77_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Stored Value Systems Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-043334.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C) on a Stored Value Systems card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-043334.json and spec-find: the validator cites the credit card list (10.1.2), but the SVC list in 10.7.3 (PDF p.126) has no Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-043713`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): Opened TD-TC-043713.json: the negative objective is the omitted Terminal Identifier (violated = Terminal Identifier, missing_mandatory); there is no different-terminal step (30-11 precedent).<br><br>**Conclusion:** Do not treat an omitted Terminal Identifier as a different-terminal flow<br><br>**Recorded review:** `a5576180`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/stored_value_systems_stored_value/Stored_Value_Systems_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-043713** (BR77_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-043713.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Terminal Identifier deliberately omitted` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened TD-TC-043713.json: the negative objective is the omitted Terminal Identifier (violated = Terminal Identifier, missing_mandatory); there is no different-terminal step (30-11 precedent).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Do not treat an omitted Terminal Identifier as a different-terminal flow

</td>
</tr>
</tbody>
</table>
