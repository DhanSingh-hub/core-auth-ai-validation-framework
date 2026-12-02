# Run Set 30-11-2026: Defect Sheet (InComm Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/incomm_stored_value/test_cases/test_cases.jsonl>) (555 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/incomm_stored_value/test_data>) (924 files)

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

**Main:** `atl105-full-generated-131df00c61`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `incomm_stored_value:main:20261130-222344-6287da` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** FAIL 554 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [InComm_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [InComm_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md>)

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

1-9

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

10-13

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

14-20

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

21-23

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (6 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-20

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

21-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

2 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 9 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `incomm_stored_value@20261130-222344-6287da`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-018245 → TD-TC-018245.step1.purchase.json, TD-TC-018245.step2.reversal.json<br>TC-018246 → TD-TC-018246.step1.purchase.json, TD-TC-018246.step2.reversal.json<br>TC-018247 → TD-TC-018247.step1.purchase.json, TD-TC-018247.step2.timeout-reversal.json<br>TC-018248 → TD-TC-018248.step1.purchase.json, TD-TC-018248.step2.timeout-reversal.json<br>TC-018250 → TD-TC-018250.step1.purchase.json, TD-TC-018250.step2.reversal.json<br>TC-018251 → TD-TC-018251.step1.purchase.json, TD-TC-018251.step2.timeout-reversal.json<br>TC-018252 → TD-TC-018252.step1.purchase.json, TD-TC-018252.step2.timeout-reversal.json, TD-TC-018252.step3.timeout-reversal.json<br>TC-018253 → TD-TC-018253.step1.purchase.json, TD-TC-018253.step2.timeout-reversal.json<br>TC-018254 → TD-TC-018254.step1.purchase.json, TD-TC-018254.step2.timeout-reversal.json<br>TC-018255 → TD-TC-018255.step1.purchase.json, TD-TC-018255.step2.timeout-reversal.json<br>TC-018256 → TD-TC-018256.step1.purchase.json, TD-TC-018256.step2.timeout-reversal.json, TD-TC-018256.step3.timeout-reversal.json, TD-TC-018256.step4.timeout-reversal.json<br>TC-018257 → TD-TC-018257.step1.purchase.json, TD-TC-018257.step2.reversal.json, TD-TC-018257.step3.totals.json<br>TC-018261 → TD-TC-018261.step1.purchase.json, TD-TC-018261.step2.reversal.json<br>TC-018262 → TD-TC-018262.step1.purchase.json, TD-TC-018262.step2.reversal.json<br>TC-018263 → TD-TC-018263.step1.purchase.json, TD-TC-018263.step2.timeout-reversal.json<br>TC-018264 → TD-TC-018264.step1.purchase.json, TD-TC-018264.step2.timeout-reversal.json<br>TC-018266 → TD-TC-018266.step1.purchase.json, TD-TC-018266.step2.reversal.json<br>TC-018267 → TD-TC-018267.step1.purchase.json, TD-TC-018267.step2.timeout-reversal.json<br>TC-018268 → TD-TC-018268.step1.purchase.json, TD-TC-018268.step2.timeout-reversal.json, TD-TC-018268.step3.timeout-reversal.json<br>TC-018269 → TD-TC-018269.step1.purchase.json, TD-TC-018269.step2.timeout-reversal.json<br>TC-018270 → TD-TC-018270.step1.purchase.json, TD-TC-018270.step2.timeout-reversal.json<br>TC-018271 → TD-TC-018271.step1.purchase.json, TD-TC-018271.step2.timeout-reversal.json<br>TC-018272 → TD-TC-018272.step1.purchase.json, TD-TC-018272.step2.timeout-reversal.json, TD-TC-018272.step3.timeout-reversal.json, TD-TC-018272.step4.timeout-reversal.json<br>TC-018273 → TD-TC-018273.step1.purchase.json, TD-TC-018273.step2.reversal.json, TD-TC-018273.step3.totals.json<br>TC-018277 → TD-TC-018277.step1.purchase.json, TD-TC-018277.step2.reversal.json<br>TC-018278 → TD-TC-018278.step1.purchase.json, TD-TC-018278.step2.reversal.json<br>TC-018279 → TD-TC-018279.step1.purchase.json, TD-TC-018279.step2.timeout-reversal.json<br>TC-018280 → TD-TC-018280.step1.purchase.json, TD-TC-018280.step2.timeout-reversal.json<br>TC-018282 → TD-TC-018282.step1.purchase.json, TD-TC-018282.step2.reversal.json<br>TC-018283 → TD-TC-018283.step1.purchase.json, TD-TC-018283.step2.timeout-reversal.json<br>TC-018284 → TD-TC-018284.step1.purchase.json, TD-TC-018284.step2.timeout-reversal.json, TD-TC-018284.step3.timeout-reversal.json<br>TC-018285 → TD-TC-018285.step1.purchase.json, TD-TC-018285.step2.timeout-reversal.json<br>TC-018286 → TD-TC-018286.step1.purchase.json, TD-TC-018286.step2.timeout-reversal.json<br>TC-018287 → TD-TC-018287.step1.purchase.json, TD-TC-018287.step2.timeout-reversal.json<br>TC-018288 → TD-TC-018288.step1.purchase.json, TD-TC-018288.step2.timeout-reversal.json, TD-TC-018288.step3.timeout-reversal.json, TD-TC-018288.step4.timeout-reversal.json<br>TC-018289 → TD-TC-018289.step1.purchase.json, TD-TC-018289.step2.reversal.json, TD-TC-018289.step3.totals.json<br>TC-018468 → TD-TC-018468.step1.auth-only.json, TD-TC-018468.step2.cancellation.json<br>TC-018469 → TD-TC-018469.step1.auth-only.json, TD-TC-018469.step2.cancellation.json<br>TC-018474 → TD-TC-018474.step1.auth-only.json, TD-TC-018474.step2.cancellation.json<br>TC-018476 → TD-TC-018476.step1.auth-only.json, TD-TC-018476.step2.completion.json, TD-TC-018476.step3.reversal.json<br>TC-018477 → TD-TC-018477.step1.auth-only.json, TD-TC-018477.step2.completion.json, TD-TC-018477.step3.timeout-reversal.json<br>TC-018480 → TD-TC-018480.step1.auth-only.json, TD-TC-018480.step2.cancellation.json, TD-TC-018480.step3.cancellation.json<br>TC-018481 → TD-TC-018481.step1.auth-only.json, TD-TC-018481.step2.cancellation.json, TD-TC-018481.step3.totals.json<br>TC-018501 → TD-TC-018501.step1.auth-only.json, TD-TC-018501.step2.cancellation.json<br>TC-018502 → TD-TC-018502.step1.auth-only.json, TD-TC-018502.step2.cancellation.json<br>TC-018507 → TD-TC-018507.step1.auth-only.json, TD-TC-018507.step2.cancellation.json<br>TC-018509 → TD-TC-018509.step1.auth-only.json, TD-TC-018509.step2.completion.json, TD-TC-018509.step3.reversal.json<br>TC-018510 → TD-TC-018510.step1.auth-only.json, TD-TC-018510.step2.completion.json, TD-TC-018510.step3.timeout-reversal.json<br>TC-018513 → TD-TC-018513.step1.auth-only.json, TD-TC-018513.step2.cancellation.json, TD-TC-018513.step3.cancellation.json<br>TC-018514 → TD-TC-018514.step1.auth-only.json, TD-TC-018514.step2.cancellation.json, TD-TC-018514.step3.totals.json<br>TC-018534 → TD-TC-018534.step1.auth-only.json, TD-TC-018534.step2.cancellation.json<br>TC-018535 → TD-TC-018535.step1.auth-only.json, TD-TC-018535.step2.cancellation.json<br>TC-018539 → TD-TC-018539.step1.auth-only.json, TD-TC-018539.step2.cancellation.json<br>TC-018541 → TD-TC-018541.step1.auth-only.json, TD-TC-018541.step2.completion.json, TD-TC-018541.step3.reversal.json<br>TC-018542 → TD-TC-018542.step1.auth-only.json, TD-TC-018542.step2.completion.json, TD-TC-018542.step3.timeout-reversal.json<br>TC-018545 → TD-TC-018545.step1.auth-only.json, TD-TC-018545.step2.cancellation.json, TD-TC-018545.step3.cancellation.json<br>TC-018546 → TD-TC-018546.step1.auth-only.json, TD-TC-018546.step2.cancellation.json, TD-TC-018546.step3.totals.json<br>TC-018784 → TD-TC-018784.step1.purchase.json, TD-TC-018784.step2.reversal.json, TD-TC-018784.step3.reversal.json<br>TC-018786 → TD-TC-018786.step1.purchase.json, TD-TC-018786.step2.reversal.json, TD-TC-018786.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-018245.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3104 (YYMM; the sidecar's own replaceWith asks for 'expiration date YYMM (follow-on)')<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018245** (BR17_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018245.step1.purchase.json`, `TD-TC-018245.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018245.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5567342158741041`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`182451`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-018245.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5567342158741041`**<br>• **Card Discretionary Block Data** = **`0431`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`2HZ0BH`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-018245.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0431' (April 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3104'; the file repeats '0431', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0431` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3104` - the expiry as YYMM (the original's MMYY `0431` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3104 (YYMM; the sidecar's own replaceWith asks for 'expiration date YYMM (follow-on)')<br><br>**Check by hand:** step 2, [TD-TC-018245.step2.reversal.json line 15](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018245.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-018190 → TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json<br>TC-018191 → TD-TC-018191.step1.purchase.json, TD-TC-018191.step2.totals.json<br>TC-018207 → TD-TC-018207.step1.purchase.json, TD-TC-018207.step2.reversal.json, TD-TC-018207.step3.totals.json<br>TC-018208 → TD-TC-018208.step1.purchase.json, TD-TC-018208.step2.totals.json<br>TC-018225 → TD-TC-018225.step1.purchase.json, TD-TC-018225.step2.reversal.json, TD-TC-018225.step3.totals.json<br>TC-018226 → TD-TC-018226.step1.purchase.json, TD-TC-018226.step2.totals.json<br>TC-018241 → TD-TC-018241.step1.purchase.json, TD-TC-018241.step2.reversal.json, TD-TC-018241.step3.totals.json<br>TC-018242 → TD-TC-018242.step1.purchase.json, TD-TC-018242.step2.totals.json<br>TC-018257 → TD-TC-018257.step1.purchase.json, TD-TC-018257.step2.reversal.json, TD-TC-018257.step3.totals.json<br>TC-018258 → TD-TC-018258.step1.purchase.json, TD-TC-018258.step2.totals.json<br>TC-018273 → TD-TC-018273.step1.purchase.json, TD-TC-018273.step2.reversal.json, TD-TC-018273.step3.totals.json<br>TC-018274 → TD-TC-018274.step1.purchase.json, TD-TC-018274.step2.totals.json<br>TC-018289 → TD-TC-018289.step1.purchase.json, TD-TC-018289.step2.reversal.json, TD-TC-018289.step3.totals.json<br>TC-018290 → TD-TC-018290.step1.purchase.json, TD-TC-018290.step2.totals.json<br>TC-018305 → TD-TC-018305.step1.purchase.json, TD-TC-018305.step2.reversal.json, TD-TC-018305.step3.totals.json<br>TC-018306 → TD-TC-018306.step1.purchase.json, TD-TC-018306.step2.totals.json<br>TC-018336 → TD-TC-018336.step1.auth-only.json, TD-TC-018336.step2.completion.json, TD-TC-018336.step3.totals.json<br>TC-018337 → TD-TC-018337.step1.auth-only.json, TD-TC-018337.step2.totals.json<br>TC-018376 → TD-TC-018376.step1.auth-only.json, TD-TC-018376.step2.completion.json, TD-TC-018376.step3.totals.json<br>TC-018377 → TD-TC-018377.step1.auth-only.json, TD-TC-018377.step2.totals.json<br>TC-018412 → TD-TC-018412.step1.auth-only.json, TD-TC-018412.step2.completion.json, TD-TC-018412.step3.totals.json<br>TC-018413 → TD-TC-018413.step1.auth-only.json, TD-TC-018413.step2.totals.json<br>TC-018449 → TD-TC-018449.step1.auth-only.json, TD-TC-018449.step2.completion.json, TD-TC-018449.step3.totals.json<br>TC-018450 → TD-TC-018450.step1.auth-only.json, TD-TC-018450.step2.totals.json<br>TC-018482 → TD-TC-018482.step1.auth-only.json, TD-TC-018482.step2.completion.json, TD-TC-018482.step3.totals.json<br>TC-018483 → TD-TC-018483.step1.auth-only.json, TD-TC-018483.step2.totals.json<br>TC-018515 → TD-TC-018515.step1.auth-only.json, TD-TC-018515.step2.completion.json, TD-TC-018515.step3.totals.json<br>TC-018516 → TD-TC-018516.step1.auth-only.json, TD-TC-018516.step2.totals.json<br>TC-018547 → TD-TC-018547.step1.auth-only.json, TD-TC-018547.step2.completion.json, TD-TC-018547.step3.totals.json<br>TC-018548 → TD-TC-018548.step1.auth-only.json, TD-TC-018548.step2.totals.json<br>TC-018581 → TD-TC-018581.step1.auth-only.json, TD-TC-018581.step2.completion.json, TD-TC-018581.step3.totals.json<br>TC-018582 → TD-TC-018582.step1.auth-only.json, TD-TC-018582.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** purchase +1/+1500 and reversal -1/-1500 net to count 00000, amount 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018190** (BR17_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-018190.step1.purchase.json`, `TD-TC-018190.step2.reversal.json`, `TD-TC-018190.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018190.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`28092013224373987610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018190.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`2809`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181901`**<br>• **Approval Number** = **`9HM89F`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-018190.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`G2F09JV4`**<br>• **Software Version** = **`6RTI8DPY`**<br>• **Firmware Version** = **`244VHX1O`**<br>• **Sequence Number** = **`181902`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** purchase +1/+1500 and reversal -1/-1500 net to count 00000, amount 00000000<br><br>**Check by hand:** step 3, [TD-TC-018190.step3.totals.json line 5](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018190.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-018831 → TD-TC-018831.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-018831.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5561053414691104' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** 24-character value for the at-maximum boundary test<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018831** (BR17_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-018831.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561053414691104`** ❌<br>• **Card Discretionary Block Data** = **`27062014934888485210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188311`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-018831.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5561053414691104' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5561053414691104` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** 24-character value for the at-maximum boundary test<br><br>**Check by hand:** step 1, [TD-TC-018831.json line 14](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018831.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**126 TCs** (Main)<br>TC-018179 → TD-TC-018179.step1.purchase.json, TD-TC-018179.step2.reversal.json<br>TC-018180 → TD-TC-018180.step1.purchase.json, TD-TC-018180.step2.timeout-reversal.json<br>TC-018181 → TD-TC-018181.step1.purchase.json, TD-TC-018181.step2.timeout-reversal.json<br>TC-018185 → TD-TC-018185.step1.purchase.json, TD-TC-018185.step2.timeout-reversal.json, TD-TC-018185.step3.timeout-reversal.json<br>TC-018186 → TD-TC-018186.step1.purchase.json, TD-TC-018186.step2.timeout-reversal.json<br>TC-018195 → TD-TC-018195.step1.purchase.json, TD-TC-018195.step2.reversal.json<br>TC-018196 → TD-TC-018196.step1.purchase.json, TD-TC-018196.step2.reversal.json<br>TC-018197 → TD-TC-018197.step1.purchase.json, TD-TC-018197.step2.timeout-reversal.json<br>TC-018198 → TD-TC-018198.step1.purchase.json, TD-TC-018198.step2.timeout-reversal.json<br>TC-018202 → TD-TC-018202.step1.purchase.json, TD-TC-018202.step2.timeout-reversal.json, TD-TC-018202.step3.timeout-reversal.json<br>TC-018203 → TD-TC-018203.step1.purchase.json, TD-TC-018203.step2.timeout-reversal.json<br>TC-018213 → TD-TC-018213.step1.purchase.json, TD-TC-018213.step2.reversal.json<br>TC-018214 → TD-TC-018214.step1.purchase.json, TD-TC-018214.step2.reversal.json<br>TC-018215 → TD-TC-018215.step1.purchase.json, TD-TC-018215.step2.timeout-reversal.json<br>TC-018216 → TD-TC-018216.step1.purchase.json, TD-TC-018216.step2.timeout-reversal.json<br>TC-018220 → TD-TC-018220.step1.purchase.json, TD-TC-018220.step2.timeout-reversal.json, TD-TC-018220.step3.timeout-reversal.json<br>TC-018221 → TD-TC-018221.step1.purchase.json, TD-TC-018221.step2.timeout-reversal.json<br>TC-018229 → TD-TC-018229.step1.purchase.json, TD-TC-018229.step2.reversal.json<br>TC-018230 → TD-TC-018230.step1.purchase.json, TD-TC-018230.step2.reversal.json<br>TC-018231 → TD-TC-018231.step1.purchase.json, TD-TC-018231.step2.timeout-reversal.json<br>TC-018232 → TD-TC-018232.step1.purchase.json, TD-TC-018232.step2.timeout-reversal.json<br>TC-018236 → TD-TC-018236.step1.purchase.json, TD-TC-018236.step2.timeout-reversal.json, TD-TC-018236.step3.timeout-reversal.json<br>TC-018237 → TD-TC-018237.step1.purchase.json, TD-TC-018237.step2.timeout-reversal.json<br>TC-018245 → TD-TC-018245.step1.purchase.json, TD-TC-018245.step2.reversal.json<br>TC-018246 → TD-TC-018246.step1.purchase.json, TD-TC-018246.step2.reversal.json<br>TC-018247 → TD-TC-018247.step1.purchase.json, TD-TC-018247.step2.timeout-reversal.json<br>TC-018248 → TD-TC-018248.step1.purchase.json, TD-TC-018248.step2.timeout-reversal.json<br>TC-018252 → TD-TC-018252.step1.purchase.json, TD-TC-018252.step2.timeout-reversal.json, TD-TC-018252.step3.timeout-reversal.json<br>TC-018253 → TD-TC-018253.step1.purchase.json, TD-TC-018253.step2.timeout-reversal.json<br>TC-018261 → TD-TC-018261.step1.purchase.json, TD-TC-018261.step2.reversal.json<br>TC-018262 → TD-TC-018262.step1.purchase.json, TD-TC-018262.step2.reversal.json<br>TC-018263 → TD-TC-018263.step1.purchase.json, TD-TC-018263.step2.timeout-reversal.json<br>TC-018264 → TD-TC-018264.step1.purchase.json, TD-TC-018264.step2.timeout-reversal.json<br>TC-018268 → TD-TC-018268.step1.purchase.json, TD-TC-018268.step2.timeout-reversal.json, TD-TC-018268.step3.timeout-reversal.json<br>TC-018269 → TD-TC-018269.step1.purchase.json, TD-TC-018269.step2.timeout-reversal.json<br>TC-018277 → TD-TC-018277.step1.purchase.json, TD-TC-018277.step2.reversal.json<br>TC-018278 → TD-TC-018278.step1.purchase.json, TD-TC-018278.step2.reversal.json<br>TC-018279 → TD-TC-018279.step1.purchase.json, TD-TC-018279.step2.timeout-reversal.json<br>TC-018280 → TD-TC-018280.step1.purchase.json, TD-TC-018280.step2.timeout-reversal.json<br>TC-018284 → TD-TC-018284.step1.purchase.json, TD-TC-018284.step2.timeout-reversal.json, TD-TC-018284.step3.timeout-reversal.json<br>TC-018285 → TD-TC-018285.step1.purchase.json, TD-TC-018285.step2.timeout-reversal.json<br>TC-018293 → TD-TC-018293.step1.purchase.json, TD-TC-018293.step2.reversal.json<br>TC-018294 → TD-TC-018294.step1.purchase.json, TD-TC-018294.step2.reversal.json<br>TC-018295 → TD-TC-018295.step1.purchase.json, TD-TC-018295.step2.timeout-reversal.json<br>TC-018296 → TD-TC-018296.step1.purchase.json, TD-TC-018296.step2.timeout-reversal.json<br>TC-018300 → TD-TC-018300.step1.purchase.json, TD-TC-018300.step2.timeout-reversal.json, TD-TC-018300.step3.timeout-reversal.json<br>TC-018301 → TD-TC-018301.step1.purchase.json, TD-TC-018301.step2.timeout-reversal.json<br>TC-018320 → TD-TC-018320.step1.auth-only.json, TD-TC-018320.step2.cancellation.json<br>TC-018321 → TD-TC-018321.step1.auth-only.json, TD-TC-018321.step2.cancellation.json<br>TC-018322 → TD-TC-018322.step1.auth-only.json, TD-TC-018322.step2.completion.json<br>TC-018323 → TD-TC-018323.step1.auth-only.json, TD-TC-018323.step2.completion.json<br>TC-018334 → TD-TC-018334.step1.auth-only.json, TD-TC-018334.step2.cancellation.json, TD-TC-018334.step3.cancellation.json<br>TC-018342 → TD-TC-018342.step1.auth-only.json, TD-TC-018342.step2.completion.json<br>TC-018359 → TD-TC-018359.step1.auth-only.json, TD-TC-018359.step2.cancellation.json<br>TC-018360 → TD-TC-018360.step1.auth-only.json, TD-TC-018360.step2.cancellation.json<br>TC-018361 → TD-TC-018361.step1.auth-only.json, TD-TC-018361.step2.completion.json<br>TC-018362 → TD-TC-018362.step1.auth-only.json, TD-TC-018362.step2.completion.json<br>TC-018374 → TD-TC-018374.step1.auth-only.json, TD-TC-018374.step2.cancellation.json, TD-TC-018374.step3.cancellation.json<br>TC-018380 → TD-TC-018380.step1.auth-only.json, TD-TC-018380.step2.completion.json<br>TC-018398 → TD-TC-018398.step1.auth-only.json, TD-TC-018398.step2.cancellation.json<br>TC-018399 → TD-TC-018399.step1.auth-only.json, TD-TC-018399.step2.cancellation.json<br>TC-018400 → TD-TC-018400.step1.auth-only.json, TD-TC-018400.step2.completion.json<br>TC-018401 → TD-TC-018401.step1.auth-only.json, TD-TC-018401.step2.completion.json<br>TC-018410 → TD-TC-018410.step1.auth-only.json, TD-TC-018410.step2.cancellation.json, TD-TC-018410.step3.cancellation.json<br>TC-018415 → TD-TC-018415.step1.auth-only.json, TD-TC-018415.step2.completion.json<br>TC-018422 → TD-TC-018422.json<br>TC-018423 → TD-TC-018423.json<br>TC-018435 → TD-TC-018435.step1.auth-only.json, TD-TC-018435.step2.cancellation.json<br>TC-018436 → TD-TC-018436.step1.auth-only.json, TD-TC-018436.step2.cancellation.json<br>TC-018437 → TD-TC-018437.step1.auth-only.json, TD-TC-018437.step2.completion.json<br>TC-018438 → TD-TC-018438.step1.auth-only.json, TD-TC-018438.step2.completion.json<br>TC-018447 → TD-TC-018447.step1.auth-only.json, TD-TC-018447.step2.cancellation.json, TD-TC-018447.step3.cancellation.json<br>TC-018452 → TD-TC-018452.step1.auth-only.json, TD-TC-018452.step2.completion.json<br>TC-018468 → TD-TC-018468.step1.auth-only.json, TD-TC-018468.step2.cancellation.json<br>TC-018469 → TD-TC-018469.step1.auth-only.json, TD-TC-018469.step2.cancellation.json<br>TC-018470 → TD-TC-018470.step1.auth-only.json, TD-TC-018470.step2.completion.json<br>TC-018471 → TD-TC-018471.step1.auth-only.json, TD-TC-018471.step2.completion.json<br>TC-018480 → TD-TC-018480.step1.auth-only.json, TD-TC-018480.step2.cancellation.json, TD-TC-018480.step3.cancellation.json<br>TC-018485 → TD-TC-018485.step1.auth-only.json, TD-TC-018485.step2.completion.json<br>TC-018501 → TD-TC-018501.step1.auth-only.json, TD-TC-018501.step2.cancellation.json<br>TC-018502 → TD-TC-018502.step1.auth-only.json, TD-TC-018502.step2.cancellation.json<br>TC-018503 → TD-TC-018503.step1.auth-only.json, TD-TC-018503.step2.completion.json<br>TC-018504 → TD-TC-018504.step1.auth-only.json, TD-TC-018504.step2.completion.json<br>TC-018513 → TD-TC-018513.step1.auth-only.json, TD-TC-018513.step2.cancellation.json, TD-TC-018513.step3.cancellation.json<br>TC-018518 → TD-TC-018518.step1.auth-only.json, TD-TC-018518.step2.completion.json<br>TC-018534 → TD-TC-018534.step1.auth-only.json, TD-TC-018534.step2.cancellation.json<br>TC-018535 → TD-TC-018535.step1.auth-only.json, TD-TC-018535.step2.cancellation.json<br>TC-018536 → TD-TC-018536.step1.auth-only.json, TD-TC-018536.step2.completion.json<br>TC-018537 → TD-TC-018537.step1.auth-only.json, TD-TC-018537.step2.completion.json<br>TC-018545 → TD-TC-018545.step1.auth-only.json, TD-TC-018545.step2.cancellation.json, TD-TC-018545.step3.cancellation.json<br>TC-018549 → TD-TC-018549.step1.auth-only.json, TD-TC-018549.step2.completion.json<br>TC-018567 → TD-TC-018567.step1.auth-only.json, TD-TC-018567.step2.cancellation.json<br>TC-018568 → TD-TC-018568.step1.auth-only.json, TD-TC-018568.step2.cancellation.json<br>TC-018569 → TD-TC-018569.step1.auth-only.json, TD-TC-018569.step2.completion.json<br>TC-018570 → TD-TC-018570.step1.auth-only.json, TD-TC-018570.step2.completion.json<br>TC-018579 → TD-TC-018579.step1.auth-only.json, TD-TC-018579.step2.cancellation.json, TD-TC-018579.step3.cancellation.json<br>TC-018584 → TD-TC-018584.step1.auth-only.json, TD-TC-018584.step2.completion.json<br>TC-018644 → TD-TC-018644.json<br>TC-018645 → TD-TC-018645.json<br>TC-018664 → TD-TC-018664.json<br>TC-018665 → TD-TC-018665.json<br>TC-018684 → TD-TC-018684.json<br>TC-018685 → TD-TC-018685.json<br>TC-018704 → TD-TC-018704.json<br>TC-018705 → TD-TC-018705.json<br>TC-018724 → TD-TC-018724.json<br>TC-018725 → TD-TC-018725.json<br>TC-018744 → TD-TC-018744.json<br>TC-018745 → TD-TC-018745.json<br>TC-018776 → TD-TC-018776.step1.purchase.json, TD-TC-018776.step2.reversal.json, TD-TC-018776.step3.reversal.json<br>TC-018778 → TD-TC-018778.step1.purchase.json, TD-TC-018778.step2.reversal.json, TD-TC-018778.step3.reversal.json<br>TC-018780 → TD-TC-018780.step1.purchase.json, TD-TC-018780.step2.reversal.json, TD-TC-018780.step3.reversal.json<br>TC-018782 → TD-TC-018782.step1.purchase.json, TD-TC-018782.step2.reversal.json, TD-TC-018782.step3.reversal.json<br>TC-018784 → TD-TC-018784.step1.purchase.json, TD-TC-018784.step2.reversal.json, TD-TC-018784.step3.reversal.json<br>TC-018786 → TD-TC-018786.step1.purchase.json, TD-TC-018786.step2.reversal.json, TD-TC-018786.step3.reversal.json<br>TC-018788 → TD-TC-018788.step1.purchase.json, TD-TC-018788.step2.reversal.json, TD-TC-018788.step3.reversal.json<br>TC-018819 → TD-TC-018819.json<br>TC-018820 → TD-TC-018820.json<br>TC-018821 → TD-TC-018821.json<br>TC-018822 → TD-TC-018822.json<br>TC-018823 → TD-TC-018823.json<br>TC-018825 → TD-TC-018825.json<br>TC-018826 → TD-TC-018826.json<br>TC-018827 → TD-TC-018827.json<br>TC-018829 → TD-TC-018829.json<br>TC-018830 → TD-TC-018830.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-018178.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018179** (BR17_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-018179.step1.purchase.json`, `TD-TC-018179.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018179.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5564863103592596`**<br>• **Card Discretionary Block Data** = **`30012011179918405310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181791`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018179.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5564863103592596`**<br>• **Card Discretionary Block Data** = **`3001`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181791`**<br>• **Approval Number** = **`RHXM1Z`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-018179.step1.purchase.json line 10](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018179.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-018277 → TD-TC-018277.step1.purchase.json, TD-TC-018277.step2.reversal.json<br>TC-018278 → TD-TC-018278.step1.purchase.json, TD-TC-018278.step2.reversal.json<br>TC-018279 → TD-TC-018279.step1.purchase.json, TD-TC-018279.step2.timeout-reversal.json<br>TC-018280 → TD-TC-018280.step1.purchase.json, TD-TC-018280.step2.timeout-reversal.json<br>TC-018284 → TD-TC-018284.step1.purchase.json, TD-TC-018284.step2.timeout-reversal.json, TD-TC-018284.step3.timeout-reversal.json<br>TC-018285 → TD-TC-018285.step1.purchase.json, TD-TC-018285.step2.timeout-reversal.json<br>TC-018534 → TD-TC-018534.step1.auth-only.json, TD-TC-018534.step2.cancellation.json<br>TC-018535 → TD-TC-018535.step1.auth-only.json, TD-TC-018535.step2.cancellation.json<br>TC-018536 → TD-TC-018536.step1.auth-only.json, TD-TC-018536.step2.completion.json<br>TC-018537 → TD-TC-018537.step1.auth-only.json, TD-TC-018537.step2.completion.json<br>TC-018545 → TD-TC-018545.step1.auth-only.json, TD-TC-018545.step2.cancellation.json, TD-TC-018545.step3.cancellation.json<br>TC-018549 → TD-TC-018549.step1.auth-only.json, TD-TC-018549.step2.completion.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018277** (BR17_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018277.step1.purchase.json`, `TD-TC-018277.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018277.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561739514232654`**<br>• **Card Discretionary Block Data** = **`1031`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`182771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-018277.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5561739514232654`**<br>• **Card Discretionary Block Data** = **`1031`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`KXNWQ0`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-018277.step1.purchase.json line 27](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018277.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-018830 → TD-TC-018830.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018830** (BR17_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-018830.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`188301`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-018830.json line 15](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018830.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**426 TCs** (Main)<br>TC-018182 → TD-TC-018182.json<br>TC-018183 → TD-TC-018183.step1.purchase.json, TD-TC-018183.step2.reversal.json<br>TC-018184 → TD-TC-018184.step1.purchase.json, TD-TC-018184.step2.timeout-reversal.json<br>TC-018187 → TD-TC-018187.step1.purchase.json, TD-TC-018187.step2.timeout-reversal.json<br>TC-018188 → TD-TC-018188.step1.purchase.json, TD-TC-018188.step2.timeout-reversal.json<br>TC-018189 → TD-TC-018189.step1.purchase.json, TD-TC-018189.step2.timeout-reversal.json, TD-TC-018189.step3.timeout-reversal.json, TD-TC-018189.step4.timeout-reversal.json<br>TC-018190 → TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json<br>TC-018191 → TD-TC-018191.step1.purchase.json, TD-TC-018191.step2.totals.json<br>TC-018192 → TD-TC-018192.json<br>TC-018194 → TD-TC-018194.json<br>TC-018199 → TD-TC-018199.json<br>TC-018200 → TD-TC-018200.step1.purchase.json, TD-TC-018200.step2.reversal.json<br>TC-018201 → TD-TC-018201.step1.purchase.json, TD-TC-018201.step2.timeout-reversal.json<br>TC-018204 → TD-TC-018204.step1.purchase.json, TD-TC-018204.step2.timeout-reversal.json<br>TC-018205 → TD-TC-018205.step1.purchase.json, TD-TC-018205.step2.timeout-reversal.json<br>TC-018206 → TD-TC-018206.step1.purchase.json, TD-TC-018206.step2.timeout-reversal.json, TD-TC-018206.step3.timeout-reversal.json, TD-TC-018206.step4.timeout-reversal.json<br>TC-018207 → TD-TC-018207.step1.purchase.json, TD-TC-018207.step2.reversal.json, TD-TC-018207.step3.totals.json<br>TC-018208 → TD-TC-018208.step1.purchase.json, TD-TC-018208.step2.totals.json<br>TC-018209 → TD-TC-018209.json<br>TC-018211 → TD-TC-018211.step1.purchase.json, TD-TC-018211.step2.reversal.json<br>TC-018212 → TD-TC-018212.json<br>TC-018217 → TD-TC-018217.json<br>TC-018218 → TD-TC-018218.step1.purchase.json, TD-TC-018218.step2.reversal.json<br>TC-018219 → TD-TC-018219.step1.purchase.json, TD-TC-018219.step2.timeout-reversal.json<br>TC-018222 → TD-TC-018222.step1.purchase.json, TD-TC-018222.step2.timeout-reversal.json<br>TC-018223 → TD-TC-018223.step1.purchase.json, TD-TC-018223.step2.timeout-reversal.json<br>TC-018224 → TD-TC-018224.step1.purchase.json, TD-TC-018224.step2.timeout-reversal.json, TD-TC-018224.step3.timeout-reversal.json, TD-TC-018224.step4.timeout-reversal.json<br>TC-018225 → TD-TC-018225.step1.purchase.json, TD-TC-018225.step2.reversal.json, TD-TC-018225.step3.totals.json<br>TC-018226 → TD-TC-018226.step1.purchase.json, TD-TC-018226.step2.totals.json<br>TC-018228 → TD-TC-018228.json<br>TC-018233 → TD-TC-018233.json<br>TC-018234 → TD-TC-018234.step1.purchase.json, TD-TC-018234.step2.reversal.json<br>TC-018235 → TD-TC-018235.step1.purchase.json, TD-TC-018235.step2.timeout-reversal.json<br>TC-018238 → TD-TC-018238.step1.purchase.json, TD-TC-018238.step2.timeout-reversal.json<br>TC-018239 → TD-TC-018239.step1.purchase.json, TD-TC-018239.step2.timeout-reversal.json<br>TC-018240 → TD-TC-018240.step1.purchase.json, TD-TC-018240.step2.timeout-reversal.json, TD-TC-018240.step3.timeout-reversal.json, TD-TC-018240.step4.timeout-reversal.json<br>TC-018241 → TD-TC-018241.step1.purchase.json, TD-TC-018241.step2.reversal.json, TD-TC-018241.step3.totals.json<br>TC-018242 → TD-TC-018242.step1.purchase.json, TD-TC-018242.step2.totals.json<br>TC-018244 → TD-TC-018244.json<br>TC-018249 → TD-TC-018249.json<br>TC-018250 → TD-TC-018250.step1.purchase.json, TD-TC-018250.step2.reversal.json<br>TC-018251 → TD-TC-018251.step1.purchase.json, TD-TC-018251.step2.timeout-reversal.json<br>TC-018254 → TD-TC-018254.step1.purchase.json, TD-TC-018254.step2.timeout-reversal.json<br>TC-018255 → TD-TC-018255.step1.purchase.json, TD-TC-018255.step2.timeout-reversal.json<br>TC-018256 → TD-TC-018256.step1.purchase.json, TD-TC-018256.step2.timeout-reversal.json, TD-TC-018256.step3.timeout-reversal.json, TD-TC-018256.step4.timeout-reversal.json<br>TC-018257 → TD-TC-018257.step1.purchase.json, TD-TC-018257.step2.reversal.json, TD-TC-018257.step3.totals.json<br>TC-018258 → TD-TC-018258.step1.purchase.json, TD-TC-018258.step2.totals.json<br>TC-018260 → TD-TC-018260.json<br>TC-018265 → TD-TC-018265.json<br>TC-018266 → TD-TC-018266.step1.purchase.json, TD-TC-018266.step2.reversal.json<br>TC-018267 → TD-TC-018267.step1.purchase.json, TD-TC-018267.step2.timeout-reversal.json<br>TC-018270 → TD-TC-018270.step1.purchase.json, TD-TC-018270.step2.timeout-reversal.json<br>TC-018271 → TD-TC-018271.step1.purchase.json, TD-TC-018271.step2.timeout-reversal.json<br>TC-018272 → TD-TC-018272.step1.purchase.json, TD-TC-018272.step2.timeout-reversal.json, TD-TC-018272.step3.timeout-reversal.json, TD-TC-018272.step4.timeout-reversal.json<br>TC-018273 → TD-TC-018273.step1.purchase.json, TD-TC-018273.step2.reversal.json, TD-TC-018273.step3.totals.json<br>TC-018274 → TD-TC-018274.step1.purchase.json, TD-TC-018274.step2.totals.json<br>TC-018276 → TD-TC-018276.json<br>TC-018281 → TD-TC-018281.json<br>TC-018282 → TD-TC-018282.step1.purchase.json, TD-TC-018282.step2.reversal.json<br>TC-018283 → TD-TC-018283.step1.purchase.json, TD-TC-018283.step2.timeout-reversal.json<br>TC-018286 → TD-TC-018286.step1.purchase.json, TD-TC-018286.step2.timeout-reversal.json<br>TC-018287 → TD-TC-018287.step1.purchase.json, TD-TC-018287.step2.timeout-reversal.json<br>TC-018288 → TD-TC-018288.step1.purchase.json, TD-TC-018288.step2.timeout-reversal.json, TD-TC-018288.step3.timeout-reversal.json, TD-TC-018288.step4.timeout-reversal.json<br>TC-018289 → TD-TC-018289.step1.purchase.json, TD-TC-018289.step2.reversal.json, TD-TC-018289.step3.totals.json<br>TC-018290 → TD-TC-018290.step1.purchase.json, TD-TC-018290.step2.totals.json<br>TC-018292 → TD-TC-018292.json<br>TC-018297 → TD-TC-018297.json<br>TC-018298 → TD-TC-018298.step1.purchase.json, TD-TC-018298.step2.reversal.json<br>TC-018299 → TD-TC-018299.step1.purchase.json, TD-TC-018299.step2.timeout-reversal.json<br>TC-018302 → TD-TC-018302.step1.purchase.json, TD-TC-018302.step2.timeout-reversal.json<br>TC-018303 → TD-TC-018303.step1.purchase.json, TD-TC-018303.step2.timeout-reversal.json<br>TC-018304 → TD-TC-018304.step1.purchase.json, TD-TC-018304.step2.timeout-reversal.json, TD-TC-018304.step3.timeout-reversal.json, TD-TC-018304.step4.timeout-reversal.json<br>TC-018305 → TD-TC-018305.step1.purchase.json, TD-TC-018305.step2.reversal.json, TD-TC-018305.step3.totals.json<br>TC-018306 → TD-TC-018306.step1.purchase.json, TD-TC-018306.step2.totals.json<br>TC-018308 → TD-TC-018308.json<br>TC-018309 → TD-TC-018309.json<br>TC-018310 → TD-TC-018310.json<br>TC-018311 → TD-TC-018311.json<br>TC-018312 → TD-TC-018312.json<br>TC-018313 → TD-TC-018313.json<br>TC-018314 → TD-TC-018314.json<br>TC-018315 → TD-TC-018315.json<br>TC-018316 → TD-TC-018316.json<br>TC-018317 → TD-TC-018317.json<br>TC-018318 → TD-TC-018318.json<br>TC-018319 → TD-TC-018319.json<br>TC-018324 → TD-TC-018324.json<br>TC-018325 → TD-TC-018325.json<br>TC-018326 → TD-TC-018326.step1.auth-only.json, TD-TC-018326.step2.cancellation.json<br>TC-018327 → TD-TC-018327.step1.auth-only.json, TD-TC-018327.step2.completion.json<br>TC-018328 → TD-TC-018328.step1.auth-only.json, TD-TC-018328.step2.completion.json, TD-TC-018328.step3.reversal.json<br>TC-018329 → TD-TC-018329.step1.auth-only.json, TD-TC-018329.step2.completion.json, TD-TC-018329.step3.timeout-reversal.json<br>TC-018330 → TD-TC-018330.step1.auth-only.json, TD-TC-018330.step2.completion.json<br>TC-018331 → TD-TC-018331.step1.auth-only.json, TD-TC-018331.step2.completion.json<br>TC-018332 → TD-TC-018332.step1.auth-only.json, TD-TC-018332.step2.completion.json<br>TC-018333 → TD-TC-018333.step1.auth-only.json, TD-TC-018333.step2.completion.json<br>TC-018335 → TD-TC-018335.step1.auth-only.json, TD-TC-018335.step2.cancellation.json, TD-TC-018335.step3.totals.json<br>TC-018336 → TD-TC-018336.step1.auth-only.json, TD-TC-018336.step2.completion.json, TD-TC-018336.step3.totals.json<br>TC-018337 → TD-TC-018337.step1.auth-only.json, TD-TC-018337.step2.totals.json<br>TC-018338 → TD-TC-018338.json<br>TC-018339 → TD-TC-018339.json<br>TC-018340 → TD-TC-018340.json<br>TC-018341 → TD-TC-018341.json<br>TC-018343 → TD-TC-018343.json<br>TC-018344 → TD-TC-018344.json<br>TC-018346 → TD-TC-018346.json<br>TC-018347 → TD-TC-018347.json<br>TC-018348 → TD-TC-018348.json<br>TC-018349 → TD-TC-018349.json<br>TC-018350 → TD-TC-018350.json<br>TC-018351 → TD-TC-018351.json<br>TC-018352 → TD-TC-018352.json<br>TC-018353 → TD-TC-018353.json<br>TC-018354 → TD-TC-018354.json<br>TC-018355 → TD-TC-018355.json<br>TC-018356 → TD-TC-018356.json<br>TC-018357 → TD-TC-018357.json<br>TC-018358 → TD-TC-018358.json<br>TC-018363 → TD-TC-018363.json<br>TC-018364 → TD-TC-018364.json<br>TC-018365 → TD-TC-018365.json<br>TC-018366 → TD-TC-018366.step1.auth-only.json, TD-TC-018366.step2.cancellation.json<br>TC-018367 → TD-TC-018367.step1.auth-only.json, TD-TC-018367.step2.completion.json<br>TC-018368 → TD-TC-018368.step1.auth-only.json, TD-TC-018368.step2.completion.json, TD-TC-018368.step3.reversal.json<br>TC-018369 → TD-TC-018369.step1.auth-only.json, TD-TC-018369.step2.completion.json, TD-TC-018369.step3.timeout-reversal.json<br>TC-018370 → TD-TC-018370.step1.auth-only.json, TD-TC-018370.step2.completion.json<br>TC-018371 → TD-TC-018371.step1.auth-only.json, TD-TC-018371.step2.completion.json<br>TC-018372 → TD-TC-018372.step1.auth-only.json, TD-TC-018372.step2.completion.json<br>TC-018373 → TD-TC-018373.step1.auth-only.json, TD-TC-018373.step2.completion.json<br>TC-018375 → TD-TC-018375.step1.auth-only.json, TD-TC-018375.step2.cancellation.json, TD-TC-018375.step3.totals.json<br>TC-018376 → TD-TC-018376.step1.auth-only.json, TD-TC-018376.step2.completion.json, TD-TC-018376.step3.totals.json<br>TC-018377 → TD-TC-018377.step1.auth-only.json, TD-TC-018377.step2.totals.json<br>TC-018378 → TD-TC-018378.json<br>TC-018379 → TD-TC-018379.json<br>TC-018381 → TD-TC-018381.json<br>TC-018382 → TD-TC-018382.json<br>TC-018384 → TD-TC-018384.json<br>TC-018385 → TD-TC-018385.step1.auth-only.json, TD-TC-018385.step2.cancellation.json<br>TC-018386 → TD-TC-018386.step1.auth-only.json, TD-TC-018386.step2.completion.json<br>TC-018387 → TD-TC-018387.json<br>TC-018389 → TD-TC-018389.json<br>TC-018390 → TD-TC-018390.json<br>TC-018391 → TD-TC-018391.json<br>TC-018392 → TD-TC-018392.json<br>TC-018394 → TD-TC-018394.json<br>TC-018395 → TD-TC-018395.json<br>TC-018396 → TD-TC-018396.json<br>TC-018397 → TD-TC-018397.json<br>TC-018402 → TD-TC-018402.json<br>TC-018404 → TD-TC-018404.step1.auth-only.json, TD-TC-018404.step2.cancellation.json<br>TC-018405 → TD-TC-018405.step1.auth-only.json, TD-TC-018405.step2.completion.json<br>TC-018406 → TD-TC-018406.step1.auth-only.json, TD-TC-018406.step2.completion.json, TD-TC-018406.step3.reversal.json<br>TC-018407 → TD-TC-018407.step1.auth-only.json, TD-TC-018407.step2.completion.json, TD-TC-018407.step3.timeout-reversal.json<br>TC-018408 → TD-TC-018408.step1.auth-only.json, TD-TC-018408.step2.completion.json<br>TC-018409 → TD-TC-018409.step1.auth-only.json, TD-TC-018409.step2.completion.json<br>TC-018411 → TD-TC-018411.step1.auth-only.json, TD-TC-018411.step2.cancellation.json, TD-TC-018411.step3.totals.json<br>TC-018412 → TD-TC-018412.step1.auth-only.json, TD-TC-018412.step2.completion.json, TD-TC-018412.step3.totals.json<br>TC-018413 → TD-TC-018413.step1.auth-only.json, TD-TC-018413.step2.totals.json<br>TC-018414 → TD-TC-018414.json<br>TC-018416 → TD-TC-018416.json<br>TC-018417 → TD-TC-018417.json<br>TC-018420 → TD-TC-018420.json<br>TC-018421 → TD-TC-018421.json<br>TC-018424 → TD-TC-018424.json<br>TC-018426 → TD-TC-018426.json<br>TC-018427 → TD-TC-018427.json<br>TC-018428 → TD-TC-018428.json<br>TC-018429 → TD-TC-018429.json<br>TC-018431 → TD-TC-018431.json<br>TC-018432 → TD-TC-018432.json<br>TC-018433 → TD-TC-018433.json<br>TC-018434 → TD-TC-018434.json<br>TC-018439 → TD-TC-018439.json<br>TC-018441 → TD-TC-018441.step1.auth-only.json, TD-TC-018441.step2.cancellation.json<br>TC-018442 → TD-TC-018442.step1.auth-only.json, TD-TC-018442.step2.completion.json<br>TC-018443 → TD-TC-018443.step1.auth-only.json, TD-TC-018443.step2.completion.json, TD-TC-018443.step3.reversal.json<br>TC-018444 → TD-TC-018444.step1.auth-only.json, TD-TC-018444.step2.completion.json, TD-TC-018444.step3.timeout-reversal.json<br>TC-018445 → TD-TC-018445.step1.auth-only.json, TD-TC-018445.step2.completion.json<br>TC-018446 → TD-TC-018446.step1.auth-only.json, TD-TC-018446.step2.completion.json<br>TC-018448 → TD-TC-018448.step1.auth-only.json, TD-TC-018448.step2.cancellation.json, TD-TC-018448.step3.totals.json<br>TC-018449 → TD-TC-018449.step1.auth-only.json, TD-TC-018449.step2.completion.json, TD-TC-018449.step3.totals.json<br>TC-018450 → TD-TC-018450.step1.auth-only.json, TD-TC-018450.step2.totals.json<br>TC-018451 → TD-TC-018451.json<br>TC-018453 → TD-TC-018453.json<br>TC-018454 → TD-TC-018454.json<br>TC-018457 → TD-TC-018457.json<br>TC-018459 → TD-TC-018459.json<br>TC-018460 → TD-TC-018460.json<br>TC-018461 → TD-TC-018461.json<br>TC-018462 → TD-TC-018462.json<br>TC-018464 → TD-TC-018464.json<br>TC-018465 → TD-TC-018465.json<br>TC-018466 → TD-TC-018466.json<br>TC-018467 → TD-TC-018467.json<br>TC-018472 → TD-TC-018472.json<br>TC-018474 → TD-TC-018474.step1.auth-only.json, TD-TC-018474.step2.cancellation.json<br>TC-018475 → TD-TC-018475.step1.auth-only.json, TD-TC-018475.step2.completion.json<br>TC-018476 → TD-TC-018476.step1.auth-only.json, TD-TC-018476.step2.completion.json, TD-TC-018476.step3.reversal.json<br>TC-018477 → TD-TC-018477.step1.auth-only.json, TD-TC-018477.step2.completion.json, TD-TC-018477.step3.timeout-reversal.json<br>TC-018478 → TD-TC-018478.step1.auth-only.json, TD-TC-018478.step2.completion.json<br>TC-018479 → TD-TC-018479.step1.auth-only.json, TD-TC-018479.step2.completion.json<br>TC-018481 → TD-TC-018481.step1.auth-only.json, TD-TC-018481.step2.cancellation.json, TD-TC-018481.step3.totals.json<br>TC-018482 → TD-TC-018482.step1.auth-only.json, TD-TC-018482.step2.completion.json, TD-TC-018482.step3.totals.json<br>TC-018483 → TD-TC-018483.step1.auth-only.json, TD-TC-018483.step2.totals.json<br>TC-018484 → TD-TC-018484.json<br>TC-018486 → TD-TC-018486.json<br>TC-018487 → TD-TC-018487.json<br>TC-018490 → TD-TC-018490.json<br>TC-018492 → TD-TC-018492.json<br>TC-018493 → TD-TC-018493.json<br>TC-018494 → TD-TC-018494.json<br>TC-018495 → TD-TC-018495.json<br>TC-018497 → TD-TC-018497.json<br>TC-018498 → TD-TC-018498.json<br>TC-018499 → TD-TC-018499.json<br>TC-018500 → TD-TC-018500.json<br>TC-018505 → TD-TC-018505.json<br>TC-018507 → TD-TC-018507.step1.auth-only.json, TD-TC-018507.step2.cancellation.json<br>TC-018508 → TD-TC-018508.step1.auth-only.json, TD-TC-018508.step2.completion.json<br>TC-018509 → TD-TC-018509.step1.auth-only.json, TD-TC-018509.step2.completion.json, TD-TC-018509.step3.reversal.json<br>TC-018510 → TD-TC-018510.step1.auth-only.json, TD-TC-018510.step2.completion.json, TD-TC-018510.step3.timeout-reversal.json<br>TC-018511 → TD-TC-018511.step1.auth-only.json, TD-TC-018511.step2.completion.json<br>TC-018512 → TD-TC-018512.step1.auth-only.json, TD-TC-018512.step2.completion.json<br>TC-018514 → TD-TC-018514.step1.auth-only.json, TD-TC-018514.step2.cancellation.json, TD-TC-018514.step3.totals.json<br>TC-018515 → TD-TC-018515.step1.auth-only.json, TD-TC-018515.step2.completion.json, TD-TC-018515.step3.totals.json<br>TC-018516 → TD-TC-018516.step1.auth-only.json, TD-TC-018516.step2.totals.json<br>TC-018517 → TD-TC-018517.json<br>TC-018519 → TD-TC-018519.json<br>TC-018520 → TD-TC-018520.json<br>TC-018523 → TD-TC-018523.json<br>TC-018525 → TD-TC-018525.json<br>TC-018526 → TD-TC-018526.json<br>TC-018527 → TD-TC-018527.json<br>TC-018528 → TD-TC-018528.json<br>TC-018530 → TD-TC-018530.json<br>TC-018531 → TD-TC-018531.json<br>TC-018532 → TD-TC-018532.json<br>TC-018533 → TD-TC-018533.json<br>TC-018538 → TD-TC-018538.json<br>TC-018539 → TD-TC-018539.step1.auth-only.json, TD-TC-018539.step2.cancellation.json<br>TC-018540 → TD-TC-018540.step1.auth-only.json, TD-TC-018540.step2.completion.json<br>TC-018541 → TD-TC-018541.step1.auth-only.json, TD-TC-018541.step2.completion.json, TD-TC-018541.step3.reversal.json<br>TC-018542 → TD-TC-018542.step1.auth-only.json, TD-TC-018542.step2.completion.json, TD-TC-018542.step3.timeout-reversal.json<br>TC-018543 → TD-TC-018543.step1.auth-only.json, TD-TC-018543.step2.completion.json<br>TC-018544 → TD-TC-018544.step1.auth-only.json, TD-TC-018544.step2.completion.json<br>TC-018546 → TD-TC-018546.step1.auth-only.json, TD-TC-018546.step2.cancellation.json, TD-TC-018546.step3.totals.json<br>TC-018547 → TD-TC-018547.step1.auth-only.json, TD-TC-018547.step2.completion.json, TD-TC-018547.step3.totals.json<br>TC-018548 → TD-TC-018548.step1.auth-only.json, TD-TC-018548.step2.totals.json<br>TC-018550 → TD-TC-018550.json<br>TC-018551 → TD-TC-018551.json<br>TC-018555 → TD-TC-018555.json<br>TC-018556 → TD-TC-018556.json<br>TC-018558 → TD-TC-018558.json<br>TC-018559 → TD-TC-018559.json<br>TC-018560 → TD-TC-018560.json<br>TC-018561 → TD-TC-018561.json<br>TC-018563 → TD-TC-018563.json<br>TC-018564 → TD-TC-018564.json<br>TC-018565 → TD-TC-018565.json<br>TC-018566 → TD-TC-018566.json<br>TC-018571 → TD-TC-018571.json<br>TC-018573 → TD-TC-018573.step1.auth-only.json, TD-TC-018573.step2.cancellation.json<br>TC-018574 → TD-TC-018574.step1.auth-only.json, TD-TC-018574.step2.completion.json<br>TC-018575 → TD-TC-018575.step1.auth-only.json, TD-TC-018575.step2.completion.json, TD-TC-018575.step3.reversal.json<br>TC-018576 → TD-TC-018576.step1.auth-only.json, TD-TC-018576.step2.completion.json, TD-TC-018576.step3.timeout-reversal.json<br>TC-018577 → TD-TC-018577.step1.auth-only.json, TD-TC-018577.step2.completion.json<br>TC-018578 → TD-TC-018578.step1.auth-only.json, TD-TC-018578.step2.completion.json<br>TC-018580 → TD-TC-018580.step1.auth-only.json, TD-TC-018580.step2.cancellation.json, TD-TC-018580.step3.totals.json<br>TC-018581 → TD-TC-018581.step1.auth-only.json, TD-TC-018581.step2.completion.json, TD-TC-018581.step3.totals.json<br>TC-018582 → TD-TC-018582.step1.auth-only.json, TD-TC-018582.step2.totals.json<br>TC-018583 → TD-TC-018583.json<br>TC-018585 → TD-TC-018585.json<br>TC-018586 → TD-TC-018586.json<br>TC-018589 → TD-TC-018589.json<br>TC-018590 → TD-TC-018590.step1.return.json, TD-TC-018590.step2.totals.json<br>TC-018591 → TD-TC-018591.json<br>TC-018593 → TD-TC-018593.json<br>TC-018594 → TD-TC-018594.step1.return.json, TD-TC-018594.step2.totals.json<br>TC-018595 → TD-TC-018595.json<br>TC-018597 → TD-TC-018597.json<br>TC-018598 → TD-TC-018598.step1.return.json, TD-TC-018598.step2.totals.json<br>TC-018600 → TD-TC-018600.json<br>TC-018601 → TD-TC-018601.step1.return.json, TD-TC-018601.step2.totals.json<br>TC-018603 → TD-TC-018603.json<br>TC-018604 → TD-TC-018604.step1.return.json, TD-TC-018604.step2.totals.json<br>TC-018606 → TD-TC-018606.json<br>TC-018607 → TD-TC-018607.step1.return.json, TD-TC-018607.step2.totals.json<br>TC-018609 → TD-TC-018609.json<br>TC-018610 → TD-TC-018610.step1.return.json, TD-TC-018610.step2.totals.json<br>TC-018612 → TD-TC-018612.json<br>TC-018613 → TD-TC-018613.step1.return.json, TD-TC-018613.step2.totals.json<br>TC-018615 → TD-TC-018615.json<br>TC-018616 → TD-TC-018616.step1.balance-inquiry.json, TD-TC-018616.step2.totals.json<br>TC-018617 → TD-TC-018617.json<br>TC-018619 → TD-TC-018619.json<br>TC-018620 → TD-TC-018620.step1.balance-inquiry.json, TD-TC-018620.step2.totals.json<br>TC-018621 → TD-TC-018621.json<br>TC-018623 → TD-TC-018623.json<br>TC-018624 → TD-TC-018624.step1.balance-inquiry.json, TD-TC-018624.step2.totals.json<br>TC-018626 → TD-TC-018626.json<br>TC-018627 → TD-TC-018627.step1.balance-inquiry.json, TD-TC-018627.step2.totals.json<br>TC-018629 → TD-TC-018629.json<br>TC-018630 → TD-TC-018630.step1.balance-inquiry.json, TD-TC-018630.step2.totals.json<br>TC-018632 → TD-TC-018632.json<br>TC-018633 → TD-TC-018633.step1.balance-inquiry.json, TD-TC-018633.step2.totals.json<br>TC-018635 → TD-TC-018635.json<br>TC-018636 → TD-TC-018636.step1.balance-inquiry.json, TD-TC-018636.step2.totals.json<br>TC-018638 → TD-TC-018638.json<br>TC-018639 → TD-TC-018639.step1.balance-inquiry.json, TD-TC-018639.step2.totals.json<br>TC-018641 → TD-TC-018641.json<br>TC-018642 → TD-TC-018642.step1.account-verification.json, TD-TC-018642.step2.totals.json<br>TC-018646 → TD-TC-018646.json<br>TC-018647 → TD-TC-018647.step1.account-verification.json, TD-TC-018647.step2.totals.json<br>TC-018649 → TD-TC-018649.json<br>TC-018650 → TD-TC-018650.step1.account-verification.json, TD-TC-018650.step2.totals.json<br>TC-018652 → TD-TC-018652.json<br>TC-018653 → TD-TC-018653.step1.account-verification.json, TD-TC-018653.step2.totals.json<br>TC-018655 → TD-TC-018655.json<br>TC-018656 → TD-TC-018656.step1.account-verification.json, TD-TC-018656.step2.totals.json<br>TC-018658 → TD-TC-018658.json<br>TC-018659 → TD-TC-018659.step1.account-verification.json, TD-TC-018659.step2.totals.json<br>TC-018661 → TD-TC-018661.json<br>TC-018662 → TD-TC-018662.step1.sv-activation.json, TD-TC-018662.step2.totals.json<br>TC-018666 → TD-TC-018666.json<br>TC-018667 → TD-TC-018667.step1.sv-activation.json, TD-TC-018667.step2.totals.json<br>TC-018669 → TD-TC-018669.json<br>TC-018670 → TD-TC-018670.step1.sv-activation.json, TD-TC-018670.step2.totals.json<br>TC-018672 → TD-TC-018672.json<br>TC-018673 → TD-TC-018673.step1.sv-activation.json, TD-TC-018673.step2.totals.json<br>TC-018675 → TD-TC-018675.json<br>TC-018676 → TD-TC-018676.step1.sv-activation.json, TD-TC-018676.step2.totals.json<br>TC-018678 → TD-TC-018678.json<br>TC-018679 → TD-TC-018679.step1.sv-activation.json, TD-TC-018679.step2.totals.json<br>TC-018681 → TD-TC-018681.json<br>TC-018682 → TD-TC-018682.step1.sv-deactivation.json, TD-TC-018682.step2.totals.json<br>TC-018686 → TD-TC-018686.json<br>TC-018687 → TD-TC-018687.step1.sv-deactivation.json, TD-TC-018687.step2.totals.json<br>TC-018689 → TD-TC-018689.json<br>TC-018690 → TD-TC-018690.step1.sv-deactivation.json, TD-TC-018690.step2.totals.json<br>TC-018692 → TD-TC-018692.json<br>TC-018693 → TD-TC-018693.step1.sv-deactivation.json, TD-TC-018693.step2.totals.json<br>TC-018695 → TD-TC-018695.json<br>TC-018696 → TD-TC-018696.step1.sv-deactivation.json, TD-TC-018696.step2.totals.json<br>TC-018698 → TD-TC-018698.json<br>TC-018699 → TD-TC-018699.step1.sv-deactivation.json, TD-TC-018699.step2.totals.json<br>TC-018701 → TD-TC-018701.json<br>TC-018702 → TD-TC-018702.step1.sv-balance-merge.json, TD-TC-018702.step2.totals.json<br>TC-018706 → TD-TC-018706.json<br>TC-018707 → TD-TC-018707.step1.sv-balance-merge.json, TD-TC-018707.step2.totals.json<br>TC-018709 → TD-TC-018709.json<br>TC-018710 → TD-TC-018710.step1.sv-balance-merge.json, TD-TC-018710.step2.totals.json<br>TC-018712 → TD-TC-018712.json<br>TC-018713 → TD-TC-018713.step1.sv-balance-merge.json, TD-TC-018713.step2.totals.json<br>TC-018715 → TD-TC-018715.json<br>TC-018716 → TD-TC-018716.step1.sv-balance-merge.json, TD-TC-018716.step2.totals.json<br>TC-018718 → TD-TC-018718.json<br>TC-018719 → TD-TC-018719.step1.sv-balance-merge.json, TD-TC-018719.step2.totals.json<br>TC-018721 → TD-TC-018721.json<br>TC-018722 → TD-TC-018722.step1.sv-replace-card.json, TD-TC-018722.step2.totals.json<br>TC-018726 → TD-TC-018726.json<br>TC-018727 → TD-TC-018727.step1.sv-replace-card.json, TD-TC-018727.step2.totals.json<br>TC-018729 → TD-TC-018729.json<br>TC-018730 → TD-TC-018730.step1.sv-replace-card.json, TD-TC-018730.step2.totals.json<br>TC-018732 → TD-TC-018732.json<br>TC-018733 → TD-TC-018733.step1.sv-replace-card.json, TD-TC-018733.step2.totals.json<br>TC-018735 → TD-TC-018735.json<br>TC-018736 → TD-TC-018736.step1.sv-replace-card.json, TD-TC-018736.step2.totals.json<br>TC-018738 → TD-TC-018738.json<br>TC-018739 → TD-TC-018739.step1.sv-replace-card.json, TD-TC-018739.step2.totals.json<br>TC-018741 → TD-TC-018741.json<br>TC-018742 → TD-TC-018742.step1.sv-recharge.json, TD-TC-018742.step2.totals.json<br>TC-018746 → TD-TC-018746.json<br>TC-018747 → TD-TC-018747.step1.sv-recharge.json, TD-TC-018747.step2.totals.json<br>TC-018749 → TD-TC-018749.json<br>TC-018750 → TD-TC-018750.step1.sv-recharge.json, TD-TC-018750.step2.totals.json<br>TC-018752 → TD-TC-018752.json<br>TC-018753 → TD-TC-018753.step1.sv-recharge.json, TD-TC-018753.step2.totals.json<br>TC-018755 → TD-TC-018755.json<br>TC-018756 → TD-TC-018756.step1.sv-recharge.json, TD-TC-018756.step2.totals.json<br>TC-018758 → TD-TC-018758.json<br>TC-018759 → TD-TC-018759.step1.sv-recharge.json, TD-TC-018759.step2.totals.json<br>TC-018761 → TD-TC-018761.json<br>TC-018762 → TD-TC-018762.json<br>TC-018763 → TD-TC-018763.json<br>TC-018764 → TD-TC-018764.json<br>TC-018765 → TD-TC-018765.json<br>TC-018766 → TD-TC-018766.json<br>TC-018767 → TD-TC-018767.json<br>TC-018768 → TD-TC-018768.json<br>TC-018769 → TD-TC-018769.json<br>TC-018770 → TD-TC-018770.json<br>TC-018771 → TD-TC-018771.json<br>TC-018772 → TD-TC-018772.json<br>TC-018773 → TD-TC-018773.json<br>TC-018774 → TD-TC-018774.json<br>TC-018775 → TD-TC-018775.json<br>TC-018777 → TD-TC-018777.json<br>TC-018779 → TD-TC-018779.json<br>TC-018781 → TD-TC-018781.json<br>TC-018783 → TD-TC-018783.json<br>… and 26 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-018177.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018182** (BR17_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-018182.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5564258098230916`**<br>• **Card Discretionary Block Data** = **`31012013746667380410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181821`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`3391`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-018182.json line 10](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018182.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**47 TCs** (Main)<br>TC-018276 → TD-TC-018276.json<br>TC-018281 → TD-TC-018281.json<br>TC-018282 → TD-TC-018282.step1.purchase.json, TD-TC-018282.step2.reversal.json<br>TC-018283 → TD-TC-018283.step1.purchase.json, TD-TC-018283.step2.timeout-reversal.json<br>TC-018286 → TD-TC-018286.step1.purchase.json, TD-TC-018286.step2.timeout-reversal.json<br>TC-018287 → TD-TC-018287.step1.purchase.json, TD-TC-018287.step2.timeout-reversal.json<br>TC-018288 → TD-TC-018288.step1.purchase.json, TD-TC-018288.step2.timeout-reversal.json, TD-TC-018288.step3.timeout-reversal.json, TD-TC-018288.step4.timeout-reversal.json<br>TC-018289 → TD-TC-018289.step1.purchase.json, TD-TC-018289.step2.reversal.json, TD-TC-018289.step3.totals.json<br>TC-018290 → TD-TC-018290.step1.purchase.json, TD-TC-018290.step2.totals.json<br>TC-018523 → TD-TC-018523.json<br>TC-018525 → TD-TC-018525.json<br>TC-018526 → TD-TC-018526.json<br>TC-018527 → TD-TC-018527.json<br>TC-018528 → TD-TC-018528.json<br>TC-018530 → TD-TC-018530.json<br>TC-018531 → TD-TC-018531.json<br>TC-018532 → TD-TC-018532.json<br>TC-018533 → TD-TC-018533.json<br>TC-018538 → TD-TC-018538.json<br>TC-018539 → TD-TC-018539.step1.auth-only.json, TD-TC-018539.step2.cancellation.json<br>TC-018540 → TD-TC-018540.step1.auth-only.json, TD-TC-018540.step2.completion.json<br>TC-018541 → TD-TC-018541.step1.auth-only.json, TD-TC-018541.step2.completion.json, TD-TC-018541.step3.reversal.json<br>TC-018542 → TD-TC-018542.step1.auth-only.json, TD-TC-018542.step2.completion.json, TD-TC-018542.step3.timeout-reversal.json<br>TC-018543 → TD-TC-018543.step1.auth-only.json, TD-TC-018543.step2.completion.json<br>TC-018544 → TD-TC-018544.step1.auth-only.json, TD-TC-018544.step2.completion.json<br>TC-018546 → TD-TC-018546.step1.auth-only.json, TD-TC-018546.step2.cancellation.json, TD-TC-018546.step3.totals.json<br>TC-018547 → TD-TC-018547.step1.auth-only.json, TD-TC-018547.step2.completion.json, TD-TC-018547.step3.totals.json<br>TC-018548 → TD-TC-018548.step1.auth-only.json, TD-TC-018548.step2.totals.json<br>TC-018550 → TD-TC-018550.json<br>TC-018551 → TD-TC-018551.json<br>TC-018555 → TD-TC-018555.json<br>TC-018609 → TD-TC-018609.json<br>TC-018610 → TD-TC-018610.step1.return.json, TD-TC-018610.step2.totals.json<br>TC-018635 → TD-TC-018635.json<br>TC-018636 → TD-TC-018636.step1.balance-inquiry.json, TD-TC-018636.step2.totals.json<br>TC-018655 → TD-TC-018655.json<br>TC-018656 → TD-TC-018656.step1.account-verification.json, TD-TC-018656.step2.totals.json<br>TC-018675 → TD-TC-018675.json<br>TC-018676 → TD-TC-018676.step1.sv-activation.json, TD-TC-018676.step2.totals.json<br>TC-018695 → TD-TC-018695.json<br>TC-018696 → TD-TC-018696.step1.sv-deactivation.json, TD-TC-018696.step2.totals.json<br>TC-018715 → TD-TC-018715.json<br>TC-018716 → TD-TC-018716.step1.sv-balance-merge.json, TD-TC-018716.step2.totals.json<br>TC-018735 → TD-TC-018735.json<br>TC-018736 → TD-TC-018736.step1.sv-replace-card.json, TD-TC-018736.step2.totals.json<br>TC-018755 → TD-TC-018755.json<br>TC-018756 → TD-TC-018756.step1.sv-recharge.json, TD-TC-018756.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018276** (BR17_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018276.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5532909177508767`**<br>• **Card Discretionary Block Data** = **`0131`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`182761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-018276.json line 27](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018276.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-018337 → TD-TC-018337.step1.auth-only.json, TD-TC-018337.step2.totals.json<br>TC-018377 → TD-TC-018377.step1.auth-only.json, TD-TC-018377.step2.totals.json<br>TC-018413 → TD-TC-018413.step1.auth-only.json, TD-TC-018413.step2.totals.json<br>TC-018450 → TD-TC-018450.step1.auth-only.json, TD-TC-018450.step2.totals.json<br>TC-018483 → TD-TC-018483.step1.auth-only.json, TD-TC-018483.step2.totals.json<br>TC-018516 → TD-TC-018516.step1.auth-only.json, TD-TC-018516.step2.totals.json<br>TC-018548 → TD-TC-018548.step1.auth-only.json, TD-TC-018548.step2.totals.json<br>TC-018582 → TD-TC-018582.step1.auth-only.json, TD-TC-018582.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018337** (BR17_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-018337.step1.auth-only.json`, `TD-TC-018337.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018337.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5532527194362412`**<br>• **Card Discretionary Block Data** = **`31032015396656468410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`183371`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018337.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`O44UOGLX`**<br>• **Software Version** = **`4DOUNTP7`**<br>• **Firmware Version** = **`MDPU4O1P`**<br>• **Sequence Number** = **`183372`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-018337.step2.totals.json line 20](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018337.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-018179 → TD-TC-018179.step1.purchase.json, TD-TC-018179.step2.reversal.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>('Different terminal' negative tests use a terminal BUYPASS does not know)<br>`C-07`

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** a second real Terminal Identifier of the same merchant assigned by BUYPASS<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.38** (printed 2-5), Section 2.3.1 Time-out by Customer's Host/Controller/POS System: "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=38>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77): definition of Element 102 Terminal Identifier (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**Compendium p.75**: Element 102 Terminal Identifier, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=75>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018179** (BR17_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-018179.step1.purchase.json`, `TD-TC-018179.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018179.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564863103592596`**<br>• **Card Discretionary Block Data** = **`30012011179918405310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181791`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018179.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5564863103592596`**<br>• **Card Discretionary Block Data** = **`3001`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181791`**<br>• **Approval Number** = **`RHXM1Z`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** a second real Terminal Identifier of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-018179.step2.reversal.json line 9](<../../../../30_11_11_full_run/incomm_stored_value/test_data/TD-TC-018179.step2.reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**220 TCs** (Main)<br>TC-018183 → TD-TC-018183.step1.purchase.json, TD-TC-018183.step2.reversal.json<br>TC-018184 → TD-TC-018184.step1.purchase.json, TD-TC-018184.step2.timeout-reversal.json<br>TC-018185 → TD-TC-018185.step1.purchase.json, TD-TC-018185.step2.timeout-reversal.json, TD-TC-018185.step3.timeout-reversal.json<br>TC-018187 → TD-TC-018187.step1.purchase.json, TD-TC-018187.step2.timeout-reversal.json<br>TC-018188 → TD-TC-018188.step1.purchase.json, TD-TC-018188.step2.timeout-reversal.json<br>TC-018189 → TD-TC-018189.step1.purchase.json, TD-TC-018189.step2.timeout-reversal.json, TD-TC-018189.step3.timeout-reversal.json, TD-TC-018189.step4.timeout-reversal.json<br>TC-018190 → TD-TC-018190.step1.purchase.json, TD-TC-018190.step2.reversal.json, TD-TC-018190.step3.totals.json<br>TC-018200 → TD-TC-018200.step1.purchase.json, TD-TC-018200.step2.reversal.json<br>TC-018201 → TD-TC-018201.step1.purchase.json, TD-TC-018201.step2.timeout-reversal.json<br>TC-018202 → TD-TC-018202.step1.purchase.json, TD-TC-018202.step2.timeout-reversal.json, TD-TC-018202.step3.timeout-reversal.json<br>TC-018204 → TD-TC-018204.step1.purchase.json, TD-TC-018204.step2.timeout-reversal.json<br>TC-018205 → TD-TC-018205.step1.purchase.json, TD-TC-018205.step2.timeout-reversal.json<br>TC-018206 → TD-TC-018206.step1.purchase.json, TD-TC-018206.step2.timeout-reversal.json, TD-TC-018206.step3.timeout-reversal.json, TD-TC-018206.step4.timeout-reversal.json<br>TC-018207 → TD-TC-018207.step1.purchase.json, TD-TC-018207.step2.reversal.json, TD-TC-018207.step3.totals.json<br>TC-018211 → TD-TC-018211.step1.purchase.json, TD-TC-018211.step2.reversal.json<br>TC-018218 → TD-TC-018218.step1.purchase.json, TD-TC-018218.step2.reversal.json<br>TC-018219 → TD-TC-018219.step1.purchase.json, TD-TC-018219.step2.timeout-reversal.json<br>TC-018220 → TD-TC-018220.step1.purchase.json, TD-TC-018220.step2.timeout-reversal.json, TD-TC-018220.step3.timeout-reversal.json<br>TC-018222 → TD-TC-018222.step1.purchase.json, TD-TC-018222.step2.timeout-reversal.json<br>TC-018223 → TD-TC-018223.step1.purchase.json, TD-TC-018223.step2.timeout-reversal.json<br>TC-018224 → TD-TC-018224.step1.purchase.json, TD-TC-018224.step2.timeout-reversal.json, TD-TC-018224.step3.timeout-reversal.json, TD-TC-018224.step4.timeout-reversal.json<br>TC-018225 → TD-TC-018225.step1.purchase.json, TD-TC-018225.step2.reversal.json, TD-TC-018225.step3.totals.json<br>TC-018234 → TD-TC-018234.step1.purchase.json, TD-TC-018234.step2.reversal.json<br>TC-018235 → TD-TC-018235.step1.purchase.json, TD-TC-018235.step2.timeout-reversal.json<br>TC-018236 → TD-TC-018236.step1.purchase.json, TD-TC-018236.step2.timeout-reversal.json, TD-TC-018236.step3.timeout-reversal.json<br>TC-018238 → TD-TC-018238.step1.purchase.json, TD-TC-018238.step2.timeout-reversal.json<br>TC-018239 → TD-TC-018239.step1.purchase.json, TD-TC-018239.step2.timeout-reversal.json<br>TC-018240 → TD-TC-018240.step1.purchase.json, TD-TC-018240.step2.timeout-reversal.json, TD-TC-018240.step3.timeout-reversal.json, TD-TC-018240.step4.timeout-reversal.json<br>TC-018241 → TD-TC-018241.step1.purchase.json, TD-TC-018241.step2.reversal.json, TD-TC-018241.step3.totals.json<br>TC-018250 → TD-TC-018250.step1.purchase.json, TD-TC-018250.step2.reversal.json<br>TC-018251 → TD-TC-018251.step1.purchase.json, TD-TC-018251.step2.timeout-reversal.json<br>TC-018252 → TD-TC-018252.step1.purchase.json, TD-TC-018252.step2.timeout-reversal.json, TD-TC-018252.step3.timeout-reversal.json<br>TC-018254 → TD-TC-018254.step1.purchase.json, TD-TC-018254.step2.timeout-reversal.json<br>TC-018255 → TD-TC-018255.step1.purchase.json, TD-TC-018255.step2.timeout-reversal.json<br>TC-018256 → TD-TC-018256.step1.purchase.json, TD-TC-018256.step2.timeout-reversal.json, TD-TC-018256.step3.timeout-reversal.json, TD-TC-018256.step4.timeout-reversal.json<br>TC-018257 → TD-TC-018257.step1.purchase.json, TD-TC-018257.step2.reversal.json, TD-TC-018257.step3.totals.json<br>TC-018266 → TD-TC-018266.step1.purchase.json, TD-TC-018266.step2.reversal.json<br>TC-018267 → TD-TC-018267.step1.purchase.json, TD-TC-018267.step2.timeout-reversal.json<br>TC-018268 → TD-TC-018268.step1.purchase.json, TD-TC-018268.step2.timeout-reversal.json, TD-TC-018268.step3.timeout-reversal.json<br>TC-018270 → TD-TC-018270.step1.purchase.json, TD-TC-018270.step2.timeout-reversal.json<br>TC-018271 → TD-TC-018271.step1.purchase.json, TD-TC-018271.step2.timeout-reversal.json<br>TC-018272 → TD-TC-018272.step1.purchase.json, TD-TC-018272.step2.timeout-reversal.json, TD-TC-018272.step3.timeout-reversal.json, TD-TC-018272.step4.timeout-reversal.json<br>TC-018273 → TD-TC-018273.step1.purchase.json, TD-TC-018273.step2.reversal.json, TD-TC-018273.step3.totals.json<br>TC-018282 → TD-TC-018282.step1.purchase.json, TD-TC-018282.step2.reversal.json<br>TC-018283 → TD-TC-018283.step1.purchase.json, TD-TC-018283.step2.timeout-reversal.json<br>TC-018284 → TD-TC-018284.step1.purchase.json, TD-TC-018284.step2.timeout-reversal.json, TD-TC-018284.step3.timeout-reversal.json<br>TC-018286 → TD-TC-018286.step1.purchase.json, TD-TC-018286.step2.timeout-reversal.json<br>TC-018287 → TD-TC-018287.step1.purchase.json, TD-TC-018287.step2.timeout-reversal.json<br>TC-018288 → TD-TC-018288.step1.purchase.json, TD-TC-018288.step2.timeout-reversal.json, TD-TC-018288.step3.timeout-reversal.json, TD-TC-018288.step4.timeout-reversal.json<br>TC-018289 → TD-TC-018289.step1.purchase.json, TD-TC-018289.step2.reversal.json, TD-TC-018289.step3.totals.json<br>TC-018298 → TD-TC-018298.step1.purchase.json, TD-TC-018298.step2.reversal.json<br>TC-018299 → TD-TC-018299.step1.purchase.json, TD-TC-018299.step2.timeout-reversal.json<br>TC-018300 → TD-TC-018300.step1.purchase.json, TD-TC-018300.step2.timeout-reversal.json, TD-TC-018300.step3.timeout-reversal.json<br>TC-018302 → TD-TC-018302.step1.purchase.json, TD-TC-018302.step2.timeout-reversal.json<br>TC-018303 → TD-TC-018303.step1.purchase.json, TD-TC-018303.step2.timeout-reversal.json<br>TC-018304 → TD-TC-018304.step1.purchase.json, TD-TC-018304.step2.timeout-reversal.json, TD-TC-018304.step3.timeout-reversal.json, TD-TC-018304.step4.timeout-reversal.json<br>TC-018305 → TD-TC-018305.step1.purchase.json, TD-TC-018305.step2.reversal.json, TD-TC-018305.step3.totals.json<br>TC-018326 → TD-TC-018326.step1.auth-only.json, TD-TC-018326.step2.cancellation.json<br>TC-018328 → TD-TC-018328.step1.auth-only.json, TD-TC-018328.step2.completion.json, TD-TC-018328.step3.reversal.json<br>TC-018329 → TD-TC-018329.step1.auth-only.json, TD-TC-018329.step2.completion.json, TD-TC-018329.step3.timeout-reversal.json<br>TC-018334 → TD-TC-018334.step1.auth-only.json, TD-TC-018334.step2.cancellation.json, TD-TC-018334.step3.cancellation.json<br>TC-018335 → TD-TC-018335.step1.auth-only.json, TD-TC-018335.step2.cancellation.json, TD-TC-018335.step3.totals.json<br>TC-018366 → TD-TC-018366.step1.auth-only.json, TD-TC-018366.step2.cancellation.json<br>TC-018368 → TD-TC-018368.step1.auth-only.json, TD-TC-018368.step2.completion.json, TD-TC-018368.step3.reversal.json<br>TC-018369 → TD-TC-018369.step1.auth-only.json, TD-TC-018369.step2.completion.json, TD-TC-018369.step3.timeout-reversal.json<br>TC-018374 → TD-TC-018374.step1.auth-only.json, TD-TC-018374.step2.cancellation.json, TD-TC-018374.step3.cancellation.json<br>TC-018375 → TD-TC-018375.step1.auth-only.json, TD-TC-018375.step2.cancellation.json, TD-TC-018375.step3.totals.json<br>TC-018385 → TD-TC-018385.step1.auth-only.json, TD-TC-018385.step2.cancellation.json<br>TC-018404 → TD-TC-018404.step1.auth-only.json, TD-TC-018404.step2.cancellation.json<br>TC-018406 → TD-TC-018406.step1.auth-only.json, TD-TC-018406.step2.completion.json, TD-TC-018406.step3.reversal.json<br>TC-018407 → TD-TC-018407.step1.auth-only.json, TD-TC-018407.step2.completion.json, TD-TC-018407.step3.timeout-reversal.json<br>TC-018410 → TD-TC-018410.step1.auth-only.json, TD-TC-018410.step2.cancellation.json, TD-TC-018410.step3.cancellation.json<br>TC-018411 → TD-TC-018411.step1.auth-only.json, TD-TC-018411.step2.cancellation.json, TD-TC-018411.step3.totals.json<br>TC-018441 → TD-TC-018441.step1.auth-only.json, TD-TC-018441.step2.cancellation.json<br>TC-018443 → TD-TC-018443.step1.auth-only.json, TD-TC-018443.step2.completion.json, TD-TC-018443.step3.reversal.json<br>TC-018444 → TD-TC-018444.step1.auth-only.json, TD-TC-018444.step2.completion.json, TD-TC-018444.step3.timeout-reversal.json<br>TC-018447 → TD-TC-018447.step1.auth-only.json, TD-TC-018447.step2.cancellation.json, TD-TC-018447.step3.cancellation.json<br>TC-018448 → TD-TC-018448.step1.auth-only.json, TD-TC-018448.step2.cancellation.json, TD-TC-018448.step3.totals.json<br>TC-018474 → TD-TC-018474.step1.auth-only.json, TD-TC-018474.step2.cancellation.json<br>TC-018476 → TD-TC-018476.step1.auth-only.json, TD-TC-018476.step2.completion.json, TD-TC-018476.step3.reversal.json<br>TC-018477 → TD-TC-018477.step1.auth-only.json, TD-TC-018477.step2.completion.json, TD-TC-018477.step3.timeout-reversal.json<br>TC-018480 → TD-TC-018480.step1.auth-only.json, TD-TC-018480.step2.cancellation.json, TD-TC-018480.step3.cancellation.json<br>TC-018481 → TD-TC-018481.step1.auth-only.json, TD-TC-018481.step2.cancellation.json, TD-TC-018481.step3.totals.json<br>TC-018507 → TD-TC-018507.step1.auth-only.json, TD-TC-018507.step2.cancellation.json<br>TC-018509 → TD-TC-018509.step1.auth-only.json, TD-TC-018509.step2.completion.json, TD-TC-018509.step3.reversal.json<br>TC-018510 → TD-TC-018510.step1.auth-only.json, TD-TC-018510.step2.completion.json, TD-TC-018510.step3.timeout-reversal.json<br>TC-018513 → TD-TC-018513.step1.auth-only.json, TD-TC-018513.step2.cancellation.json, TD-TC-018513.step3.cancellation.json<br>TC-018514 → TD-TC-018514.step1.auth-only.json, TD-TC-018514.step2.cancellation.json, TD-TC-018514.step3.totals.json<br>TC-018539 → TD-TC-018539.step1.auth-only.json, TD-TC-018539.step2.cancellation.json<br>TC-018541 → TD-TC-018541.step1.auth-only.json, TD-TC-018541.step2.completion.json, TD-TC-018541.step3.reversal.json<br>TC-018542 → TD-TC-018542.step1.auth-only.json, TD-TC-018542.step2.completion.json, TD-TC-018542.step3.timeout-reversal.json<br>TC-018545 → TD-TC-018545.step1.auth-only.json, TD-TC-018545.step2.cancellation.json, TD-TC-018545.step3.cancellation.json<br>TC-018546 → TD-TC-018546.step1.auth-only.json, TD-TC-018546.step2.cancellation.json, TD-TC-018546.step3.totals.json<br>TC-018573 → TD-TC-018573.step1.auth-only.json, TD-TC-018573.step2.cancellation.json<br>TC-018575 → TD-TC-018575.step1.auth-only.json, TD-TC-018575.step2.completion.json, TD-TC-018575.step3.reversal.json<br>TC-018576 → TD-TC-018576.step1.auth-only.json, TD-TC-018576.step2.completion.json, TD-TC-018576.step3.timeout-reversal.json<br>TC-018579 → TD-TC-018579.step1.auth-only.json, TD-TC-018579.step2.cancellation.json, TD-TC-018579.step3.cancellation.json<br>TC-018580 → TD-TC-018580.step1.auth-only.json, TD-TC-018580.step2.cancellation.json, TD-TC-018580.step3.totals.json<br>TC-018589 → TD-TC-018589.json<br>TC-018590 → TD-TC-018590.step1.return.json, TD-TC-018590.step2.totals.json<br>TC-018591 → TD-TC-018591.json<br>TC-018593 → TD-TC-018593.json<br>TC-018594 → TD-TC-018594.step1.return.json, TD-TC-018594.step2.totals.json<br>TC-018595 → TD-TC-018595.json<br>TC-018597 → TD-TC-018597.json<br>TC-018598 → TD-TC-018598.step1.return.json, TD-TC-018598.step2.totals.json<br>TC-018600 → TD-TC-018600.json<br>TC-018601 → TD-TC-018601.step1.return.json, TD-TC-018601.step2.totals.json<br>TC-018603 → TD-TC-018603.json<br>TC-018604 → TD-TC-018604.step1.return.json, TD-TC-018604.step2.totals.json<br>TC-018606 → TD-TC-018606.json<br>TC-018607 → TD-TC-018607.step1.return.json, TD-TC-018607.step2.totals.json<br>TC-018609 → TD-TC-018609.json<br>TC-018610 → TD-TC-018610.step1.return.json, TD-TC-018610.step2.totals.json<br>TC-018612 → TD-TC-018612.json<br>TC-018613 → TD-TC-018613.step1.return.json, TD-TC-018613.step2.totals.json<br>TC-018615 → TD-TC-018615.json<br>TC-018616 → TD-TC-018616.step1.balance-inquiry.json, TD-TC-018616.step2.totals.json<br>TC-018617 → TD-TC-018617.json<br>TC-018619 → TD-TC-018619.json<br>TC-018620 → TD-TC-018620.step1.balance-inquiry.json, TD-TC-018620.step2.totals.json<br>TC-018621 → TD-TC-018621.json<br>TC-018623 → TD-TC-018623.json<br>TC-018624 → TD-TC-018624.step1.balance-inquiry.json, TD-TC-018624.step2.totals.json<br>TC-018626 → TD-TC-018626.json<br>TC-018627 → TD-TC-018627.step1.balance-inquiry.json, TD-TC-018627.step2.totals.json<br>TC-018629 → TD-TC-018629.json<br>TC-018630 → TD-TC-018630.step1.balance-inquiry.json, TD-TC-018630.step2.totals.json<br>TC-018632 → TD-TC-018632.json<br>TC-018633 → TD-TC-018633.step1.balance-inquiry.json, TD-TC-018633.step2.totals.json<br>TC-018635 → TD-TC-018635.json<br>TC-018636 → TD-TC-018636.step1.balance-inquiry.json, TD-TC-018636.step2.totals.json<br>TC-018638 → TD-TC-018638.json<br>TC-018639 → TD-TC-018639.step1.balance-inquiry.json, TD-TC-018639.step2.totals.json<br>TC-018641 → TD-TC-018641.json<br>TC-018642 → TD-TC-018642.step1.account-verification.json, TD-TC-018642.step2.totals.json<br>TC-018646 → TD-TC-018646.json<br>TC-018647 → TD-TC-018647.step1.account-verification.json, TD-TC-018647.step2.totals.json<br>TC-018649 → TD-TC-018649.json<br>TC-018650 → TD-TC-018650.step1.account-verification.json, TD-TC-018650.step2.totals.json<br>TC-018652 → TD-TC-018652.json<br>TC-018653 → TD-TC-018653.step1.account-verification.json, TD-TC-018653.step2.totals.json<br>TC-018655 → TD-TC-018655.json<br>TC-018656 → TD-TC-018656.step1.account-verification.json, TD-TC-018656.step2.totals.json<br>TC-018658 → TD-TC-018658.json<br>TC-018659 → TD-TC-018659.step1.account-verification.json, TD-TC-018659.step2.totals.json<br>TC-018661 → TD-TC-018661.json<br>TC-018662 → TD-TC-018662.step1.sv-activation.json, TD-TC-018662.step2.totals.json<br>TC-018666 → TD-TC-018666.json<br>TC-018667 → TD-TC-018667.step1.sv-activation.json, TD-TC-018667.step2.totals.json<br>TC-018669 → TD-TC-018669.json<br>TC-018670 → TD-TC-018670.step1.sv-activation.json, TD-TC-018670.step2.totals.json<br>TC-018672 → TD-TC-018672.json<br>TC-018673 → TD-TC-018673.step1.sv-activation.json, TD-TC-018673.step2.totals.json<br>TC-018675 → TD-TC-018675.json<br>TC-018676 → TD-TC-018676.step1.sv-activation.json, TD-TC-018676.step2.totals.json<br>TC-018678 → TD-TC-018678.json<br>TC-018679 → TD-TC-018679.step1.sv-activation.json, TD-TC-018679.step2.totals.json<br>TC-018681 → TD-TC-018681.json<br>TC-018682 → TD-TC-018682.step1.sv-deactivation.json, TD-TC-018682.step2.totals.json<br>TC-018686 → TD-TC-018686.json<br>TC-018687 → TD-TC-018687.step1.sv-deactivation.json, TD-TC-018687.step2.totals.json<br>TC-018689 → TD-TC-018689.json<br>TC-018690 → TD-TC-018690.step1.sv-deactivation.json, TD-TC-018690.step2.totals.json<br>TC-018692 → TD-TC-018692.json<br>TC-018693 → TD-TC-018693.step1.sv-deactivation.json, TD-TC-018693.step2.totals.json<br>TC-018695 → TD-TC-018695.json<br>TC-018696 → TD-TC-018696.step1.sv-deactivation.json, TD-TC-018696.step2.totals.json<br>TC-018698 → TD-TC-018698.json<br>TC-018699 → TD-TC-018699.step1.sv-deactivation.json, TD-TC-018699.step2.totals.json<br>TC-018701 → TD-TC-018701.json<br>TC-018702 → TD-TC-018702.step1.sv-balance-merge.json, TD-TC-018702.step2.totals.json<br>TC-018706 → TD-TC-018706.json<br>TC-018707 → TD-TC-018707.step1.sv-balance-merge.json, TD-TC-018707.step2.totals.json<br>TC-018709 → TD-TC-018709.json<br>TC-018710 → TD-TC-018710.step1.sv-balance-merge.json, TD-TC-018710.step2.totals.json<br>TC-018712 → TD-TC-018712.json<br>TC-018713 → TD-TC-018713.step1.sv-balance-merge.json, TD-TC-018713.step2.totals.json<br>TC-018715 → TD-TC-018715.json<br>TC-018716 → TD-TC-018716.step1.sv-balance-merge.json, TD-TC-018716.step2.totals.json<br>TC-018718 → TD-TC-018718.json<br>TC-018719 → TD-TC-018719.step1.sv-balance-merge.json, TD-TC-018719.step2.totals.json<br>TC-018721 → TD-TC-018721.json<br>TC-018722 → TD-TC-018722.step1.sv-replace-card.json, TD-TC-018722.step2.totals.json<br>TC-018726 → TD-TC-018726.json<br>TC-018727 → TD-TC-018727.step1.sv-replace-card.json, TD-TC-018727.step2.totals.json<br>TC-018729 → TD-TC-018729.json<br>TC-018730 → TD-TC-018730.step1.sv-replace-card.json, TD-TC-018730.step2.totals.json<br>TC-018732 → TD-TC-018732.json<br>TC-018733 → TD-TC-018733.step1.sv-replace-card.json, TD-TC-018733.step2.totals.json<br>TC-018735 → TD-TC-018735.json<br>TC-018736 → TD-TC-018736.step1.sv-replace-card.json, TD-TC-018736.step2.totals.json<br>TC-018738 → TD-TC-018738.json<br>TC-018739 → TD-TC-018739.step1.sv-replace-card.json, TD-TC-018739.step2.totals.json<br>TC-018741 → TD-TC-018741.json<br>TC-018742 → TD-TC-018742.step1.sv-recharge.json, TD-TC-018742.step2.totals.json<br>TC-018746 → TD-TC-018746.json<br>TC-018747 → TD-TC-018747.step1.sv-recharge.json, TD-TC-018747.step2.totals.json<br>TC-018749 → TD-TC-018749.json<br>TC-018750 → TD-TC-018750.step1.sv-recharge.json, TD-TC-018750.step2.totals.json<br>TC-018752 → TD-TC-018752.json<br>TC-018753 → TD-TC-018753.step1.sv-recharge.json, TD-TC-018753.step2.totals.json<br>TC-018755 → TD-TC-018755.json<br>TC-018756 → TD-TC-018756.step1.sv-recharge.json, TD-TC-018756.step2.totals.json<br>TC-018758 → TD-TC-018758.json<br>TC-018759 → TD-TC-018759.step1.sv-recharge.json, TD-TC-018759.step2.totals.json<br>TC-018776 → TD-TC-018776.step1.purchase.json, TD-TC-018776.step2.reversal.json, TD-TC-018776.step3.reversal.json<br>TC-018778 → TD-TC-018778.step1.purchase.json, TD-TC-018778.step2.reversal.json, TD-TC-018778.step3.reversal.json<br>TC-018780 → TD-TC-018780.step1.purchase.json, TD-TC-018780.step2.reversal.json, TD-TC-018780.step3.reversal.json<br>TC-018782 → TD-TC-018782.step1.purchase.json, TD-TC-018782.step2.reversal.json, TD-TC-018782.step3.reversal.json<br>TC-018784 → TD-TC-018784.step1.purchase.json, TD-TC-018784.step2.reversal.json, TD-TC-018784.step3.reversal.json<br>TC-018786 → TD-TC-018786.step1.purchase.json, TD-TC-018786.step2.reversal.json, TD-TC-018786.step3.reversal.json<br>TC-018788 → TD-TC-018788.step1.purchase.json, TD-TC-018788.step2.reversal.json, TD-TC-018788.step3.reversal.json<br>TC-018805 → TD-TC-018805.json<br>TC-018806 → TD-TC-018806.json<br>TC-018807 → TD-TC-018807.json<br>TC-018808 → TD-TC-018808.json<br>TC-018809 → TD-TC-018809.json<br>TC-018810 → TD-TC-018810.json<br>TC-018811 → TD-TC-018811.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** an explicit expected Response Code for the reversal step<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018190** (BR17_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-018190.step1.purchase.json`, `TD-TC-018190.step2.reversal.json`, `TD-TC-018190.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-018190.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`28092013224373987610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181901`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-018190.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5565098374252963`**<br>• **Card Discretionary Block Data** = **`2809`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181901`**<br>• **Approval Number** = **`9HM89F`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-018190.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`G2F09JV4`**<br>• **Software Version** = **`6RTI8DPY`**<br>• **Firmware Version** = **`244VHX1O`**<br>• **Sequence Number** = **`181902`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction. ❌<br>• **Actual** = `step 2 expected_response` = `null` ❌<br>• **Expected** = State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** an explicit expected Response Code for the reversal step<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 14](<../../../../30_11_11_full_run/incomm_stored_value/test_cases/test_cases.jsonl#L14>)) → `step 2 expected_response`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-018309 → TD-TC-018309.json<br>TC-018315 → TD-TC-018315.json<br>TC-018316 → TD-TC-018316.json<br>TC-018324 → TD-TC-018324.json<br>TC-018348 → TD-TC-018348.json<br>TC-018354 → TD-TC-018354.json<br>TC-018355 → TD-TC-018355.json<br>TC-018363 → TD-TC-018363.json<br>TC-018387 → TD-TC-018387.json<br>TC-018394 → TD-TC-018394.json<br>TC-018402 → TD-TC-018402.json<br>TC-018424 → TD-TC-018424.json<br>TC-018431 → TD-TC-018431.json<br>TC-018439 → TD-TC-018439.json<br>TC-018457 → TD-TC-018457.json<br>TC-018464 → TD-TC-018464.json<br>TC-018472 → TD-TC-018472.json<br>TC-018490 → TD-TC-018490.json<br>TC-018497 → TD-TC-018497.json<br>TC-018505 → TD-TC-018505.json<br>TC-018523 → TD-TC-018523.json<br>TC-018530 → TD-TC-018530.json<br>TC-018538 → TD-TC-018538.json<br>TC-018556 → TD-TC-018556.json<br>TC-018563 → TD-TC-018563.json<br>TC-018571 → TD-TC-018571.json<br>TC-018819 → TD-TC-018819.json<br>TC-018820 → TD-TC-018820.json<br>TC-018821 → TD-TC-018821.json<br>TC-018822 → TD-TC-018822.json<br>TC-018823 → TD-TC-018823.json<br>TC-018825 → TD-TC-018825.json<br>TC-018826 → TD-TC-018826.json<br>TC-018827 → TD-TC-018827.json<br>TC-018830 → TD-TC-018830.json<br>TC-018831 → TD-TC-018831.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018309** (BR17_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-018309.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5560993276171094`**<br>• **Card Discretionary Block Data** = **`30082010687696706510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`183091`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/incomm_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-018829 → TD-TC-018829.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018829** (BR17_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-018829.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533314281176727`**<br>• **Card Discretionary Block Data** = **`29122015765745445110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`188291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 553](<../../../../30_11_11_full_run/incomm_stored_value/test_cases/test_cases.jsonl#L553>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-018276`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A3 (30-11): opened TD-TC-018276.json; the rule governs data returned in the response (K-table), which a request-only test data set cannot certify.<br><br>**Action:** Table 039 only when request had I-049/26<br><br>**Recorded review:** `a62d496d`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018276** (BR17_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018276.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request T049=021C (sub-table 02 only, no I-049/26); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A3 (30-11): opened TD-TC-018276.json; the rule governs data returned in the response (K-table), which a request-only test data set cannot certify. ⚠️<br><br>**Step 4: Action.** Table 039 only when request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-018276`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A4 (30-11): opened TD-TC-018276.json; response-side rule (K-table) that cannot be certified from the request files.<br><br>**Action:** Table 045 only if I-049/27 = Y<br><br>**Recorded review:** `42629cae`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018276** (BR17_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018276.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request T049=021C (no I-049/27); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD-TC-018276.json; response-side rule (K-table) that cannot be certified from the request files. ⚠️<br><br>**Step 4: Action.** Table 045 only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-018276`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-018276.json; ELEM-A-RULE-036 gives MMYY for keyed cards and 10.1.8.2 gives YYMM storage format, neither names stored credentials, so BUYPASS must confirm.<br><br>**Action:** MMYY (keyed) or YYMM (stored card data) - not stated for entry mode 10<br><br>**Recorded review:** `2b20d1f4`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018276** (BR17_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018276.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (Table 005 entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0131 (MMYY)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-018276.json; ELEM-A-RULE-036 gives MMYY for keyed cards and 10.1.8.2 gives YYMM storage format, neither names stored credentials, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** MMYY (keyed) or YYMM (stored card data) - not stated for entry mode 10

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-018322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened both TD files of TC-018322; step 2 is a Purchase/Capture with Approval Number and no Segment 130, and the spec does not decide EMV data on completions.<br><br>**Action:** not stated: ATL105 exempts only reversals from EMV data<br><br>**Recorded review:** `3d0163c9`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018322** (BR17_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018322.step1.auth-only.json`, `TD-TC-018322.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `Segment 130 absent on the completion of an EMV authorization` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both TD files of TC-018322; step 2 is a Purchase/Capture with Approval Number and no Segment 130, and the spec does not decide EMV data on completions. ⚠️<br><br>**Step 4: Action.** not stated: ATL105 exempts only reversals from EMV data

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-018336`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened TD-TC-018336 steps; CODE-RULE-053 only says cancellations subtract from AO, it does not decide completed authorizations.<br><br>**Action:** not stated whether a completed authorization stays in the AO bucket<br><br>**Recorded review:** `2bd7295c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018336** (BR17_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-018336.step1.auth-only.json`, `TD-TC-018336.step2.completion.json`, `TD-TC-018336.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Totals Request → Segment 105 card buckets`<br><br>**Step 2: What the test data sends / setup.** `only bucket 'CC  ' sent after Authorization Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-018336 steps; CODE-RULE-053 only says cancellations subtract from AO, it does not decide completed authorizations. ⚠️<br><br>**Step 4: Action.** not stated whether a completed authorization stays in the AO bucket

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-018590`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened both TD files of TC-018590; CODE-RULE-052 makes the return +count/-amount but the representation of a negative net is not stated.<br><br>**Action:** net amount -1500; ATL105 defines no sign for the unsigned totals amount<br><br>**Recorded review:** `62380ea3`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018590** (BR17_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-018590.step1.return.json`, `TD-TC-018590.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Totals Request → Segment 105 Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after a Merchandise Return of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened both TD files of TC-018590; CODE-RULE-052 makes the return +count/-amount but the representation of a negative net is not stated. ⚠️<br><br>**Step 4: Action.** net amount -1500; ATL105 defines no sign for the unsigned totals amount

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-018181 → TD-TC-018181.step1.purchase.json, TD-TC-018181.step2.timeout-reversal.json<br>TC-018196 → TD-TC-018196.step1.purchase.json, TD-TC-018196.step2.reversal.json<br>TC-018198 → TD-TC-018198.step1.purchase.json, TD-TC-018198.step2.timeout-reversal.json<br>TC-018214 → TD-TC-018214.step1.purchase.json, TD-TC-018214.step2.reversal.json<br>TC-018216 → TD-TC-018216.step1.purchase.json, TD-TC-018216.step2.timeout-reversal.json<br>TC-018230 → TD-TC-018230.step1.purchase.json, TD-TC-018230.step2.reversal.json<br>TC-018232 → TD-TC-018232.step1.purchase.json, TD-TC-018232.step2.timeout-reversal.json<br>TC-018246 → TD-TC-018246.step1.purchase.json, TD-TC-018246.step2.reversal.json<br>TC-018248 → TD-TC-018248.step1.purchase.json, TD-TC-018248.step2.timeout-reversal.json<br>TC-018262 → TD-TC-018262.step1.purchase.json, TD-TC-018262.step2.reversal.json<br>TC-018264 → TD-TC-018264.step1.purchase.json, TD-TC-018264.step2.timeout-reversal.json<br>TC-018278 → TD-TC-018278.step1.purchase.json, TD-TC-018278.step2.reversal.json<br>TC-018280 → TD-TC-018280.step1.purchase.json, TD-TC-018280.step2.timeout-reversal.json<br>TC-018294 → TD-TC-018294.step1.purchase.json, TD-TC-018294.step2.reversal.json<br>TC-018296 → TD-TC-018296.step1.purchase.json, TD-TC-018296.step2.timeout-reversal.json<br>TC-018321 → TD-TC-018321.step1.auth-only.json, TD-TC-018321.step2.cancellation.json<br>TC-018323 → TD-TC-018323.step1.auth-only.json, TD-TC-018323.step2.completion.json<br>TC-018360 → TD-TC-018360.step1.auth-only.json, TD-TC-018360.step2.cancellation.json<br>TC-018362 → TD-TC-018362.step1.auth-only.json, TD-TC-018362.step2.completion.json<br>TC-018399 → TD-TC-018399.step1.auth-only.json, TD-TC-018399.step2.cancellation.json<br>TC-018401 → TD-TC-018401.step1.auth-only.json, TD-TC-018401.step2.completion.json<br>TC-018436 → TD-TC-018436.step1.auth-only.json, TD-TC-018436.step2.cancellation.json<br>TC-018438 → TD-TC-018438.step1.auth-only.json, TD-TC-018438.step2.completion.json<br>TC-018469 → TD-TC-018469.step1.auth-only.json, TD-TC-018469.step2.cancellation.json<br>TC-018471 → TD-TC-018471.step1.auth-only.json, TD-TC-018471.step2.completion.json<br>TC-018502 → TD-TC-018502.step1.auth-only.json, TD-TC-018502.step2.cancellation.json<br>TC-018504 → TD-TC-018504.step1.auth-only.json, TD-TC-018504.step2.completion.json<br>TC-018535 → TD-TC-018535.step1.auth-only.json, TD-TC-018535.step2.cancellation.json<br>TC-018537 → TD-TC-018537.step1.auth-only.json, TD-TC-018537.step2.completion.json<br>TC-018568 → TD-TC-018568.step1.auth-only.json, TD-TC-018568.step2.cancellation.json<br>TC-018570 → TD-TC-018570.step1.auth-only.json, TD-TC-018570.step2.completion.json<br>TC-018821 → TD-TC-018821.json<br>TC-018828 → TD-TC-018828.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018181** (BR17_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-018181.step1.purchase.json`, `TD-TC-018181.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-018181.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-018178`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-018178 steps and ATL105 Appendix E (financial prompt codes list '078 Phone Stored value', Appendix C authorizer 16 InComm Stored value/Phone/Gift); 078 is a valid card type for an InComm stored value BR, the 'not 020 Credit' reason is a brand mix-up.<br><br>**Conclusion:** validator wants Card Type 020 (Credit)<br><br>**Recorded review:** `af0b1a88`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018178** (BR17_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-018178.step1.purchase.json`, `TD-TC-018178.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0078 / 8078 (Card Type 078)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-018178 steps and ATL105 Appendix E (financial prompt codes list '078 Phone Stored value', Appendix C authorizer 16 InComm Stored value/Phone/Gift); 078 is a valid card type for an InComm stored value BR, the 'not 020 Credit' reason is a brand mix-up.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wants Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-018423`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-018423.json and ATL105 section 10.7.3 (SVC supported transaction types: Purchase/Capture, Reversal, Auth Only... no Mail/Phone Reversal; InComm adds only Account Verification); the validator applied the credit card list, so the premise is grounded in ATL105.<br><br>**Conclusion:** validator: Mail/Phone Reversal is supported (cites 10.1.2 credit card list)<br><br>**Recorded review:** `e5174bff`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018423** (BR17_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 InComm Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-018423.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective (Mail/Phone Reversal not supported)`<br><br>**Step 2: What the test data sends / setup.** `Prompt Code C078, Mail/Phone Reversal on an InComm stored value card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-018423.json and ATL105 section 10.7.3 (SVC supported transaction types: Purchase/Capture, Reversal, Auth Only... no Mail/Phone Reversal; InComm adds only Account Verification); the validator applied the credit card list, so the premise is grounded in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: Mail/Phone Reversal is supported (cites 10.1.2 credit card list)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-018177`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-018177.json and Appendix E (Card Types used in financial prompt codes include '078 Phone Stored value'); for the InComm stored value BR 0078 is a valid Prompt Code, the Credit expectation is wrong.<br><br>**Conclusion:** validator wants Card Type 020 (Credit)<br><br>**Recorded review:** `9866b92d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/incomm_stored_value/InComm_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018177** (BR17_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-018177.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0078` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-018177.json and Appendix E (Card Types used in financial prompt codes include '078 Phone Stored value'); for the InComm stored value BR 0078 is a valid Prompt Code, the Credit expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wants Card Type 020 (Credit)

</td>
</tr>
</tbody>
</table>
