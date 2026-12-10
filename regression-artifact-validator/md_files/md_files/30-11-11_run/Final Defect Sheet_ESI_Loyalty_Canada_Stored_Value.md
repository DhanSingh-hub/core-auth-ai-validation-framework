# Run Set 30-11-2026: Defect Sheet (ESI Loyalty (Canada) Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-ed6f951890`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `esi_loyalty_canada_stored_value:main:20261130-222235-6a5f05` (status `finalized`)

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

**Main:** [ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md>)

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

28-30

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

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

28-30

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 7 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `esi_loyalty_canada_stored_value@20261130-222235-6a5f05`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-021788 → TD-TC-021788.step1.purchase.json, TD-TC-021788.step2.reversal.json<br>TC-021789 → TD-TC-021789.step1.purchase.json, TD-TC-021789.step2.reversal.json<br>TC-021790 → TD-TC-021790.step1.purchase.json, TD-TC-021790.step2.timeout-reversal.json<br>TC-021791 → TD-TC-021791.step1.purchase.json, TD-TC-021791.step2.timeout-reversal.json<br>TC-021793 → TD-TC-021793.step1.purchase.json, TD-TC-021793.step2.reversal.json<br>TC-021794 → TD-TC-021794.step1.purchase.json, TD-TC-021794.step2.timeout-reversal.json<br>TC-021795 → TD-TC-021795.step1.purchase.json, TD-TC-021795.step2.timeout-reversal.json, TD-TC-021795.step3.timeout-reversal.json<br>TC-021796 → TD-TC-021796.step1.purchase.json, TD-TC-021796.step2.timeout-reversal.json<br>TC-021797 → TD-TC-021797.step1.purchase.json, TD-TC-021797.step2.timeout-reversal.json<br>TC-021798 → TD-TC-021798.step1.purchase.json, TD-TC-021798.step2.timeout-reversal.json<br>TC-021799 → TD-TC-021799.step1.purchase.json, TD-TC-021799.step2.timeout-reversal.json, TD-TC-021799.step3.timeout-reversal.json, TD-TC-021799.step4.timeout-reversal.json<br>TC-021800 → TD-TC-021800.step1.purchase.json, TD-TC-021800.step2.reversal.json, TD-TC-021800.step3.totals.json<br>TC-021804 → TD-TC-021804.step1.purchase.json, TD-TC-021804.step2.reversal.json<br>TC-021805 → TD-TC-021805.step1.purchase.json, TD-TC-021805.step2.reversal.json<br>TC-021806 → TD-TC-021806.step1.purchase.json, TD-TC-021806.step2.timeout-reversal.json<br>TC-021807 → TD-TC-021807.step1.purchase.json, TD-TC-021807.step2.timeout-reversal.json<br>TC-021809 → TD-TC-021809.step1.purchase.json, TD-TC-021809.step2.reversal.json<br>TC-021810 → TD-TC-021810.step1.purchase.json, TD-TC-021810.step2.timeout-reversal.json<br>TC-021811 → TD-TC-021811.step1.purchase.json, TD-TC-021811.step2.timeout-reversal.json, TD-TC-021811.step3.timeout-reversal.json<br>TC-021812 → TD-TC-021812.step1.purchase.json, TD-TC-021812.step2.timeout-reversal.json<br>TC-021813 → TD-TC-021813.step1.purchase.json, TD-TC-021813.step2.timeout-reversal.json<br>TC-021814 → TD-TC-021814.step1.purchase.json, TD-TC-021814.step2.timeout-reversal.json<br>TC-021815 → TD-TC-021815.step1.purchase.json, TD-TC-021815.step2.timeout-reversal.json, TD-TC-021815.step3.timeout-reversal.json, TD-TC-021815.step4.timeout-reversal.json<br>TC-021816 → TD-TC-021816.step1.purchase.json, TD-TC-021816.step2.reversal.json, TD-TC-021816.step3.totals.json<br>TC-021820 → TD-TC-021820.step1.purchase.json, TD-TC-021820.step2.reversal.json<br>TC-021821 → TD-TC-021821.step1.purchase.json, TD-TC-021821.step2.reversal.json<br>TC-021822 → TD-TC-021822.step1.purchase.json, TD-TC-021822.step2.timeout-reversal.json<br>TC-021823 → TD-TC-021823.step1.purchase.json, TD-TC-021823.step2.timeout-reversal.json<br>TC-021825 → TD-TC-021825.step1.purchase.json, TD-TC-021825.step2.reversal.json<br>TC-021826 → TD-TC-021826.step1.purchase.json, TD-TC-021826.step2.timeout-reversal.json<br>TC-021827 → TD-TC-021827.step1.purchase.json, TD-TC-021827.step2.timeout-reversal.json, TD-TC-021827.step3.timeout-reversal.json<br>TC-021828 → TD-TC-021828.step1.purchase.json, TD-TC-021828.step2.timeout-reversal.json<br>TC-021829 → TD-TC-021829.step1.purchase.json, TD-TC-021829.step2.timeout-reversal.json<br>TC-021830 → TD-TC-021830.step1.purchase.json, TD-TC-021830.step2.timeout-reversal.json<br>TC-021831 → TD-TC-021831.step1.purchase.json, TD-TC-021831.step2.timeout-reversal.json, TD-TC-021831.step3.timeout-reversal.json, TD-TC-021831.step4.timeout-reversal.json<br>TC-021832 → TD-TC-021832.step1.purchase.json, TD-TC-021832.step2.reversal.json, TD-TC-021832.step3.totals.json<br>TC-022012 → TD-TC-022012.step1.auth-only.json, TD-TC-022012.step2.cancellation.json<br>TC-022013 → TD-TC-022013.step1.auth-only.json, TD-TC-022013.step2.cancellation.json<br>TC-022018 → TD-TC-022018.step1.auth-only.json, TD-TC-022018.step2.cancellation.json<br>TC-022020 → TD-TC-022020.step1.auth-only.json, TD-TC-022020.step2.completion.json, TD-TC-022020.step3.reversal.json<br>TC-022021 → TD-TC-022021.step1.auth-only.json, TD-TC-022021.step2.completion.json, TD-TC-022021.step3.timeout-reversal.json<br>TC-022024 → TD-TC-022024.step1.auth-only.json, TD-TC-022024.step2.cancellation.json, TD-TC-022024.step3.cancellation.json<br>TC-022025 → TD-TC-022025.step1.auth-only.json, TD-TC-022025.step2.cancellation.json, TD-TC-022025.step3.totals.json<br>TC-022045 → TD-TC-022045.step1.auth-only.json, TD-TC-022045.step2.cancellation.json<br>TC-022046 → TD-TC-022046.step1.auth-only.json, TD-TC-022046.step2.cancellation.json<br>TC-022051 → TD-TC-022051.step1.auth-only.json, TD-TC-022051.step2.cancellation.json<br>TC-022053 → TD-TC-022053.step1.auth-only.json, TD-TC-022053.step2.completion.json, TD-TC-022053.step3.reversal.json<br>TC-022054 → TD-TC-022054.step1.auth-only.json, TD-TC-022054.step2.completion.json, TD-TC-022054.step3.timeout-reversal.json<br>TC-022057 → TD-TC-022057.step1.auth-only.json, TD-TC-022057.step2.cancellation.json, TD-TC-022057.step3.cancellation.json<br>TC-022058 → TD-TC-022058.step1.auth-only.json, TD-TC-022058.step2.cancellation.json, TD-TC-022058.step3.totals.json<br>TC-022078 → TD-TC-022078.step1.auth-only.json, TD-TC-022078.step2.cancellation.json<br>TC-022079 → TD-TC-022079.step1.auth-only.json, TD-TC-022079.step2.cancellation.json<br>TC-022083 → TD-TC-022083.step1.auth-only.json, TD-TC-022083.step2.cancellation.json<br>TC-022085 → TD-TC-022085.step1.auth-only.json, TD-TC-022085.step2.completion.json, TD-TC-022085.step3.reversal.json<br>TC-022086 → TD-TC-022086.step1.auth-only.json, TD-TC-022086.step2.completion.json, TD-TC-022086.step3.timeout-reversal.json<br>TC-022089 → TD-TC-022089.step1.auth-only.json, TD-TC-022089.step2.cancellation.json, TD-TC-022089.step3.cancellation.json<br>TC-022090 → TD-TC-022090.step1.auth-only.json, TD-TC-022090.step2.cancellation.json, TD-TC-022090.step3.totals.json<br>TC-022308 → TD-TC-022308.step1.purchase.json, TD-TC-022308.step2.reversal.json, TD-TC-022308.step3.reversal.json<br>TC-022310 → TD-TC-022310.step1.purchase.json, TD-TC-022310.step2.reversal.json, TD-TC-022310.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-021788.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1127' (November 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2711'; the file repeats '1127', which read as YYMM is month '27' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2711 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021788** (BR24_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-021788.step1.purchase.json`, `TD-TC-021788.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021788.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5565260756121022`**<br>• **Card Discretionary Block Data** = **`1127`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217881`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-021788.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5565260756121022`**<br>• **Card Discretionary Block Data** = **`1127`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`Y1JVVM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-021788.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1127' (November 2027). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2711'; the file repeats '1127', which read as YYMM is month '27' - not a valid month. ❌<br>• **Actual** = `1127` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2711` - the expiry as YYMM (the original's MMYY `1127` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2711 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-021788.step2.reversal.json line 15](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-021788.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-021733 → TD-TC-021733.step1.purchase.json, TD-TC-021733.step2.reversal.json, TD-TC-021733.step3.totals.json<br>TC-021734 → TD-TC-021734.step1.purchase.json, TD-TC-021734.step2.totals.json<br>TC-021750 → TD-TC-021750.step1.purchase.json, TD-TC-021750.step2.reversal.json, TD-TC-021750.step3.totals.json<br>TC-021751 → TD-TC-021751.step1.purchase.json, TD-TC-021751.step2.totals.json<br>TC-021768 → TD-TC-021768.step1.purchase.json, TD-TC-021768.step2.reversal.json, TD-TC-021768.step3.totals.json<br>TC-021769 → TD-TC-021769.step1.purchase.json, TD-TC-021769.step2.totals.json<br>TC-021784 → TD-TC-021784.step1.purchase.json, TD-TC-021784.step2.reversal.json, TD-TC-021784.step3.totals.json<br>TC-021785 → TD-TC-021785.step1.purchase.json, TD-TC-021785.step2.totals.json<br>TC-021800 → TD-TC-021800.step1.purchase.json, TD-TC-021800.step2.reversal.json, TD-TC-021800.step3.totals.json<br>TC-021801 → TD-TC-021801.step1.purchase.json, TD-TC-021801.step2.totals.json<br>TC-021816 → TD-TC-021816.step1.purchase.json, TD-TC-021816.step2.reversal.json, TD-TC-021816.step3.totals.json<br>TC-021817 → TD-TC-021817.step1.purchase.json, TD-TC-021817.step2.totals.json<br>TC-021832 → TD-TC-021832.step1.purchase.json, TD-TC-021832.step2.reversal.json, TD-TC-021832.step3.totals.json<br>TC-021833 → TD-TC-021833.step1.purchase.json, TD-TC-021833.step2.totals.json<br>TC-021848 → TD-TC-021848.step1.purchase.json, TD-TC-021848.step2.reversal.json, TD-TC-021848.step3.totals.json<br>TC-021849 → TD-TC-021849.step1.purchase.json, TD-TC-021849.step2.totals.json<br>TC-021879 → TD-TC-021879.step1.auth-only.json, TD-TC-021879.step2.completion.json, TD-TC-021879.step3.totals.json<br>TC-021880 → TD-TC-021880.step1.auth-only.json, TD-TC-021880.step2.totals.json<br>TC-021919 → TD-TC-021919.step1.auth-only.json, TD-TC-021919.step2.completion.json, TD-TC-021919.step3.totals.json<br>TC-021920 → TD-TC-021920.step1.auth-only.json, TD-TC-021920.step2.totals.json<br>TC-021955 → TD-TC-021955.step1.auth-only.json, TD-TC-021955.step2.completion.json, TD-TC-021955.step3.totals.json<br>TC-021956 → TD-TC-021956.step1.auth-only.json, TD-TC-021956.step2.totals.json<br>TC-021993 → TD-TC-021993.step1.auth-only.json, TD-TC-021993.step2.completion.json, TD-TC-021993.step3.totals.json<br>TC-021994 → TD-TC-021994.step1.auth-only.json, TD-TC-021994.step2.totals.json<br>TC-022026 → TD-TC-022026.step1.auth-only.json, TD-TC-022026.step2.completion.json, TD-TC-022026.step3.totals.json<br>TC-022027 → TD-TC-022027.step1.auth-only.json, TD-TC-022027.step2.totals.json<br>TC-022059 → TD-TC-022059.step1.auth-only.json, TD-TC-022059.step2.completion.json, TD-TC-022059.step3.totals.json<br>TC-022060 → TD-TC-022060.step1.auth-only.json, TD-TC-022060.step2.totals.json<br>TC-022091 → TD-TC-022091.step1.auth-only.json, TD-TC-022091.step2.completion.json, TD-TC-022091.step3.totals.json<br>TC-022092 → TD-TC-022092.step1.auth-only.json, TD-TC-022092.step2.totals.json<br>TC-022125 → TD-TC-022125.step1.auth-only.json, TD-TC-022125.step2.completion.json, TD-TC-022125.step3.totals.json<br>TC-022126 → TD-TC-022126.step1.auth-only.json, TD-TC-022126.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** no category bucket (net count 0), Grand Total 00000000<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**SEG-RULE-058** (compendium p.39) [AI review]: "its category total is not sent" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021733** (BR24_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-021733.step1.purchase.json`, `TD-TC-021733.step2.reversal.json`, `TD-TC-021733.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021733.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560924951145913`**<br>• **Card Discretionary Block Data** = **`29092016548961574510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-021733.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560924951145913`**<br>• **Card Discretionary Block Data** = **`2909`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217331`**<br>• **Approval Number** = **`NCGS5H`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-021733.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`DXZ4XKE3`**<br>• **Software Version** = **`M4RR5B3K`**<br>• **Firmware Version** = **`0QTXQK55`**<br>• **Sequence Number** = **`217332`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** no category bucket (net count 0), Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-021733.step3.totals.json line 5](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-021733.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-022355 → TD-TC-022355.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-022355.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533189660181104' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**ELEM-A-RULE-003** (compendium p.79) [AI review]: "variable, ≤24 bytes" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-003** (compendium p.79): "Non-TransArmor request Account Number (2) → variable, ≤24 bytes. p13-23/24" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022355** (BR24_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-022355.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533189660181104`** ❌<br>• **Card Discretionary Block Data** = **`27102012213276197110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223551`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-022355.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533189660181104' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5533189660181104` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** exactly 24 characters<br><br>**Check by hand:** step 1, [TD-TC-022355.json line 14](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-022355.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-021722 → TD-TC-021722.step1.purchase.json, TD-TC-021722.step2.reversal.json<br>TC-021723 → TD-TC-021723.step1.purchase.json, TD-TC-021723.step2.timeout-reversal.json<br>TC-021724 → TD-TC-021724.step1.purchase.json, TD-TC-021724.step2.timeout-reversal.json<br>TC-021728 → TD-TC-021728.step1.purchase.json, TD-TC-021728.step2.timeout-reversal.json, TD-TC-021728.step3.timeout-reversal.json<br>TC-021729 → TD-TC-021729.step1.purchase.json, TD-TC-021729.step2.timeout-reversal.json<br>TC-021738 → TD-TC-021738.step1.purchase.json, TD-TC-021738.step2.reversal.json<br>TC-021739 → TD-TC-021739.step1.purchase.json, TD-TC-021739.step2.reversal.json<br>TC-021740 → TD-TC-021740.step1.purchase.json, TD-TC-021740.step2.timeout-reversal.json<br>TC-021741 → TD-TC-021741.step1.purchase.json, TD-TC-021741.step2.timeout-reversal.json<br>TC-021745 → TD-TC-021745.step1.purchase.json, TD-TC-021745.step2.timeout-reversal.json, TD-TC-021745.step3.timeout-reversal.json<br>TC-021746 → TD-TC-021746.step1.purchase.json, TD-TC-021746.step2.timeout-reversal.json<br>TC-021756 → TD-TC-021756.step1.purchase.json, TD-TC-021756.step2.reversal.json<br>TC-021757 → TD-TC-021757.step1.purchase.json, TD-TC-021757.step2.reversal.json<br>TC-021758 → TD-TC-021758.step1.purchase.json, TD-TC-021758.step2.timeout-reversal.json<br>TC-021759 → TD-TC-021759.step1.purchase.json, TD-TC-021759.step2.timeout-reversal.json<br>TC-021763 → TD-TC-021763.step1.purchase.json, TD-TC-021763.step2.timeout-reversal.json, TD-TC-021763.step3.timeout-reversal.json<br>TC-021764 → TD-TC-021764.step1.purchase.json, TD-TC-021764.step2.timeout-reversal.json<br>TC-021772 → TD-TC-021772.step1.purchase.json, TD-TC-021772.step2.reversal.json<br>TC-021773 → TD-TC-021773.step1.purchase.json, TD-TC-021773.step2.reversal.json<br>TC-021774 → TD-TC-021774.step1.purchase.json, TD-TC-021774.step2.timeout-reversal.json<br>TC-021775 → TD-TC-021775.step1.purchase.json, TD-TC-021775.step2.timeout-reversal.json<br>TC-021779 → TD-TC-021779.step1.purchase.json, TD-TC-021779.step2.timeout-reversal.json, TD-TC-021779.step3.timeout-reversal.json<br>TC-021780 → TD-TC-021780.step1.purchase.json, TD-TC-021780.step2.timeout-reversal.json<br>TC-021788 → TD-TC-021788.step1.purchase.json, TD-TC-021788.step2.reversal.json<br>TC-021789 → TD-TC-021789.step1.purchase.json, TD-TC-021789.step2.reversal.json<br>TC-021790 → TD-TC-021790.step1.purchase.json, TD-TC-021790.step2.timeout-reversal.json<br>TC-021791 → TD-TC-021791.step1.purchase.json, TD-TC-021791.step2.timeout-reversal.json<br>TC-021795 → TD-TC-021795.step1.purchase.json, TD-TC-021795.step2.timeout-reversal.json, TD-TC-021795.step3.timeout-reversal.json<br>TC-021796 → TD-TC-021796.step1.purchase.json, TD-TC-021796.step2.timeout-reversal.json<br>TC-021804 → TD-TC-021804.step1.purchase.json, TD-TC-021804.step2.reversal.json<br>TC-021805 → TD-TC-021805.step1.purchase.json, TD-TC-021805.step2.reversal.json<br>TC-021806 → TD-TC-021806.step1.purchase.json, TD-TC-021806.step2.timeout-reversal.json<br>TC-021807 → TD-TC-021807.step1.purchase.json, TD-TC-021807.step2.timeout-reversal.json<br>TC-021811 → TD-TC-021811.step1.purchase.json, TD-TC-021811.step2.timeout-reversal.json, TD-TC-021811.step3.timeout-reversal.json<br>TC-021812 → TD-TC-021812.step1.purchase.json, TD-TC-021812.step2.timeout-reversal.json<br>TC-021820 → TD-TC-021820.step1.purchase.json, TD-TC-021820.step2.reversal.json<br>TC-021821 → TD-TC-021821.step1.purchase.json, TD-TC-021821.step2.reversal.json<br>TC-021822 → TD-TC-021822.step1.purchase.json, TD-TC-021822.step2.timeout-reversal.json<br>TC-021823 → TD-TC-021823.step1.purchase.json, TD-TC-021823.step2.timeout-reversal.json<br>TC-021827 → TD-TC-021827.step1.purchase.json, TD-TC-021827.step2.timeout-reversal.json, TD-TC-021827.step3.timeout-reversal.json<br>TC-021828 → TD-TC-021828.step1.purchase.json, TD-TC-021828.step2.timeout-reversal.json<br>TC-021836 → TD-TC-021836.step1.purchase.json, TD-TC-021836.step2.reversal.json<br>TC-021837 → TD-TC-021837.step1.purchase.json, TD-TC-021837.step2.reversal.json<br>TC-021838 → TD-TC-021838.step1.purchase.json, TD-TC-021838.step2.timeout-reversal.json<br>TC-021839 → TD-TC-021839.step1.purchase.json, TD-TC-021839.step2.timeout-reversal.json<br>TC-021843 → TD-TC-021843.step1.purchase.json, TD-TC-021843.step2.timeout-reversal.json, TD-TC-021843.step3.timeout-reversal.json<br>TC-021844 → TD-TC-021844.step1.purchase.json, TD-TC-021844.step2.timeout-reversal.json<br>TC-021863 → TD-TC-021863.step1.auth-only.json, TD-TC-021863.step2.cancellation.json<br>TC-021864 → TD-TC-021864.step1.auth-only.json, TD-TC-021864.step2.cancellation.json<br>TC-021865 → TD-TC-021865.step1.auth-only.json, TD-TC-021865.step2.completion.json<br>TC-021866 → TD-TC-021866.step1.auth-only.json, TD-TC-021866.step2.completion.json<br>TC-021877 → TD-TC-021877.step1.auth-only.json, TD-TC-021877.step2.cancellation.json, TD-TC-021877.step3.cancellation.json<br>TC-021885 → TD-TC-021885.step1.auth-only.json, TD-TC-021885.step2.completion.json<br>TC-021902 → TD-TC-021902.step1.auth-only.json, TD-TC-021902.step2.cancellation.json<br>TC-021903 → TD-TC-021903.step1.auth-only.json, TD-TC-021903.step2.cancellation.json<br>TC-021904 → TD-TC-021904.step1.auth-only.json, TD-TC-021904.step2.completion.json<br>TC-021905 → TD-TC-021905.step1.auth-only.json, TD-TC-021905.step2.completion.json<br>TC-021917 → TD-TC-021917.step1.auth-only.json, TD-TC-021917.step2.cancellation.json, TD-TC-021917.step3.cancellation.json<br>TC-021923 → TD-TC-021923.step1.auth-only.json, TD-TC-021923.step2.completion.json<br>TC-021941 → TD-TC-021941.step1.auth-only.json, TD-TC-021941.step2.cancellation.json<br>TC-021942 → TD-TC-021942.step1.auth-only.json, TD-TC-021942.step2.cancellation.json<br>TC-021943 → TD-TC-021943.step1.auth-only.json, TD-TC-021943.step2.completion.json<br>TC-021944 → TD-TC-021944.step1.auth-only.json, TD-TC-021944.step2.completion.json<br>TC-021953 → TD-TC-021953.step1.auth-only.json, TD-TC-021953.step2.cancellation.json, TD-TC-021953.step3.cancellation.json<br>TC-021958 → TD-TC-021958.step1.auth-only.json, TD-TC-021958.step2.completion.json<br>TC-021965 → TD-TC-021965.json<br>TC-021966 → TD-TC-021966.json<br>TC-021979 → TD-TC-021979.step1.auth-only.json, TD-TC-021979.step2.cancellation.json<br>TC-021980 → TD-TC-021980.step1.auth-only.json, TD-TC-021980.step2.cancellation.json<br>TC-021981 → TD-TC-021981.step1.auth-only.json, TD-TC-021981.step2.completion.json<br>TC-021982 → TD-TC-021982.step1.auth-only.json, TD-TC-021982.step2.completion.json<br>TC-021991 → TD-TC-021991.step1.auth-only.json, TD-TC-021991.step2.cancellation.json, TD-TC-021991.step3.cancellation.json<br>TC-021996 → TD-TC-021996.step1.auth-only.json, TD-TC-021996.step2.completion.json<br>TC-022012 → TD-TC-022012.step1.auth-only.json, TD-TC-022012.step2.cancellation.json<br>TC-022013 → TD-TC-022013.step1.auth-only.json, TD-TC-022013.step2.cancellation.json<br>TC-022014 → TD-TC-022014.step1.auth-only.json, TD-TC-022014.step2.completion.json<br>TC-022015 → TD-TC-022015.step1.auth-only.json, TD-TC-022015.step2.completion.json<br>TC-022024 → TD-TC-022024.step1.auth-only.json, TD-TC-022024.step2.cancellation.json, TD-TC-022024.step3.cancellation.json<br>TC-022029 → TD-TC-022029.step1.auth-only.json, TD-TC-022029.step2.completion.json<br>TC-022045 → TD-TC-022045.step1.auth-only.json, TD-TC-022045.step2.cancellation.json<br>TC-022046 → TD-TC-022046.step1.auth-only.json, TD-TC-022046.step2.cancellation.json<br>TC-022047 → TD-TC-022047.step1.auth-only.json, TD-TC-022047.step2.completion.json<br>TC-022048 → TD-TC-022048.step1.auth-only.json, TD-TC-022048.step2.completion.json<br>TC-022057 → TD-TC-022057.step1.auth-only.json, TD-TC-022057.step2.cancellation.json, TD-TC-022057.step3.cancellation.json<br>TC-022062 → TD-TC-022062.step1.auth-only.json, TD-TC-022062.step2.completion.json<br>TC-022078 → TD-TC-022078.step1.auth-only.json, TD-TC-022078.step2.cancellation.json<br>TC-022079 → TD-TC-022079.step1.auth-only.json, TD-TC-022079.step2.cancellation.json<br>TC-022080 → TD-TC-022080.step1.auth-only.json, TD-TC-022080.step2.completion.json<br>TC-022081 → TD-TC-022081.step1.auth-only.json, TD-TC-022081.step2.completion.json<br>TC-022089 → TD-TC-022089.step1.auth-only.json, TD-TC-022089.step2.cancellation.json, TD-TC-022089.step3.cancellation.json<br>TC-022093 → TD-TC-022093.step1.auth-only.json, TD-TC-022093.step2.completion.json<br>TC-022111 → TD-TC-022111.step1.auth-only.json, TD-TC-022111.step2.cancellation.json<br>TC-022112 → TD-TC-022112.step1.auth-only.json, TD-TC-022112.step2.cancellation.json<br>TC-022113 → TD-TC-022113.step1.auth-only.json, TD-TC-022113.step2.completion.json<br>TC-022114 → TD-TC-022114.step1.auth-only.json, TD-TC-022114.step2.completion.json<br>TC-022123 → TD-TC-022123.step1.auth-only.json, TD-TC-022123.step2.cancellation.json, TD-TC-022123.step3.cancellation.json<br>TC-022128 → TD-TC-022128.step1.auth-only.json, TD-TC-022128.step2.completion.json<br>TC-022188 → TD-TC-022188.json<br>TC-022189 → TD-TC-022189.json<br>TC-022208 → TD-TC-022208.json<br>TC-022209 → TD-TC-022209.json<br>TC-022228 → TD-TC-022228.json<br>TC-022229 → TD-TC-022229.json<br>TC-022248 → TD-TC-022248.json<br>TC-022249 → TD-TC-022249.json<br>TC-022268 → TD-TC-022268.json<br>TC-022269 → TD-TC-022269.json<br>TC-022300 → TD-TC-022300.step1.purchase.json, TD-TC-022300.step2.reversal.json, TD-TC-022300.step3.reversal.json<br>TC-022302 → TD-TC-022302.step1.purchase.json, TD-TC-022302.step2.reversal.json, TD-TC-022302.step3.reversal.json<br>TC-022304 → TD-TC-022304.step1.purchase.json, TD-TC-022304.step2.reversal.json, TD-TC-022304.step3.reversal.json<br>TC-022306 → TD-TC-022306.step1.purchase.json, TD-TC-022306.step2.reversal.json, TD-TC-022306.step3.reversal.json<br>TC-022308 → TD-TC-022308.step1.purchase.json, TD-TC-022308.step2.reversal.json, TD-TC-022308.step3.reversal.json<br>TC-022310 → TD-TC-022310.step1.purchase.json, TD-TC-022310.step2.reversal.json, TD-TC-022310.step3.reversal.json<br>TC-022312 → TD-TC-022312.step1.purchase.json, TD-TC-022312.step2.reversal.json, TD-TC-022312.step3.reversal.json<br>TC-022343 → TD-TC-022343.json<br>TC-022344 → TD-TC-022344.json<br>TC-022345 → TD-TC-022345.json<br>TC-022346 → TD-TC-022346.json<br>TC-022347 → TD-TC-022347.json<br>TC-022348 → TD-TC-022348.json<br>TC-022350 → TD-TC-022350.json<br>TC-022351 → TD-TC-022351.json<br>TC-022353 → TD-TC-022353.json<br>TC-022354 → TD-TC-022354.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-021721.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021722** (BR24_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-021722.step1.purchase.json`, `TD-TC-021722.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021722.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5533248305268385`**<br>• **Card Discretionary Block Data** = **`27122016482413988710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217221`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-021722.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5533248305268385`**<br>• **Card Discretionary Block Data** = **`2712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217221`**<br>• **Approval Number** = **`558BQN`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-021722.step1.purchase.json line 10](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-021722.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-021820 → TD-TC-021820.step1.purchase.json, TD-TC-021820.step2.reversal.json<br>TC-021821 → TD-TC-021821.step1.purchase.json, TD-TC-021821.step2.reversal.json<br>TC-021822 → TD-TC-021822.step1.purchase.json, TD-TC-021822.step2.timeout-reversal.json<br>TC-021823 → TD-TC-021823.step1.purchase.json, TD-TC-021823.step2.timeout-reversal.json<br>TC-021827 → TD-TC-021827.step1.purchase.json, TD-TC-021827.step2.timeout-reversal.json, TD-TC-021827.step3.timeout-reversal.json<br>TC-021828 → TD-TC-021828.step1.purchase.json, TD-TC-021828.step2.timeout-reversal.json<br>TC-022078 → TD-TC-022078.step1.auth-only.json, TD-TC-022078.step2.cancellation.json<br>TC-022079 → TD-TC-022079.step1.auth-only.json, TD-TC-022079.step2.cancellation.json<br>TC-022080 → TD-TC-022080.step1.auth-only.json, TD-TC-022080.step2.completion.json<br>TC-022081 → TD-TC-022081.step1.auth-only.json, TD-TC-022081.step2.completion.json<br>TC-022089 → TD-TC-022089.step1.auth-only.json, TD-TC-022089.step2.cancellation.json, TD-TC-022089.step3.cancellation.json<br>TC-022093 → TD-TC-022093.step1.auth-only.json, TD-TC-022093.step2.completion.json<br>TC-022345 → TD-TC-022345.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021820** (BR24_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-021820.step1.purchase.json`, `TD-TC-021820.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021820.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5564130287575494`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`218201`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-021820.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5564130287575494`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`W424E5`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-021820.step1.purchase.json line 27](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-021820.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-022345 → TD-TC-022345.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022345** (BR24_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-022345.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5533482402363191`**<br>• **Card Discretionary Block Data** = **`0532`**<br>• **Sequence Number** = **`223451`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-022345.json line 27](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-022345.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-022354 → TD-TC-022354.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022354** (BR24_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-022354.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`223541`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-022354.json line 15](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-022354.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-021725 → TD-TC-021725.json<br>TC-021726 → TD-TC-021726.step1.purchase.json, TD-TC-021726.step2.reversal.json<br>TC-021727 → TD-TC-021727.step1.purchase.json, TD-TC-021727.step2.timeout-reversal.json<br>TC-021730 → TD-TC-021730.step1.purchase.json, TD-TC-021730.step2.timeout-reversal.json<br>TC-021731 → TD-TC-021731.step1.purchase.json, TD-TC-021731.step2.timeout-reversal.json<br>TC-021732 → TD-TC-021732.step1.purchase.json, TD-TC-021732.step2.timeout-reversal.json, TD-TC-021732.step3.timeout-reversal.json, TD-TC-021732.step4.timeout-reversal.json<br>TC-021733 → TD-TC-021733.step1.purchase.json, TD-TC-021733.step2.reversal.json, TD-TC-021733.step3.totals.json<br>TC-021734 → TD-TC-021734.step1.purchase.json, TD-TC-021734.step2.totals.json<br>TC-021735 → TD-TC-021735.json<br>TC-021737 → TD-TC-021737.json<br>TC-021742 → TD-TC-021742.json<br>TC-021743 → TD-TC-021743.step1.purchase.json, TD-TC-021743.step2.reversal.json<br>TC-021744 → TD-TC-021744.step1.purchase.json, TD-TC-021744.step2.timeout-reversal.json<br>TC-021747 → TD-TC-021747.step1.purchase.json, TD-TC-021747.step2.timeout-reversal.json<br>TC-021748 → TD-TC-021748.step1.purchase.json, TD-TC-021748.step2.timeout-reversal.json<br>TC-021749 → TD-TC-021749.step1.purchase.json, TD-TC-021749.step2.timeout-reversal.json, TD-TC-021749.step3.timeout-reversal.json, TD-TC-021749.step4.timeout-reversal.json<br>TC-021750 → TD-TC-021750.step1.purchase.json, TD-TC-021750.step2.reversal.json, TD-TC-021750.step3.totals.json<br>TC-021751 → TD-TC-021751.step1.purchase.json, TD-TC-021751.step2.totals.json<br>TC-021752 → TD-TC-021752.json<br>TC-021754 → TD-TC-021754.step1.purchase.json, TD-TC-021754.step2.reversal.json<br>TC-021755 → TD-TC-021755.json<br>TC-021760 → TD-TC-021760.json<br>TC-021761 → TD-TC-021761.step1.purchase.json, TD-TC-021761.step2.reversal.json<br>TC-021762 → TD-TC-021762.step1.purchase.json, TD-TC-021762.step2.timeout-reversal.json<br>TC-021765 → TD-TC-021765.step1.purchase.json, TD-TC-021765.step2.timeout-reversal.json<br>TC-021766 → TD-TC-021766.step1.purchase.json, TD-TC-021766.step2.timeout-reversal.json<br>TC-021767 → TD-TC-021767.step1.purchase.json, TD-TC-021767.step2.timeout-reversal.json, TD-TC-021767.step3.timeout-reversal.json, TD-TC-021767.step4.timeout-reversal.json<br>TC-021768 → TD-TC-021768.step1.purchase.json, TD-TC-021768.step2.reversal.json, TD-TC-021768.step3.totals.json<br>TC-021769 → TD-TC-021769.step1.purchase.json, TD-TC-021769.step2.totals.json<br>TC-021771 → TD-TC-021771.json<br>TC-021776 → TD-TC-021776.json<br>TC-021777 → TD-TC-021777.step1.purchase.json, TD-TC-021777.step2.reversal.json<br>TC-021778 → TD-TC-021778.step1.purchase.json, TD-TC-021778.step2.timeout-reversal.json<br>TC-021781 → TD-TC-021781.step1.purchase.json, TD-TC-021781.step2.timeout-reversal.json<br>TC-021782 → TD-TC-021782.step1.purchase.json, TD-TC-021782.step2.timeout-reversal.json<br>TC-021783 → TD-TC-021783.step1.purchase.json, TD-TC-021783.step2.timeout-reversal.json, TD-TC-021783.step3.timeout-reversal.json, TD-TC-021783.step4.timeout-reversal.json<br>TC-021784 → TD-TC-021784.step1.purchase.json, TD-TC-021784.step2.reversal.json, TD-TC-021784.step3.totals.json<br>TC-021785 → TD-TC-021785.step1.purchase.json, TD-TC-021785.step2.totals.json<br>TC-021787 → TD-TC-021787.json<br>TC-021792 → TD-TC-021792.json<br>TC-021793 → TD-TC-021793.step1.purchase.json, TD-TC-021793.step2.reversal.json<br>TC-021794 → TD-TC-021794.step1.purchase.json, TD-TC-021794.step2.timeout-reversal.json<br>TC-021797 → TD-TC-021797.step1.purchase.json, TD-TC-021797.step2.timeout-reversal.json<br>TC-021798 → TD-TC-021798.step1.purchase.json, TD-TC-021798.step2.timeout-reversal.json<br>TC-021799 → TD-TC-021799.step1.purchase.json, TD-TC-021799.step2.timeout-reversal.json, TD-TC-021799.step3.timeout-reversal.json, TD-TC-021799.step4.timeout-reversal.json<br>TC-021800 → TD-TC-021800.step1.purchase.json, TD-TC-021800.step2.reversal.json, TD-TC-021800.step3.totals.json<br>TC-021801 → TD-TC-021801.step1.purchase.json, TD-TC-021801.step2.totals.json<br>TC-021803 → TD-TC-021803.json<br>TC-021808 → TD-TC-021808.json<br>TC-021809 → TD-TC-021809.step1.purchase.json, TD-TC-021809.step2.reversal.json<br>TC-021810 → TD-TC-021810.step1.purchase.json, TD-TC-021810.step2.timeout-reversal.json<br>TC-021813 → TD-TC-021813.step1.purchase.json, TD-TC-021813.step2.timeout-reversal.json<br>TC-021814 → TD-TC-021814.step1.purchase.json, TD-TC-021814.step2.timeout-reversal.json<br>TC-021815 → TD-TC-021815.step1.purchase.json, TD-TC-021815.step2.timeout-reversal.json, TD-TC-021815.step3.timeout-reversal.json, TD-TC-021815.step4.timeout-reversal.json<br>TC-021816 → TD-TC-021816.step1.purchase.json, TD-TC-021816.step2.reversal.json, TD-TC-021816.step3.totals.json<br>TC-021817 → TD-TC-021817.step1.purchase.json, TD-TC-021817.step2.totals.json<br>TC-021819 → TD-TC-021819.json<br>TC-021824 → TD-TC-021824.json<br>TC-021825 → TD-TC-021825.step1.purchase.json, TD-TC-021825.step2.reversal.json<br>TC-021826 → TD-TC-021826.step1.purchase.json, TD-TC-021826.step2.timeout-reversal.json<br>TC-021829 → TD-TC-021829.step1.purchase.json, TD-TC-021829.step2.timeout-reversal.json<br>TC-021830 → TD-TC-021830.step1.purchase.json, TD-TC-021830.step2.timeout-reversal.json<br>TC-021831 → TD-TC-021831.step1.purchase.json, TD-TC-021831.step2.timeout-reversal.json, TD-TC-021831.step3.timeout-reversal.json, TD-TC-021831.step4.timeout-reversal.json<br>TC-021832 → TD-TC-021832.step1.purchase.json, TD-TC-021832.step2.reversal.json, TD-TC-021832.step3.totals.json<br>TC-021833 → TD-TC-021833.step1.purchase.json, TD-TC-021833.step2.totals.json<br>TC-021835 → TD-TC-021835.json<br>TC-021840 → TD-TC-021840.json<br>TC-021841 → TD-TC-021841.step1.purchase.json, TD-TC-021841.step2.reversal.json<br>TC-021842 → TD-TC-021842.step1.purchase.json, TD-TC-021842.step2.timeout-reversal.json<br>TC-021845 → TD-TC-021845.step1.purchase.json, TD-TC-021845.step2.timeout-reversal.json<br>TC-021846 → TD-TC-021846.step1.purchase.json, TD-TC-021846.step2.timeout-reversal.json<br>TC-021847 → TD-TC-021847.step1.purchase.json, TD-TC-021847.step2.timeout-reversal.json, TD-TC-021847.step3.timeout-reversal.json, TD-TC-021847.step4.timeout-reversal.json<br>TC-021848 → TD-TC-021848.step1.purchase.json, TD-TC-021848.step2.reversal.json, TD-TC-021848.step3.totals.json<br>TC-021849 → TD-TC-021849.step1.purchase.json, TD-TC-021849.step2.totals.json<br>TC-021851 → TD-TC-021851.json<br>TC-021852 → TD-TC-021852.json<br>TC-021853 → TD-TC-021853.json<br>TC-021854 → TD-TC-021854.json<br>TC-021855 → TD-TC-021855.json<br>TC-021856 → TD-TC-021856.json<br>TC-021857 → TD-TC-021857.json<br>TC-021858 → TD-TC-021858.json<br>TC-021859 → TD-TC-021859.json<br>TC-021860 → TD-TC-021860.json<br>TC-021861 → TD-TC-021861.json<br>TC-021862 → TD-TC-021862.json<br>TC-021867 → TD-TC-021867.json<br>TC-021868 → TD-TC-021868.json<br>TC-021869 → TD-TC-021869.step1.auth-only.json, TD-TC-021869.step2.cancellation.json<br>TC-021870 → TD-TC-021870.step1.auth-only.json, TD-TC-021870.step2.completion.json<br>TC-021871 → TD-TC-021871.step1.auth-only.json, TD-TC-021871.step2.completion.json, TD-TC-021871.step3.reversal.json<br>TC-021872 → TD-TC-021872.step1.auth-only.json, TD-TC-021872.step2.completion.json, TD-TC-021872.step3.timeout-reversal.json<br>TC-021873 → TD-TC-021873.step1.auth-only.json, TD-TC-021873.step2.completion.json<br>TC-021874 → TD-TC-021874.step1.auth-only.json, TD-TC-021874.step2.completion.json<br>TC-021875 → TD-TC-021875.step1.auth-only.json, TD-TC-021875.step2.completion.json<br>TC-021876 → TD-TC-021876.step1.auth-only.json, TD-TC-021876.step2.completion.json<br>TC-021878 → TD-TC-021878.step1.auth-only.json, TD-TC-021878.step2.cancellation.json, TD-TC-021878.step3.totals.json<br>TC-021879 → TD-TC-021879.step1.auth-only.json, TD-TC-021879.step2.completion.json, TD-TC-021879.step3.totals.json<br>TC-021880 → TD-TC-021880.step1.auth-only.json, TD-TC-021880.step2.totals.json<br>TC-021881 → TD-TC-021881.json<br>TC-021882 → TD-TC-021882.json<br>TC-021883 → TD-TC-021883.json<br>TC-021884 → TD-TC-021884.json<br>TC-021886 → TD-TC-021886.json<br>TC-021887 → TD-TC-021887.json<br>TC-021889 → TD-TC-021889.json<br>TC-021890 → TD-TC-021890.json<br>TC-021891 → TD-TC-021891.json<br>TC-021892 → TD-TC-021892.json<br>TC-021893 → TD-TC-021893.json<br>TC-021894 → TD-TC-021894.json<br>TC-021895 → TD-TC-021895.json<br>TC-021896 → TD-TC-021896.json<br>TC-021897 → TD-TC-021897.json<br>TC-021898 → TD-TC-021898.json<br>TC-021899 → TD-TC-021899.json<br>TC-021900 → TD-TC-021900.json<br>TC-021901 → TD-TC-021901.json<br>TC-021906 → TD-TC-021906.json<br>TC-021907 → TD-TC-021907.json<br>TC-021908 → TD-TC-021908.json<br>TC-021909 → TD-TC-021909.step1.auth-only.json, TD-TC-021909.step2.cancellation.json<br>TC-021910 → TD-TC-021910.step1.auth-only.json, TD-TC-021910.step2.completion.json<br>TC-021911 → TD-TC-021911.step1.auth-only.json, TD-TC-021911.step2.completion.json, TD-TC-021911.step3.reversal.json<br>TC-021912 → TD-TC-021912.step1.auth-only.json, TD-TC-021912.step2.completion.json, TD-TC-021912.step3.timeout-reversal.json<br>TC-021913 → TD-TC-021913.step1.auth-only.json, TD-TC-021913.step2.completion.json<br>TC-021914 → TD-TC-021914.step1.auth-only.json, TD-TC-021914.step2.completion.json<br>TC-021915 → TD-TC-021915.step1.auth-only.json, TD-TC-021915.step2.completion.json<br>TC-021916 → TD-TC-021916.step1.auth-only.json, TD-TC-021916.step2.completion.json<br>TC-021918 → TD-TC-021918.step1.auth-only.json, TD-TC-021918.step2.cancellation.json, TD-TC-021918.step3.totals.json<br>TC-021919 → TD-TC-021919.step1.auth-only.json, TD-TC-021919.step2.completion.json, TD-TC-021919.step3.totals.json<br>TC-021920 → TD-TC-021920.step1.auth-only.json, TD-TC-021920.step2.totals.json<br>TC-021921 → TD-TC-021921.json<br>TC-021922 → TD-TC-021922.json<br>TC-021924 → TD-TC-021924.json<br>TC-021925 → TD-TC-021925.json<br>TC-021927 → TD-TC-021927.json<br>TC-021928 → TD-TC-021928.step1.auth-only.json, TD-TC-021928.step2.cancellation.json<br>TC-021929 → TD-TC-021929.step1.auth-only.json, TD-TC-021929.step2.completion.json<br>TC-021930 → TD-TC-021930.json<br>TC-021932 → TD-TC-021932.json<br>TC-021933 → TD-TC-021933.json<br>TC-021934 → TD-TC-021934.json<br>TC-021935 → TD-TC-021935.json<br>TC-021937 → TD-TC-021937.json<br>TC-021938 → TD-TC-021938.json<br>TC-021939 → TD-TC-021939.json<br>TC-021940 → TD-TC-021940.json<br>TC-021945 → TD-TC-021945.json<br>TC-021947 → TD-TC-021947.step1.auth-only.json, TD-TC-021947.step2.cancellation.json<br>TC-021948 → TD-TC-021948.step1.auth-only.json, TD-TC-021948.step2.completion.json<br>TC-021949 → TD-TC-021949.step1.auth-only.json, TD-TC-021949.step2.completion.json, TD-TC-021949.step3.reversal.json<br>TC-021950 → TD-TC-021950.step1.auth-only.json, TD-TC-021950.step2.completion.json, TD-TC-021950.step3.timeout-reversal.json<br>TC-021951 → TD-TC-021951.step1.auth-only.json, TD-TC-021951.step2.completion.json<br>TC-021952 → TD-TC-021952.step1.auth-only.json, TD-TC-021952.step2.completion.json<br>TC-021954 → TD-TC-021954.step1.auth-only.json, TD-TC-021954.step2.cancellation.json, TD-TC-021954.step3.totals.json<br>TC-021955 → TD-TC-021955.step1.auth-only.json, TD-TC-021955.step2.completion.json, TD-TC-021955.step3.totals.json<br>TC-021956 → TD-TC-021956.step1.auth-only.json, TD-TC-021956.step2.totals.json<br>TC-021957 → TD-TC-021957.json<br>TC-021959 → TD-TC-021959.json<br>TC-021960 → TD-TC-021960.json<br>TC-021963 → TD-TC-021963.json<br>TC-021964 → TD-TC-021964.json<br>TC-021967 → TD-TC-021967.json<br>TC-021968 → TD-TC-021968.json<br>TC-021970 → TD-TC-021970.json<br>TC-021971 → TD-TC-021971.json<br>TC-021972 → TD-TC-021972.json<br>TC-021973 → TD-TC-021973.json<br>TC-021975 → TD-TC-021975.json<br>TC-021976 → TD-TC-021976.json<br>TC-021977 → TD-TC-021977.json<br>TC-021978 → TD-TC-021978.json<br>TC-021983 → TD-TC-021983.json<br>TC-021985 → TD-TC-021985.step1.auth-only.json, TD-TC-021985.step2.cancellation.json<br>TC-021986 → TD-TC-021986.step1.auth-only.json, TD-TC-021986.step2.completion.json<br>TC-021987 → TD-TC-021987.step1.auth-only.json, TD-TC-021987.step2.completion.json, TD-TC-021987.step3.reversal.json<br>TC-021988 → TD-TC-021988.step1.auth-only.json, TD-TC-021988.step2.completion.json, TD-TC-021988.step3.timeout-reversal.json<br>TC-021989 → TD-TC-021989.step1.auth-only.json, TD-TC-021989.step2.completion.json<br>TC-021990 → TD-TC-021990.step1.auth-only.json, TD-TC-021990.step2.completion.json<br>TC-021992 → TD-TC-021992.step1.auth-only.json, TD-TC-021992.step2.cancellation.json, TD-TC-021992.step3.totals.json<br>TC-021993 → TD-TC-021993.step1.auth-only.json, TD-TC-021993.step2.completion.json, TD-TC-021993.step3.totals.json<br>TC-021994 → TD-TC-021994.step1.auth-only.json, TD-TC-021994.step2.totals.json<br>TC-021995 → TD-TC-021995.json<br>TC-021997 → TD-TC-021997.json<br>TC-021998 → TD-TC-021998.json<br>TC-022001 → TD-TC-022001.json<br>TC-022003 → TD-TC-022003.json<br>TC-022004 → TD-TC-022004.json<br>TC-022005 → TD-TC-022005.json<br>TC-022006 → TD-TC-022006.json<br>TC-022008 → TD-TC-022008.json<br>TC-022009 → TD-TC-022009.json<br>TC-022010 → TD-TC-022010.json<br>TC-022011 → TD-TC-022011.json<br>TC-022016 → TD-TC-022016.json<br>TC-022018 → TD-TC-022018.step1.auth-only.json, TD-TC-022018.step2.cancellation.json<br>TC-022019 → TD-TC-022019.step1.auth-only.json, TD-TC-022019.step2.completion.json<br>TC-022020 → TD-TC-022020.step1.auth-only.json, TD-TC-022020.step2.completion.json, TD-TC-022020.step3.reversal.json<br>TC-022021 → TD-TC-022021.step1.auth-only.json, TD-TC-022021.step2.completion.json, TD-TC-022021.step3.timeout-reversal.json<br>TC-022022 → TD-TC-022022.step1.auth-only.json, TD-TC-022022.step2.completion.json<br>TC-022023 → TD-TC-022023.step1.auth-only.json, TD-TC-022023.step2.completion.json<br>TC-022025 → TD-TC-022025.step1.auth-only.json, TD-TC-022025.step2.cancellation.json, TD-TC-022025.step3.totals.json<br>TC-022026 → TD-TC-022026.step1.auth-only.json, TD-TC-022026.step2.completion.json, TD-TC-022026.step3.totals.json<br>TC-022027 → TD-TC-022027.step1.auth-only.json, TD-TC-022027.step2.totals.json<br>TC-022028 → TD-TC-022028.json<br>TC-022030 → TD-TC-022030.json<br>TC-022031 → TD-TC-022031.json<br>TC-022034 → TD-TC-022034.json<br>TC-022036 → TD-TC-022036.json<br>TC-022037 → TD-TC-022037.json<br>TC-022038 → TD-TC-022038.json<br>TC-022039 → TD-TC-022039.json<br>TC-022041 → TD-TC-022041.json<br>TC-022042 → TD-TC-022042.json<br>TC-022043 → TD-TC-022043.json<br>TC-022044 → TD-TC-022044.json<br>TC-022049 → TD-TC-022049.json<br>TC-022051 → TD-TC-022051.step1.auth-only.json, TD-TC-022051.step2.cancellation.json<br>TC-022052 → TD-TC-022052.step1.auth-only.json, TD-TC-022052.step2.completion.json<br>TC-022053 → TD-TC-022053.step1.auth-only.json, TD-TC-022053.step2.completion.json, TD-TC-022053.step3.reversal.json<br>TC-022054 → TD-TC-022054.step1.auth-only.json, TD-TC-022054.step2.completion.json, TD-TC-022054.step3.timeout-reversal.json<br>TC-022055 → TD-TC-022055.step1.auth-only.json, TD-TC-022055.step2.completion.json<br>TC-022056 → TD-TC-022056.step1.auth-only.json, TD-TC-022056.step2.completion.json<br>TC-022058 → TD-TC-022058.step1.auth-only.json, TD-TC-022058.step2.cancellation.json, TD-TC-022058.step3.totals.json<br>TC-022059 → TD-TC-022059.step1.auth-only.json, TD-TC-022059.step2.completion.json, TD-TC-022059.step3.totals.json<br>TC-022060 → TD-TC-022060.step1.auth-only.json, TD-TC-022060.step2.totals.json<br>TC-022061 → TD-TC-022061.json<br>TC-022063 → TD-TC-022063.json<br>TC-022064 → TD-TC-022064.json<br>TC-022067 → TD-TC-022067.json<br>TC-022069 → TD-TC-022069.json<br>TC-022070 → TD-TC-022070.json<br>TC-022071 → TD-TC-022071.json<br>TC-022072 → TD-TC-022072.json<br>TC-022074 → TD-TC-022074.json<br>TC-022075 → TD-TC-022075.json<br>TC-022076 → TD-TC-022076.json<br>TC-022077 → TD-TC-022077.json<br>TC-022082 → TD-TC-022082.json<br>TC-022083 → TD-TC-022083.step1.auth-only.json, TD-TC-022083.step2.cancellation.json<br>TC-022084 → TD-TC-022084.step1.auth-only.json, TD-TC-022084.step2.completion.json<br>TC-022085 → TD-TC-022085.step1.auth-only.json, TD-TC-022085.step2.completion.json, TD-TC-022085.step3.reversal.json<br>TC-022086 → TD-TC-022086.step1.auth-only.json, TD-TC-022086.step2.completion.json, TD-TC-022086.step3.timeout-reversal.json<br>TC-022087 → TD-TC-022087.step1.auth-only.json, TD-TC-022087.step2.completion.json<br>TC-022088 → TD-TC-022088.step1.auth-only.json, TD-TC-022088.step2.completion.json<br>TC-022090 → TD-TC-022090.step1.auth-only.json, TD-TC-022090.step2.cancellation.json, TD-TC-022090.step3.totals.json<br>TC-022091 → TD-TC-022091.step1.auth-only.json, TD-TC-022091.step2.completion.json, TD-TC-022091.step3.totals.json<br>TC-022092 → TD-TC-022092.step1.auth-only.json, TD-TC-022092.step2.totals.json<br>TC-022094 → TD-TC-022094.json<br>TC-022095 → TD-TC-022095.json<br>TC-022099 → TD-TC-022099.json<br>TC-022100 → TD-TC-022100.json<br>TC-022102 → TD-TC-022102.json<br>TC-022103 → TD-TC-022103.json<br>TC-022104 → TD-TC-022104.json<br>TC-022105 → TD-TC-022105.json<br>TC-022107 → TD-TC-022107.json<br>TC-022108 → TD-TC-022108.json<br>TC-022109 → TD-TC-022109.json<br>TC-022110 → TD-TC-022110.json<br>TC-022115 → TD-TC-022115.json<br>TC-022117 → TD-TC-022117.step1.auth-only.json, TD-TC-022117.step2.cancellation.json<br>TC-022118 → TD-TC-022118.step1.auth-only.json, TD-TC-022118.step2.completion.json<br>TC-022119 → TD-TC-022119.step1.auth-only.json, TD-TC-022119.step2.completion.json, TD-TC-022119.step3.reversal.json<br>TC-022120 → TD-TC-022120.step1.auth-only.json, TD-TC-022120.step2.completion.json, TD-TC-022120.step3.timeout-reversal.json<br>TC-022121 → TD-TC-022121.step1.auth-only.json, TD-TC-022121.step2.completion.json<br>TC-022122 → TD-TC-022122.step1.auth-only.json, TD-TC-022122.step2.completion.json<br>TC-022124 → TD-TC-022124.step1.auth-only.json, TD-TC-022124.step2.cancellation.json, TD-TC-022124.step3.totals.json<br>TC-022125 → TD-TC-022125.step1.auth-only.json, TD-TC-022125.step2.completion.json, TD-TC-022125.step3.totals.json<br>TC-022126 → TD-TC-022126.step1.auth-only.json, TD-TC-022126.step2.totals.json<br>TC-022127 → TD-TC-022127.json<br>TC-022129 → TD-TC-022129.json<br>TC-022130 → TD-TC-022130.json<br>TC-022133 → TD-TC-022133.json<br>TC-022134 → TD-TC-022134.step1.return.json, TD-TC-022134.step2.totals.json<br>TC-022135 → TD-TC-022135.json<br>TC-022137 → TD-TC-022137.json<br>TC-022138 → TD-TC-022138.step1.return.json, TD-TC-022138.step2.totals.json<br>TC-022139 → TD-TC-022139.json<br>TC-022141 → TD-TC-022141.json<br>TC-022142 → TD-TC-022142.step1.return.json, TD-TC-022142.step2.totals.json<br>TC-022144 → TD-TC-022144.json<br>TC-022145 → TD-TC-022145.step1.return.json, TD-TC-022145.step2.totals.json<br>TC-022147 → TD-TC-022147.json<br>TC-022148 → TD-TC-022148.step1.return.json, TD-TC-022148.step2.totals.json<br>TC-022150 → TD-TC-022150.json<br>TC-022151 → TD-TC-022151.step1.return.json, TD-TC-022151.step2.totals.json<br>TC-022153 → TD-TC-022153.json<br>TC-022154 → TD-TC-022154.step1.return.json, TD-TC-022154.step2.totals.json<br>TC-022156 → TD-TC-022156.json<br>TC-022157 → TD-TC-022157.step1.return.json, TD-TC-022157.step2.totals.json<br>TC-022159 → TD-TC-022159.json<br>TC-022160 → TD-TC-022160.step1.balance-inquiry.json, TD-TC-022160.step2.totals.json<br>TC-022161 → TD-TC-022161.json<br>TC-022163 → TD-TC-022163.json<br>TC-022164 → TD-TC-022164.step1.balance-inquiry.json, TD-TC-022164.step2.totals.json<br>TC-022165 → TD-TC-022165.json<br>TC-022167 → TD-TC-022167.json<br>TC-022168 → TD-TC-022168.step1.balance-inquiry.json, TD-TC-022168.step2.totals.json<br>TC-022170 → TD-TC-022170.json<br>TC-022171 → TD-TC-022171.step1.balance-inquiry.json, TD-TC-022171.step2.totals.json<br>TC-022173 → TD-TC-022173.json<br>TC-022174 → TD-TC-022174.step1.balance-inquiry.json, TD-TC-022174.step2.totals.json<br>TC-022176 → TD-TC-022176.json<br>TC-022177 → TD-TC-022177.step1.balance-inquiry.json, TD-TC-022177.step2.totals.json<br>TC-022179 → TD-TC-022179.json<br>TC-022180 → TD-TC-022180.step1.balance-inquiry.json, TD-TC-022180.step2.totals.json<br>TC-022182 → TD-TC-022182.json<br>TC-022183 → TD-TC-022183.step1.balance-inquiry.json, TD-TC-022183.step2.totals.json<br>TC-022185 → TD-TC-022185.json<br>TC-022186 → TD-TC-022186.step1.sv-activation.json, TD-TC-022186.step2.totals.json<br>TC-022190 → TD-TC-022190.json<br>TC-022191 → TD-TC-022191.step1.sv-activation.json, TD-TC-022191.step2.totals.json<br>TC-022193 → TD-TC-022193.json<br>TC-022194 → TD-TC-022194.step1.sv-activation.json, TD-TC-022194.step2.totals.json<br>TC-022196 → TD-TC-022196.json<br>TC-022197 → TD-TC-022197.step1.sv-activation.json, TD-TC-022197.step2.totals.json<br>TC-022199 → TD-TC-022199.json<br>TC-022200 → TD-TC-022200.step1.sv-activation.json, TD-TC-022200.step2.totals.json<br>TC-022202 → TD-TC-022202.json<br>TC-022203 → TD-TC-022203.step1.sv-activation.json, TD-TC-022203.step2.totals.json<br>TC-022205 → TD-TC-022205.json<br>TC-022206 → TD-TC-022206.step1.sv-deactivation.json, TD-TC-022206.step2.totals.json<br>TC-022210 → TD-TC-022210.json<br>TC-022211 → TD-TC-022211.step1.sv-deactivation.json, TD-TC-022211.step2.totals.json<br>TC-022213 → TD-TC-022213.json<br>TC-022214 → TD-TC-022214.step1.sv-deactivation.json, TD-TC-022214.step2.totals.json<br>TC-022216 → TD-TC-022216.json<br>TC-022217 → TD-TC-022217.step1.sv-deactivation.json, TD-TC-022217.step2.totals.json<br>TC-022219 → TD-TC-022219.json<br>TC-022220 → TD-TC-022220.step1.sv-deactivation.json, TD-TC-022220.step2.totals.json<br>TC-022222 → TD-TC-022222.json<br>TC-022223 → TD-TC-022223.step1.sv-deactivation.json, TD-TC-022223.step2.totals.json<br>TC-022225 → TD-TC-022225.json<br>TC-022226 → TD-TC-022226.step1.sv-balance-merge.json, TD-TC-022226.step2.totals.json<br>TC-022230 → TD-TC-022230.json<br>TC-022231 → TD-TC-022231.step1.sv-balance-merge.json, TD-TC-022231.step2.totals.json<br>TC-022233 → TD-TC-022233.json<br>TC-022234 → TD-TC-022234.step1.sv-balance-merge.json, TD-TC-022234.step2.totals.json<br>TC-022236 → TD-TC-022236.json<br>TC-022237 → TD-TC-022237.step1.sv-balance-merge.json, TD-TC-022237.step2.totals.json<br>TC-022239 → TD-TC-022239.json<br>TC-022240 → TD-TC-022240.step1.sv-balance-merge.json, TD-TC-022240.step2.totals.json<br>TC-022242 → TD-TC-022242.json<br>TC-022243 → TD-TC-022243.step1.sv-balance-merge.json, TD-TC-022243.step2.totals.json<br>TC-022245 → TD-TC-022245.json<br>TC-022246 → TD-TC-022246.step1.sv-replace-card.json, TD-TC-022246.step2.totals.json<br>TC-022250 → TD-TC-022250.json<br>TC-022251 → TD-TC-022251.step1.sv-replace-card.json, TD-TC-022251.step2.totals.json<br>TC-022253 → TD-TC-022253.json<br>TC-022254 → TD-TC-022254.step1.sv-replace-card.json, TD-TC-022254.step2.totals.json<br>TC-022256 → TD-TC-022256.json<br>TC-022257 → TD-TC-022257.step1.sv-replace-card.json, TD-TC-022257.step2.totals.json<br>TC-022259 → TD-TC-022259.json<br>TC-022260 → TD-TC-022260.step1.sv-replace-card.json, TD-TC-022260.step2.totals.json<br>TC-022262 → TD-TC-022262.json<br>TC-022263 → TD-TC-022263.step1.sv-replace-card.json, TD-TC-022263.step2.totals.json<br>TC-022265 → TD-TC-022265.json<br>TC-022266 → TD-TC-022266.step1.sv-recharge.json, TD-TC-022266.step2.totals.json<br>TC-022270 → TD-TC-022270.json<br>TC-022271 → TD-TC-022271.step1.sv-recharge.json, TD-TC-022271.step2.totals.json<br>TC-022273 → TD-TC-022273.json<br>TC-022274 → TD-TC-022274.step1.sv-recharge.json, TD-TC-022274.step2.totals.json<br>TC-022276 → TD-TC-022276.json<br>TC-022277 → TD-TC-022277.step1.sv-recharge.json, TD-TC-022277.step2.totals.json<br>TC-022279 → TD-TC-022279.json<br>TC-022280 → TD-TC-022280.step1.sv-recharge.json, TD-TC-022280.step2.totals.json<br>TC-022282 → TD-TC-022282.json<br>TC-022283 → TD-TC-022283.step1.sv-recharge.json, TD-TC-022283.step2.totals.json<br>TC-022285 → TD-TC-022285.json<br>TC-022286 → TD-TC-022286.json<br>TC-022287 → TD-TC-022287.json<br>TC-022288 → TD-TC-022288.json<br>TC-022289 → TD-TC-022289.json<br>TC-022290 → TD-TC-022290.json<br>TC-022291 → TD-TC-022291.json<br>TC-022292 → TD-TC-022292.json<br>TC-022293 → TD-TC-022293.json<br>TC-022294 → TD-TC-022294.json<br>TC-022295 → TD-TC-022295.json<br>TC-022296 → TD-TC-022296.json<br>TC-022297 → TD-TC-022297.json<br>TC-022298 → TD-TC-022298.json<br>TC-022299 → TD-TC-022299.json<br>TC-022301 → TD-TC-022301.json<br>TC-022303 → TD-TC-022303.json<br>TC-022305 → TD-TC-022305.json<br>TC-022307 → TD-TC-022307.json<br>TC-022309 → TD-TC-022309.json<br>TC-022311 → TD-TC-022311.json<br>TC-022313 → TD-TC-022313.json<br>TC-022314 → TD-TC-022314.json<br>TC-022316 → TD-TC-022316.json<br>TC-022317 → TD-TC-022317.json<br>TC-022319 → TD-TC-022319.json<br>TC-022321 → TD-TC-022321.json<br>TC-022323 → TD-TC-022323.json<br>TC-022325 → TD-TC-022325.json<br>TC-022327 → TD-TC-022327.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-021720.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021725** (BR24_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-021725.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5563665426020051`**<br>• **Card Discretionary Block Data** = **`28122013897230864810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217251`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`9975`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-021725.json line 10](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-021725.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-021819 → TD-TC-021819.json<br>TC-021824 → TD-TC-021824.json<br>TC-021825 → TD-TC-021825.step1.purchase.json, TD-TC-021825.step2.reversal.json<br>TC-021826 → TD-TC-021826.step1.purchase.json, TD-TC-021826.step2.timeout-reversal.json<br>TC-021829 → TD-TC-021829.step1.purchase.json, TD-TC-021829.step2.timeout-reversal.json<br>TC-021830 → TD-TC-021830.step1.purchase.json, TD-TC-021830.step2.timeout-reversal.json<br>TC-021831 → TD-TC-021831.step1.purchase.json, TD-TC-021831.step2.timeout-reversal.json, TD-TC-021831.step3.timeout-reversal.json, TD-TC-021831.step4.timeout-reversal.json<br>TC-021832 → TD-TC-021832.step1.purchase.json, TD-TC-021832.step2.reversal.json, TD-TC-021832.step3.totals.json<br>TC-021833 → TD-TC-021833.step1.purchase.json, TD-TC-021833.step2.totals.json<br>TC-022067 → TD-TC-022067.json<br>TC-022069 → TD-TC-022069.json<br>TC-022070 → TD-TC-022070.json<br>TC-022071 → TD-TC-022071.json<br>TC-022072 → TD-TC-022072.json<br>TC-022074 → TD-TC-022074.json<br>TC-022075 → TD-TC-022075.json<br>TC-022076 → TD-TC-022076.json<br>TC-022077 → TD-TC-022077.json<br>TC-022082 → TD-TC-022082.json<br>TC-022083 → TD-TC-022083.step1.auth-only.json, TD-TC-022083.step2.cancellation.json<br>TC-022084 → TD-TC-022084.step1.auth-only.json, TD-TC-022084.step2.completion.json<br>TC-022085 → TD-TC-022085.step1.auth-only.json, TD-TC-022085.step2.completion.json, TD-TC-022085.step3.reversal.json<br>TC-022086 → TD-TC-022086.step1.auth-only.json, TD-TC-022086.step2.completion.json, TD-TC-022086.step3.timeout-reversal.json<br>TC-022087 → TD-TC-022087.step1.auth-only.json, TD-TC-022087.step2.completion.json<br>TC-022088 → TD-TC-022088.step1.auth-only.json, TD-TC-022088.step2.completion.json<br>TC-022090 → TD-TC-022090.step1.auth-only.json, TD-TC-022090.step2.cancellation.json, TD-TC-022090.step3.totals.json<br>TC-022091 → TD-TC-022091.step1.auth-only.json, TD-TC-022091.step2.completion.json, TD-TC-022091.step3.totals.json<br>TC-022092 → TD-TC-022092.step1.auth-only.json, TD-TC-022092.step2.totals.json<br>TC-022094 → TD-TC-022094.json<br>TC-022095 → TD-TC-022095.json<br>TC-022099 → TD-TC-022099.json<br>TC-022153 → TD-TC-022153.json<br>TC-022154 → TD-TC-022154.step1.return.json, TD-TC-022154.step2.totals.json<br>TC-022179 → TD-TC-022179.json<br>TC-022180 → TD-TC-022180.step1.balance-inquiry.json, TD-TC-022180.step2.totals.json<br>TC-022199 → TD-TC-022199.json<br>TC-022200 → TD-TC-022200.step1.sv-activation.json, TD-TC-022200.step2.totals.json<br>TC-022219 → TD-TC-022219.json<br>TC-022220 → TD-TC-022220.step1.sv-deactivation.json, TD-TC-022220.step2.totals.json<br>TC-022239 → TD-TC-022239.json<br>TC-022240 → TD-TC-022240.step1.sv-balance-merge.json, TD-TC-022240.step2.totals.json<br>TC-022259 → TD-TC-022259.json<br>TC-022260 → TD-TC-022260.step1.sv-replace-card.json, TD-TC-022260.step2.totals.json<br>TC-022279 → TD-TC-022279.json<br>TC-022280 → TD-TC-022280.step1.sv-recharge.json, TD-TC-022280.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561367146955623`**<br>• **Card Discretionary Block Data** = **`0628`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`218191`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-021819.json line 27](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-021819.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-021880 → TD-TC-021880.step1.auth-only.json, TD-TC-021880.step2.totals.json<br>TC-021920 → TD-TC-021920.step1.auth-only.json, TD-TC-021920.step2.totals.json<br>TC-021956 → TD-TC-021956.step1.auth-only.json, TD-TC-021956.step2.totals.json<br>TC-021994 → TD-TC-021994.step1.auth-only.json, TD-TC-021994.step2.totals.json<br>TC-022027 → TD-TC-022027.step1.auth-only.json, TD-TC-022027.step2.totals.json<br>TC-022060 → TD-TC-022060.step1.auth-only.json, TD-TC-022060.step2.totals.json<br>TC-022092 → TD-TC-022092.step1.auth-only.json, TD-TC-022092.step2.totals.json<br>TC-022126 → TD-TC-022126.step1.auth-only.json, TD-TC-022126.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021880** (BR24_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-021880.step1.auth-only.json`, `TD-TC-021880.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021880.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5560976882783774`**<br>• **Card Discretionary Block Data** = **`32102014784574832110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`218801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-021880.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`3EBFZ7NN`**<br>• **Software Version** = **`43MXY0Z6`**<br>• **Firmware Version** = **`IKLDAKS4`**<br>• **Sequence Number** = **`218802`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-021880.step2.totals.json line 20](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_data/TD-TC-021880.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**208 TCs** (Main)<br>TC-021726 → TD-TC-021726.step1.purchase.json, TD-TC-021726.step2.reversal.json<br>TC-021727 → TD-TC-021727.step1.purchase.json, TD-TC-021727.step2.timeout-reversal.json<br>TC-021728 → TD-TC-021728.step1.purchase.json, TD-TC-021728.step2.timeout-reversal.json, TD-TC-021728.step3.timeout-reversal.json<br>TC-021730 → TD-TC-021730.step1.purchase.json, TD-TC-021730.step2.timeout-reversal.json<br>TC-021731 → TD-TC-021731.step1.purchase.json, TD-TC-021731.step2.timeout-reversal.json<br>TC-021732 → TD-TC-021732.step1.purchase.json, TD-TC-021732.step2.timeout-reversal.json, TD-TC-021732.step3.timeout-reversal.json, TD-TC-021732.step4.timeout-reversal.json<br>TC-021743 → TD-TC-021743.step1.purchase.json, TD-TC-021743.step2.reversal.json<br>TC-021744 → TD-TC-021744.step1.purchase.json, TD-TC-021744.step2.timeout-reversal.json<br>TC-021745 → TD-TC-021745.step1.purchase.json, TD-TC-021745.step2.timeout-reversal.json, TD-TC-021745.step3.timeout-reversal.json<br>TC-021747 → TD-TC-021747.step1.purchase.json, TD-TC-021747.step2.timeout-reversal.json<br>TC-021748 → TD-TC-021748.step1.purchase.json, TD-TC-021748.step2.timeout-reversal.json<br>TC-021749 → TD-TC-021749.step1.purchase.json, TD-TC-021749.step2.timeout-reversal.json, TD-TC-021749.step3.timeout-reversal.json, TD-TC-021749.step4.timeout-reversal.json<br>TC-021750 → TD-TC-021750.step1.purchase.json, TD-TC-021750.step2.reversal.json, TD-TC-021750.step3.totals.json<br>TC-021754 → TD-TC-021754.step1.purchase.json, TD-TC-021754.step2.reversal.json<br>TC-021761 → TD-TC-021761.step1.purchase.json, TD-TC-021761.step2.reversal.json<br>TC-021762 → TD-TC-021762.step1.purchase.json, TD-TC-021762.step2.timeout-reversal.json<br>TC-021763 → TD-TC-021763.step1.purchase.json, TD-TC-021763.step2.timeout-reversal.json, TD-TC-021763.step3.timeout-reversal.json<br>TC-021765 → TD-TC-021765.step1.purchase.json, TD-TC-021765.step2.timeout-reversal.json<br>TC-021766 → TD-TC-021766.step1.purchase.json, TD-TC-021766.step2.timeout-reversal.json<br>TC-021767 → TD-TC-021767.step1.purchase.json, TD-TC-021767.step2.timeout-reversal.json, TD-TC-021767.step3.timeout-reversal.json, TD-TC-021767.step4.timeout-reversal.json<br>TC-021768 → TD-TC-021768.step1.purchase.json, TD-TC-021768.step2.reversal.json, TD-TC-021768.step3.totals.json<br>TC-021777 → TD-TC-021777.step1.purchase.json, TD-TC-021777.step2.reversal.json<br>TC-021778 → TD-TC-021778.step1.purchase.json, TD-TC-021778.step2.timeout-reversal.json<br>TC-021779 → TD-TC-021779.step1.purchase.json, TD-TC-021779.step2.timeout-reversal.json, TD-TC-021779.step3.timeout-reversal.json<br>TC-021781 → TD-TC-021781.step1.purchase.json, TD-TC-021781.step2.timeout-reversal.json<br>TC-021782 → TD-TC-021782.step1.purchase.json, TD-TC-021782.step2.timeout-reversal.json<br>TC-021783 → TD-TC-021783.step1.purchase.json, TD-TC-021783.step2.timeout-reversal.json, TD-TC-021783.step3.timeout-reversal.json, TD-TC-021783.step4.timeout-reversal.json<br>TC-021784 → TD-TC-021784.step1.purchase.json, TD-TC-021784.step2.reversal.json, TD-TC-021784.step3.totals.json<br>TC-021793 → TD-TC-021793.step1.purchase.json, TD-TC-021793.step2.reversal.json<br>TC-021794 → TD-TC-021794.step1.purchase.json, TD-TC-021794.step2.timeout-reversal.json<br>TC-021795 → TD-TC-021795.step1.purchase.json, TD-TC-021795.step2.timeout-reversal.json, TD-TC-021795.step3.timeout-reversal.json<br>TC-021797 → TD-TC-021797.step1.purchase.json, TD-TC-021797.step2.timeout-reversal.json<br>TC-021798 → TD-TC-021798.step1.purchase.json, TD-TC-021798.step2.timeout-reversal.json<br>TC-021799 → TD-TC-021799.step1.purchase.json, TD-TC-021799.step2.timeout-reversal.json, TD-TC-021799.step3.timeout-reversal.json, TD-TC-021799.step4.timeout-reversal.json<br>TC-021800 → TD-TC-021800.step1.purchase.json, TD-TC-021800.step2.reversal.json, TD-TC-021800.step3.totals.json<br>TC-021809 → TD-TC-021809.step1.purchase.json, TD-TC-021809.step2.reversal.json<br>TC-021810 → TD-TC-021810.step1.purchase.json, TD-TC-021810.step2.timeout-reversal.json<br>TC-021811 → TD-TC-021811.step1.purchase.json, TD-TC-021811.step2.timeout-reversal.json, TD-TC-021811.step3.timeout-reversal.json<br>TC-021813 → TD-TC-021813.step1.purchase.json, TD-TC-021813.step2.timeout-reversal.json<br>TC-021814 → TD-TC-021814.step1.purchase.json, TD-TC-021814.step2.timeout-reversal.json<br>TC-021815 → TD-TC-021815.step1.purchase.json, TD-TC-021815.step2.timeout-reversal.json, TD-TC-021815.step3.timeout-reversal.json, TD-TC-021815.step4.timeout-reversal.json<br>TC-021816 → TD-TC-021816.step1.purchase.json, TD-TC-021816.step2.reversal.json, TD-TC-021816.step3.totals.json<br>TC-021825 → TD-TC-021825.step1.purchase.json, TD-TC-021825.step2.reversal.json<br>TC-021826 → TD-TC-021826.step1.purchase.json, TD-TC-021826.step2.timeout-reversal.json<br>TC-021827 → TD-TC-021827.step1.purchase.json, TD-TC-021827.step2.timeout-reversal.json, TD-TC-021827.step3.timeout-reversal.json<br>TC-021829 → TD-TC-021829.step1.purchase.json, TD-TC-021829.step2.timeout-reversal.json<br>TC-021830 → TD-TC-021830.step1.purchase.json, TD-TC-021830.step2.timeout-reversal.json<br>TC-021831 → TD-TC-021831.step1.purchase.json, TD-TC-021831.step2.timeout-reversal.json, TD-TC-021831.step3.timeout-reversal.json, TD-TC-021831.step4.timeout-reversal.json<br>TC-021832 → TD-TC-021832.step1.purchase.json, TD-TC-021832.step2.reversal.json, TD-TC-021832.step3.totals.json<br>TC-021841 → TD-TC-021841.step1.purchase.json, TD-TC-021841.step2.reversal.json<br>TC-021842 → TD-TC-021842.step1.purchase.json, TD-TC-021842.step2.timeout-reversal.json<br>TC-021843 → TD-TC-021843.step1.purchase.json, TD-TC-021843.step2.timeout-reversal.json, TD-TC-021843.step3.timeout-reversal.json<br>TC-021845 → TD-TC-021845.step1.purchase.json, TD-TC-021845.step2.timeout-reversal.json<br>TC-021846 → TD-TC-021846.step1.purchase.json, TD-TC-021846.step2.timeout-reversal.json<br>TC-021847 → TD-TC-021847.step1.purchase.json, TD-TC-021847.step2.timeout-reversal.json, TD-TC-021847.step3.timeout-reversal.json, TD-TC-021847.step4.timeout-reversal.json<br>TC-021848 → TD-TC-021848.step1.purchase.json, TD-TC-021848.step2.reversal.json, TD-TC-021848.step3.totals.json<br>TC-021869 → TD-TC-021869.step1.auth-only.json, TD-TC-021869.step2.cancellation.json<br>TC-021871 → TD-TC-021871.step1.auth-only.json, TD-TC-021871.step2.completion.json, TD-TC-021871.step3.reversal.json<br>TC-021872 → TD-TC-021872.step1.auth-only.json, TD-TC-021872.step2.completion.json, TD-TC-021872.step3.timeout-reversal.json<br>TC-021877 → TD-TC-021877.step1.auth-only.json, TD-TC-021877.step2.cancellation.json, TD-TC-021877.step3.cancellation.json<br>TC-021878 → TD-TC-021878.step1.auth-only.json, TD-TC-021878.step2.cancellation.json, TD-TC-021878.step3.totals.json<br>TC-021909 → TD-TC-021909.step1.auth-only.json, TD-TC-021909.step2.cancellation.json<br>TC-021911 → TD-TC-021911.step1.auth-only.json, TD-TC-021911.step2.completion.json, TD-TC-021911.step3.reversal.json<br>TC-021912 → TD-TC-021912.step1.auth-only.json, TD-TC-021912.step2.completion.json, TD-TC-021912.step3.timeout-reversal.json<br>TC-021917 → TD-TC-021917.step1.auth-only.json, TD-TC-021917.step2.cancellation.json, TD-TC-021917.step3.cancellation.json<br>TC-021918 → TD-TC-021918.step1.auth-only.json, TD-TC-021918.step2.cancellation.json, TD-TC-021918.step3.totals.json<br>TC-021928 → TD-TC-021928.step1.auth-only.json, TD-TC-021928.step2.cancellation.json<br>TC-021947 → TD-TC-021947.step1.auth-only.json, TD-TC-021947.step2.cancellation.json<br>TC-021949 → TD-TC-021949.step1.auth-only.json, TD-TC-021949.step2.completion.json, TD-TC-021949.step3.reversal.json<br>TC-021950 → TD-TC-021950.step1.auth-only.json, TD-TC-021950.step2.completion.json, TD-TC-021950.step3.timeout-reversal.json<br>TC-021953 → TD-TC-021953.step1.auth-only.json, TD-TC-021953.step2.cancellation.json, TD-TC-021953.step3.cancellation.json<br>TC-021954 → TD-TC-021954.step1.auth-only.json, TD-TC-021954.step2.cancellation.json, TD-TC-021954.step3.totals.json<br>TC-021967 → TD-TC-021967.json<br>TC-021985 → TD-TC-021985.step1.auth-only.json, TD-TC-021985.step2.cancellation.json<br>TC-021987 → TD-TC-021987.step1.auth-only.json, TD-TC-021987.step2.completion.json, TD-TC-021987.step3.reversal.json<br>TC-021988 → TD-TC-021988.step1.auth-only.json, TD-TC-021988.step2.completion.json, TD-TC-021988.step3.timeout-reversal.json<br>TC-021991 → TD-TC-021991.step1.auth-only.json, TD-TC-021991.step2.cancellation.json, TD-TC-021991.step3.cancellation.json<br>TC-021992 → TD-TC-021992.step1.auth-only.json, TD-TC-021992.step2.cancellation.json, TD-TC-021992.step3.totals.json<br>TC-022018 → TD-TC-022018.step1.auth-only.json, TD-TC-022018.step2.cancellation.json<br>TC-022020 → TD-TC-022020.step1.auth-only.json, TD-TC-022020.step2.completion.json, TD-TC-022020.step3.reversal.json<br>TC-022021 → TD-TC-022021.step1.auth-only.json, TD-TC-022021.step2.completion.json, TD-TC-022021.step3.timeout-reversal.json<br>TC-022024 → TD-TC-022024.step1.auth-only.json, TD-TC-022024.step2.cancellation.json, TD-TC-022024.step3.cancellation.json<br>TC-022025 → TD-TC-022025.step1.auth-only.json, TD-TC-022025.step2.cancellation.json, TD-TC-022025.step3.totals.json<br>TC-022051 → TD-TC-022051.step1.auth-only.json, TD-TC-022051.step2.cancellation.json<br>TC-022053 → TD-TC-022053.step1.auth-only.json, TD-TC-022053.step2.completion.json, TD-TC-022053.step3.reversal.json<br>TC-022054 → TD-TC-022054.step1.auth-only.json, TD-TC-022054.step2.completion.json, TD-TC-022054.step3.timeout-reversal.json<br>TC-022057 → TD-TC-022057.step1.auth-only.json, TD-TC-022057.step2.cancellation.json, TD-TC-022057.step3.cancellation.json<br>TC-022058 → TD-TC-022058.step1.auth-only.json, TD-TC-022058.step2.cancellation.json, TD-TC-022058.step3.totals.json<br>TC-022083 → TD-TC-022083.step1.auth-only.json, TD-TC-022083.step2.cancellation.json<br>TC-022085 → TD-TC-022085.step1.auth-only.json, TD-TC-022085.step2.completion.json, TD-TC-022085.step3.reversal.json<br>TC-022086 → TD-TC-022086.step1.auth-only.json, TD-TC-022086.step2.completion.json, TD-TC-022086.step3.timeout-reversal.json<br>TC-022089 → TD-TC-022089.step1.auth-only.json, TD-TC-022089.step2.cancellation.json, TD-TC-022089.step3.cancellation.json<br>TC-022090 → TD-TC-022090.step1.auth-only.json, TD-TC-022090.step2.cancellation.json, TD-TC-022090.step3.totals.json<br>TC-022117 → TD-TC-022117.step1.auth-only.json, TD-TC-022117.step2.cancellation.json<br>TC-022119 → TD-TC-022119.step1.auth-only.json, TD-TC-022119.step2.completion.json, TD-TC-022119.step3.reversal.json<br>TC-022120 → TD-TC-022120.step1.auth-only.json, TD-TC-022120.step2.completion.json, TD-TC-022120.step3.timeout-reversal.json<br>TC-022123 → TD-TC-022123.step1.auth-only.json, TD-TC-022123.step2.cancellation.json, TD-TC-022123.step3.cancellation.json<br>TC-022124 → TD-TC-022124.step1.auth-only.json, TD-TC-022124.step2.cancellation.json, TD-TC-022124.step3.totals.json<br>TC-022133 → TD-TC-022133.json<br>TC-022134 → TD-TC-022134.step1.return.json, TD-TC-022134.step2.totals.json<br>TC-022135 → TD-TC-022135.json<br>TC-022137 → TD-TC-022137.json<br>TC-022138 → TD-TC-022138.step1.return.json, TD-TC-022138.step2.totals.json<br>TC-022139 → TD-TC-022139.json<br>TC-022141 → TD-TC-022141.json<br>TC-022142 → TD-TC-022142.step1.return.json, TD-TC-022142.step2.totals.json<br>TC-022144 → TD-TC-022144.json<br>TC-022145 → TD-TC-022145.step1.return.json, TD-TC-022145.step2.totals.json<br>TC-022147 → TD-TC-022147.json<br>TC-022148 → TD-TC-022148.step1.return.json, TD-TC-022148.step2.totals.json<br>TC-022150 → TD-TC-022150.json<br>TC-022151 → TD-TC-022151.step1.return.json, TD-TC-022151.step2.totals.json<br>TC-022153 → TD-TC-022153.json<br>TC-022154 → TD-TC-022154.step1.return.json, TD-TC-022154.step2.totals.json<br>TC-022156 → TD-TC-022156.json<br>TC-022157 → TD-TC-022157.step1.return.json, TD-TC-022157.step2.totals.json<br>TC-022159 → TD-TC-022159.json<br>TC-022160 → TD-TC-022160.step1.balance-inquiry.json, TD-TC-022160.step2.totals.json<br>TC-022161 → TD-TC-022161.json<br>TC-022163 → TD-TC-022163.json<br>TC-022164 → TD-TC-022164.step1.balance-inquiry.json, TD-TC-022164.step2.totals.json<br>TC-022165 → TD-TC-022165.json<br>TC-022167 → TD-TC-022167.json<br>TC-022168 → TD-TC-022168.step1.balance-inquiry.json, TD-TC-022168.step2.totals.json<br>TC-022170 → TD-TC-022170.json<br>TC-022171 → TD-TC-022171.step1.balance-inquiry.json, TD-TC-022171.step2.totals.json<br>TC-022173 → TD-TC-022173.json<br>TC-022174 → TD-TC-022174.step1.balance-inquiry.json, TD-TC-022174.step2.totals.json<br>TC-022176 → TD-TC-022176.json<br>TC-022177 → TD-TC-022177.step1.balance-inquiry.json, TD-TC-022177.step2.totals.json<br>TC-022179 → TD-TC-022179.json<br>TC-022180 → TD-TC-022180.step1.balance-inquiry.json, TD-TC-022180.step2.totals.json<br>TC-022182 → TD-TC-022182.json<br>TC-022183 → TD-TC-022183.step1.balance-inquiry.json, TD-TC-022183.step2.totals.json<br>TC-022185 → TD-TC-022185.json<br>TC-022186 → TD-TC-022186.step1.sv-activation.json, TD-TC-022186.step2.totals.json<br>TC-022190 → TD-TC-022190.json<br>TC-022191 → TD-TC-022191.step1.sv-activation.json, TD-TC-022191.step2.totals.json<br>TC-022193 → TD-TC-022193.json<br>TC-022194 → TD-TC-022194.step1.sv-activation.json, TD-TC-022194.step2.totals.json<br>TC-022196 → TD-TC-022196.json<br>TC-022197 → TD-TC-022197.step1.sv-activation.json, TD-TC-022197.step2.totals.json<br>TC-022199 → TD-TC-022199.json<br>TC-022200 → TD-TC-022200.step1.sv-activation.json, TD-TC-022200.step2.totals.json<br>TC-022202 → TD-TC-022202.json<br>TC-022203 → TD-TC-022203.step1.sv-activation.json, TD-TC-022203.step2.totals.json<br>TC-022205 → TD-TC-022205.json<br>TC-022206 → TD-TC-022206.step1.sv-deactivation.json, TD-TC-022206.step2.totals.json<br>TC-022210 → TD-TC-022210.json<br>TC-022211 → TD-TC-022211.step1.sv-deactivation.json, TD-TC-022211.step2.totals.json<br>TC-022213 → TD-TC-022213.json<br>TC-022214 → TD-TC-022214.step1.sv-deactivation.json, TD-TC-022214.step2.totals.json<br>TC-022216 → TD-TC-022216.json<br>TC-022217 → TD-TC-022217.step1.sv-deactivation.json, TD-TC-022217.step2.totals.json<br>TC-022219 → TD-TC-022219.json<br>TC-022220 → TD-TC-022220.step1.sv-deactivation.json, TD-TC-022220.step2.totals.json<br>TC-022222 → TD-TC-022222.json<br>TC-022223 → TD-TC-022223.step1.sv-deactivation.json, TD-TC-022223.step2.totals.json<br>TC-022225 → TD-TC-022225.json<br>TC-022226 → TD-TC-022226.step1.sv-balance-merge.json, TD-TC-022226.step2.totals.json<br>TC-022230 → TD-TC-022230.json<br>TC-022231 → TD-TC-022231.step1.sv-balance-merge.json, TD-TC-022231.step2.totals.json<br>TC-022233 → TD-TC-022233.json<br>TC-022234 → TD-TC-022234.step1.sv-balance-merge.json, TD-TC-022234.step2.totals.json<br>TC-022236 → TD-TC-022236.json<br>TC-022237 → TD-TC-022237.step1.sv-balance-merge.json, TD-TC-022237.step2.totals.json<br>TC-022239 → TD-TC-022239.json<br>TC-022240 → TD-TC-022240.step1.sv-balance-merge.json, TD-TC-022240.step2.totals.json<br>TC-022242 → TD-TC-022242.json<br>TC-022243 → TD-TC-022243.step1.sv-balance-merge.json, TD-TC-022243.step2.totals.json<br>TC-022245 → TD-TC-022245.json<br>TC-022246 → TD-TC-022246.step1.sv-replace-card.json, TD-TC-022246.step2.totals.json<br>TC-022250 → TD-TC-022250.json<br>TC-022251 → TD-TC-022251.step1.sv-replace-card.json, TD-TC-022251.step2.totals.json<br>TC-022253 → TD-TC-022253.json<br>TC-022254 → TD-TC-022254.step1.sv-replace-card.json, TD-TC-022254.step2.totals.json<br>TC-022256 → TD-TC-022256.json<br>TC-022257 → TD-TC-022257.step1.sv-replace-card.json, TD-TC-022257.step2.totals.json<br>TC-022259 → TD-TC-022259.json<br>TC-022260 → TD-TC-022260.step1.sv-replace-card.json, TD-TC-022260.step2.totals.json<br>TC-022262 → TD-TC-022262.json<br>TC-022263 → TD-TC-022263.step1.sv-replace-card.json, TD-TC-022263.step2.totals.json<br>TC-022265 → TD-TC-022265.json<br>TC-022266 → TD-TC-022266.step1.sv-recharge.json, TD-TC-022266.step2.totals.json<br>TC-022270 → TD-TC-022270.json<br>TC-022271 → TD-TC-022271.step1.sv-recharge.json, TD-TC-022271.step2.totals.json<br>TC-022273 → TD-TC-022273.json<br>TC-022274 → TD-TC-022274.step1.sv-recharge.json, TD-TC-022274.step2.totals.json<br>TC-022276 → TD-TC-022276.json<br>TC-022277 → TD-TC-022277.step1.sv-recharge.json, TD-TC-022277.step2.totals.json<br>TC-022279 → TD-TC-022279.json<br>TC-022280 → TD-TC-022280.step1.sv-recharge.json, TD-TC-022280.step2.totals.json<br>TC-022282 → TD-TC-022282.json<br>TC-022283 → TD-TC-022283.step1.sv-recharge.json, TD-TC-022283.step2.totals.json<br>TC-022300 → TD-TC-022300.step1.purchase.json, TD-TC-022300.step2.reversal.json, TD-TC-022300.step3.reversal.json<br>TC-022302 → TD-TC-022302.step1.purchase.json, TD-TC-022302.step2.reversal.json, TD-TC-022302.step3.reversal.json<br>TC-022304 → TD-TC-022304.step1.purchase.json, TD-TC-022304.step2.reversal.json, TD-TC-022304.step3.reversal.json<br>TC-022306 → TD-TC-022306.step1.purchase.json, TD-TC-022306.step2.reversal.json, TD-TC-022306.step3.reversal.json<br>TC-022308 → TD-TC-022308.step1.purchase.json, TD-TC-022308.step2.reversal.json, TD-TC-022308.step3.reversal.json<br>TC-022310 → TD-TC-022310.step1.purchase.json, TD-TC-022310.step2.reversal.json, TD-TC-022310.step3.reversal.json<br>TC-022312 → TD-TC-022312.step1.purchase.json, TD-TC-022312.step2.reversal.json, TD-TC-022312.step3.reversal.json<br>TC-022329 → TD-TC-022329.json<br>TC-022330 → TD-TC-022330.json<br>TC-022331 → TD-TC-022331.json<br>TC-022332 → TD-TC-022332.json<br>TC-022333 → TD-TC-022333.json<br>TC-022334 → TD-TC-022334.json<br>TC-022335 → TD-TC-022335.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-021733.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021726** (BR24_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-021726.step1.purchase.json`, `TD-TC-021726.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-021726.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533339722375570`**<br>• **Card Discretionary Block Data** = **`27072015025251049110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217261`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-021726.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5533339722375570`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`217261`**<br>• **Approval Number** = **`CW9DTY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 7](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_cases/test_cases.jsonl#L7>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-021852 → TD-TC-021852.json<br>TC-021858 → TD-TC-021858.json<br>TC-021859 → TD-TC-021859.json<br>TC-021867 → TD-TC-021867.json<br>TC-021891 → TD-TC-021891.json<br>TC-021897 → TD-TC-021897.json<br>TC-021898 → TD-TC-021898.json<br>TC-021906 → TD-TC-021906.json<br>TC-021930 → TD-TC-021930.json<br>TC-021937 → TD-TC-021937.json<br>TC-021945 → TD-TC-021945.json<br>TC-021968 → TD-TC-021968.json<br>TC-021975 → TD-TC-021975.json<br>TC-021983 → TD-TC-021983.json<br>TC-022001 → TD-TC-022001.json<br>TC-022008 → TD-TC-022008.json<br>TC-022016 → TD-TC-022016.json<br>TC-022034 → TD-TC-022034.json<br>TC-022041 → TD-TC-022041.json<br>TC-022049 → TD-TC-022049.json<br>TC-022067 → TD-TC-022067.json<br>TC-022074 → TD-TC-022074.json<br>TC-022082 → TD-TC-022082.json<br>TC-022100 → TD-TC-022100.json<br>TC-022107 → TD-TC-022107.json<br>TC-022115 → TD-TC-022115.json<br>TC-022343 → TD-TC-022343.json<br>TC-022344 → TD-TC-022344.json<br>TC-022345 → TD-TC-022345.json<br>TC-022346 → TD-TC-022346.json<br>TC-022347 → TD-TC-022347.json<br>TC-022348 → TD-TC-022348.json<br>TC-022350 → TD-TC-022350.json<br>TC-022351 → TD-TC-022351.json<br>TC-022354 → TD-TC-022354.json<br>TC-022355 → TD-TC-022355.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021852** (BR24_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-021852.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5533544763428085`**<br>• **Card Discretionary Block Data** = **`28042011302119776310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`218521`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-022353 → TD-TC-022353.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022353** (BR24_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-022353.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5561520263249663`**<br>• **Card Discretionary Block Data** = **`29112013142537468610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`223531`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/esi_loyalty_canada_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-021819`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 034.**<br><br>Worklist main A7 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `c322cd1f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/18)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-021819`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 038.**<br><br>Worklist main A8 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `d43035dd`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/22)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-021819`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 039.**<br><br>Worklist main A9 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `b5431c26`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/26)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-021819`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 044.**<br><br>Worklist main A10 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `7b0bb539`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/25)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-021819`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 045.**<br><br>Worklist main A11 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `97dd8200`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/27)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-021819`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 046.**<br><br>Worklist main A12 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `43f67cd6`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/28)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-021819`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Table 047.**<br><br>Worklist main A13 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data.<br><br>**Action:** response-side rule<br><br>**Recorded review:** `3b18955f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 D=021C (no I-049/30)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened the TD files of 021819/021820/021821 - the rule governs data returned in the response, which cannot be certified from request test data. ⚠️<br><br>**Step 4: Action.** response-side rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-021966`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-021966.json and searched the spec (spec-find) - no ATL105 list of supported stored-value transactions was found to state that Mail/Phone Reversal is unsupported, but absence could not be proven; SME to confirm.<br><br>**Action:** -<br><br>**Recorded review:** `0cde87cc`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021966** (BR24_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ESI Loyalty (Canada) Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-021966.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on stored value Card Type 078 - 'transaction not supported'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-021966.json and searched the spec (spec-find) - no ATL105 list of supported stored-value transactions was found to state that Mail/Phone Reversal is unsupported, but absence could not be proven; SME to confirm. ⚠️<br><br>**Step 4: Action.** -

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-021733`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-021733 and its TD files - the expected code for the step is open and no host setup is stated; per precedent NEEDS_SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `b15ecc72`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021733** (BR24_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-021733.step1.purchase.json`, `TD-TC-021733.step2.reversal.json`, `TD-TC-021733.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case step 2 expected_response`<br><br>**Step 2: What the test data sends / setup.** `? (FLAG) - no Response Code stated for the reversal step` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-021733 and its TD files - the expected code for the step is open and no host setup is stated; per precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-021819`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-021819.json - ELEM-A-RULE-036 covers manually keyed cards, not stored credentials; the expiry format for entry mode 10 is not decided.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `d9390d5f`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021819** (BR24_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021819.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0628 with Table 005 entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-021819.json - ELEM-A-RULE-036 covers manually keyed cards, not stored credentials; the expiry format for entry mode 10 is not decided. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-021865`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened both TD files of TC-021865 - completion of an EMV Auth Only carries no chip data; no compendium rule found that requires Segment 130 on completions.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `043b7ec6`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021865** (BR24_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-021865.step1.auth-only.json`, `TD-TC-021865.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-021865.step2.completion.json → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `completion sent without Segment 130` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both TD files of TC-021865 - completion of an EMV Auth Only carries no chip data; no compendium rule found that requires Segment 130 on completions. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-021879`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened the three TD files of TC-021879 - CODE-RULE-053 excludes AO from the grand total but does not say whether an AO bucket is sent after completion.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `ad78f768`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021879** (BR24_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-021879.step1.auth-only.json`, `TD-TC-021879.step2.completion.json`, `TD-TC-021879.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `only card label 'CC  ' bucket, no AO bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened the three TD files of TC-021879 - CODE-RULE-053 excludes AO from the grand total but does not say whether an AO bucket is sent after completion. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-022134`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened both TD files of TC-022134 - a return gives a negative net amount and ATL105 states no sign for totals amounts; SME point.<br><br>**Action:** to confirm with BUYPASS<br><br>**Recorded review:** `8d9d5617`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022134** (BR24_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-022134.step1.return.json`, `TD-TC-022134.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Totals Data Segment`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after a Merchandise Return of 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened both TD files of TC-022134 - a return gives a negative net amount and ATL105 states no sign for totals amounts; SME point. ⚠️<br><br>**Step 4: Action.** to confirm with BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-021722 → TD-TC-021722.step1.purchase.json, TD-TC-021722.step2.reversal.json<br>TC-021724 → TD-TC-021724.step1.purchase.json, TD-TC-021724.step2.timeout-reversal.json<br>TC-021739 → TD-TC-021739.step1.purchase.json, TD-TC-021739.step2.reversal.json<br>TC-021741 → TD-TC-021741.step1.purchase.json, TD-TC-021741.step2.timeout-reversal.json<br>TC-021757 → TD-TC-021757.step1.purchase.json, TD-TC-021757.step2.reversal.json<br>TC-021759 → TD-TC-021759.step1.purchase.json, TD-TC-021759.step2.timeout-reversal.json<br>TC-021773 → TD-TC-021773.step1.purchase.json, TD-TC-021773.step2.reversal.json<br>TC-021775 → TD-TC-021775.step1.purchase.json, TD-TC-021775.step2.timeout-reversal.json<br>TC-021789 → TD-TC-021789.step1.purchase.json, TD-TC-021789.step2.reversal.json<br>TC-021791 → TD-TC-021791.step1.purchase.json, TD-TC-021791.step2.timeout-reversal.json<br>TC-021805 → TD-TC-021805.step1.purchase.json, TD-TC-021805.step2.reversal.json<br>TC-021807 → TD-TC-021807.step1.purchase.json, TD-TC-021807.step2.timeout-reversal.json<br>TC-021821 → TD-TC-021821.step1.purchase.json, TD-TC-021821.step2.reversal.json<br>TC-021823 → TD-TC-021823.step1.purchase.json, TD-TC-021823.step2.timeout-reversal.json<br>TC-021837 → TD-TC-021837.step1.purchase.json, TD-TC-021837.step2.reversal.json<br>TC-021839 → TD-TC-021839.step1.purchase.json, TD-TC-021839.step2.timeout-reversal.json<br>TC-021864 → TD-TC-021864.step1.auth-only.json, TD-TC-021864.step2.cancellation.json<br>TC-021866 → TD-TC-021866.step1.auth-only.json, TD-TC-021866.step2.completion.json<br>TC-021903 → TD-TC-021903.step1.auth-only.json, TD-TC-021903.step2.cancellation.json<br>TC-021905 → TD-TC-021905.step1.auth-only.json, TD-TC-021905.step2.completion.json<br>TC-021942 → TD-TC-021942.step1.auth-only.json, TD-TC-021942.step2.cancellation.json<br>TC-021944 → TD-TC-021944.step1.auth-only.json, TD-TC-021944.step2.completion.json<br>TC-021980 → TD-TC-021980.step1.auth-only.json, TD-TC-021980.step2.cancellation.json<br>TC-021982 → TD-TC-021982.step1.auth-only.json, TD-TC-021982.step2.completion.json<br>TC-022013 → TD-TC-022013.step1.auth-only.json, TD-TC-022013.step2.cancellation.json<br>TC-022015 → TD-TC-022015.step1.auth-only.json, TD-TC-022015.step2.completion.json<br>TC-022046 → TD-TC-022046.step1.auth-only.json, TD-TC-022046.step2.cancellation.json<br>TC-022048 → TD-TC-022048.step1.auth-only.json, TD-TC-022048.step2.completion.json<br>TC-022079 → TD-TC-022079.step1.auth-only.json, TD-TC-022079.step2.cancellation.json<br>TC-022081 → TD-TC-022081.step1.auth-only.json, TD-TC-022081.step2.completion.json<br>TC-022112 → TD-TC-022112.step1.auth-only.json, TD-TC-022112.step2.cancellation.json<br>TC-022114 → TD-TC-022114.step1.auth-only.json, TD-TC-022114.step2.completion.json<br>TC-022346 → TD-TC-022346.json<br>TC-022352 → TD-TC-022352.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021722** (BR24_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-021722.step1.purchase.json`, `TD-TC-021722.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-021722.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-021721`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened both TD files of TC-021721 - a ESI Loyalty (Canada) Stored Value test sends Card Type 078, an Appendix E stored-value card type; the validator's demand for Credit 020 does not fit (whether 078 or 079 is the program's code is for the SME).<br><br>**Conclusion:** validator wanted Card Type 020 (Credit)<br><br>**Recorded review:** `4ad84dc9`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021721** (BR24_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-021721.step1.purchase.json`, `TD-TC-021721.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0078 / 8078 (Card Type 078)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened both TD files of TC-021721 - a ESI Loyalty (Canada) Stored Value test sends Card Type 078, an Appendix E stored-value card type; the validator's demand for Credit 020 does not fit (whether 078 or 079 is the program's code is for the SME).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-021720`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-021720.json - Card Type 078 is an Appendix E stored-value card type, fitting a ESI Loyalty (Canada) Stored Value purchase; the Credit 020 expectation is wrong.<br><br>**Conclusion:** validator wanted Card Type 020 (Credit)<br><br>**Recorded review:** `94a1e603`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021720** (BR24_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-021720.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0078 (Card Type 078)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-021720.json - Card Type 078 is an Appendix E stored-value card type, fitting a ESI Loyalty (Canada) Stored Value purchase; the Credit 020 expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wanted Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-022345`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TD-TC-022345.json - the test's objective is omission of the Terminal Identifier, so no 'different terminal' is involved; per precedent C-07 is rejected.<br><br>**Conclusion:** -<br><br>**Recorded review:** `b3820876`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/esi_loyalty_canada_stored_value/ESI_Loyalty_(Canada)_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-022345** (BR24_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-022345.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Terminal Identifier omitted (None)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-022345.json - the test's objective is omission of the Terminal Identifier, so no 'different terminal' is involved; per precedent C-07 is rejected.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** -

</td>
</tr>
</tbody>
</table>
