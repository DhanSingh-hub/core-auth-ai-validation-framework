# Run Set 30-11-2026: Defect Sheet (HRS Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/hrs_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/hrs_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-3248f7a71f`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `hrs_stored_value:main:20261130-222324-cbec82` (status `finalized`)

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

**Main:** [HRS_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [HRS_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md>)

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

14-27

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

28-29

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (13 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

28-29

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 8 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `hrs_stored_value@20261130-222324-cbec82`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-034178 → TD-TC-034178.step1.purchase.json, TD-TC-034178.step2.reversal.json<br>TC-034179 → TD-TC-034179.step1.purchase.json, TD-TC-034179.step2.reversal.json<br>TC-034180 → TD-TC-034180.step1.purchase.json, TD-TC-034180.step2.timeout-reversal.json<br>TC-034181 → TD-TC-034181.step1.purchase.json, TD-TC-034181.step2.timeout-reversal.json<br>TC-034183 → TD-TC-034183.step1.purchase.json, TD-TC-034183.step2.reversal.json<br>TC-034184 → TD-TC-034184.step1.purchase.json, TD-TC-034184.step2.timeout-reversal.json<br>TC-034185 → TD-TC-034185.step1.purchase.json, TD-TC-034185.step2.timeout-reversal.json, TD-TC-034185.step3.timeout-reversal.json<br>TC-034186 → TD-TC-034186.step1.purchase.json, TD-TC-034186.step2.timeout-reversal.json<br>TC-034187 → TD-TC-034187.step1.purchase.json, TD-TC-034187.step2.timeout-reversal.json<br>TC-034188 → TD-TC-034188.step1.purchase.json, TD-TC-034188.step2.timeout-reversal.json<br>TC-034189 → TD-TC-034189.step1.purchase.json, TD-TC-034189.step2.timeout-reversal.json, TD-TC-034189.step3.timeout-reversal.json, TD-TC-034189.step4.timeout-reversal.json<br>TC-034190 → TD-TC-034190.step1.purchase.json, TD-TC-034190.step2.reversal.json, TD-TC-034190.step3.totals.json<br>TC-034194 → TD-TC-034194.step1.purchase.json, TD-TC-034194.step2.reversal.json<br>TC-034195 → TD-TC-034195.step1.purchase.json, TD-TC-034195.step2.reversal.json<br>TC-034196 → TD-TC-034196.step1.purchase.json, TD-TC-034196.step2.timeout-reversal.json<br>TC-034197 → TD-TC-034197.step1.purchase.json, TD-TC-034197.step2.timeout-reversal.json<br>TC-034199 → TD-TC-034199.step1.purchase.json, TD-TC-034199.step2.reversal.json<br>TC-034200 → TD-TC-034200.step1.purchase.json, TD-TC-034200.step2.timeout-reversal.json<br>TC-034201 → TD-TC-034201.step1.purchase.json, TD-TC-034201.step2.timeout-reversal.json, TD-TC-034201.step3.timeout-reversal.json<br>TC-034202 → TD-TC-034202.step1.purchase.json, TD-TC-034202.step2.timeout-reversal.json<br>TC-034203 → TD-TC-034203.step1.purchase.json, TD-TC-034203.step2.timeout-reversal.json<br>TC-034204 → TD-TC-034204.step1.purchase.json, TD-TC-034204.step2.timeout-reversal.json<br>TC-034205 → TD-TC-034205.step1.purchase.json, TD-TC-034205.step2.timeout-reversal.json, TD-TC-034205.step3.timeout-reversal.json, TD-TC-034205.step4.timeout-reversal.json<br>TC-034206 → TD-TC-034206.step1.purchase.json, TD-TC-034206.step2.reversal.json, TD-TC-034206.step3.totals.json<br>TC-034210 → TD-TC-034210.step1.purchase.json, TD-TC-034210.step2.reversal.json<br>TC-034211 → TD-TC-034211.step1.purchase.json, TD-TC-034211.step2.reversal.json<br>TC-034212 → TD-TC-034212.step1.purchase.json, TD-TC-034212.step2.timeout-reversal.json<br>TC-034213 → TD-TC-034213.step1.purchase.json, TD-TC-034213.step2.timeout-reversal.json<br>TC-034215 → TD-TC-034215.step1.purchase.json, TD-TC-034215.step2.reversal.json<br>TC-034216 → TD-TC-034216.step1.purchase.json, TD-TC-034216.step2.timeout-reversal.json<br>TC-034217 → TD-TC-034217.step1.purchase.json, TD-TC-034217.step2.timeout-reversal.json, TD-TC-034217.step3.timeout-reversal.json<br>TC-034218 → TD-TC-034218.step1.purchase.json, TD-TC-034218.step2.timeout-reversal.json<br>TC-034219 → TD-TC-034219.step1.purchase.json, TD-TC-034219.step2.timeout-reversal.json<br>TC-034220 → TD-TC-034220.step1.purchase.json, TD-TC-034220.step2.timeout-reversal.json<br>TC-034221 → TD-TC-034221.step1.purchase.json, TD-TC-034221.step2.timeout-reversal.json, TD-TC-034221.step3.timeout-reversal.json, TD-TC-034221.step4.timeout-reversal.json<br>TC-034222 → TD-TC-034222.step1.purchase.json, TD-TC-034222.step2.reversal.json, TD-TC-034222.step3.totals.json<br>TC-034402 → TD-TC-034402.step1.auth-only.json, TD-TC-034402.step2.cancellation.json<br>TC-034403 → TD-TC-034403.step1.auth-only.json, TD-TC-034403.step2.cancellation.json<br>TC-034408 → TD-TC-034408.step1.auth-only.json, TD-TC-034408.step2.cancellation.json<br>TC-034410 → TD-TC-034410.step1.auth-only.json, TD-TC-034410.step2.completion.json, TD-TC-034410.step3.reversal.json<br>TC-034411 → TD-TC-034411.step1.auth-only.json, TD-TC-034411.step2.completion.json, TD-TC-034411.step3.timeout-reversal.json<br>TC-034414 → TD-TC-034414.step1.auth-only.json, TD-TC-034414.step2.cancellation.json, TD-TC-034414.step3.cancellation.json<br>TC-034415 → TD-TC-034415.step1.auth-only.json, TD-TC-034415.step2.cancellation.json, TD-TC-034415.step3.totals.json<br>TC-034435 → TD-TC-034435.step1.auth-only.json, TD-TC-034435.step2.cancellation.json<br>TC-034436 → TD-TC-034436.step1.auth-only.json, TD-TC-034436.step2.cancellation.json<br>TC-034441 → TD-TC-034441.step1.auth-only.json, TD-TC-034441.step2.cancellation.json<br>TC-034443 → TD-TC-034443.step1.auth-only.json, TD-TC-034443.step2.completion.json, TD-TC-034443.step3.reversal.json<br>TC-034444 → TD-TC-034444.step1.auth-only.json, TD-TC-034444.step2.completion.json, TD-TC-034444.step3.timeout-reversal.json<br>TC-034447 → TD-TC-034447.step1.auth-only.json, TD-TC-034447.step2.cancellation.json, TD-TC-034447.step3.cancellation.json<br>TC-034448 → TD-TC-034448.step1.auth-only.json, TD-TC-034448.step2.cancellation.json, TD-TC-034448.step3.totals.json<br>TC-034468 → TD-TC-034468.step1.auth-only.json, TD-TC-034468.step2.cancellation.json<br>TC-034469 → TD-TC-034469.step1.auth-only.json, TD-TC-034469.step2.cancellation.json<br>TC-034473 → TD-TC-034473.step1.auth-only.json, TD-TC-034473.step2.cancellation.json<br>TC-034475 → TD-TC-034475.step1.auth-only.json, TD-TC-034475.step2.completion.json, TD-TC-034475.step3.reversal.json<br>TC-034476 → TD-TC-034476.step1.auth-only.json, TD-TC-034476.step2.completion.json, TD-TC-034476.step3.timeout-reversal.json<br>TC-034479 → TD-TC-034479.step1.auth-only.json, TD-TC-034479.step2.cancellation.json, TD-TC-034479.step3.cancellation.json<br>TC-034480 → TD-TC-034480.step1.auth-only.json, TD-TC-034480.step2.cancellation.json, TD-TC-034480.step3.totals.json<br>TC-034698 → TD-TC-034698.step1.purchase.json, TD-TC-034698.step2.reversal.json, TD-TC-034698.step3.reversal.json<br>TC-034700 → TD-TC-034700.step1.purchase.json, TD-TC-034700.step2.reversal.json, TD-TC-034700.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-034178.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0732' (July 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3207'; the file repeats '0732', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3207 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034178** (BR56_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-034178.step1.purchase.json`, `TD-TC-034178.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034178.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569913389091980`**<br>• **Card Discretionary Block Data** = **`0732`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341781`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-034178.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5569913389091980`**<br>• **Card Discretionary Block Data** = **`0732`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`V01RSY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-034178.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0732' (July 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3207'; the file repeats '0732', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0732` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3207` - the expiry as YYMM (the original's MMYY `0732` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3207 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-034178.step2.reversal.json line 15](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034178.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-034123 → TD-TC-034123.step1.purchase.json, TD-TC-034123.step2.reversal.json, TD-TC-034123.step3.totals.json<br>TC-034124 → TD-TC-034124.step1.purchase.json, TD-TC-034124.step2.totals.json<br>TC-034140 → TD-TC-034140.step1.purchase.json, TD-TC-034140.step2.reversal.json, TD-TC-034140.step3.totals.json<br>TC-034141 → TD-TC-034141.step1.purchase.json, TD-TC-034141.step2.totals.json<br>TC-034158 → TD-TC-034158.step1.purchase.json, TD-TC-034158.step2.reversal.json, TD-TC-034158.step3.totals.json<br>TC-034159 → TD-TC-034159.step1.purchase.json, TD-TC-034159.step2.totals.json<br>TC-034174 → TD-TC-034174.step1.purchase.json, TD-TC-034174.step2.reversal.json, TD-TC-034174.step3.totals.json<br>TC-034175 → TD-TC-034175.step1.purchase.json, TD-TC-034175.step2.totals.json<br>TC-034190 → TD-TC-034190.step1.purchase.json, TD-TC-034190.step2.reversal.json, TD-TC-034190.step3.totals.json<br>TC-034191 → TD-TC-034191.step1.purchase.json, TD-TC-034191.step2.totals.json<br>TC-034206 → TD-TC-034206.step1.purchase.json, TD-TC-034206.step2.reversal.json, TD-TC-034206.step3.totals.json<br>TC-034207 → TD-TC-034207.step1.purchase.json, TD-TC-034207.step2.totals.json<br>TC-034222 → TD-TC-034222.step1.purchase.json, TD-TC-034222.step2.reversal.json, TD-TC-034222.step3.totals.json<br>TC-034223 → TD-TC-034223.step1.purchase.json, TD-TC-034223.step2.totals.json<br>TC-034238 → TD-TC-034238.step1.purchase.json, TD-TC-034238.step2.reversal.json, TD-TC-034238.step3.totals.json<br>TC-034239 → TD-TC-034239.step1.purchase.json, TD-TC-034239.step2.totals.json<br>TC-034269 → TD-TC-034269.step1.auth-only.json, TD-TC-034269.step2.completion.json, TD-TC-034269.step3.totals.json<br>TC-034270 → TD-TC-034270.step1.auth-only.json, TD-TC-034270.step2.totals.json<br>TC-034309 → TD-TC-034309.step1.auth-only.json, TD-TC-034309.step2.completion.json, TD-TC-034309.step3.totals.json<br>TC-034310 → TD-TC-034310.step1.auth-only.json, TD-TC-034310.step2.totals.json<br>TC-034345 → TD-TC-034345.step1.auth-only.json, TD-TC-034345.step2.completion.json, TD-TC-034345.step3.totals.json<br>TC-034346 → TD-TC-034346.step1.auth-only.json, TD-TC-034346.step2.totals.json<br>TC-034383 → TD-TC-034383.step1.auth-only.json, TD-TC-034383.step2.completion.json, TD-TC-034383.step3.totals.json<br>TC-034384 → TD-TC-034384.step1.auth-only.json, TD-TC-034384.step2.totals.json<br>TC-034416 → TD-TC-034416.step1.auth-only.json, TD-TC-034416.step2.completion.json, TD-TC-034416.step3.totals.json<br>TC-034417 → TD-TC-034417.step1.auth-only.json, TD-TC-034417.step2.totals.json<br>TC-034449 → TD-TC-034449.step1.auth-only.json, TD-TC-034449.step2.completion.json, TD-TC-034449.step3.totals.json<br>TC-034450 → TD-TC-034450.step1.auth-only.json, TD-TC-034450.step2.totals.json<br>TC-034481 → TD-TC-034481.step1.auth-only.json, TD-TC-034481.step2.completion.json, TD-TC-034481.step3.totals.json<br>TC-034482 → TD-TC-034482.step1.auth-only.json, TD-TC-034482.step2.totals.json<br>TC-034515 → TD-TC-034515.step1.auth-only.json, TD-TC-034515.step2.completion.json, TD-TC-034515.step3.totals.json<br>TC-034516 → TD-TC-034516.step1.auth-only.json, TD-TC-034516.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** purchase +1/+1500 and reversal -1/-1500 net to 0: bucket not sent, Grand Total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034123** (BR56_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-034123.step1.purchase.json`, `TD-TC-034123.step2.reversal.json`, `TD-TC-034123.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034123.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565156506298021`**<br>• **Card Discretionary Block Data** = **`29102019370907588610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341231`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-034123.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5565156506298021`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341231`**<br>• **Approval Number** = **`QKJ7TI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-034123.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ZA0ICOAX`**<br>• **Software Version** = **`8BBHE73E`**<br>• **Firmware Version** = **`Y4NK7RJB`**<br>• **Sequence Number** = **`341232`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** purchase +1/+1500 and reversal -1/-1500 net to 0: bucket not sent, Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-034123.step3.totals.json line 5](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034123.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-034745 → TD-TC-034745.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-034745.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5560917410079640' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** Account Number of exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034745** (BR56_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-034745.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560917410079640`** ❌<br>• **Card Discretionary Block Data** = **`28082010714263531710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347451`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-034745.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5560917410079640' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5560917410079640` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** Account Number of exactly 24 characters<br><br>**Check by hand:** step 1, [TD-TC-034745.json line 14](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034745.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-034112 → TD-TC-034112.step1.purchase.json, TD-TC-034112.step2.reversal.json<br>TC-034113 → TD-TC-034113.step1.purchase.json, TD-TC-034113.step2.timeout-reversal.json<br>TC-034114 → TD-TC-034114.step1.purchase.json, TD-TC-034114.step2.timeout-reversal.json<br>TC-034118 → TD-TC-034118.step1.purchase.json, TD-TC-034118.step2.timeout-reversal.json, TD-TC-034118.step3.timeout-reversal.json<br>TC-034119 → TD-TC-034119.step1.purchase.json, TD-TC-034119.step2.timeout-reversal.json<br>TC-034128 → TD-TC-034128.step1.purchase.json, TD-TC-034128.step2.reversal.json<br>TC-034129 → TD-TC-034129.step1.purchase.json, TD-TC-034129.step2.reversal.json<br>TC-034130 → TD-TC-034130.step1.purchase.json, TD-TC-034130.step2.timeout-reversal.json<br>TC-034131 → TD-TC-034131.step1.purchase.json, TD-TC-034131.step2.timeout-reversal.json<br>TC-034135 → TD-TC-034135.step1.purchase.json, TD-TC-034135.step2.timeout-reversal.json, TD-TC-034135.step3.timeout-reversal.json<br>TC-034136 → TD-TC-034136.step1.purchase.json, TD-TC-034136.step2.timeout-reversal.json<br>TC-034146 → TD-TC-034146.step1.purchase.json, TD-TC-034146.step2.reversal.json<br>TC-034147 → TD-TC-034147.step1.purchase.json, TD-TC-034147.step2.reversal.json<br>TC-034148 → TD-TC-034148.step1.purchase.json, TD-TC-034148.step2.timeout-reversal.json<br>TC-034149 → TD-TC-034149.step1.purchase.json, TD-TC-034149.step2.timeout-reversal.json<br>TC-034153 → TD-TC-034153.step1.purchase.json, TD-TC-034153.step2.timeout-reversal.json, TD-TC-034153.step3.timeout-reversal.json<br>TC-034154 → TD-TC-034154.step1.purchase.json, TD-TC-034154.step2.timeout-reversal.json<br>TC-034162 → TD-TC-034162.step1.purchase.json, TD-TC-034162.step2.reversal.json<br>TC-034163 → TD-TC-034163.step1.purchase.json, TD-TC-034163.step2.reversal.json<br>TC-034164 → TD-TC-034164.step1.purchase.json, TD-TC-034164.step2.timeout-reversal.json<br>TC-034165 → TD-TC-034165.step1.purchase.json, TD-TC-034165.step2.timeout-reversal.json<br>TC-034169 → TD-TC-034169.step1.purchase.json, TD-TC-034169.step2.timeout-reversal.json, TD-TC-034169.step3.timeout-reversal.json<br>TC-034170 → TD-TC-034170.step1.purchase.json, TD-TC-034170.step2.timeout-reversal.json<br>TC-034178 → TD-TC-034178.step1.purchase.json, TD-TC-034178.step2.reversal.json<br>TC-034179 → TD-TC-034179.step1.purchase.json, TD-TC-034179.step2.reversal.json<br>TC-034180 → TD-TC-034180.step1.purchase.json, TD-TC-034180.step2.timeout-reversal.json<br>TC-034181 → TD-TC-034181.step1.purchase.json, TD-TC-034181.step2.timeout-reversal.json<br>TC-034185 → TD-TC-034185.step1.purchase.json, TD-TC-034185.step2.timeout-reversal.json, TD-TC-034185.step3.timeout-reversal.json<br>TC-034186 → TD-TC-034186.step1.purchase.json, TD-TC-034186.step2.timeout-reversal.json<br>TC-034194 → TD-TC-034194.step1.purchase.json, TD-TC-034194.step2.reversal.json<br>TC-034195 → TD-TC-034195.step1.purchase.json, TD-TC-034195.step2.reversal.json<br>TC-034196 → TD-TC-034196.step1.purchase.json, TD-TC-034196.step2.timeout-reversal.json<br>TC-034197 → TD-TC-034197.step1.purchase.json, TD-TC-034197.step2.timeout-reversal.json<br>TC-034201 → TD-TC-034201.step1.purchase.json, TD-TC-034201.step2.timeout-reversal.json, TD-TC-034201.step3.timeout-reversal.json<br>TC-034202 → TD-TC-034202.step1.purchase.json, TD-TC-034202.step2.timeout-reversal.json<br>TC-034210 → TD-TC-034210.step1.purchase.json, TD-TC-034210.step2.reversal.json<br>TC-034211 → TD-TC-034211.step1.purchase.json, TD-TC-034211.step2.reversal.json<br>TC-034212 → TD-TC-034212.step1.purchase.json, TD-TC-034212.step2.timeout-reversal.json<br>TC-034213 → TD-TC-034213.step1.purchase.json, TD-TC-034213.step2.timeout-reversal.json<br>TC-034217 → TD-TC-034217.step1.purchase.json, TD-TC-034217.step2.timeout-reversal.json, TD-TC-034217.step3.timeout-reversal.json<br>TC-034218 → TD-TC-034218.step1.purchase.json, TD-TC-034218.step2.timeout-reversal.json<br>TC-034226 → TD-TC-034226.step1.purchase.json, TD-TC-034226.step2.reversal.json<br>TC-034227 → TD-TC-034227.step1.purchase.json, TD-TC-034227.step2.reversal.json<br>TC-034228 → TD-TC-034228.step1.purchase.json, TD-TC-034228.step2.timeout-reversal.json<br>TC-034229 → TD-TC-034229.step1.purchase.json, TD-TC-034229.step2.timeout-reversal.json<br>TC-034233 → TD-TC-034233.step1.purchase.json, TD-TC-034233.step2.timeout-reversal.json, TD-TC-034233.step3.timeout-reversal.json<br>TC-034234 → TD-TC-034234.step1.purchase.json, TD-TC-034234.step2.timeout-reversal.json<br>TC-034253 → TD-TC-034253.step1.auth-only.json, TD-TC-034253.step2.cancellation.json<br>TC-034254 → TD-TC-034254.step1.auth-only.json, TD-TC-034254.step2.cancellation.json<br>TC-034255 → TD-TC-034255.step1.auth-only.json, TD-TC-034255.step2.completion.json<br>TC-034256 → TD-TC-034256.step1.auth-only.json, TD-TC-034256.step2.completion.json<br>TC-034267 → TD-TC-034267.step1.auth-only.json, TD-TC-034267.step2.cancellation.json, TD-TC-034267.step3.cancellation.json<br>TC-034275 → TD-TC-034275.step1.auth-only.json, TD-TC-034275.step2.completion.json<br>TC-034292 → TD-TC-034292.step1.auth-only.json, TD-TC-034292.step2.cancellation.json<br>TC-034293 → TD-TC-034293.step1.auth-only.json, TD-TC-034293.step2.cancellation.json<br>TC-034294 → TD-TC-034294.step1.auth-only.json, TD-TC-034294.step2.completion.json<br>TC-034295 → TD-TC-034295.step1.auth-only.json, TD-TC-034295.step2.completion.json<br>TC-034307 → TD-TC-034307.step1.auth-only.json, TD-TC-034307.step2.cancellation.json, TD-TC-034307.step3.cancellation.json<br>TC-034313 → TD-TC-034313.step1.auth-only.json, TD-TC-034313.step2.completion.json<br>TC-034331 → TD-TC-034331.step1.auth-only.json, TD-TC-034331.step2.cancellation.json<br>TC-034332 → TD-TC-034332.step1.auth-only.json, TD-TC-034332.step2.cancellation.json<br>TC-034333 → TD-TC-034333.step1.auth-only.json, TD-TC-034333.step2.completion.json<br>TC-034334 → TD-TC-034334.step1.auth-only.json, TD-TC-034334.step2.completion.json<br>TC-034343 → TD-TC-034343.step1.auth-only.json, TD-TC-034343.step2.cancellation.json, TD-TC-034343.step3.cancellation.json<br>TC-034348 → TD-TC-034348.step1.auth-only.json, TD-TC-034348.step2.completion.json<br>TC-034355 → TD-TC-034355.json<br>TC-034356 → TD-TC-034356.json<br>TC-034369 → TD-TC-034369.step1.auth-only.json, TD-TC-034369.step2.cancellation.json<br>TC-034370 → TD-TC-034370.step1.auth-only.json, TD-TC-034370.step2.cancellation.json<br>TC-034371 → TD-TC-034371.step1.auth-only.json, TD-TC-034371.step2.completion.json<br>TC-034372 → TD-TC-034372.step1.auth-only.json, TD-TC-034372.step2.completion.json<br>TC-034381 → TD-TC-034381.step1.auth-only.json, TD-TC-034381.step2.cancellation.json, TD-TC-034381.step3.cancellation.json<br>TC-034386 → TD-TC-034386.step1.auth-only.json, TD-TC-034386.step2.completion.json<br>TC-034402 → TD-TC-034402.step1.auth-only.json, TD-TC-034402.step2.cancellation.json<br>TC-034403 → TD-TC-034403.step1.auth-only.json, TD-TC-034403.step2.cancellation.json<br>TC-034404 → TD-TC-034404.step1.auth-only.json, TD-TC-034404.step2.completion.json<br>TC-034405 → TD-TC-034405.step1.auth-only.json, TD-TC-034405.step2.completion.json<br>TC-034414 → TD-TC-034414.step1.auth-only.json, TD-TC-034414.step2.cancellation.json, TD-TC-034414.step3.cancellation.json<br>TC-034419 → TD-TC-034419.step1.auth-only.json, TD-TC-034419.step2.completion.json<br>TC-034435 → TD-TC-034435.step1.auth-only.json, TD-TC-034435.step2.cancellation.json<br>TC-034436 → TD-TC-034436.step1.auth-only.json, TD-TC-034436.step2.cancellation.json<br>TC-034437 → TD-TC-034437.step1.auth-only.json, TD-TC-034437.step2.completion.json<br>TC-034438 → TD-TC-034438.step1.auth-only.json, TD-TC-034438.step2.completion.json<br>TC-034447 → TD-TC-034447.step1.auth-only.json, TD-TC-034447.step2.cancellation.json, TD-TC-034447.step3.cancellation.json<br>TC-034452 → TD-TC-034452.step1.auth-only.json, TD-TC-034452.step2.completion.json<br>TC-034468 → TD-TC-034468.step1.auth-only.json, TD-TC-034468.step2.cancellation.json<br>TC-034469 → TD-TC-034469.step1.auth-only.json, TD-TC-034469.step2.cancellation.json<br>TC-034470 → TD-TC-034470.step1.auth-only.json, TD-TC-034470.step2.completion.json<br>TC-034471 → TD-TC-034471.step1.auth-only.json, TD-TC-034471.step2.completion.json<br>TC-034479 → TD-TC-034479.step1.auth-only.json, TD-TC-034479.step2.cancellation.json, TD-TC-034479.step3.cancellation.json<br>TC-034483 → TD-TC-034483.step1.auth-only.json, TD-TC-034483.step2.completion.json<br>TC-034501 → TD-TC-034501.step1.auth-only.json, TD-TC-034501.step2.cancellation.json<br>TC-034502 → TD-TC-034502.step1.auth-only.json, TD-TC-034502.step2.cancellation.json<br>TC-034503 → TD-TC-034503.step1.auth-only.json, TD-TC-034503.step2.completion.json<br>TC-034504 → TD-TC-034504.step1.auth-only.json, TD-TC-034504.step2.completion.json<br>TC-034513 → TD-TC-034513.step1.auth-only.json, TD-TC-034513.step2.cancellation.json, TD-TC-034513.step3.cancellation.json<br>TC-034518 → TD-TC-034518.step1.auth-only.json, TD-TC-034518.step2.completion.json<br>TC-034578 → TD-TC-034578.json<br>TC-034579 → TD-TC-034579.json<br>TC-034598 → TD-TC-034598.json<br>TC-034599 → TD-TC-034599.json<br>TC-034618 → TD-TC-034618.json<br>TC-034619 → TD-TC-034619.json<br>TC-034638 → TD-TC-034638.json<br>TC-034639 → TD-TC-034639.json<br>TC-034658 → TD-TC-034658.json<br>TC-034659 → TD-TC-034659.json<br>TC-034690 → TD-TC-034690.step1.purchase.json, TD-TC-034690.step2.reversal.json, TD-TC-034690.step3.reversal.json<br>TC-034692 → TD-TC-034692.step1.purchase.json, TD-TC-034692.step2.reversal.json, TD-TC-034692.step3.reversal.json<br>TC-034694 → TD-TC-034694.step1.purchase.json, TD-TC-034694.step2.reversal.json, TD-TC-034694.step3.reversal.json<br>TC-034696 → TD-TC-034696.step1.purchase.json, TD-TC-034696.step2.reversal.json, TD-TC-034696.step3.reversal.json<br>TC-034698 → TD-TC-034698.step1.purchase.json, TD-TC-034698.step2.reversal.json, TD-TC-034698.step3.reversal.json<br>TC-034700 → TD-TC-034700.step1.purchase.json, TD-TC-034700.step2.reversal.json, TD-TC-034700.step3.reversal.json<br>TC-034702 → TD-TC-034702.step1.purchase.json, TD-TC-034702.step2.reversal.json, TD-TC-034702.step3.reversal.json<br>TC-034733 → TD-TC-034733.json<br>TC-034734 → TD-TC-034734.json<br>TC-034735 → TD-TC-034735.json<br>TC-034736 → TD-TC-034736.json<br>TC-034737 → TD-TC-034737.json<br>TC-034738 → TD-TC-034738.json<br>TC-034740 → TD-TC-034740.json<br>TC-034741 → TD-TC-034741.json<br>TC-034743 → TD-TC-034743.json<br>TC-034744 → TD-TC-034744.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-034111.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034112** (BR56_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-034112.step1.purchase.json`, `TD-TC-034112.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034112.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5568566941088018`**<br>• **Card Discretionary Block Data** = **`31072012053603187010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341121`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-034112.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5568566941088018`**<br>• **Card Discretionary Block Data** = **`3107`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341121`**<br>• **Approval Number** = **`UQZT49`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-034112.step1.purchase.json line 10](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034112.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-034210 → TD-TC-034210.step1.purchase.json, TD-TC-034210.step2.reversal.json<br>TC-034211 → TD-TC-034211.step1.purchase.json, TD-TC-034211.step2.reversal.json<br>TC-034212 → TD-TC-034212.step1.purchase.json, TD-TC-034212.step2.timeout-reversal.json<br>TC-034213 → TD-TC-034213.step1.purchase.json, TD-TC-034213.step2.timeout-reversal.json<br>TC-034217 → TD-TC-034217.step1.purchase.json, TD-TC-034217.step2.timeout-reversal.json, TD-TC-034217.step3.timeout-reversal.json<br>TC-034218 → TD-TC-034218.step1.purchase.json, TD-TC-034218.step2.timeout-reversal.json<br>TC-034468 → TD-TC-034468.step1.auth-only.json, TD-TC-034468.step2.cancellation.json<br>TC-034469 → TD-TC-034469.step1.auth-only.json, TD-TC-034469.step2.cancellation.json<br>TC-034470 → TD-TC-034470.step1.auth-only.json, TD-TC-034470.step2.completion.json<br>TC-034471 → TD-TC-034471.step1.auth-only.json, TD-TC-034471.step2.completion.json<br>TC-034479 → TD-TC-034479.step1.auth-only.json, TD-TC-034479.step2.cancellation.json, TD-TC-034479.step3.cancellation.json<br>TC-034483 → TD-TC-034483.step1.auth-only.json, TD-TC-034483.step2.completion.json<br>TC-034735 → TD-TC-034735.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034210** (BR56_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-034210.step1.purchase.json`, `TD-TC-034210.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034210.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561660714085645`**<br>• **Card Discretionary Block Data** = **`0930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`342101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-034210.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5561660714085645`**<br>• **Card Discretionary Block Data** = **`0930`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`ECQPE3`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-034210.step1.purchase.json line 27](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034210.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-034735 → TD-TC-034735.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034735** (BR56_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-034735.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5560830444555677`**<br>• **Card Discretionary Block Data** = **`0227`**<br>• **Sequence Number** = **`347351`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-034735.json line 27](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034735.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-034744 → TD-TC-034744.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034744** (BR56_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-034744.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`347441`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-034744.json line 15](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034744.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-034115 → TD-TC-034115.json<br>TC-034116 → TD-TC-034116.step1.purchase.json, TD-TC-034116.step2.reversal.json<br>TC-034117 → TD-TC-034117.step1.purchase.json, TD-TC-034117.step2.timeout-reversal.json<br>TC-034120 → TD-TC-034120.step1.purchase.json, TD-TC-034120.step2.timeout-reversal.json<br>TC-034121 → TD-TC-034121.step1.purchase.json, TD-TC-034121.step2.timeout-reversal.json<br>TC-034122 → TD-TC-034122.step1.purchase.json, TD-TC-034122.step2.timeout-reversal.json, TD-TC-034122.step3.timeout-reversal.json, TD-TC-034122.step4.timeout-reversal.json<br>TC-034123 → TD-TC-034123.step1.purchase.json, TD-TC-034123.step2.reversal.json, TD-TC-034123.step3.totals.json<br>TC-034124 → TD-TC-034124.step1.purchase.json, TD-TC-034124.step2.totals.json<br>TC-034125 → TD-TC-034125.json<br>TC-034127 → TD-TC-034127.json<br>TC-034132 → TD-TC-034132.json<br>TC-034133 → TD-TC-034133.step1.purchase.json, TD-TC-034133.step2.reversal.json<br>TC-034134 → TD-TC-034134.step1.purchase.json, TD-TC-034134.step2.timeout-reversal.json<br>TC-034137 → TD-TC-034137.step1.purchase.json, TD-TC-034137.step2.timeout-reversal.json<br>TC-034138 → TD-TC-034138.step1.purchase.json, TD-TC-034138.step2.timeout-reversal.json<br>TC-034139 → TD-TC-034139.step1.purchase.json, TD-TC-034139.step2.timeout-reversal.json, TD-TC-034139.step3.timeout-reversal.json, TD-TC-034139.step4.timeout-reversal.json<br>TC-034140 → TD-TC-034140.step1.purchase.json, TD-TC-034140.step2.reversal.json, TD-TC-034140.step3.totals.json<br>TC-034141 → TD-TC-034141.step1.purchase.json, TD-TC-034141.step2.totals.json<br>TC-034142 → TD-TC-034142.json<br>TC-034144 → TD-TC-034144.step1.purchase.json, TD-TC-034144.step2.reversal.json<br>TC-034145 → TD-TC-034145.json<br>TC-034150 → TD-TC-034150.json<br>TC-034151 → TD-TC-034151.step1.purchase.json, TD-TC-034151.step2.reversal.json<br>TC-034152 → TD-TC-034152.step1.purchase.json, TD-TC-034152.step2.timeout-reversal.json<br>TC-034155 → TD-TC-034155.step1.purchase.json, TD-TC-034155.step2.timeout-reversal.json<br>TC-034156 → TD-TC-034156.step1.purchase.json, TD-TC-034156.step2.timeout-reversal.json<br>TC-034157 → TD-TC-034157.step1.purchase.json, TD-TC-034157.step2.timeout-reversal.json, TD-TC-034157.step3.timeout-reversal.json, TD-TC-034157.step4.timeout-reversal.json<br>TC-034158 → TD-TC-034158.step1.purchase.json, TD-TC-034158.step2.reversal.json, TD-TC-034158.step3.totals.json<br>TC-034159 → TD-TC-034159.step1.purchase.json, TD-TC-034159.step2.totals.json<br>TC-034161 → TD-TC-034161.json<br>TC-034166 → TD-TC-034166.json<br>TC-034167 → TD-TC-034167.step1.purchase.json, TD-TC-034167.step2.reversal.json<br>TC-034168 → TD-TC-034168.step1.purchase.json, TD-TC-034168.step2.timeout-reversal.json<br>TC-034171 → TD-TC-034171.step1.purchase.json, TD-TC-034171.step2.timeout-reversal.json<br>TC-034172 → TD-TC-034172.step1.purchase.json, TD-TC-034172.step2.timeout-reversal.json<br>TC-034173 → TD-TC-034173.step1.purchase.json, TD-TC-034173.step2.timeout-reversal.json, TD-TC-034173.step3.timeout-reversal.json, TD-TC-034173.step4.timeout-reversal.json<br>TC-034174 → TD-TC-034174.step1.purchase.json, TD-TC-034174.step2.reversal.json, TD-TC-034174.step3.totals.json<br>TC-034175 → TD-TC-034175.step1.purchase.json, TD-TC-034175.step2.totals.json<br>TC-034177 → TD-TC-034177.json<br>TC-034182 → TD-TC-034182.json<br>TC-034183 → TD-TC-034183.step1.purchase.json, TD-TC-034183.step2.reversal.json<br>TC-034184 → TD-TC-034184.step1.purchase.json, TD-TC-034184.step2.timeout-reversal.json<br>TC-034187 → TD-TC-034187.step1.purchase.json, TD-TC-034187.step2.timeout-reversal.json<br>TC-034188 → TD-TC-034188.step1.purchase.json, TD-TC-034188.step2.timeout-reversal.json<br>TC-034189 → TD-TC-034189.step1.purchase.json, TD-TC-034189.step2.timeout-reversal.json, TD-TC-034189.step3.timeout-reversal.json, TD-TC-034189.step4.timeout-reversal.json<br>TC-034190 → TD-TC-034190.step1.purchase.json, TD-TC-034190.step2.reversal.json, TD-TC-034190.step3.totals.json<br>TC-034191 → TD-TC-034191.step1.purchase.json, TD-TC-034191.step2.totals.json<br>TC-034193 → TD-TC-034193.json<br>TC-034198 → TD-TC-034198.json<br>TC-034199 → TD-TC-034199.step1.purchase.json, TD-TC-034199.step2.reversal.json<br>TC-034200 → TD-TC-034200.step1.purchase.json, TD-TC-034200.step2.timeout-reversal.json<br>TC-034203 → TD-TC-034203.step1.purchase.json, TD-TC-034203.step2.timeout-reversal.json<br>TC-034204 → TD-TC-034204.step1.purchase.json, TD-TC-034204.step2.timeout-reversal.json<br>TC-034205 → TD-TC-034205.step1.purchase.json, TD-TC-034205.step2.timeout-reversal.json, TD-TC-034205.step3.timeout-reversal.json, TD-TC-034205.step4.timeout-reversal.json<br>TC-034206 → TD-TC-034206.step1.purchase.json, TD-TC-034206.step2.reversal.json, TD-TC-034206.step3.totals.json<br>TC-034207 → TD-TC-034207.step1.purchase.json, TD-TC-034207.step2.totals.json<br>TC-034209 → TD-TC-034209.json<br>TC-034214 → TD-TC-034214.json<br>TC-034215 → TD-TC-034215.step1.purchase.json, TD-TC-034215.step2.reversal.json<br>TC-034216 → TD-TC-034216.step1.purchase.json, TD-TC-034216.step2.timeout-reversal.json<br>TC-034219 → TD-TC-034219.step1.purchase.json, TD-TC-034219.step2.timeout-reversal.json<br>TC-034220 → TD-TC-034220.step1.purchase.json, TD-TC-034220.step2.timeout-reversal.json<br>TC-034221 → TD-TC-034221.step1.purchase.json, TD-TC-034221.step2.timeout-reversal.json, TD-TC-034221.step3.timeout-reversal.json, TD-TC-034221.step4.timeout-reversal.json<br>TC-034222 → TD-TC-034222.step1.purchase.json, TD-TC-034222.step2.reversal.json, TD-TC-034222.step3.totals.json<br>TC-034223 → TD-TC-034223.step1.purchase.json, TD-TC-034223.step2.totals.json<br>TC-034225 → TD-TC-034225.json<br>TC-034230 → TD-TC-034230.json<br>TC-034231 → TD-TC-034231.step1.purchase.json, TD-TC-034231.step2.reversal.json<br>TC-034232 → TD-TC-034232.step1.purchase.json, TD-TC-034232.step2.timeout-reversal.json<br>TC-034235 → TD-TC-034235.step1.purchase.json, TD-TC-034235.step2.timeout-reversal.json<br>TC-034236 → TD-TC-034236.step1.purchase.json, TD-TC-034236.step2.timeout-reversal.json<br>TC-034237 → TD-TC-034237.step1.purchase.json, TD-TC-034237.step2.timeout-reversal.json, TD-TC-034237.step3.timeout-reversal.json, TD-TC-034237.step4.timeout-reversal.json<br>TC-034238 → TD-TC-034238.step1.purchase.json, TD-TC-034238.step2.reversal.json, TD-TC-034238.step3.totals.json<br>TC-034239 → TD-TC-034239.step1.purchase.json, TD-TC-034239.step2.totals.json<br>TC-034241 → TD-TC-034241.json<br>TC-034242 → TD-TC-034242.json<br>TC-034243 → TD-TC-034243.json<br>TC-034244 → TD-TC-034244.json<br>TC-034245 → TD-TC-034245.json<br>TC-034246 → TD-TC-034246.json<br>TC-034247 → TD-TC-034247.json<br>TC-034248 → TD-TC-034248.json<br>TC-034249 → TD-TC-034249.json<br>TC-034250 → TD-TC-034250.json<br>TC-034251 → TD-TC-034251.json<br>TC-034252 → TD-TC-034252.json<br>TC-034257 → TD-TC-034257.json<br>TC-034258 → TD-TC-034258.json<br>TC-034259 → TD-TC-034259.step1.auth-only.json, TD-TC-034259.step2.cancellation.json<br>TC-034260 → TD-TC-034260.step1.auth-only.json, TD-TC-034260.step2.completion.json<br>TC-034261 → TD-TC-034261.step1.auth-only.json, TD-TC-034261.step2.completion.json, TD-TC-034261.step3.reversal.json<br>TC-034262 → TD-TC-034262.step1.auth-only.json, TD-TC-034262.step2.completion.json, TD-TC-034262.step3.timeout-reversal.json<br>TC-034263 → TD-TC-034263.step1.auth-only.json, TD-TC-034263.step2.completion.json<br>TC-034264 → TD-TC-034264.step1.auth-only.json, TD-TC-034264.step2.completion.json<br>TC-034265 → TD-TC-034265.step1.auth-only.json, TD-TC-034265.step2.completion.json<br>TC-034266 → TD-TC-034266.step1.auth-only.json, TD-TC-034266.step2.completion.json<br>TC-034268 → TD-TC-034268.step1.auth-only.json, TD-TC-034268.step2.cancellation.json, TD-TC-034268.step3.totals.json<br>TC-034269 → TD-TC-034269.step1.auth-only.json, TD-TC-034269.step2.completion.json, TD-TC-034269.step3.totals.json<br>TC-034270 → TD-TC-034270.step1.auth-only.json, TD-TC-034270.step2.totals.json<br>TC-034271 → TD-TC-034271.json<br>TC-034272 → TD-TC-034272.json<br>TC-034273 → TD-TC-034273.json<br>TC-034274 → TD-TC-034274.json<br>TC-034276 → TD-TC-034276.json<br>TC-034277 → TD-TC-034277.json<br>TC-034279 → TD-TC-034279.json<br>TC-034280 → TD-TC-034280.json<br>TC-034281 → TD-TC-034281.json<br>TC-034282 → TD-TC-034282.json<br>TC-034283 → TD-TC-034283.json<br>TC-034284 → TD-TC-034284.json<br>TC-034285 → TD-TC-034285.json<br>TC-034286 → TD-TC-034286.json<br>TC-034287 → TD-TC-034287.json<br>TC-034288 → TD-TC-034288.json<br>TC-034289 → TD-TC-034289.json<br>TC-034290 → TD-TC-034290.json<br>TC-034291 → TD-TC-034291.json<br>TC-034296 → TD-TC-034296.json<br>TC-034297 → TD-TC-034297.json<br>TC-034298 → TD-TC-034298.json<br>TC-034299 → TD-TC-034299.step1.auth-only.json, TD-TC-034299.step2.cancellation.json<br>TC-034300 → TD-TC-034300.step1.auth-only.json, TD-TC-034300.step2.completion.json<br>TC-034301 → TD-TC-034301.step1.auth-only.json, TD-TC-034301.step2.completion.json, TD-TC-034301.step3.reversal.json<br>TC-034302 → TD-TC-034302.step1.auth-only.json, TD-TC-034302.step2.completion.json, TD-TC-034302.step3.timeout-reversal.json<br>TC-034303 → TD-TC-034303.step1.auth-only.json, TD-TC-034303.step2.completion.json<br>TC-034304 → TD-TC-034304.step1.auth-only.json, TD-TC-034304.step2.completion.json<br>TC-034305 → TD-TC-034305.step1.auth-only.json, TD-TC-034305.step2.completion.json<br>TC-034306 → TD-TC-034306.step1.auth-only.json, TD-TC-034306.step2.completion.json<br>TC-034308 → TD-TC-034308.step1.auth-only.json, TD-TC-034308.step2.cancellation.json, TD-TC-034308.step3.totals.json<br>TC-034309 → TD-TC-034309.step1.auth-only.json, TD-TC-034309.step2.completion.json, TD-TC-034309.step3.totals.json<br>TC-034310 → TD-TC-034310.step1.auth-only.json, TD-TC-034310.step2.totals.json<br>TC-034311 → TD-TC-034311.json<br>TC-034312 → TD-TC-034312.json<br>TC-034314 → TD-TC-034314.json<br>TC-034315 → TD-TC-034315.json<br>TC-034317 → TD-TC-034317.json<br>TC-034318 → TD-TC-034318.step1.auth-only.json, TD-TC-034318.step2.cancellation.json<br>TC-034319 → TD-TC-034319.step1.auth-only.json, TD-TC-034319.step2.completion.json<br>TC-034320 → TD-TC-034320.json<br>TC-034322 → TD-TC-034322.json<br>TC-034323 → TD-TC-034323.json<br>TC-034324 → TD-TC-034324.json<br>TC-034325 → TD-TC-034325.json<br>TC-034327 → TD-TC-034327.json<br>TC-034328 → TD-TC-034328.json<br>TC-034329 → TD-TC-034329.json<br>TC-034330 → TD-TC-034330.json<br>TC-034335 → TD-TC-034335.json<br>TC-034337 → TD-TC-034337.step1.auth-only.json, TD-TC-034337.step2.cancellation.json<br>TC-034338 → TD-TC-034338.step1.auth-only.json, TD-TC-034338.step2.completion.json<br>TC-034339 → TD-TC-034339.step1.auth-only.json, TD-TC-034339.step2.completion.json, TD-TC-034339.step3.reversal.json<br>TC-034340 → TD-TC-034340.step1.auth-only.json, TD-TC-034340.step2.completion.json, TD-TC-034340.step3.timeout-reversal.json<br>TC-034341 → TD-TC-034341.step1.auth-only.json, TD-TC-034341.step2.completion.json<br>TC-034342 → TD-TC-034342.step1.auth-only.json, TD-TC-034342.step2.completion.json<br>TC-034344 → TD-TC-034344.step1.auth-only.json, TD-TC-034344.step2.cancellation.json, TD-TC-034344.step3.totals.json<br>TC-034345 → TD-TC-034345.step1.auth-only.json, TD-TC-034345.step2.completion.json, TD-TC-034345.step3.totals.json<br>TC-034346 → TD-TC-034346.step1.auth-only.json, TD-TC-034346.step2.totals.json<br>TC-034347 → TD-TC-034347.json<br>TC-034349 → TD-TC-034349.json<br>TC-034350 → TD-TC-034350.json<br>TC-034353 → TD-TC-034353.json<br>TC-034354 → TD-TC-034354.json<br>TC-034357 → TD-TC-034357.json<br>TC-034358 → TD-TC-034358.json<br>TC-034360 → TD-TC-034360.json<br>TC-034361 → TD-TC-034361.json<br>TC-034362 → TD-TC-034362.json<br>TC-034363 → TD-TC-034363.json<br>TC-034365 → TD-TC-034365.json<br>TC-034366 → TD-TC-034366.json<br>TC-034367 → TD-TC-034367.json<br>TC-034368 → TD-TC-034368.json<br>TC-034373 → TD-TC-034373.json<br>TC-034375 → TD-TC-034375.step1.auth-only.json, TD-TC-034375.step2.cancellation.json<br>TC-034376 → TD-TC-034376.step1.auth-only.json, TD-TC-034376.step2.completion.json<br>TC-034377 → TD-TC-034377.step1.auth-only.json, TD-TC-034377.step2.completion.json, TD-TC-034377.step3.reversal.json<br>TC-034378 → TD-TC-034378.step1.auth-only.json, TD-TC-034378.step2.completion.json, TD-TC-034378.step3.timeout-reversal.json<br>TC-034379 → TD-TC-034379.step1.auth-only.json, TD-TC-034379.step2.completion.json<br>TC-034380 → TD-TC-034380.step1.auth-only.json, TD-TC-034380.step2.completion.json<br>TC-034382 → TD-TC-034382.step1.auth-only.json, TD-TC-034382.step2.cancellation.json, TD-TC-034382.step3.totals.json<br>TC-034383 → TD-TC-034383.step1.auth-only.json, TD-TC-034383.step2.completion.json, TD-TC-034383.step3.totals.json<br>TC-034384 → TD-TC-034384.step1.auth-only.json, TD-TC-034384.step2.totals.json<br>TC-034385 → TD-TC-034385.json<br>TC-034387 → TD-TC-034387.json<br>TC-034388 → TD-TC-034388.json<br>TC-034391 → TD-TC-034391.json<br>TC-034393 → TD-TC-034393.json<br>TC-034394 → TD-TC-034394.json<br>TC-034395 → TD-TC-034395.json<br>TC-034396 → TD-TC-034396.json<br>TC-034398 → TD-TC-034398.json<br>TC-034399 → TD-TC-034399.json<br>TC-034400 → TD-TC-034400.json<br>TC-034401 → TD-TC-034401.json<br>TC-034406 → TD-TC-034406.json<br>TC-034408 → TD-TC-034408.step1.auth-only.json, TD-TC-034408.step2.cancellation.json<br>TC-034409 → TD-TC-034409.step1.auth-only.json, TD-TC-034409.step2.completion.json<br>TC-034410 → TD-TC-034410.step1.auth-only.json, TD-TC-034410.step2.completion.json, TD-TC-034410.step3.reversal.json<br>TC-034411 → TD-TC-034411.step1.auth-only.json, TD-TC-034411.step2.completion.json, TD-TC-034411.step3.timeout-reversal.json<br>TC-034412 → TD-TC-034412.step1.auth-only.json, TD-TC-034412.step2.completion.json<br>TC-034413 → TD-TC-034413.step1.auth-only.json, TD-TC-034413.step2.completion.json<br>TC-034415 → TD-TC-034415.step1.auth-only.json, TD-TC-034415.step2.cancellation.json, TD-TC-034415.step3.totals.json<br>TC-034416 → TD-TC-034416.step1.auth-only.json, TD-TC-034416.step2.completion.json, TD-TC-034416.step3.totals.json<br>TC-034417 → TD-TC-034417.step1.auth-only.json, TD-TC-034417.step2.totals.json<br>TC-034418 → TD-TC-034418.json<br>TC-034420 → TD-TC-034420.json<br>TC-034421 → TD-TC-034421.json<br>TC-034424 → TD-TC-034424.json<br>TC-034426 → TD-TC-034426.json<br>TC-034427 → TD-TC-034427.json<br>TC-034428 → TD-TC-034428.json<br>TC-034429 → TD-TC-034429.json<br>TC-034431 → TD-TC-034431.json<br>TC-034432 → TD-TC-034432.json<br>TC-034433 → TD-TC-034433.json<br>TC-034434 → TD-TC-034434.json<br>TC-034439 → TD-TC-034439.json<br>TC-034441 → TD-TC-034441.step1.auth-only.json, TD-TC-034441.step2.cancellation.json<br>TC-034442 → TD-TC-034442.step1.auth-only.json, TD-TC-034442.step2.completion.json<br>TC-034443 → TD-TC-034443.step1.auth-only.json, TD-TC-034443.step2.completion.json, TD-TC-034443.step3.reversal.json<br>TC-034444 → TD-TC-034444.step1.auth-only.json, TD-TC-034444.step2.completion.json, TD-TC-034444.step3.timeout-reversal.json<br>TC-034445 → TD-TC-034445.step1.auth-only.json, TD-TC-034445.step2.completion.json<br>TC-034446 → TD-TC-034446.step1.auth-only.json, TD-TC-034446.step2.completion.json<br>TC-034448 → TD-TC-034448.step1.auth-only.json, TD-TC-034448.step2.cancellation.json, TD-TC-034448.step3.totals.json<br>TC-034449 → TD-TC-034449.step1.auth-only.json, TD-TC-034449.step2.completion.json, TD-TC-034449.step3.totals.json<br>TC-034450 → TD-TC-034450.step1.auth-only.json, TD-TC-034450.step2.totals.json<br>TC-034451 → TD-TC-034451.json<br>TC-034453 → TD-TC-034453.json<br>TC-034454 → TD-TC-034454.json<br>TC-034457 → TD-TC-034457.json<br>TC-034459 → TD-TC-034459.json<br>TC-034460 → TD-TC-034460.json<br>TC-034461 → TD-TC-034461.json<br>TC-034462 → TD-TC-034462.json<br>TC-034464 → TD-TC-034464.json<br>TC-034465 → TD-TC-034465.json<br>TC-034466 → TD-TC-034466.json<br>TC-034467 → TD-TC-034467.json<br>TC-034472 → TD-TC-034472.json<br>TC-034473 → TD-TC-034473.step1.auth-only.json, TD-TC-034473.step2.cancellation.json<br>TC-034474 → TD-TC-034474.step1.auth-only.json, TD-TC-034474.step2.completion.json<br>TC-034475 → TD-TC-034475.step1.auth-only.json, TD-TC-034475.step2.completion.json, TD-TC-034475.step3.reversal.json<br>TC-034476 → TD-TC-034476.step1.auth-only.json, TD-TC-034476.step2.completion.json, TD-TC-034476.step3.timeout-reversal.json<br>TC-034477 → TD-TC-034477.step1.auth-only.json, TD-TC-034477.step2.completion.json<br>TC-034478 → TD-TC-034478.step1.auth-only.json, TD-TC-034478.step2.completion.json<br>TC-034480 → TD-TC-034480.step1.auth-only.json, TD-TC-034480.step2.cancellation.json, TD-TC-034480.step3.totals.json<br>TC-034481 → TD-TC-034481.step1.auth-only.json, TD-TC-034481.step2.completion.json, TD-TC-034481.step3.totals.json<br>TC-034482 → TD-TC-034482.step1.auth-only.json, TD-TC-034482.step2.totals.json<br>TC-034484 → TD-TC-034484.json<br>TC-034485 → TD-TC-034485.json<br>TC-034489 → TD-TC-034489.json<br>TC-034490 → TD-TC-034490.json<br>TC-034492 → TD-TC-034492.json<br>TC-034493 → TD-TC-034493.json<br>TC-034494 → TD-TC-034494.json<br>TC-034495 → TD-TC-034495.json<br>TC-034497 → TD-TC-034497.json<br>TC-034498 → TD-TC-034498.json<br>TC-034499 → TD-TC-034499.json<br>TC-034500 → TD-TC-034500.json<br>TC-034505 → TD-TC-034505.json<br>TC-034507 → TD-TC-034507.step1.auth-only.json, TD-TC-034507.step2.cancellation.json<br>TC-034508 → TD-TC-034508.step1.auth-only.json, TD-TC-034508.step2.completion.json<br>TC-034509 → TD-TC-034509.step1.auth-only.json, TD-TC-034509.step2.completion.json, TD-TC-034509.step3.reversal.json<br>TC-034510 → TD-TC-034510.step1.auth-only.json, TD-TC-034510.step2.completion.json, TD-TC-034510.step3.timeout-reversal.json<br>TC-034511 → TD-TC-034511.step1.auth-only.json, TD-TC-034511.step2.completion.json<br>TC-034512 → TD-TC-034512.step1.auth-only.json, TD-TC-034512.step2.completion.json<br>TC-034514 → TD-TC-034514.step1.auth-only.json, TD-TC-034514.step2.cancellation.json, TD-TC-034514.step3.totals.json<br>TC-034515 → TD-TC-034515.step1.auth-only.json, TD-TC-034515.step2.completion.json, TD-TC-034515.step3.totals.json<br>TC-034516 → TD-TC-034516.step1.auth-only.json, TD-TC-034516.step2.totals.json<br>TC-034517 → TD-TC-034517.json<br>TC-034519 → TD-TC-034519.json<br>TC-034520 → TD-TC-034520.json<br>TC-034523 → TD-TC-034523.json<br>TC-034524 → TD-TC-034524.step1.return.json, TD-TC-034524.step2.totals.json<br>TC-034525 → TD-TC-034525.json<br>TC-034527 → TD-TC-034527.json<br>TC-034528 → TD-TC-034528.step1.return.json, TD-TC-034528.step2.totals.json<br>TC-034529 → TD-TC-034529.json<br>TC-034531 → TD-TC-034531.json<br>TC-034532 → TD-TC-034532.step1.return.json, TD-TC-034532.step2.totals.json<br>TC-034534 → TD-TC-034534.json<br>TC-034535 → TD-TC-034535.step1.return.json, TD-TC-034535.step2.totals.json<br>TC-034537 → TD-TC-034537.json<br>TC-034538 → TD-TC-034538.step1.return.json, TD-TC-034538.step2.totals.json<br>TC-034540 → TD-TC-034540.json<br>TC-034541 → TD-TC-034541.step1.return.json, TD-TC-034541.step2.totals.json<br>TC-034543 → TD-TC-034543.json<br>TC-034544 → TD-TC-034544.step1.return.json, TD-TC-034544.step2.totals.json<br>TC-034546 → TD-TC-034546.json<br>TC-034547 → TD-TC-034547.step1.return.json, TD-TC-034547.step2.totals.json<br>TC-034549 → TD-TC-034549.json<br>TC-034550 → TD-TC-034550.step1.balance-inquiry.json, TD-TC-034550.step2.totals.json<br>TC-034551 → TD-TC-034551.json<br>TC-034553 → TD-TC-034553.json<br>TC-034554 → TD-TC-034554.step1.balance-inquiry.json, TD-TC-034554.step2.totals.json<br>TC-034555 → TD-TC-034555.json<br>TC-034557 → TD-TC-034557.json<br>TC-034558 → TD-TC-034558.step1.balance-inquiry.json, TD-TC-034558.step2.totals.json<br>TC-034560 → TD-TC-034560.json<br>TC-034561 → TD-TC-034561.step1.balance-inquiry.json, TD-TC-034561.step2.totals.json<br>TC-034563 → TD-TC-034563.json<br>TC-034564 → TD-TC-034564.step1.balance-inquiry.json, TD-TC-034564.step2.totals.json<br>TC-034566 → TD-TC-034566.json<br>TC-034567 → TD-TC-034567.step1.balance-inquiry.json, TD-TC-034567.step2.totals.json<br>TC-034569 → TD-TC-034569.json<br>TC-034570 → TD-TC-034570.step1.balance-inquiry.json, TD-TC-034570.step2.totals.json<br>TC-034572 → TD-TC-034572.json<br>TC-034573 → TD-TC-034573.step1.balance-inquiry.json, TD-TC-034573.step2.totals.json<br>TC-034575 → TD-TC-034575.json<br>TC-034576 → TD-TC-034576.step1.sv-activation.json, TD-TC-034576.step2.totals.json<br>TC-034580 → TD-TC-034580.json<br>TC-034581 → TD-TC-034581.step1.sv-activation.json, TD-TC-034581.step2.totals.json<br>TC-034583 → TD-TC-034583.json<br>TC-034584 → TD-TC-034584.step1.sv-activation.json, TD-TC-034584.step2.totals.json<br>TC-034586 → TD-TC-034586.json<br>TC-034587 → TD-TC-034587.step1.sv-activation.json, TD-TC-034587.step2.totals.json<br>TC-034589 → TD-TC-034589.json<br>TC-034590 → TD-TC-034590.step1.sv-activation.json, TD-TC-034590.step2.totals.json<br>TC-034592 → TD-TC-034592.json<br>TC-034593 → TD-TC-034593.step1.sv-activation.json, TD-TC-034593.step2.totals.json<br>TC-034595 → TD-TC-034595.json<br>TC-034596 → TD-TC-034596.step1.sv-deactivation.json, TD-TC-034596.step2.totals.json<br>TC-034600 → TD-TC-034600.json<br>TC-034601 → TD-TC-034601.step1.sv-deactivation.json, TD-TC-034601.step2.totals.json<br>TC-034603 → TD-TC-034603.json<br>TC-034604 → TD-TC-034604.step1.sv-deactivation.json, TD-TC-034604.step2.totals.json<br>TC-034606 → TD-TC-034606.json<br>TC-034607 → TD-TC-034607.step1.sv-deactivation.json, TD-TC-034607.step2.totals.json<br>TC-034609 → TD-TC-034609.json<br>TC-034610 → TD-TC-034610.step1.sv-deactivation.json, TD-TC-034610.step2.totals.json<br>TC-034612 → TD-TC-034612.json<br>TC-034613 → TD-TC-034613.step1.sv-deactivation.json, TD-TC-034613.step2.totals.json<br>TC-034615 → TD-TC-034615.json<br>TC-034616 → TD-TC-034616.step1.sv-balance-merge.json, TD-TC-034616.step2.totals.json<br>TC-034620 → TD-TC-034620.json<br>TC-034621 → TD-TC-034621.step1.sv-balance-merge.json, TD-TC-034621.step2.totals.json<br>TC-034623 → TD-TC-034623.json<br>TC-034624 → TD-TC-034624.step1.sv-balance-merge.json, TD-TC-034624.step2.totals.json<br>TC-034626 → TD-TC-034626.json<br>TC-034627 → TD-TC-034627.step1.sv-balance-merge.json, TD-TC-034627.step2.totals.json<br>TC-034629 → TD-TC-034629.json<br>TC-034630 → TD-TC-034630.step1.sv-balance-merge.json, TD-TC-034630.step2.totals.json<br>TC-034632 → TD-TC-034632.json<br>TC-034633 → TD-TC-034633.step1.sv-balance-merge.json, TD-TC-034633.step2.totals.json<br>TC-034635 → TD-TC-034635.json<br>TC-034636 → TD-TC-034636.step1.sv-replace-card.json, TD-TC-034636.step2.totals.json<br>TC-034640 → TD-TC-034640.json<br>TC-034641 → TD-TC-034641.step1.sv-replace-card.json, TD-TC-034641.step2.totals.json<br>TC-034643 → TD-TC-034643.json<br>TC-034644 → TD-TC-034644.step1.sv-replace-card.json, TD-TC-034644.step2.totals.json<br>TC-034646 → TD-TC-034646.json<br>TC-034647 → TD-TC-034647.step1.sv-replace-card.json, TD-TC-034647.step2.totals.json<br>TC-034649 → TD-TC-034649.json<br>TC-034650 → TD-TC-034650.step1.sv-replace-card.json, TD-TC-034650.step2.totals.json<br>TC-034652 → TD-TC-034652.json<br>TC-034653 → TD-TC-034653.step1.sv-replace-card.json, TD-TC-034653.step2.totals.json<br>TC-034655 → TD-TC-034655.json<br>TC-034656 → TD-TC-034656.step1.sv-recharge.json, TD-TC-034656.step2.totals.json<br>TC-034660 → TD-TC-034660.json<br>TC-034661 → TD-TC-034661.step1.sv-recharge.json, TD-TC-034661.step2.totals.json<br>TC-034663 → TD-TC-034663.json<br>TC-034664 → TD-TC-034664.step1.sv-recharge.json, TD-TC-034664.step2.totals.json<br>TC-034666 → TD-TC-034666.json<br>TC-034667 → TD-TC-034667.step1.sv-recharge.json, TD-TC-034667.step2.totals.json<br>TC-034669 → TD-TC-034669.json<br>TC-034670 → TD-TC-034670.step1.sv-recharge.json, TD-TC-034670.step2.totals.json<br>TC-034672 → TD-TC-034672.json<br>TC-034673 → TD-TC-034673.step1.sv-recharge.json, TD-TC-034673.step2.totals.json<br>TC-034675 → TD-TC-034675.json<br>TC-034676 → TD-TC-034676.json<br>TC-034677 → TD-TC-034677.json<br>TC-034678 → TD-TC-034678.json<br>TC-034679 → TD-TC-034679.json<br>TC-034680 → TD-TC-034680.json<br>TC-034681 → TD-TC-034681.json<br>TC-034682 → TD-TC-034682.json<br>TC-034683 → TD-TC-034683.json<br>TC-034684 → TD-TC-034684.json<br>TC-034685 → TD-TC-034685.json<br>TC-034686 → TD-TC-034686.json<br>TC-034687 → TD-TC-034687.json<br>TC-034688 → TD-TC-034688.json<br>TC-034689 → TD-TC-034689.json<br>TC-034691 → TD-TC-034691.json<br>TC-034693 → TD-TC-034693.json<br>TC-034695 → TD-TC-034695.json<br>TC-034697 → TD-TC-034697.json<br>TC-034699 → TD-TC-034699.json<br>TC-034701 → TD-TC-034701.json<br>TC-034703 → TD-TC-034703.json<br>TC-034704 → TD-TC-034704.json<br>TC-034706 → TD-TC-034706.json<br>TC-034707 → TD-TC-034707.json<br>TC-034709 → TD-TC-034709.json<br>TC-034711 → TD-TC-034711.json<br>TC-034713 → TD-TC-034713.json<br>TC-034715 → TD-TC-034715.json<br>TC-034717 → TD-TC-034717.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-034110.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034115** (BR56_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-034115.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5560856695995932`**<br>• **Card Discretionary Block Data** = **`29062017557564407810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341151`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`4100`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-034115.json line 10](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034115.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-034209 → TD-TC-034209.json<br>TC-034214 → TD-TC-034214.json<br>TC-034215 → TD-TC-034215.step1.purchase.json, TD-TC-034215.step2.reversal.json<br>TC-034216 → TD-TC-034216.step1.purchase.json, TD-TC-034216.step2.timeout-reversal.json<br>TC-034219 → TD-TC-034219.step1.purchase.json, TD-TC-034219.step2.timeout-reversal.json<br>TC-034220 → TD-TC-034220.step1.purchase.json, TD-TC-034220.step2.timeout-reversal.json<br>TC-034221 → TD-TC-034221.step1.purchase.json, TD-TC-034221.step2.timeout-reversal.json, TD-TC-034221.step3.timeout-reversal.json, TD-TC-034221.step4.timeout-reversal.json<br>TC-034222 → TD-TC-034222.step1.purchase.json, TD-TC-034222.step2.reversal.json, TD-TC-034222.step3.totals.json<br>TC-034223 → TD-TC-034223.step1.purchase.json, TD-TC-034223.step2.totals.json<br>TC-034457 → TD-TC-034457.json<br>TC-034459 → TD-TC-034459.json<br>TC-034460 → TD-TC-034460.json<br>TC-034461 → TD-TC-034461.json<br>TC-034462 → TD-TC-034462.json<br>TC-034464 → TD-TC-034464.json<br>TC-034465 → TD-TC-034465.json<br>TC-034466 → TD-TC-034466.json<br>TC-034467 → TD-TC-034467.json<br>TC-034472 → TD-TC-034472.json<br>TC-034473 → TD-TC-034473.step1.auth-only.json, TD-TC-034473.step2.cancellation.json<br>TC-034474 → TD-TC-034474.step1.auth-only.json, TD-TC-034474.step2.completion.json<br>TC-034475 → TD-TC-034475.step1.auth-only.json, TD-TC-034475.step2.completion.json, TD-TC-034475.step3.reversal.json<br>TC-034476 → TD-TC-034476.step1.auth-only.json, TD-TC-034476.step2.completion.json, TD-TC-034476.step3.timeout-reversal.json<br>TC-034477 → TD-TC-034477.step1.auth-only.json, TD-TC-034477.step2.completion.json<br>TC-034478 → TD-TC-034478.step1.auth-only.json, TD-TC-034478.step2.completion.json<br>TC-034480 → TD-TC-034480.step1.auth-only.json, TD-TC-034480.step2.cancellation.json, TD-TC-034480.step3.totals.json<br>TC-034481 → TD-TC-034481.step1.auth-only.json, TD-TC-034481.step2.completion.json, TD-TC-034481.step3.totals.json<br>TC-034482 → TD-TC-034482.step1.auth-only.json, TD-TC-034482.step2.totals.json<br>TC-034484 → TD-TC-034484.json<br>TC-034485 → TD-TC-034485.json<br>TC-034489 → TD-TC-034489.json<br>TC-034543 → TD-TC-034543.json<br>TC-034544 → TD-TC-034544.step1.return.json, TD-TC-034544.step2.totals.json<br>TC-034569 → TD-TC-034569.json<br>TC-034570 → TD-TC-034570.step1.balance-inquiry.json, TD-TC-034570.step2.totals.json<br>TC-034589 → TD-TC-034589.json<br>TC-034590 → TD-TC-034590.step1.sv-activation.json, TD-TC-034590.step2.totals.json<br>TC-034609 → TD-TC-034609.json<br>TC-034610 → TD-TC-034610.step1.sv-deactivation.json, TD-TC-034610.step2.totals.json<br>TC-034629 → TD-TC-034629.json<br>TC-034630 → TD-TC-034630.step1.sv-balance-merge.json, TD-TC-034630.step2.totals.json<br>TC-034649 → TD-TC-034649.json<br>TC-034650 → TD-TC-034650.step1.sv-replace-card.json, TD-TC-034650.step2.totals.json<br>TC-034669 → TD-TC-034669.json<br>TC-034670 → TD-TC-034670.step1.sv-recharge.json, TD-TC-034670.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569602993127492`**<br>• **Card Discretionary Block Data** = **`0732`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`342091`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-034209.json line 27](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034209.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-034270 → TD-TC-034270.step1.auth-only.json, TD-TC-034270.step2.totals.json<br>TC-034310 → TD-TC-034310.step1.auth-only.json, TD-TC-034310.step2.totals.json<br>TC-034346 → TD-TC-034346.step1.auth-only.json, TD-TC-034346.step2.totals.json<br>TC-034384 → TD-TC-034384.step1.auth-only.json, TD-TC-034384.step2.totals.json<br>TC-034417 → TD-TC-034417.step1.auth-only.json, TD-TC-034417.step2.totals.json<br>TC-034450 → TD-TC-034450.step1.auth-only.json, TD-TC-034450.step2.totals.json<br>TC-034482 → TD-TC-034482.step1.auth-only.json, TD-TC-034482.step2.totals.json<br>TC-034516 → TD-TC-034516.step1.auth-only.json, TD-TC-034516.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034270** (BR56_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-034270.step1.auth-only.json`, `TD-TC-034270.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034270.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5533062934012076`**<br>• **Card Discretionary Block Data** = **`27062017847589472310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`342701`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-034270.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`32L1K43O`**<br>• **Software Version** = **`M8DDAOV0`**<br>• **Firmware Version** = **`C3H2JEEX`**<br>• **Sequence Number** = **`342702`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-034270.step2.totals.json line 20](<../../../../30_11_11_full_run/hrs_stored_value/test_data/TD-TC-034270.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**209 TCs** (Main)<br>TC-034116 → TD-TC-034116.step1.purchase.json, TD-TC-034116.step2.reversal.json<br>TC-034117 → TD-TC-034117.step1.purchase.json, TD-TC-034117.step2.timeout-reversal.json<br>TC-034118 → TD-TC-034118.step1.purchase.json, TD-TC-034118.step2.timeout-reversal.json, TD-TC-034118.step3.timeout-reversal.json<br>TC-034120 → TD-TC-034120.step1.purchase.json, TD-TC-034120.step2.timeout-reversal.json<br>TC-034121 → TD-TC-034121.step1.purchase.json, TD-TC-034121.step2.timeout-reversal.json<br>TC-034122 → TD-TC-034122.step1.purchase.json, TD-TC-034122.step2.timeout-reversal.json, TD-TC-034122.step3.timeout-reversal.json, TD-TC-034122.step4.timeout-reversal.json<br>TC-034123 → TD-TC-034123.step1.purchase.json, TD-TC-034123.step2.reversal.json, TD-TC-034123.step3.totals.json<br>TC-034133 → TD-TC-034133.step1.purchase.json, TD-TC-034133.step2.reversal.json<br>TC-034134 → TD-TC-034134.step1.purchase.json, TD-TC-034134.step2.timeout-reversal.json<br>TC-034135 → TD-TC-034135.step1.purchase.json, TD-TC-034135.step2.timeout-reversal.json, TD-TC-034135.step3.timeout-reversal.json<br>TC-034137 → TD-TC-034137.step1.purchase.json, TD-TC-034137.step2.timeout-reversal.json<br>TC-034138 → TD-TC-034138.step1.purchase.json, TD-TC-034138.step2.timeout-reversal.json<br>TC-034139 → TD-TC-034139.step1.purchase.json, TD-TC-034139.step2.timeout-reversal.json, TD-TC-034139.step3.timeout-reversal.json, TD-TC-034139.step4.timeout-reversal.json<br>TC-034140 → TD-TC-034140.step1.purchase.json, TD-TC-034140.step2.reversal.json, TD-TC-034140.step3.totals.json<br>TC-034144 → TD-TC-034144.step1.purchase.json, TD-TC-034144.step2.reversal.json<br>TC-034151 → TD-TC-034151.step1.purchase.json, TD-TC-034151.step2.reversal.json<br>TC-034152 → TD-TC-034152.step1.purchase.json, TD-TC-034152.step2.timeout-reversal.json<br>TC-034153 → TD-TC-034153.step1.purchase.json, TD-TC-034153.step2.timeout-reversal.json, TD-TC-034153.step3.timeout-reversal.json<br>TC-034155 → TD-TC-034155.step1.purchase.json, TD-TC-034155.step2.timeout-reversal.json<br>TC-034156 → TD-TC-034156.step1.purchase.json, TD-TC-034156.step2.timeout-reversal.json<br>TC-034157 → TD-TC-034157.step1.purchase.json, TD-TC-034157.step2.timeout-reversal.json, TD-TC-034157.step3.timeout-reversal.json, TD-TC-034157.step4.timeout-reversal.json<br>TC-034158 → TD-TC-034158.step1.purchase.json, TD-TC-034158.step2.reversal.json, TD-TC-034158.step3.totals.json<br>TC-034167 → TD-TC-034167.step1.purchase.json, TD-TC-034167.step2.reversal.json<br>TC-034168 → TD-TC-034168.step1.purchase.json, TD-TC-034168.step2.timeout-reversal.json<br>TC-034169 → TD-TC-034169.step1.purchase.json, TD-TC-034169.step2.timeout-reversal.json, TD-TC-034169.step3.timeout-reversal.json<br>TC-034171 → TD-TC-034171.step1.purchase.json, TD-TC-034171.step2.timeout-reversal.json<br>TC-034172 → TD-TC-034172.step1.purchase.json, TD-TC-034172.step2.timeout-reversal.json<br>TC-034173 → TD-TC-034173.step1.purchase.json, TD-TC-034173.step2.timeout-reversal.json, TD-TC-034173.step3.timeout-reversal.json, TD-TC-034173.step4.timeout-reversal.json<br>TC-034174 → TD-TC-034174.step1.purchase.json, TD-TC-034174.step2.reversal.json, TD-TC-034174.step3.totals.json<br>TC-034183 → TD-TC-034183.step1.purchase.json, TD-TC-034183.step2.reversal.json<br>TC-034184 → TD-TC-034184.step1.purchase.json, TD-TC-034184.step2.timeout-reversal.json<br>TC-034185 → TD-TC-034185.step1.purchase.json, TD-TC-034185.step2.timeout-reversal.json, TD-TC-034185.step3.timeout-reversal.json<br>TC-034187 → TD-TC-034187.step1.purchase.json, TD-TC-034187.step2.timeout-reversal.json<br>TC-034188 → TD-TC-034188.step1.purchase.json, TD-TC-034188.step2.timeout-reversal.json<br>TC-034189 → TD-TC-034189.step1.purchase.json, TD-TC-034189.step2.timeout-reversal.json, TD-TC-034189.step3.timeout-reversal.json, TD-TC-034189.step4.timeout-reversal.json<br>TC-034190 → TD-TC-034190.step1.purchase.json, TD-TC-034190.step2.reversal.json, TD-TC-034190.step3.totals.json<br>TC-034199 → TD-TC-034199.step1.purchase.json, TD-TC-034199.step2.reversal.json<br>TC-034200 → TD-TC-034200.step1.purchase.json, TD-TC-034200.step2.timeout-reversal.json<br>TC-034201 → TD-TC-034201.step1.purchase.json, TD-TC-034201.step2.timeout-reversal.json, TD-TC-034201.step3.timeout-reversal.json<br>TC-034203 → TD-TC-034203.step1.purchase.json, TD-TC-034203.step2.timeout-reversal.json<br>TC-034204 → TD-TC-034204.step1.purchase.json, TD-TC-034204.step2.timeout-reversal.json<br>TC-034205 → TD-TC-034205.step1.purchase.json, TD-TC-034205.step2.timeout-reversal.json, TD-TC-034205.step3.timeout-reversal.json, TD-TC-034205.step4.timeout-reversal.json<br>TC-034206 → TD-TC-034206.step1.purchase.json, TD-TC-034206.step2.reversal.json, TD-TC-034206.step3.totals.json<br>TC-034215 → TD-TC-034215.step1.purchase.json, TD-TC-034215.step2.reversal.json<br>TC-034216 → TD-TC-034216.step1.purchase.json, TD-TC-034216.step2.timeout-reversal.json<br>TC-034217 → TD-TC-034217.step1.purchase.json, TD-TC-034217.step2.timeout-reversal.json, TD-TC-034217.step3.timeout-reversal.json<br>TC-034219 → TD-TC-034219.step1.purchase.json, TD-TC-034219.step2.timeout-reversal.json<br>TC-034220 → TD-TC-034220.step1.purchase.json, TD-TC-034220.step2.timeout-reversal.json<br>TC-034221 → TD-TC-034221.step1.purchase.json, TD-TC-034221.step2.timeout-reversal.json, TD-TC-034221.step3.timeout-reversal.json, TD-TC-034221.step4.timeout-reversal.json<br>TC-034222 → TD-TC-034222.step1.purchase.json, TD-TC-034222.step2.reversal.json, TD-TC-034222.step3.totals.json<br>TC-034231 → TD-TC-034231.step1.purchase.json, TD-TC-034231.step2.reversal.json<br>TC-034232 → TD-TC-034232.step1.purchase.json, TD-TC-034232.step2.timeout-reversal.json<br>TC-034233 → TD-TC-034233.step1.purchase.json, TD-TC-034233.step2.timeout-reversal.json, TD-TC-034233.step3.timeout-reversal.json<br>TC-034235 → TD-TC-034235.step1.purchase.json, TD-TC-034235.step2.timeout-reversal.json<br>TC-034236 → TD-TC-034236.step1.purchase.json, TD-TC-034236.step2.timeout-reversal.json<br>TC-034237 → TD-TC-034237.step1.purchase.json, TD-TC-034237.step2.timeout-reversal.json, TD-TC-034237.step3.timeout-reversal.json, TD-TC-034237.step4.timeout-reversal.json<br>TC-034238 → TD-TC-034238.step1.purchase.json, TD-TC-034238.step2.reversal.json, TD-TC-034238.step3.totals.json<br>TC-034259 → TD-TC-034259.step1.auth-only.json, TD-TC-034259.step2.cancellation.json<br>TC-034261 → TD-TC-034261.step1.auth-only.json, TD-TC-034261.step2.completion.json, TD-TC-034261.step3.reversal.json<br>TC-034262 → TD-TC-034262.step1.auth-only.json, TD-TC-034262.step2.completion.json, TD-TC-034262.step3.timeout-reversal.json<br>TC-034267 → TD-TC-034267.step1.auth-only.json, TD-TC-034267.step2.cancellation.json, TD-TC-034267.step3.cancellation.json<br>TC-034268 → TD-TC-034268.step1.auth-only.json, TD-TC-034268.step2.cancellation.json, TD-TC-034268.step3.totals.json<br>TC-034299 → TD-TC-034299.step1.auth-only.json, TD-TC-034299.step2.cancellation.json<br>TC-034301 → TD-TC-034301.step1.auth-only.json, TD-TC-034301.step2.completion.json, TD-TC-034301.step3.reversal.json<br>TC-034302 → TD-TC-034302.step1.auth-only.json, TD-TC-034302.step2.completion.json, TD-TC-034302.step3.timeout-reversal.json<br>TC-034307 → TD-TC-034307.step1.auth-only.json, TD-TC-034307.step2.cancellation.json, TD-TC-034307.step3.cancellation.json<br>TC-034308 → TD-TC-034308.step1.auth-only.json, TD-TC-034308.step2.cancellation.json, TD-TC-034308.step3.totals.json<br>TC-034318 → TD-TC-034318.step1.auth-only.json, TD-TC-034318.step2.cancellation.json<br>TC-034337 → TD-TC-034337.step1.auth-only.json, TD-TC-034337.step2.cancellation.json<br>TC-034339 → TD-TC-034339.step1.auth-only.json, TD-TC-034339.step2.completion.json, TD-TC-034339.step3.reversal.json<br>TC-034340 → TD-TC-034340.step1.auth-only.json, TD-TC-034340.step2.completion.json, TD-TC-034340.step3.timeout-reversal.json<br>TC-034343 → TD-TC-034343.step1.auth-only.json, TD-TC-034343.step2.cancellation.json, TD-TC-034343.step3.cancellation.json<br>TC-034344 → TD-TC-034344.step1.auth-only.json, TD-TC-034344.step2.cancellation.json, TD-TC-034344.step3.totals.json<br>TC-034357 → TD-TC-034357.json<br>TC-034375 → TD-TC-034375.step1.auth-only.json, TD-TC-034375.step2.cancellation.json<br>TC-034377 → TD-TC-034377.step1.auth-only.json, TD-TC-034377.step2.completion.json, TD-TC-034377.step3.reversal.json<br>TC-034378 → TD-TC-034378.step1.auth-only.json, TD-TC-034378.step2.completion.json, TD-TC-034378.step3.timeout-reversal.json<br>TC-034381 → TD-TC-034381.step1.auth-only.json, TD-TC-034381.step2.cancellation.json, TD-TC-034381.step3.cancellation.json<br>TC-034382 → TD-TC-034382.step1.auth-only.json, TD-TC-034382.step2.cancellation.json, TD-TC-034382.step3.totals.json<br>TC-034408 → TD-TC-034408.step1.auth-only.json, TD-TC-034408.step2.cancellation.json<br>TC-034410 → TD-TC-034410.step1.auth-only.json, TD-TC-034410.step2.completion.json, TD-TC-034410.step3.reversal.json<br>TC-034411 → TD-TC-034411.step1.auth-only.json, TD-TC-034411.step2.completion.json, TD-TC-034411.step3.timeout-reversal.json<br>TC-034414 → TD-TC-034414.step1.auth-only.json, TD-TC-034414.step2.cancellation.json, TD-TC-034414.step3.cancellation.json<br>TC-034415 → TD-TC-034415.step1.auth-only.json, TD-TC-034415.step2.cancellation.json, TD-TC-034415.step3.totals.json<br>TC-034441 → TD-TC-034441.step1.auth-only.json, TD-TC-034441.step2.cancellation.json<br>TC-034443 → TD-TC-034443.step1.auth-only.json, TD-TC-034443.step2.completion.json, TD-TC-034443.step3.reversal.json<br>TC-034444 → TD-TC-034444.step1.auth-only.json, TD-TC-034444.step2.completion.json, TD-TC-034444.step3.timeout-reversal.json<br>TC-034447 → TD-TC-034447.step1.auth-only.json, TD-TC-034447.step2.cancellation.json, TD-TC-034447.step3.cancellation.json<br>TC-034448 → TD-TC-034448.step1.auth-only.json, TD-TC-034448.step2.cancellation.json, TD-TC-034448.step3.totals.json<br>TC-034473 → TD-TC-034473.step1.auth-only.json, TD-TC-034473.step2.cancellation.json<br>TC-034475 → TD-TC-034475.step1.auth-only.json, TD-TC-034475.step2.completion.json, TD-TC-034475.step3.reversal.json<br>TC-034476 → TD-TC-034476.step1.auth-only.json, TD-TC-034476.step2.completion.json, TD-TC-034476.step3.timeout-reversal.json<br>TC-034479 → TD-TC-034479.step1.auth-only.json, TD-TC-034479.step2.cancellation.json, TD-TC-034479.step3.cancellation.json<br>TC-034480 → TD-TC-034480.step1.auth-only.json, TD-TC-034480.step2.cancellation.json, TD-TC-034480.step3.totals.json<br>TC-034507 → TD-TC-034507.step1.auth-only.json, TD-TC-034507.step2.cancellation.json<br>TC-034509 → TD-TC-034509.step1.auth-only.json, TD-TC-034509.step2.completion.json, TD-TC-034509.step3.reversal.json<br>TC-034510 → TD-TC-034510.step1.auth-only.json, TD-TC-034510.step2.completion.json, TD-TC-034510.step3.timeout-reversal.json<br>TC-034513 → TD-TC-034513.step1.auth-only.json, TD-TC-034513.step2.cancellation.json, TD-TC-034513.step3.cancellation.json<br>TC-034514 → TD-TC-034514.step1.auth-only.json, TD-TC-034514.step2.cancellation.json, TD-TC-034514.step3.totals.json<br>TC-034523 → TD-TC-034523.json<br>TC-034524 → TD-TC-034524.step1.return.json, TD-TC-034524.step2.totals.json<br>TC-034525 → TD-TC-034525.json<br>TC-034527 → TD-TC-034527.json<br>TC-034528 → TD-TC-034528.step1.return.json, TD-TC-034528.step2.totals.json<br>TC-034529 → TD-TC-034529.json<br>TC-034531 → TD-TC-034531.json<br>TC-034532 → TD-TC-034532.step1.return.json, TD-TC-034532.step2.totals.json<br>TC-034534 → TD-TC-034534.json<br>TC-034535 → TD-TC-034535.step1.return.json, TD-TC-034535.step2.totals.json<br>TC-034537 → TD-TC-034537.json<br>TC-034538 → TD-TC-034538.step1.return.json, TD-TC-034538.step2.totals.json<br>TC-034540 → TD-TC-034540.json<br>TC-034541 → TD-TC-034541.step1.return.json, TD-TC-034541.step2.totals.json<br>TC-034543 → TD-TC-034543.json<br>TC-034544 → TD-TC-034544.step1.return.json, TD-TC-034544.step2.totals.json<br>TC-034546 → TD-TC-034546.json<br>TC-034547 → TD-TC-034547.step1.return.json, TD-TC-034547.step2.totals.json<br>TC-034549 → TD-TC-034549.json<br>TC-034550 → TD-TC-034550.step1.balance-inquiry.json, TD-TC-034550.step2.totals.json<br>TC-034551 → TD-TC-034551.json<br>TC-034553 → TD-TC-034553.json<br>TC-034554 → TD-TC-034554.step1.balance-inquiry.json, TD-TC-034554.step2.totals.json<br>TC-034555 → TD-TC-034555.json<br>TC-034557 → TD-TC-034557.json<br>TC-034558 → TD-TC-034558.step1.balance-inquiry.json, TD-TC-034558.step2.totals.json<br>TC-034560 → TD-TC-034560.json<br>TC-034561 → TD-TC-034561.step1.balance-inquiry.json, TD-TC-034561.step2.totals.json<br>TC-034563 → TD-TC-034563.json<br>TC-034564 → TD-TC-034564.step1.balance-inquiry.json, TD-TC-034564.step2.totals.json<br>TC-034566 → TD-TC-034566.json<br>TC-034567 → TD-TC-034567.step1.balance-inquiry.json, TD-TC-034567.step2.totals.json<br>TC-034569 → TD-TC-034569.json<br>TC-034570 → TD-TC-034570.step1.balance-inquiry.json, TD-TC-034570.step2.totals.json<br>TC-034572 → TD-TC-034572.json<br>TC-034573 → TD-TC-034573.step1.balance-inquiry.json, TD-TC-034573.step2.totals.json<br>TC-034575 → TD-TC-034575.json<br>TC-034576 → TD-TC-034576.step1.sv-activation.json, TD-TC-034576.step2.totals.json<br>TC-034580 → TD-TC-034580.json<br>TC-034581 → TD-TC-034581.step1.sv-activation.json, TD-TC-034581.step2.totals.json<br>TC-034583 → TD-TC-034583.json<br>TC-034584 → TD-TC-034584.step1.sv-activation.json, TD-TC-034584.step2.totals.json<br>TC-034586 → TD-TC-034586.json<br>TC-034587 → TD-TC-034587.step1.sv-activation.json, TD-TC-034587.step2.totals.json<br>TC-034589 → TD-TC-034589.json<br>TC-034590 → TD-TC-034590.step1.sv-activation.json, TD-TC-034590.step2.totals.json<br>TC-034592 → TD-TC-034592.json<br>TC-034593 → TD-TC-034593.step1.sv-activation.json, TD-TC-034593.step2.totals.json<br>TC-034595 → TD-TC-034595.json<br>TC-034596 → TD-TC-034596.step1.sv-deactivation.json, TD-TC-034596.step2.totals.json<br>TC-034600 → TD-TC-034600.json<br>TC-034601 → TD-TC-034601.step1.sv-deactivation.json, TD-TC-034601.step2.totals.json<br>TC-034603 → TD-TC-034603.json<br>TC-034604 → TD-TC-034604.step1.sv-deactivation.json, TD-TC-034604.step2.totals.json<br>TC-034606 → TD-TC-034606.json<br>TC-034607 → TD-TC-034607.step1.sv-deactivation.json, TD-TC-034607.step2.totals.json<br>TC-034609 → TD-TC-034609.json<br>TC-034610 → TD-TC-034610.step1.sv-deactivation.json, TD-TC-034610.step2.totals.json<br>TC-034612 → TD-TC-034612.json<br>TC-034613 → TD-TC-034613.step1.sv-deactivation.json, TD-TC-034613.step2.totals.json<br>TC-034615 → TD-TC-034615.json<br>TC-034616 → TD-TC-034616.step1.sv-balance-merge.json, TD-TC-034616.step2.totals.json<br>TC-034620 → TD-TC-034620.json<br>TC-034621 → TD-TC-034621.step1.sv-balance-merge.json, TD-TC-034621.step2.totals.json<br>TC-034623 → TD-TC-034623.json<br>TC-034624 → TD-TC-034624.step1.sv-balance-merge.json, TD-TC-034624.step2.totals.json<br>TC-034626 → TD-TC-034626.json<br>TC-034627 → TD-TC-034627.step1.sv-balance-merge.json, TD-TC-034627.step2.totals.json<br>TC-034629 → TD-TC-034629.json<br>TC-034630 → TD-TC-034630.step1.sv-balance-merge.json, TD-TC-034630.step2.totals.json<br>TC-034632 → TD-TC-034632.json<br>TC-034633 → TD-TC-034633.step1.sv-balance-merge.json, TD-TC-034633.step2.totals.json<br>TC-034635 → TD-TC-034635.json<br>TC-034636 → TD-TC-034636.step1.sv-replace-card.json, TD-TC-034636.step2.totals.json<br>TC-034640 → TD-TC-034640.json<br>TC-034641 → TD-TC-034641.step1.sv-replace-card.json, TD-TC-034641.step2.totals.json<br>TC-034643 → TD-TC-034643.json<br>TC-034644 → TD-TC-034644.step1.sv-replace-card.json, TD-TC-034644.step2.totals.json<br>TC-034646 → TD-TC-034646.json<br>TC-034647 → TD-TC-034647.step1.sv-replace-card.json, TD-TC-034647.step2.totals.json<br>TC-034649 → TD-TC-034649.json<br>TC-034650 → TD-TC-034650.step1.sv-replace-card.json, TD-TC-034650.step2.totals.json<br>TC-034652 → TD-TC-034652.json<br>TC-034653 → TD-TC-034653.step1.sv-replace-card.json, TD-TC-034653.step2.totals.json<br>TC-034655 → TD-TC-034655.json<br>TC-034656 → TD-TC-034656.step1.sv-recharge.json, TD-TC-034656.step2.totals.json<br>TC-034660 → TD-TC-034660.json<br>TC-034661 → TD-TC-034661.step1.sv-recharge.json, TD-TC-034661.step2.totals.json<br>TC-034663 → TD-TC-034663.json<br>TC-034664 → TD-TC-034664.step1.sv-recharge.json, TD-TC-034664.step2.totals.json<br>TC-034666 → TD-TC-034666.json<br>TC-034667 → TD-TC-034667.step1.sv-recharge.json, TD-TC-034667.step2.totals.json<br>TC-034669 → TD-TC-034669.json<br>TC-034670 → TD-TC-034670.step1.sv-recharge.json, TD-TC-034670.step2.totals.json<br>TC-034672 → TD-TC-034672.json<br>TC-034673 → TD-TC-034673.step1.sv-recharge.json, TD-TC-034673.step2.totals.json<br>TC-034690 → TD-TC-034690.step1.purchase.json, TD-TC-034690.step2.reversal.json, TD-TC-034690.step3.reversal.json<br>TC-034692 → TD-TC-034692.step1.purchase.json, TD-TC-034692.step2.reversal.json, TD-TC-034692.step3.reversal.json<br>TC-034694 → TD-TC-034694.step1.purchase.json, TD-TC-034694.step2.reversal.json, TD-TC-034694.step3.reversal.json<br>TC-034696 → TD-TC-034696.step1.purchase.json, TD-TC-034696.step2.reversal.json, TD-TC-034696.step3.reversal.json<br>TC-034698 → TD-TC-034698.step1.purchase.json, TD-TC-034698.step2.reversal.json, TD-TC-034698.step3.reversal.json<br>TC-034700 → TD-TC-034700.step1.purchase.json, TD-TC-034700.step2.reversal.json, TD-TC-034700.step3.reversal.json<br>TC-034702 → TD-TC-034702.step1.purchase.json, TD-TC-034702.step2.reversal.json, TD-TC-034702.step3.reversal.json<br>TC-034719 → TD-TC-034719.json<br>TC-034720 → TD-TC-034720.json<br>TC-034721 → TD-TC-034721.json<br>TC-034722 → TD-TC-034722.json<br>TC-034723 → TD-TC-034723.json<br>TC-034724 → TD-TC-034724.json<br>TC-034725 → TD-TC-034725.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** one stated Response Code per step<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034123** (BR56_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-034123.step1.purchase.json`, `TD-TC-034123.step2.reversal.json`, `TD-TC-034123.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034123.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565156506298021`**<br>• **Card Discretionary Block Data** = **`29102019370907588610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341231`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-034123.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5565156506298021`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`341231`**<br>• **Approval Number** = **`QKJ7TI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-034123.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ZA0ICOAX`**<br>• **Software Version** = **`8BBHE73E`**<br>• **Firmware Version** = **`Y4NK7RJB`**<br>• **Sequence Number** = **`341232`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction. ❌<br>• **Actual** = `step 2 expected_response` = `null` ❌<br>• **Expected** = State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** one stated Response Code per step<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 14](<../../../../30_11_11_full_run/hrs_stored_value/test_cases/test_cases.jsonl#L14>)) → `step 2 expected_response`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-034242 → TD-TC-034242.json<br>TC-034248 → TD-TC-034248.json<br>TC-034249 → TD-TC-034249.json<br>TC-034257 → TD-TC-034257.json<br>TC-034281 → TD-TC-034281.json<br>TC-034287 → TD-TC-034287.json<br>TC-034288 → TD-TC-034288.json<br>TC-034296 → TD-TC-034296.json<br>TC-034320 → TD-TC-034320.json<br>TC-034327 → TD-TC-034327.json<br>TC-034335 → TD-TC-034335.json<br>TC-034358 → TD-TC-034358.json<br>TC-034365 → TD-TC-034365.json<br>TC-034373 → TD-TC-034373.json<br>TC-034391 → TD-TC-034391.json<br>TC-034398 → TD-TC-034398.json<br>TC-034406 → TD-TC-034406.json<br>TC-034424 → TD-TC-034424.json<br>TC-034431 → TD-TC-034431.json<br>TC-034439 → TD-TC-034439.json<br>TC-034457 → TD-TC-034457.json<br>TC-034464 → TD-TC-034464.json<br>TC-034472 → TD-TC-034472.json<br>TC-034490 → TD-TC-034490.json<br>TC-034497 → TD-TC-034497.json<br>TC-034505 → TD-TC-034505.json<br>TC-034733 → TD-TC-034733.json<br>TC-034734 → TD-TC-034734.json<br>TC-034735 → TD-TC-034735.json<br>TC-034736 → TD-TC-034736.json<br>TC-034737 → TD-TC-034737.json<br>TC-034738 → TD-TC-034738.json<br>TC-034740 → TD-TC-034740.json<br>TC-034741 → TD-TC-034741.json<br>TC-034744 → TD-TC-034744.json<br>TC-034745 → TD-TC-034745.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034242** (BR56_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-034242.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5533766283884287`**<br>• **Card Discretionary Block Data** = **`31112010290435572110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`342421`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/hrs_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-034743 → TD-TC-034743.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034743** (BR56_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-034743.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560993686365617`**<br>• **Card Discretionary Block Data** = **`31032015322861708410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347431`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/hrs_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-034209`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 034 (response); request Segment 111 Table 049.**<br><br>Worklist main A7 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-046 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 034 returned by the host only under the rule's condition<br><br>**Recorded review:** `987aa342`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 034 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-046 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 034 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-034209`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 038 (response); request Segment 111 Table 049.**<br><br>Worklist main A8 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-051 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 038 returned by the host only under the rule's condition<br><br>**Recorded review:** `82003c24`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 038 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-051 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 038 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-034209`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 039 (response); request Segment 111 Table 049.**<br><br>Worklist main A9 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 039 returned by the host only under the rule's condition<br><br>**Recorded review:** `e458e659`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 039 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 039 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-034209`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 044 (response); request Segment 111 Table 049.**<br><br>Worklist main A10 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-060 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 044 returned by the host only under the rule's condition<br><br>**Recorded review:** `4149d0d0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 044 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-060 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 044 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-034209`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 045 (response); request Segment 111 Table 049.**<br><br>Worklist main A11 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 045 returned by the host only under the rule's condition<br><br>**Recorded review:** `c493f5c3`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 045 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 045 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-034209`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 046 (response); request Segment 111 Table 049.**<br><br>Worklist main A12 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-062 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 046 returned by the host only under the rule's condition<br><br>**Recorded review:** `450cf3c1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 046 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-062 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 046 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-034209`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 047 (response); request Segment 111 Table 049.**<br><br>Worklist main A13 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-063 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 047 returned by the host only under the rule's condition<br><br>**Recorded review:** `740a1d66`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 047 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-034209, TC-034210, TC-034211; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-063 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 047 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-034111`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-034111; 078 is an Appendix E 2b code ('Phone Stored value', compendium p.275), so the validator's expectation of 020 Credit does not fit a stored value card, but 079 'Stored value' also exists - which card type this program uses needs SME.<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `5f8da763`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034111** (BR56_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-034111.step1.purchase.json`, `TD-TC-034111.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-034111; 078 is an Appendix E 2b code ('Phone Stored value', compendium p.275), so the validator's expectation of 020 Credit does not fit a stored value card, but 079 'Stored value' also exists - which card type this program uses needs SME. ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-034110`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-034110; 078 is an Appendix E 2b code ('Phone Stored value', compendium p.275), so the validator's expectation of 020 Credit does not fit a stored value card, but 079 'Stored value' also exists - which card type this program uses needs SME.<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `65b41a89`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034110** (BR56_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034110.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-034110; 078 is an Appendix E 2b code ('Phone Stored value', compendium p.275), so the validator's expectation of 020 Credit does not fit a stored value card, but 079 'Stored value' also exists - which card type this program uses needs SME. ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-034209`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TC-034209 (Table 005 entry mode 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `95fdb269`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034209** (BR56_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0732` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-034209 (Table 005 entry mode 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-034255`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened both steps of TC-034255; step 1 auth-only has Segment 130, the completion has none; no rule opened decides it.<br><br>**Action:** BUYPASS to state whether a completion of an EMV authorization carries Segment 130<br><br>**Recorded review:** `0269bf10`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034255** (BR56_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-034255.step1.auth-only.json`, `TD-TC-034255.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both steps of TC-034255; step 1 auth-only has Segment 130, the completion has none; no rule opened decides it. ⚠️<br><br>**Step 4: Action.** BUYPASS to state whether a completion of an EMV authorization carries Segment 130

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-034269`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened all steps of TC-034269 (auth-only, completion, totals); CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion.<br><br>**Action:** BUYPASS to state whether the AO bucket is sent after completion<br><br>**Recorded review:** `8422679b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034269** (BR56_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-034269.step1.auth-only.json`, `TD-TC-034269.step2.completion.json`, `TD-TC-034269.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → Card Label`<br><br>**Step 2: What the test data sends / setup.** `CC  count 00001 amount 00000000 (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened all steps of TC-034269 (auth-only, completion, totals); CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion. ⚠️<br><br>**Step 4: Action.** BUYPASS to state whether the AO bucket is sent after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-034524`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened TC-034524; Merchandise Return gives +count/-amount (CODE-RULE-052), a negative net amount whose sign ATL105 does not define - to confirm with BUYPASS.<br><br>**Action:** sign of a negative net amount not defined<br><br>**Recorded review:** `0323fcee`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034524** (BR56_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-034524.step1.return.json`, `TD-TC-034524.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TC-034524; Merchandise Return gives +count/-amount (CODE-RULE-052), a negative net amount whose sign ATL105 does not define - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** sign of a negative net amount not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-034112 → TD-TC-034112.step1.purchase.json, TD-TC-034112.step2.reversal.json<br>TC-034114 → TD-TC-034114.step1.purchase.json, TD-TC-034114.step2.timeout-reversal.json<br>TC-034129 → TD-TC-034129.step1.purchase.json, TD-TC-034129.step2.reversal.json<br>TC-034131 → TD-TC-034131.step1.purchase.json, TD-TC-034131.step2.timeout-reversal.json<br>TC-034147 → TD-TC-034147.step1.purchase.json, TD-TC-034147.step2.reversal.json<br>TC-034149 → TD-TC-034149.step1.purchase.json, TD-TC-034149.step2.timeout-reversal.json<br>TC-034163 → TD-TC-034163.step1.purchase.json, TD-TC-034163.step2.reversal.json<br>TC-034165 → TD-TC-034165.step1.purchase.json, TD-TC-034165.step2.timeout-reversal.json<br>TC-034179 → TD-TC-034179.step1.purchase.json, TD-TC-034179.step2.reversal.json<br>TC-034181 → TD-TC-034181.step1.purchase.json, TD-TC-034181.step2.timeout-reversal.json<br>TC-034195 → TD-TC-034195.step1.purchase.json, TD-TC-034195.step2.reversal.json<br>TC-034197 → TD-TC-034197.step1.purchase.json, TD-TC-034197.step2.timeout-reversal.json<br>TC-034211 → TD-TC-034211.step1.purchase.json, TD-TC-034211.step2.reversal.json<br>TC-034213 → TD-TC-034213.step1.purchase.json, TD-TC-034213.step2.timeout-reversal.json<br>TC-034227 → TD-TC-034227.step1.purchase.json, TD-TC-034227.step2.reversal.json<br>TC-034229 → TD-TC-034229.step1.purchase.json, TD-TC-034229.step2.timeout-reversal.json<br>TC-034254 → TD-TC-034254.step1.auth-only.json, TD-TC-034254.step2.cancellation.json<br>TC-034256 → TD-TC-034256.step1.auth-only.json, TD-TC-034256.step2.completion.json<br>TC-034293 → TD-TC-034293.step1.auth-only.json, TD-TC-034293.step2.cancellation.json<br>TC-034295 → TD-TC-034295.step1.auth-only.json, TD-TC-034295.step2.completion.json<br>TC-034332 → TD-TC-034332.step1.auth-only.json, TD-TC-034332.step2.cancellation.json<br>TC-034334 → TD-TC-034334.step1.auth-only.json, TD-TC-034334.step2.completion.json<br>TC-034370 → TD-TC-034370.step1.auth-only.json, TD-TC-034370.step2.cancellation.json<br>TC-034372 → TD-TC-034372.step1.auth-only.json, TD-TC-034372.step2.completion.json<br>TC-034403 → TD-TC-034403.step1.auth-only.json, TD-TC-034403.step2.cancellation.json<br>TC-034405 → TD-TC-034405.step1.auth-only.json, TD-TC-034405.step2.completion.json<br>TC-034436 → TD-TC-034436.step1.auth-only.json, TD-TC-034436.step2.cancellation.json<br>TC-034438 → TD-TC-034438.step1.auth-only.json, TD-TC-034438.step2.completion.json<br>TC-034469 → TD-TC-034469.step1.auth-only.json, TD-TC-034469.step2.cancellation.json<br>TC-034471 → TD-TC-034471.step1.auth-only.json, TD-TC-034471.step2.completion.json<br>TC-034502 → TD-TC-034502.step1.auth-only.json, TD-TC-034502.step2.cancellation.json<br>TC-034504 → TD-TC-034504.step1.auth-only.json, TD-TC-034504.step2.completion.json<br>TC-034736 → TD-TC-034736.json<br>TC-034742 → TD-TC-034742.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034112** (BR56_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-034112.step1.purchase.json`, `TD-TC-034112.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-034112.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-034356`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-034356 (Transaction Type C, card type 078). The validator cites the credit-card list (Section 10.1.2); ATL105 2026-3 Section 10.7.3 (PDF p.126) lists the transactions supported for SVC processing and Mail/Phone Reversal is not among them, so the test's premise is in ATL105.<br><br>**Conclusion:** premise stated by ATL105 for SVC processing<br><br>**Recorded review:** `e4a024b6`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034356** (BR56_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 HRS Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-034356.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported on a stored value card` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-034356 (Transaction Type C, card type 078). The validator cites the credit-card list (Section 10.1.2); ATL105 2026-3 Section 10.7.3 (PDF p.126) lists the transactions supported for SVC processing and Mail/Phone Reversal is not among them, so the test's premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated by ATL105 for SVC processing

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-034735`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TC-034735; its objective is 'Required field Terminal Identifier omitted' and the field is absent, so there is no generated different terminal (precedent: C-07 on omission tests is rejected).<br><br>**Conclusion:** no 'different terminal' in this test<br><br>**Recorded review:** `d71da0e6`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/hrs_stored_value/HRS_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034735** (BR56_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-034735.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `(absent - deliberately omitted)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-034735; its objective is 'Required field Terminal Identifier omitted' and the field is absent, so there is no generated different terminal (precedent: C-07 on omission tests is rejected).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** no 'different terminal' in this test

</td>
</tr>
</tbody>
</table>
