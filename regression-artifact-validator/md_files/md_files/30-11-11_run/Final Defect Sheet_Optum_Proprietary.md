# Run Set 30-11-2026: Defect Sheet (Optum Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/optum_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/optum_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-a6cc28c969`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `optum_proprietary:main:20261201-154355-313b02` (status `finalized`)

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

**Main:** [Optum_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Optum_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `optum_proprietary@20261201-154355-313b02`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-052076 → TD-TC-052076.step1.purchase.json, TD-TC-052076.step2.reversal.json<br>TC-052077 → TD-TC-052077.step1.purchase.json, TD-TC-052077.step2.reversal.json<br>TC-052078 → TD-TC-052078.step1.purchase.json, TD-TC-052078.step2.timeout-reversal.json<br>TC-052079 → TD-TC-052079.step1.purchase.json, TD-TC-052079.step2.timeout-reversal.json<br>TC-052084 → TD-TC-052084.step1.purchase.json, TD-TC-052084.step2.reversal.json<br>TC-052085 → TD-TC-052085.step1.purchase.json, TD-TC-052085.step2.timeout-reversal.json<br>TC-052086 → TD-TC-052086.step1.purchase.json, TD-TC-052086.step2.timeout-reversal.json, TD-TC-052086.step3.timeout-reversal.json<br>TC-052087 → TD-TC-052087.step1.purchase.json, TD-TC-052087.step2.timeout-reversal.json<br>TC-052088 → TD-TC-052088.step1.purchase.json, TD-TC-052088.step2.timeout-reversal.json<br>TC-052089 → TD-TC-052089.step1.purchase.json, TD-TC-052089.step2.timeout-reversal.json<br>TC-052090 → TD-TC-052090.step1.purchase.json, TD-TC-052090.step2.timeout-reversal.json, TD-TC-052090.step3.timeout-reversal.json, TD-TC-052090.step4.timeout-reversal.json<br>TC-052091 → TD-TC-052091.step1.purchase.json, TD-TC-052091.step2.reversal.json, TD-TC-052091.step3.totals.json<br>TC-052106 → TD-TC-052106.step1.purchase.json, TD-TC-052106.step2.reversal.json<br>TC-052107 → TD-TC-052107.step1.purchase.json, TD-TC-052107.step2.reversal.json<br>TC-052108 → TD-TC-052108.step1.purchase.json, TD-TC-052108.step2.timeout-reversal.json<br>TC-052109 → TD-TC-052109.step1.purchase.json, TD-TC-052109.step2.timeout-reversal.json<br>TC-052114 → TD-TC-052114.step1.purchase.json, TD-TC-052114.step2.reversal.json<br>TC-052115 → TD-TC-052115.step1.purchase.json, TD-TC-052115.step2.timeout-reversal.json<br>TC-052116 → TD-TC-052116.step1.purchase.json, TD-TC-052116.step2.timeout-reversal.json, TD-TC-052116.step3.timeout-reversal.json<br>TC-052117 → TD-TC-052117.step1.purchase.json, TD-TC-052117.step2.timeout-reversal.json<br>TC-052118 → TD-TC-052118.step1.purchase.json, TD-TC-052118.step2.timeout-reversal.json<br>TC-052119 → TD-TC-052119.step1.purchase.json, TD-TC-052119.step2.timeout-reversal.json<br>TC-052120 → TD-TC-052120.step1.purchase.json, TD-TC-052120.step2.timeout-reversal.json, TD-TC-052120.step3.timeout-reversal.json, TD-TC-052120.step4.timeout-reversal.json<br>TC-052121 → TD-TC-052121.step1.purchase.json, TD-TC-052121.step2.reversal.json, TD-TC-052121.step3.totals.json<br>TC-052136 → TD-TC-052136.step1.purchase.json, TD-TC-052136.step2.reversal.json<br>TC-052137 → TD-TC-052137.step1.purchase.json, TD-TC-052137.step2.reversal.json<br>TC-052138 → TD-TC-052138.step1.purchase.json, TD-TC-052138.step2.timeout-reversal.json<br>TC-052139 → TD-TC-052139.step1.purchase.json, TD-TC-052139.step2.timeout-reversal.json<br>TC-052142 → TD-TC-052142.step1.purchase.json, TD-TC-052142.step2.reversal.json<br>TC-052143 → TD-TC-052143.step1.purchase.json, TD-TC-052143.step2.timeout-reversal.json<br>TC-052144 → TD-TC-052144.step1.purchase.json, TD-TC-052144.step2.timeout-reversal.json, TD-TC-052144.step3.timeout-reversal.json<br>TC-052145 → TD-TC-052145.step1.purchase.json, TD-TC-052145.step2.timeout-reversal.json<br>TC-052146 → TD-TC-052146.step1.purchase.json, TD-TC-052146.step2.timeout-reversal.json<br>TC-052147 → TD-TC-052147.step1.purchase.json, TD-TC-052147.step2.timeout-reversal.json<br>TC-052148 → TD-TC-052148.step1.purchase.json, TD-TC-052148.step2.timeout-reversal.json, TD-TC-052148.step3.timeout-reversal.json, TD-TC-052148.step4.timeout-reversal.json<br>TC-052149 → TD-TC-052149.step1.purchase.json, TD-TC-052149.step2.reversal.json, TD-TC-052149.step3.totals.json<br>TC-052186 → TD-TC-052186.step1.moto-purchase.json, TD-TC-052186.step2.moto-reversal.json<br>TC-052188 → TD-TC-052188.step1.moto-purchase.json, TD-TC-052188.step2.moto-reversal.json<br>TC-052189 → TD-TC-052189.step1.moto-purchase.json, TD-TC-052189.step2.moto-reversal.json<br>TC-052190 → TD-TC-052190.step1.moto-purchase.json, TD-TC-052190.step2.timeout-reversal.json<br>TC-052191 → TD-TC-052191.step1.moto-purchase.json, TD-TC-052191.step2.timeout-reversal.json<br>TC-052193 → TD-TC-052193.step1.moto-purchase.json, TD-TC-052193.step2.moto-reversal.json<br>TC-052194 → TD-TC-052194.step1.moto-purchase.json, TD-TC-052194.step2.timeout-reversal.json<br>TC-052195 → TD-TC-052195.step1.moto-purchase.json, TD-TC-052195.step2.moto-reversal.json, TD-TC-052195.step3.moto-reversal.json<br>TC-052196 → TD-TC-052196.step1.moto-purchase.json, TD-TC-052196.step2.timeout-reversal.json, TD-TC-052196.step3.timeout-reversal.json<br>TC-052197 → TD-TC-052197.step1.moto-purchase.json, TD-TC-052197.step2.timeout-reversal.json<br>TC-052198 → TD-TC-052198.step1.moto-purchase.json, TD-TC-052198.step2.moto-reversal.json, TD-TC-052198.step3.totals.json<br>TC-052203 → TD-TC-052203.step1.moto-purchase.json, TD-TC-052203.step2.moto-reversal.json<br>TC-052204 → TD-TC-052204.step1.moto-purchase.json, TD-TC-052204.step2.moto-reversal.json<br>TC-052205 → TD-TC-052205.step1.moto-purchase.json, TD-TC-052205.step2.timeout-reversal.json<br>TC-052206 → TD-TC-052206.step1.moto-purchase.json, TD-TC-052206.step2.timeout-reversal.json<br>TC-052208 → TD-TC-052208.step1.moto-purchase.json, TD-TC-052208.step2.moto-reversal.json<br>TC-052209 → TD-TC-052209.step1.moto-purchase.json, TD-TC-052209.step2.timeout-reversal.json<br>TC-052210 → TD-TC-052210.step1.moto-purchase.json, TD-TC-052210.step2.moto-reversal.json, TD-TC-052210.step3.moto-reversal.json<br>TC-052211 → TD-TC-052211.step1.moto-purchase.json, TD-TC-052211.step2.timeout-reversal.json, TD-TC-052211.step3.timeout-reversal.json<br>TC-052212 → TD-TC-052212.step1.moto-purchase.json, TD-TC-052212.step2.timeout-reversal.json<br>TC-052213 → TD-TC-052213.step1.moto-purchase.json, TD-TC-052213.step2.moto-reversal.json, TD-TC-052213.step3.totals.json<br>TC-052247 → TD-TC-052247.step1.auth-only.json, TD-TC-052247.step2.completion.json, TD-TC-052247.step3.reversal.json<br>TC-052248 → TD-TC-052248.step1.auth-only.json, TD-TC-052248.step2.completion.json, TD-TC-052248.step3.timeout-reversal.json<br>TC-052260 → TD-TC-052260.step1.auth-only.json, TD-TC-052260.step2.completion.json, TD-TC-052260.step3.reversal.json<br>TC-052261 → TD-TC-052261.step1.auth-only.json, TD-TC-052261.step2.completion.json, TD-TC-052261.step3.timeout-reversal.json<br>TC-052273 → TD-TC-052273.step1.auth-only.json, TD-TC-052273.step2.completion.json, TD-TC-052273.step3.reversal.json<br>TC-052274 → TD-TC-052274.step1.auth-only.json, TD-TC-052274.step2.completion.json, TD-TC-052274.step3.timeout-reversal.json<br>TC-052335 → TD-TC-052335.step1.return.json, TD-TC-052335.step2.void-return.json<br>TC-052336 → TD-TC-052336.step1.return.json, TD-TC-052336.step2.void-return.json<br>TC-052337 → TD-TC-052337.step1.return.json, TD-TC-052337.step2.void-return.json<br>TC-052338 → TD-TC-052338.step1.return.json, TD-TC-052338.step2.void-return.json, TD-TC-052338.step3.void-return.json<br>TC-052339 → TD-TC-052339.step1.return.json, TD-TC-052339.step2.void-return.json, TD-TC-052339.step3.totals.json<br>TC-052344 → TD-TC-052344.step1.return.json, TD-TC-052344.step2.void-return.json<br>TC-052345 → TD-TC-052345.step1.return.json, TD-TC-052345.step2.void-return.json<br>TC-052346 → TD-TC-052346.step1.return.json, TD-TC-052346.step2.void-return.json<br>TC-052347 → TD-TC-052347.step1.return.json, TD-TC-052347.step2.void-return.json, TD-TC-052347.step3.void-return.json<br>TC-052348 → TD-TC-052348.step1.return.json, TD-TC-052348.step2.void-return.json, TD-TC-052348.step3.totals.json<br>TC-052353 → TD-TC-052353.step1.return.json, TD-TC-052353.step2.void-return.json<br>TC-052354 → TD-TC-052354.step1.return.json, TD-TC-052354.step2.void-return.json<br>TC-052355 → TD-TC-052355.step1.return.json, TD-TC-052355.step2.void-return.json<br>TC-052356 → TD-TC-052356.step1.return.json, TD-TC-052356.step2.void-return.json, TD-TC-052356.step3.void-return.json<br>TC-052357 → TD-TC-052357.step1.return.json, TD-TC-052357.step2.void-return.json, TD-TC-052357.step3.totals.json<br>TC-052404 → TD-TC-052404.step1.purchase.json, TD-TC-052404.step2.reversal.json, TD-TC-052404.step3.reversal.json<br>TC-052407 → TD-TC-052407.step1.purchase.json, TD-TC-052407.step2.reversal.json, TD-TC-052407.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-052076.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0829' (August 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2908'; the file repeats '0829', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2908 (YYMM of the keyed MMYY 0829)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052076** (BR99_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-052076.step1.purchase.json`, `TD-TC-052076.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-052076.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5564944885047346`**<br>• **Card Discretionary Block Data** = **`0829`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520761`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-052076.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5564944885047346`**<br>• **Card Discretionary Block Data** = **`0829`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`5QWTND`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-052076.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0829' (August 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2908'; the file repeats '0829', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0829` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2908` - the expiry as YYMM (the original's MMYY `0829` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2908 (YYMM of the keyed MMYY 0829)<br><br>**Check by hand:** step 2, [TD-TC-052076.step2.reversal.json line 15](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052076.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-052225 → TD-TC-052225.step1.auth-only.json, TD-TC-052225.step2.completion.json, TD-TC-052225.step3.totals.json<br>TC-052226 → TD-TC-052226.step1.auth-only.json, TD-TC-052226.step2.totals.json<br>TC-052238 → TD-TC-052238.step1.auth-only.json, TD-TC-052238.step2.completion.json, TD-TC-052238.step3.totals.json<br>TC-052239 → TD-TC-052239.step1.auth-only.json, TD-TC-052239.step2.totals.json<br>TC-052251 → TD-TC-052251.step1.auth-only.json, TD-TC-052251.step2.completion.json, TD-TC-052251.step3.totals.json<br>TC-052252 → TD-TC-052252.step1.auth-only.json, TD-TC-052252.step2.totals.json<br>TC-052264 → TD-TC-052264.step1.auth-only.json, TD-TC-052264.step2.completion.json, TD-TC-052264.step3.totals.json<br>TC-052265 → TD-TC-052265.step1.auth-only.json, TD-TC-052265.step2.totals.json<br>TC-052277 → TD-TC-052277.step1.auth-only.json, TD-TC-052277.step2.completion.json, TD-TC-052277.step3.totals.json<br>TC-052278 → TD-TC-052278.step1.auth-only.json, TD-TC-052278.step2.totals.json<br>TC-052289 → TD-TC-052289.step1.auth-only.json, TD-TC-052289.step2.completion.json, TD-TC-052289.step3.totals.json<br>TC-052290 → TD-TC-052290.step1.auth-only.json, TD-TC-052290.step2.totals.json<br>TC-052298 → TD-TC-052298.step1.moto-auth-only.json, TD-TC-052298.step2.completion.json, TD-TC-052298.step3.totals.json<br>TC-052299 → TD-TC-052299.step1.moto-auth-only.json, TD-TC-052299.step2.totals.json<br>TC-052311 → TD-TC-052311.step1.moto-auth-only.json, TD-TC-052311.step2.completion.json, TD-TC-052311.step3.totals.json<br>TC-052312 → TD-TC-052312.step1.moto-auth-only.json, TD-TC-052312.step2.totals.json<br>TC-052321 → TD-TC-052321.step1.return.json, TD-TC-052321.step2.void-return.json, TD-TC-052321.step3.totals.json<br>TC-052330 → TD-TC-052330.step1.return.json, TD-TC-052330.step2.void-return.json, TD-TC-052330.step3.totals.json<br>TC-052339 → TD-TC-052339.step1.return.json, TD-TC-052339.step2.void-return.json, TD-TC-052339.step3.totals.json<br>TC-052348 → TD-TC-052348.step1.return.json, TD-TC-052348.step2.void-return.json, TD-TC-052348.step3.totals.json<br>TC-052357 → TD-TC-052357.step1.return.json, TD-TC-052357.step2.void-return.json, TD-TC-052357.step3.totals.json<br>TC-052365 → TD-TC-052365.step1.return.json, TD-TC-052365.step2.void-return.json, TD-TC-052365.step3.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052225** (BR99_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-052225.step1.auth-only.json`, `TD-TC-052225.step2.completion.json`, `TD-TC-052225.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-052225.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5564207355809920`**<br>• **Card Discretionary Block Data** = **`31081018081204023110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`522251`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-052225.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5564207355809920`**<br>• **Card Discretionary Block Data** = **`3108`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`522251`**<br>• **Approval Number** = **`2WCLD2`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-052225.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`8P43QF6L`**<br>• **Software Version** = **`N4109PMC`**<br>• **Firmware Version** = **`YPWN8TQT`**<br>• **Sequence Number** = **`522252`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** PR count 00001 with amount 00001500 for the 1500 Purchase/Capture completion<br><br>**Check by hand:** step 3, [TD-TC-052225.step3.totals.json line 5](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052225.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-052015 → TD-TC-052015.step1.purchase.json, TD-TC-052015.step2.reversal.json<br>TC-052016 → TD-TC-052016.step1.purchase.json, TD-TC-052016.step2.timeout-reversal.json<br>TC-052017 → TD-TC-052017.step1.purchase.json, TD-TC-052017.step2.timeout-reversal.json<br>TC-052024 → TD-TC-052024.step1.purchase.json, TD-TC-052024.step2.timeout-reversal.json, TD-TC-052024.step3.timeout-reversal.json<br>TC-052025 → TD-TC-052025.step1.purchase.json, TD-TC-052025.step2.timeout-reversal.json<br>TC-052035 → TD-TC-052035.json<br>TC-052046 → TD-TC-052046.step1.purchase.json, TD-TC-052046.step2.reversal.json<br>TC-052047 → TD-TC-052047.step1.purchase.json, TD-TC-052047.step2.reversal.json<br>TC-052048 → TD-TC-052048.step1.purchase.json, TD-TC-052048.step2.timeout-reversal.json<br>TC-052049 → TD-TC-052049.step1.purchase.json, TD-TC-052049.step2.timeout-reversal.json<br>TC-052056 → TD-TC-052056.step1.purchase.json, TD-TC-052056.step2.timeout-reversal.json, TD-TC-052056.step3.timeout-reversal.json<br>TC-052057 → TD-TC-052057.step1.purchase.json, TD-TC-052057.step2.timeout-reversal.json<br>TC-052076 → TD-TC-052076.step1.purchase.json, TD-TC-052076.step2.reversal.json<br>TC-052077 → TD-TC-052077.step1.purchase.json, TD-TC-052077.step2.reversal.json<br>TC-052078 → TD-TC-052078.step1.purchase.json, TD-TC-052078.step2.timeout-reversal.json<br>TC-052079 → TD-TC-052079.step1.purchase.json, TD-TC-052079.step2.timeout-reversal.json<br>TC-052086 → TD-TC-052086.step1.purchase.json, TD-TC-052086.step2.timeout-reversal.json, TD-TC-052086.step3.timeout-reversal.json<br>TC-052087 → TD-TC-052087.step1.purchase.json, TD-TC-052087.step2.timeout-reversal.json<br>TC-052106 → TD-TC-052106.step1.purchase.json, TD-TC-052106.step2.reversal.json<br>TC-052107 → TD-TC-052107.step1.purchase.json, TD-TC-052107.step2.reversal.json<br>TC-052108 → TD-TC-052108.step1.purchase.json, TD-TC-052108.step2.timeout-reversal.json<br>TC-052109 → TD-TC-052109.step1.purchase.json, TD-TC-052109.step2.timeout-reversal.json<br>TC-052116 → TD-TC-052116.step1.purchase.json, TD-TC-052116.step2.timeout-reversal.json, TD-TC-052116.step3.timeout-reversal.json<br>TC-052117 → TD-TC-052117.step1.purchase.json, TD-TC-052117.step2.timeout-reversal.json<br>TC-052136 → TD-TC-052136.step1.purchase.json, TD-TC-052136.step2.reversal.json<br>TC-052137 → TD-TC-052137.step1.purchase.json, TD-TC-052137.step2.reversal.json<br>TC-052138 → TD-TC-052138.step1.purchase.json, TD-TC-052138.step2.timeout-reversal.json<br>TC-052139 → TD-TC-052139.step1.purchase.json, TD-TC-052139.step2.timeout-reversal.json<br>TC-052144 → TD-TC-052144.step1.purchase.json, TD-TC-052144.step2.timeout-reversal.json, TD-TC-052144.step3.timeout-reversal.json<br>TC-052145 → TD-TC-052145.step1.purchase.json, TD-TC-052145.step2.timeout-reversal.json<br>TC-052166 → TD-TC-052166.step1.purchase.json, TD-TC-052166.step2.reversal.json<br>TC-052167 → TD-TC-052167.step1.purchase.json, TD-TC-052167.step2.reversal.json<br>TC-052168 → TD-TC-052168.step1.purchase.json, TD-TC-052168.step2.timeout-reversal.json<br>TC-052169 → TD-TC-052169.step1.purchase.json, TD-TC-052169.step2.timeout-reversal.json<br>TC-052176 → TD-TC-052176.step1.purchase.json, TD-TC-052176.step2.timeout-reversal.json, TD-TC-052176.step3.timeout-reversal.json<br>TC-052177 → TD-TC-052177.step1.purchase.json, TD-TC-052177.step2.timeout-reversal.json<br>TC-052188 → TD-TC-052188.step1.moto-purchase.json, TD-TC-052188.step2.moto-reversal.json<br>TC-052189 → TD-TC-052189.step1.moto-purchase.json, TD-TC-052189.step2.moto-reversal.json<br>TC-052190 → TD-TC-052190.step1.moto-purchase.json, TD-TC-052190.step2.timeout-reversal.json<br>TC-052191 → TD-TC-052191.step1.moto-purchase.json, TD-TC-052191.step2.timeout-reversal.json<br>TC-052195 → TD-TC-052195.step1.moto-purchase.json, TD-TC-052195.step2.moto-reversal.json, TD-TC-052195.step3.moto-reversal.json<br>TC-052196 → TD-TC-052196.step1.moto-purchase.json, TD-TC-052196.step2.timeout-reversal.json, TD-TC-052196.step3.timeout-reversal.json<br>TC-052203 → TD-TC-052203.step1.moto-purchase.json, TD-TC-052203.step2.moto-reversal.json<br>TC-052204 → TD-TC-052204.step1.moto-purchase.json, TD-TC-052204.step2.moto-reversal.json<br>TC-052205 → TD-TC-052205.step1.moto-purchase.json, TD-TC-052205.step2.timeout-reversal.json<br>TC-052206 → TD-TC-052206.step1.moto-purchase.json, TD-TC-052206.step2.timeout-reversal.json<br>TC-052210 → TD-TC-052210.step1.moto-purchase.json, TD-TC-052210.step2.moto-reversal.json, TD-TC-052210.step3.moto-reversal.json<br>TC-052211 → TD-TC-052211.step1.moto-purchase.json, TD-TC-052211.step2.timeout-reversal.json, TD-TC-052211.step3.timeout-reversal.json<br>TC-052218 → TD-TC-052218.step1.auth-only.json, TD-TC-052218.step2.completion.json<br>TC-052219 → TD-TC-052219.step1.auth-only.json, TD-TC-052219.step2.completion.json<br>TC-052228 → TD-TC-052228.step1.auth-only.json, TD-TC-052228.step2.completion.json<br>TC-052231 → TD-TC-052231.step1.auth-only.json, TD-TC-052231.step2.completion.json<br>TC-052232 → TD-TC-052232.step1.auth-only.json, TD-TC-052232.step2.completion.json<br>TC-052241 → TD-TC-052241.step1.auth-only.json, TD-TC-052241.step2.completion.json<br>TC-052244 → TD-TC-052244.step1.auth-only.json, TD-TC-052244.step2.completion.json<br>TC-052245 → TD-TC-052245.step1.auth-only.json, TD-TC-052245.step2.completion.json<br>TC-052254 → TD-TC-052254.step1.auth-only.json, TD-TC-052254.step2.completion.json<br>TC-052257 → TD-TC-052257.step1.auth-only.json, TD-TC-052257.step2.completion.json<br>TC-052258 → TD-TC-052258.step1.auth-only.json, TD-TC-052258.step2.completion.json<br>TC-052267 → TD-TC-052267.step1.auth-only.json, TD-TC-052267.step2.completion.json<br>TC-052270 → TD-TC-052270.step1.auth-only.json, TD-TC-052270.step2.completion.json<br>TC-052271 → TD-TC-052271.step1.auth-only.json, TD-TC-052271.step2.completion.json<br>TC-052279 → TD-TC-052279.step1.auth-only.json, TD-TC-052279.step2.completion.json<br>TC-052282 → TD-TC-052282.step1.auth-only.json, TD-TC-052282.step2.completion.json<br>TC-052283 → TD-TC-052283.step1.auth-only.json, TD-TC-052283.step2.completion.json<br>TC-052292 → TD-TC-052292.step1.auth-only.json, TD-TC-052292.step2.completion.json<br>TC-052295 → TD-TC-052295.step1.moto-auth-only.json, TD-TC-052295.step2.completion.json<br>TC-052296 → TD-TC-052296.step1.moto-auth-only.json, TD-TC-052296.step2.completion.json<br>TC-052301 → TD-TC-052301.step1.moto-auth-only.json, TD-TC-052301.step2.completion.json<br>TC-052303 → TD-TC-052303.json<br>TC-052304 → TD-TC-052304.json<br>TC-052305 → TD-TC-052305.json<br>TC-052306 → TD-TC-052306.json<br>TC-052308 → TD-TC-052308.step1.moto-auth-only.json, TD-TC-052308.step2.completion.json<br>TC-052309 → TD-TC-052309.step1.moto-auth-only.json, TD-TC-052309.step2.completion.json<br>TC-052313 → TD-TC-052313.step1.moto-auth-only.json, TD-TC-052313.step2.completion.json<br>TC-052317 → TD-TC-052317.step1.return.json, TD-TC-052317.step2.void-return.json<br>TC-052318 → TD-TC-052318.step1.return.json, TD-TC-052318.step2.void-return.json<br>TC-052320 → TD-TC-052320.step1.return.json, TD-TC-052320.step2.void-return.json, TD-TC-052320.step3.void-return.json<br>TC-052326 → TD-TC-052326.step1.return.json, TD-TC-052326.step2.void-return.json<br>TC-052327 → TD-TC-052327.step1.return.json, TD-TC-052327.step2.void-return.json<br>TC-052329 → TD-TC-052329.step1.return.json, TD-TC-052329.step2.void-return.json, TD-TC-052329.step3.void-return.json<br>TC-052335 → TD-TC-052335.step1.return.json, TD-TC-052335.step2.void-return.json<br>TC-052336 → TD-TC-052336.step1.return.json, TD-TC-052336.step2.void-return.json<br>TC-052338 → TD-TC-052338.step1.return.json, TD-TC-052338.step2.void-return.json, TD-TC-052338.step3.void-return.json<br>TC-052344 → TD-TC-052344.step1.return.json, TD-TC-052344.step2.void-return.json<br>TC-052345 → TD-TC-052345.step1.return.json, TD-TC-052345.step2.void-return.json<br>TC-052347 → TD-TC-052347.step1.return.json, TD-TC-052347.step2.void-return.json, TD-TC-052347.step3.void-return.json<br>TC-052353 → TD-TC-052353.step1.return.json, TD-TC-052353.step2.void-return.json<br>TC-052354 → TD-TC-052354.step1.return.json, TD-TC-052354.step2.void-return.json<br>TC-052356 → TD-TC-052356.step1.return.json, TD-TC-052356.step2.void-return.json, TD-TC-052356.step3.void-return.json<br>TC-052361 → TD-TC-052361.step1.return.json, TD-TC-052361.step2.void-return.json<br>TC-052362 → TD-TC-052362.step1.return.json, TD-TC-052362.step2.void-return.json<br>TC-052364 → TD-TC-052364.step1.return.json, TD-TC-052364.step2.void-return.json, TD-TC-052364.step3.void-return.json<br>TC-052398 → TD-TC-052398.step1.purchase.json, TD-TC-052398.step2.reversal.json, TD-TC-052398.step3.reversal.json<br>TC-052401 → TD-TC-052401.step1.purchase.json, TD-TC-052401.step2.reversal.json, TD-TC-052401.step3.reversal.json<br>TC-052404 → TD-TC-052404.step1.purchase.json, TD-TC-052404.step2.reversal.json, TD-TC-052404.step3.reversal.json<br>TC-052407 → TD-TC-052407.step1.purchase.json, TD-TC-052407.step2.reversal.json, TD-TC-052407.step3.reversal.json<br>TC-052410 → TD-TC-052410.step1.purchase.json, TD-TC-052410.step2.reversal.json, TD-TC-052410.step3.reversal.json<br>TC-052427 → TD-TC-052427.json<br>TC-052428 → TD-TC-052428.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-052014.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052015** (BR99_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-052015.step1.purchase.json`, `TD-TC-052015.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-052015.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5569952395628187`**<br>• **Card Discretionary Block Data** = **`30071011278001581710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520151`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-052015.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5569952395628187`**<br>• **Card Discretionary Block Data** = **`3007`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520151`**<br>• **Approval Number** = **`47AVTZ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-052015.step1.purchase.json line 10](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052015.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-052136 → TD-TC-052136.step1.purchase.json, TD-TC-052136.step2.reversal.json<br>TC-052137 → TD-TC-052137.step1.purchase.json, TD-TC-052137.step2.reversal.json<br>TC-052138 → TD-TC-052138.step1.purchase.json, TD-TC-052138.step2.timeout-reversal.json<br>TC-052139 → TD-TC-052139.step1.purchase.json, TD-TC-052139.step2.timeout-reversal.json<br>TC-052144 → TD-TC-052144.step1.purchase.json, TD-TC-052144.step2.timeout-reversal.json, TD-TC-052144.step3.timeout-reversal.json<br>TC-052145 → TD-TC-052145.step1.purchase.json, TD-TC-052145.step2.timeout-reversal.json<br>TC-052203 → TD-TC-052203.step1.moto-purchase.json, TD-TC-052203.step2.moto-reversal.json<br>TC-052204 → TD-TC-052204.step1.moto-purchase.json, TD-TC-052204.step2.moto-reversal.json<br>TC-052205 → TD-TC-052205.step1.moto-purchase.json, TD-TC-052205.step2.timeout-reversal.json<br>TC-052206 → TD-TC-052206.step1.moto-purchase.json, TD-TC-052206.step2.timeout-reversal.json<br>TC-052210 → TD-TC-052210.step1.moto-purchase.json, TD-TC-052210.step2.moto-reversal.json, TD-TC-052210.step3.moto-reversal.json<br>TC-052211 → TD-TC-052211.step1.moto-purchase.json, TD-TC-052211.step2.timeout-reversal.json, TD-TC-052211.step3.timeout-reversal.json<br>TC-052270 → TD-TC-052270.step1.auth-only.json, TD-TC-052270.step2.completion.json<br>TC-052271 → TD-TC-052271.step1.auth-only.json, TD-TC-052271.step2.completion.json<br>TC-052279 → TD-TC-052279.step1.auth-only.json, TD-TC-052279.step2.completion.json<br>TC-052308 → TD-TC-052308.step1.moto-auth-only.json, TD-TC-052308.step2.completion.json<br>TC-052309 → TD-TC-052309.step1.moto-auth-only.json, TD-TC-052309.step2.completion.json<br>TC-052313 → TD-TC-052313.step1.moto-auth-only.json, TD-TC-052313.step2.completion.json<br>TC-052353 → TD-TC-052353.step1.return.json, TD-TC-052353.step2.void-return.json<br>TC-052354 → TD-TC-052354.step1.return.json, TD-TC-052354.step2.void-return.json<br>TC-052356 → TD-TC-052356.step1.return.json, TD-TC-052356.step2.void-return.json, TD-TC-052356.step3.void-return.json<br>TC-052427 → TD-TC-052427.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052136** (BR99_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-052136.step1.purchase.json`, `TD-TC-052136.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-052136.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5561459392296321`**<br>• **Card Discretionary Block Data** = **`1228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`521361`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-052136.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5561459392296321`**<br>• **Card Discretionary Block Data** = **`1228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`C55DR3`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-052136.step1.purchase.json line 27](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052136.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-052427 → TD-TC-052427.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052427** (BR99_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-052427.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5560908677964376`**<br>• **Card Discretionary Block Data** = **`0632`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-052427.json line 27](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052427.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-052429 → TD-TC-052429.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052429** (BR99_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-052429.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5567920182176498`**<br>• **Card Discretionary Block Data** = **`29041016468296290210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`524291`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-052429.json line 24](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052429.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-052004 → TD-TC-052004.json<br>TC-052005 → TD-TC-052005.json<br>TC-052006 → TD-TC-052006.json<br>TC-052007 → TD-TC-052007.json<br>TC-052008 → TD-TC-052008.json<br>TC-052010 → TD-TC-052010.json<br>TC-052011 → TD-TC-052011.json<br>TC-052012 → TD-TC-052012.json<br>TC-052013 → TD-TC-052013.json<br>TC-052018 → TD-TC-052018.json<br>TC-052020 → TD-TC-052020.json<br>TC-052021 → TD-TC-052021.json<br>TC-052022 → TD-TC-052022.step1.purchase.json, TD-TC-052022.step2.reversal.json<br>TC-052023 → TD-TC-052023.step1.purchase.json, TD-TC-052023.step2.timeout-reversal.json<br>TC-052026 → TD-TC-052026.step1.purchase.json, TD-TC-052026.step2.timeout-reversal.json<br>TC-052027 → TD-TC-052027.step1.purchase.json, TD-TC-052027.step2.timeout-reversal.json<br>TC-052028 → TD-TC-052028.step1.purchase.json, TD-TC-052028.step2.timeout-reversal.json, TD-TC-052028.step3.timeout-reversal.json, TD-TC-052028.step4.timeout-reversal.json<br>TC-052029 → TD-TC-052029.step1.purchase.json, TD-TC-052029.step2.reversal.json, TD-TC-052029.step3.totals.json<br>TC-052030 → TD-TC-052030.step1.purchase.json, TD-TC-052030.step2.totals.json<br>TC-052031 → TD-TC-052031.json<br>TC-052032 → TD-TC-052032.json<br>TC-052034 → TD-TC-052034.json<br>TC-052036 → TD-TC-052036.json<br>TC-052037 → TD-TC-052037.json<br>TC-052038 → TD-TC-052038.json<br>TC-052039 → TD-TC-052039.json<br>TC-052040 → TD-TC-052040.json<br>TC-052042 → TD-TC-052042.json<br>TC-052043 → TD-TC-052043.json<br>TC-052044 → TD-TC-052044.json<br>TC-052045 → TD-TC-052045.json<br>TC-052050 → TD-TC-052050.json<br>TC-052052 → TD-TC-052052.json<br>TC-052053 → TD-TC-052053.json<br>TC-052054 → TD-TC-052054.step1.purchase.json, TD-TC-052054.step2.reversal.json<br>TC-052055 → TD-TC-052055.step1.purchase.json, TD-TC-052055.step2.timeout-reversal.json<br>TC-052058 → TD-TC-052058.step1.purchase.json, TD-TC-052058.step2.timeout-reversal.json<br>TC-052059 → TD-TC-052059.step1.purchase.json, TD-TC-052059.step2.timeout-reversal.json<br>TC-052060 → TD-TC-052060.step1.purchase.json, TD-TC-052060.step2.timeout-reversal.json, TD-TC-052060.step3.timeout-reversal.json, TD-TC-052060.step4.timeout-reversal.json<br>TC-052061 → TD-TC-052061.step1.purchase.json, TD-TC-052061.step2.reversal.json, TD-TC-052061.step3.totals.json<br>TC-052062 → TD-TC-052062.step1.purchase.json, TD-TC-052062.step2.totals.json<br>TC-052063 → TD-TC-052063.json<br>TC-052064 → TD-TC-052064.json<br>TC-052066 → TD-TC-052066.json<br>TC-052067 → TD-TC-052067.json<br>TC-052068 → TD-TC-052068.json<br>TC-052069 → TD-TC-052069.json<br>TC-052070 → TD-TC-052070.json<br>TC-052072 → TD-TC-052072.json<br>TC-052073 → TD-TC-052073.json<br>TC-052074 → TD-TC-052074.json<br>TC-052075 → TD-TC-052075.json<br>TC-052080 → TD-TC-052080.json<br>TC-052082 → TD-TC-052082.json<br>TC-052083 → TD-TC-052083.json<br>TC-052084 → TD-TC-052084.step1.purchase.json, TD-TC-052084.step2.reversal.json<br>TC-052085 → TD-TC-052085.step1.purchase.json, TD-TC-052085.step2.timeout-reversal.json<br>TC-052088 → TD-TC-052088.step1.purchase.json, TD-TC-052088.step2.timeout-reversal.json<br>TC-052089 → TD-TC-052089.step1.purchase.json, TD-TC-052089.step2.timeout-reversal.json<br>TC-052090 → TD-TC-052090.step1.purchase.json, TD-TC-052090.step2.timeout-reversal.json, TD-TC-052090.step3.timeout-reversal.json, TD-TC-052090.step4.timeout-reversal.json<br>TC-052091 → TD-TC-052091.step1.purchase.json, TD-TC-052091.step2.reversal.json, TD-TC-052091.step3.totals.json<br>TC-052092 → TD-TC-052092.step1.purchase.json, TD-TC-052092.step2.totals.json<br>TC-052093 → TD-TC-052093.json<br>TC-052094 → TD-TC-052094.json<br>TC-052096 → TD-TC-052096.json<br>TC-052097 → TD-TC-052097.json<br>TC-052098 → TD-TC-052098.json<br>TC-052099 → TD-TC-052099.json<br>TC-052100 → TD-TC-052100.json<br>TC-052102 → TD-TC-052102.json<br>TC-052103 → TD-TC-052103.json<br>TC-052104 → TD-TC-052104.json<br>TC-052105 → TD-TC-052105.json<br>TC-052110 → TD-TC-052110.json<br>TC-052112 → TD-TC-052112.json<br>TC-052113 → TD-TC-052113.json<br>TC-052114 → TD-TC-052114.step1.purchase.json, TD-TC-052114.step2.reversal.json<br>TC-052115 → TD-TC-052115.step1.purchase.json, TD-TC-052115.step2.timeout-reversal.json<br>TC-052118 → TD-TC-052118.step1.purchase.json, TD-TC-052118.step2.timeout-reversal.json<br>TC-052119 → TD-TC-052119.step1.purchase.json, TD-TC-052119.step2.timeout-reversal.json<br>TC-052120 → TD-TC-052120.step1.purchase.json, TD-TC-052120.step2.timeout-reversal.json, TD-TC-052120.step3.timeout-reversal.json, TD-TC-052120.step4.timeout-reversal.json<br>TC-052121 → TD-TC-052121.step1.purchase.json, TD-TC-052121.step2.reversal.json, TD-TC-052121.step3.totals.json<br>TC-052122 → TD-TC-052122.step1.purchase.json, TD-TC-052122.step2.totals.json<br>TC-052123 → TD-TC-052123.json<br>TC-052124 → TD-TC-052124.json<br>TC-052126 → TD-TC-052126.json<br>TC-052127 → TD-TC-052127.json<br>TC-052128 → TD-TC-052128.json<br>TC-052129 → TD-TC-052129.json<br>TC-052130 → TD-TC-052130.json<br>TC-052132 → TD-TC-052132.json<br>TC-052133 → TD-TC-052133.json<br>TC-052134 → TD-TC-052134.json<br>TC-052135 → TD-TC-052135.json<br>TC-052140 → TD-TC-052140.json<br>TC-052141 → TD-TC-052141.json<br>TC-052142 → TD-TC-052142.step1.purchase.json, TD-TC-052142.step2.reversal.json<br>TC-052143 → TD-TC-052143.step1.purchase.json, TD-TC-052143.step2.timeout-reversal.json<br>TC-052146 → TD-TC-052146.step1.purchase.json, TD-TC-052146.step2.timeout-reversal.json<br>TC-052147 → TD-TC-052147.step1.purchase.json, TD-TC-052147.step2.timeout-reversal.json<br>TC-052148 → TD-TC-052148.step1.purchase.json, TD-TC-052148.step2.timeout-reversal.json, TD-TC-052148.step3.timeout-reversal.json, TD-TC-052148.step4.timeout-reversal.json<br>TC-052149 → TD-TC-052149.step1.purchase.json, TD-TC-052149.step2.reversal.json, TD-TC-052149.step3.totals.json<br>TC-052150 → TD-TC-052150.step1.purchase.json, TD-TC-052150.step2.totals.json<br>TC-052151 → TD-TC-052151.json<br>TC-052152 → TD-TC-052152.json<br>TC-052155 → TD-TC-052155.json<br>TC-052156 → TD-TC-052156.json<br>TC-052157 → TD-TC-052157.json<br>TC-052158 → TD-TC-052158.json<br>TC-052159 → TD-TC-052159.json<br>TC-052160 → TD-TC-052160.json<br>TC-052162 → TD-TC-052162.json<br>TC-052163 → TD-TC-052163.json<br>TC-052164 → TD-TC-052164.json<br>TC-052165 → TD-TC-052165.json<br>TC-052170 → TD-TC-052170.json<br>TC-052172 → TD-TC-052172.json<br>TC-052173 → TD-TC-052173.json<br>TC-052174 → TD-TC-052174.step1.purchase.json, TD-TC-052174.step2.reversal.json<br>TC-052175 → TD-TC-052175.step1.purchase.json, TD-TC-052175.step2.timeout-reversal.json<br>TC-052178 → TD-TC-052178.step1.purchase.json, TD-TC-052178.step2.timeout-reversal.json<br>TC-052179 → TD-TC-052179.step1.purchase.json, TD-TC-052179.step2.timeout-reversal.json<br>TC-052180 → TD-TC-052180.step1.purchase.json, TD-TC-052180.step2.timeout-reversal.json, TD-TC-052180.step3.timeout-reversal.json, TD-TC-052180.step4.timeout-reversal.json<br>TC-052181 → TD-TC-052181.step1.purchase.json, TD-TC-052181.step2.reversal.json, TD-TC-052181.step3.totals.json<br>TC-052182 → TD-TC-052182.step1.purchase.json, TD-TC-052182.step2.totals.json<br>TC-052183 → TD-TC-052183.json<br>TC-052184 → TD-TC-052184.json<br>TC-052186 → TD-TC-052186.step1.moto-purchase.json, TD-TC-052186.step2.moto-reversal.json<br>TC-052187 → TD-TC-052187.json<br>TC-052192 → TD-TC-052192.json<br>TC-052193 → TD-TC-052193.step1.moto-purchase.json, TD-TC-052193.step2.moto-reversal.json<br>TC-052194 → TD-TC-052194.step1.moto-purchase.json, TD-TC-052194.step2.timeout-reversal.json<br>TC-052197 → TD-TC-052197.step1.moto-purchase.json, TD-TC-052197.step2.timeout-reversal.json<br>TC-052198 → TD-TC-052198.step1.moto-purchase.json, TD-TC-052198.step2.moto-reversal.json, TD-TC-052198.step3.totals.json<br>TC-052199 → TD-TC-052199.step1.moto-purchase.json, TD-TC-052199.step2.totals.json<br>TC-052202 → TD-TC-052202.json<br>TC-052207 → TD-TC-052207.json<br>TC-052208 → TD-TC-052208.step1.moto-purchase.json, TD-TC-052208.step2.moto-reversal.json<br>TC-052209 → TD-TC-052209.step1.moto-purchase.json, TD-TC-052209.step2.timeout-reversal.json<br>TC-052212 → TD-TC-052212.step1.moto-purchase.json, TD-TC-052212.step2.timeout-reversal.json<br>TC-052213 → TD-TC-052213.step1.moto-purchase.json, TD-TC-052213.step2.moto-reversal.json, TD-TC-052213.step3.totals.json<br>TC-052214 → TD-TC-052214.step1.moto-purchase.json, TD-TC-052214.step2.totals.json<br>TC-052216 → TD-TC-052216.step1.auth-only.json, TD-TC-052216.step2.completion.json<br>TC-052217 → TD-TC-052217.json<br>TC-052220 → TD-TC-052220.step1.auth-only.json, TD-TC-052220.step2.completion.json<br>TC-052221 → TD-TC-052221.step1.auth-only.json, TD-TC-052221.step2.completion.json, TD-TC-052221.step3.reversal.json<br>TC-052222 → TD-TC-052222.step1.auth-only.json, TD-TC-052222.step2.completion.json, TD-TC-052222.step3.timeout-reversal.json<br>TC-052223 → TD-TC-052223.step1.auth-only.json, TD-TC-052223.step2.completion.json<br>TC-052224 → TD-TC-052224.step1.auth-only.json, TD-TC-052224.step2.completion.json<br>TC-052225 → TD-TC-052225.step1.auth-only.json, TD-TC-052225.step2.completion.json, TD-TC-052225.step3.totals.json<br>TC-052226 → TD-TC-052226.step1.auth-only.json, TD-TC-052226.step2.totals.json<br>TC-052230 → TD-TC-052230.json<br>TC-052233 → TD-TC-052233.step1.auth-only.json, TD-TC-052233.step2.completion.json<br>TC-052234 → TD-TC-052234.step1.auth-only.json, TD-TC-052234.step2.completion.json, TD-TC-052234.step3.reversal.json<br>TC-052235 → TD-TC-052235.step1.auth-only.json, TD-TC-052235.step2.completion.json, TD-TC-052235.step3.timeout-reversal.json<br>TC-052236 → TD-TC-052236.step1.auth-only.json, TD-TC-052236.step2.completion.json<br>TC-052237 → TD-TC-052237.step1.auth-only.json, TD-TC-052237.step2.completion.json<br>TC-052238 → TD-TC-052238.step1.auth-only.json, TD-TC-052238.step2.completion.json, TD-TC-052238.step3.totals.json<br>TC-052239 → TD-TC-052239.step1.auth-only.json, TD-TC-052239.step2.totals.json<br>TC-052243 → TD-TC-052243.json<br>TC-052246 → TD-TC-052246.step1.auth-only.json, TD-TC-052246.step2.completion.json<br>TC-052247 → TD-TC-052247.step1.auth-only.json, TD-TC-052247.step2.completion.json, TD-TC-052247.step3.reversal.json<br>TC-052248 → TD-TC-052248.step1.auth-only.json, TD-TC-052248.step2.completion.json, TD-TC-052248.step3.timeout-reversal.json<br>TC-052249 → TD-TC-052249.step1.auth-only.json, TD-TC-052249.step2.completion.json<br>TC-052250 → TD-TC-052250.step1.auth-only.json, TD-TC-052250.step2.completion.json<br>TC-052251 → TD-TC-052251.step1.auth-only.json, TD-TC-052251.step2.completion.json, TD-TC-052251.step3.totals.json<br>TC-052252 → TD-TC-052252.step1.auth-only.json, TD-TC-052252.step2.totals.json<br>TC-052256 → TD-TC-052256.json<br>TC-052259 → TD-TC-052259.step1.auth-only.json, TD-TC-052259.step2.completion.json<br>TC-052260 → TD-TC-052260.step1.auth-only.json, TD-TC-052260.step2.completion.json, TD-TC-052260.step3.reversal.json<br>TC-052261 → TD-TC-052261.step1.auth-only.json, TD-TC-052261.step2.completion.json, TD-TC-052261.step3.timeout-reversal.json<br>TC-052262 → TD-TC-052262.step1.auth-only.json, TD-TC-052262.step2.completion.json<br>TC-052263 → TD-TC-052263.step1.auth-only.json, TD-TC-052263.step2.completion.json<br>TC-052264 → TD-TC-052264.step1.auth-only.json, TD-TC-052264.step2.completion.json, TD-TC-052264.step3.totals.json<br>TC-052265 → TD-TC-052265.step1.auth-only.json, TD-TC-052265.step2.totals.json<br>TC-052269 → TD-TC-052269.json<br>TC-052272 → TD-TC-052272.step1.auth-only.json, TD-TC-052272.step2.completion.json<br>TC-052273 → TD-TC-052273.step1.auth-only.json, TD-TC-052273.step2.completion.json, TD-TC-052273.step3.reversal.json<br>TC-052274 → TD-TC-052274.step1.auth-only.json, TD-TC-052274.step2.completion.json, TD-TC-052274.step3.timeout-reversal.json<br>TC-052275 → TD-TC-052275.step1.auth-only.json, TD-TC-052275.step2.completion.json<br>TC-052276 → TD-TC-052276.step1.auth-only.json, TD-TC-052276.step2.completion.json<br>TC-052277 → TD-TC-052277.step1.auth-only.json, TD-TC-052277.step2.completion.json, TD-TC-052277.step3.totals.json<br>TC-052278 → TD-TC-052278.step1.auth-only.json, TD-TC-052278.step2.totals.json<br>TC-052281 → TD-TC-052281.json<br>TC-052284 → TD-TC-052284.step1.auth-only.json, TD-TC-052284.step2.completion.json<br>TC-052285 → TD-TC-052285.step1.auth-only.json, TD-TC-052285.step2.completion.json, TD-TC-052285.step3.reversal.json<br>TC-052286 → TD-TC-052286.step1.auth-only.json, TD-TC-052286.step2.completion.json, TD-TC-052286.step3.timeout-reversal.json<br>TC-052287 → TD-TC-052287.step1.auth-only.json, TD-TC-052287.step2.completion.json<br>TC-052288 → TD-TC-052288.step1.auth-only.json, TD-TC-052288.step2.completion.json<br>TC-052289 → TD-TC-052289.step1.auth-only.json, TD-TC-052289.step2.completion.json, TD-TC-052289.step3.totals.json<br>TC-052290 → TD-TC-052290.step1.auth-only.json, TD-TC-052290.step2.totals.json<br>TC-052294 → TD-TC-052294.json<br>TC-052297 → TD-TC-052297.step1.moto-auth-only.json, TD-TC-052297.step2.completion.json<br>TC-052298 → TD-TC-052298.step1.moto-auth-only.json, TD-TC-052298.step2.completion.json, TD-TC-052298.step3.totals.json<br>TC-052299 → TD-TC-052299.step1.moto-auth-only.json, TD-TC-052299.step2.totals.json<br>TC-052307 → TD-TC-052307.json<br>TC-052310 → TD-TC-052310.step1.moto-auth-only.json, TD-TC-052310.step2.completion.json<br>TC-052311 → TD-TC-052311.step1.moto-auth-only.json, TD-TC-052311.step2.completion.json, TD-TC-052311.step3.totals.json<br>TC-052312 → TD-TC-052312.step1.moto-auth-only.json, TD-TC-052312.step2.totals.json<br>TC-052315 → TD-TC-052315.step1.return.json, TD-TC-052315.step2.void-return.json<br>TC-052316 → TD-TC-052316.json<br>TC-052319 → TD-TC-052319.step1.return.json, TD-TC-052319.step2.void-return.json<br>TC-052321 → TD-TC-052321.step1.return.json, TD-TC-052321.step2.void-return.json, TD-TC-052321.step3.totals.json<br>TC-052322 → TD-TC-052322.step1.return.json, TD-TC-052322.step2.totals.json<br>TC-052325 → TD-TC-052325.json<br>TC-052328 → TD-TC-052328.step1.return.json, TD-TC-052328.step2.void-return.json<br>TC-052330 → TD-TC-052330.step1.return.json, TD-TC-052330.step2.void-return.json, TD-TC-052330.step3.totals.json<br>TC-052331 → TD-TC-052331.step1.return.json, TD-TC-052331.step2.totals.json<br>TC-052334 → TD-TC-052334.json<br>TC-052337 → TD-TC-052337.step1.return.json, TD-TC-052337.step2.void-return.json<br>TC-052339 → TD-TC-052339.step1.return.json, TD-TC-052339.step2.void-return.json, TD-TC-052339.step3.totals.json<br>TC-052340 → TD-TC-052340.step1.return.json, TD-TC-052340.step2.totals.json<br>TC-052343 → TD-TC-052343.json<br>TC-052346 → TD-TC-052346.step1.return.json, TD-TC-052346.step2.void-return.json<br>TC-052348 → TD-TC-052348.step1.return.json, TD-TC-052348.step2.void-return.json, TD-TC-052348.step3.totals.json<br>TC-052349 → TD-TC-052349.step1.return.json, TD-TC-052349.step2.totals.json<br>TC-052352 → TD-TC-052352.json<br>TC-052355 → TD-TC-052355.step1.return.json, TD-TC-052355.step2.void-return.json<br>TC-052357 → TD-TC-052357.step1.return.json, TD-TC-052357.step2.void-return.json, TD-TC-052357.step3.totals.json<br>TC-052358 → TD-TC-052358.step1.return.json, TD-TC-052358.step2.totals.json<br>TC-052360 → TD-TC-052360.json<br>TC-052363 → TD-TC-052363.step1.return.json, TD-TC-052363.step2.void-return.json<br>TC-052365 → TD-TC-052365.step1.return.json, TD-TC-052365.step2.void-return.json, TD-TC-052365.step3.totals.json<br>TC-052366 → TD-TC-052366.step1.return.json, TD-TC-052366.step2.totals.json<br>TC-052369 → TD-TC-052369.json<br>TC-052370 → TD-TC-052370.step1.account-verification.json, TD-TC-052370.step2.totals.json<br>TC-052373 → TD-TC-052373.json<br>TC-052374 → TD-TC-052374.step1.account-verification.json, TD-TC-052374.step2.totals.json<br>TC-052377 → TD-TC-052377.json<br>TC-052378 → TD-TC-052378.step1.account-verification.json, TD-TC-052378.step2.totals.json<br>TC-052381 → TD-TC-052381.json<br>TC-052382 → TD-TC-052382.step1.account-verification.json, TD-TC-052382.step2.totals.json<br>TC-052385 → TD-TC-052385.json<br>TC-052386 → TD-TC-052386.step1.account-verification.json, TD-TC-052386.step2.totals.json<br>TC-052388 → TD-TC-052388.json<br>TC-052389 → TD-TC-052389.step1.account-verification.json, TD-TC-052389.step2.totals.json<br>TC-052392 → TD-TC-052392.json<br>TC-052393 → TD-TC-052393.json<br>TC-052394 → TD-TC-052394.json<br>TC-052395 → TD-TC-052395.json<br>TC-052396 → TD-TC-052396.json<br>TC-052397 → TD-TC-052397.json<br>TC-052400 → TD-TC-052400.json<br>TC-052403 → TD-TC-052403.json<br>TC-052406 → TD-TC-052406.json<br>TC-052409 → TD-TC-052409.json<br>TC-052412 → TD-TC-052412.json<br>TC-052414 → TD-TC-052414.json<br>TC-052416 → TD-TC-052416.json<br>TC-052418 → TD-TC-052418.json<br>TC-052420 → TD-TC-052420.json<br>TC-052422 → TD-TC-052422.json<br>TC-052423 → TD-TC-052423.json<br>TC-052424 → TD-TC-052424.json<br>TC-052425 → TD-TC-052425.json<br>TC-052426 → TD-TC-052426.json<br>TC-052433 → TD-TC-052433.json<br>TC-052434 → TD-TC-052434.json<br>TC-052435 → TD-TC-052435.json<br>TC-052436 → TD-TC-052436.json<br>TC-052437 → TD-TC-052437.json<br>TC-052438 → TD-TC-052438.json<br>TC-052439 → TD-TC-052439.json<br>TC-052440 → TD-TC-052440.json<br>TC-052441 → TD-TC-052441.json<br>TC-052442 → TD-TC-052442.json<br>TC-052443 → TD-TC-052443.json<br>TC-052444 → TD-TC-052444.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-052003.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052004** (BR99_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052004.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5569341541392437`**<br>• **Card Discretionary Block Data** = **`29031014915410363810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520041`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-052004.json line 10](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052004.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-052126 → TD-TC-052126.json<br>TC-052127 → TD-TC-052127.json<br>TC-052128 → TD-TC-052128.json<br>TC-052129 → TD-TC-052129.json<br>TC-052130 → TD-TC-052130.json<br>TC-052132 → TD-TC-052132.json<br>TC-052133 → TD-TC-052133.json<br>TC-052134 → TD-TC-052134.json<br>TC-052135 → TD-TC-052135.json<br>TC-052140 → TD-TC-052140.json<br>TC-052141 → TD-TC-052141.json<br>TC-052142 → TD-TC-052142.step1.purchase.json, TD-TC-052142.step2.reversal.json<br>TC-052143 → TD-TC-052143.step1.purchase.json, TD-TC-052143.step2.timeout-reversal.json<br>TC-052146 → TD-TC-052146.step1.purchase.json, TD-TC-052146.step2.timeout-reversal.json<br>TC-052147 → TD-TC-052147.step1.purchase.json, TD-TC-052147.step2.timeout-reversal.json<br>TC-052148 → TD-TC-052148.step1.purchase.json, TD-TC-052148.step2.timeout-reversal.json, TD-TC-052148.step3.timeout-reversal.json, TD-TC-052148.step4.timeout-reversal.json<br>TC-052149 → TD-TC-052149.step1.purchase.json, TD-TC-052149.step2.reversal.json, TD-TC-052149.step3.totals.json<br>TC-052150 → TD-TC-052150.step1.purchase.json, TD-TC-052150.step2.totals.json<br>TC-052151 → TD-TC-052151.json<br>TC-052152 → TD-TC-052152.json<br>TC-052155 → TD-TC-052155.json<br>TC-052202 → TD-TC-052202.json<br>TC-052207 → TD-TC-052207.json<br>TC-052208 → TD-TC-052208.step1.moto-purchase.json, TD-TC-052208.step2.moto-reversal.json<br>TC-052209 → TD-TC-052209.step1.moto-purchase.json, TD-TC-052209.step2.timeout-reversal.json<br>TC-052212 → TD-TC-052212.step1.moto-purchase.json, TD-TC-052212.step2.timeout-reversal.json<br>TC-052213 → TD-TC-052213.step1.moto-purchase.json, TD-TC-052213.step2.moto-reversal.json, TD-TC-052213.step3.totals.json<br>TC-052214 → TD-TC-052214.step1.moto-purchase.json, TD-TC-052214.step2.totals.json<br>TC-052269 → TD-TC-052269.json<br>TC-052272 → TD-TC-052272.step1.auth-only.json, TD-TC-052272.step2.completion.json<br>TC-052273 → TD-TC-052273.step1.auth-only.json, TD-TC-052273.step2.completion.json, TD-TC-052273.step3.reversal.json<br>TC-052274 → TD-TC-052274.step1.auth-only.json, TD-TC-052274.step2.completion.json, TD-TC-052274.step3.timeout-reversal.json<br>TC-052275 → TD-TC-052275.step1.auth-only.json, TD-TC-052275.step2.completion.json<br>TC-052276 → TD-TC-052276.step1.auth-only.json, TD-TC-052276.step2.completion.json<br>TC-052277 → TD-TC-052277.step1.auth-only.json, TD-TC-052277.step2.completion.json, TD-TC-052277.step3.totals.json<br>TC-052278 → TD-TC-052278.step1.auth-only.json, TD-TC-052278.step2.totals.json<br>TC-052307 → TD-TC-052307.json<br>TC-052310 → TD-TC-052310.step1.moto-auth-only.json, TD-TC-052310.step2.completion.json<br>TC-052311 → TD-TC-052311.step1.moto-auth-only.json, TD-TC-052311.step2.completion.json, TD-TC-052311.step3.totals.json<br>TC-052312 → TD-TC-052312.step1.moto-auth-only.json, TD-TC-052312.step2.totals.json<br>TC-052352 → TD-TC-052352.json<br>TC-052355 → TD-TC-052355.step1.return.json, TD-TC-052355.step2.void-return.json<br>TC-052357 → TD-TC-052357.step1.return.json, TD-TC-052357.step2.void-return.json, TD-TC-052357.step3.totals.json<br>TC-052358 → TD-TC-052358.step1.return.json, TD-TC-052358.step2.totals.json<br>TC-052385 → TD-TC-052385.json<br>TC-052386 → TD-TC-052386.step1.account-verification.json, TD-TC-052386.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5533729890236648`**<br>• **Card Discretionary Block Data** = **`0932`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`521261`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-052126.json line 27](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052126.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-052030 → TD-TC-052030.step1.purchase.json, TD-TC-052030.step2.totals.json<br>TC-052062 → TD-TC-052062.step1.purchase.json, TD-TC-052062.step2.totals.json<br>TC-052092 → TD-TC-052092.step1.purchase.json, TD-TC-052092.step2.totals.json<br>TC-052122 → TD-TC-052122.step1.purchase.json, TD-TC-052122.step2.totals.json<br>TC-052150 → TD-TC-052150.step1.purchase.json, TD-TC-052150.step2.totals.json<br>TC-052182 → TD-TC-052182.step1.purchase.json, TD-TC-052182.step2.totals.json<br>TC-052199 → TD-TC-052199.step1.moto-purchase.json, TD-TC-052199.step2.totals.json<br>TC-052214 → TD-TC-052214.step1.moto-purchase.json, TD-TC-052214.step2.totals.json<br>TC-052225 → TD-TC-052225.step1.auth-only.json, TD-TC-052225.step2.completion.json, TD-TC-052225.step3.totals.json<br>TC-052226 → TD-TC-052226.step1.auth-only.json, TD-TC-052226.step2.totals.json<br>TC-052238 → TD-TC-052238.step1.auth-only.json, TD-TC-052238.step2.completion.json, TD-TC-052238.step3.totals.json<br>TC-052239 → TD-TC-052239.step1.auth-only.json, TD-TC-052239.step2.totals.json<br>TC-052251 → TD-TC-052251.step1.auth-only.json, TD-TC-052251.step2.completion.json, TD-TC-052251.step3.totals.json<br>TC-052252 → TD-TC-052252.step1.auth-only.json, TD-TC-052252.step2.totals.json<br>TC-052264 → TD-TC-052264.step1.auth-only.json, TD-TC-052264.step2.completion.json, TD-TC-052264.step3.totals.json<br>TC-052265 → TD-TC-052265.step1.auth-only.json, TD-TC-052265.step2.totals.json<br>TC-052277 → TD-TC-052277.step1.auth-only.json, TD-TC-052277.step2.completion.json, TD-TC-052277.step3.totals.json<br>TC-052278 → TD-TC-052278.step1.auth-only.json, TD-TC-052278.step2.totals.json<br>TC-052289 → TD-TC-052289.step1.auth-only.json, TD-TC-052289.step2.completion.json, TD-TC-052289.step3.totals.json<br>TC-052290 → TD-TC-052290.step1.auth-only.json, TD-TC-052290.step2.totals.json<br>TC-052298 → TD-TC-052298.step1.moto-auth-only.json, TD-TC-052298.step2.completion.json, TD-TC-052298.step3.totals.json<br>TC-052299 → TD-TC-052299.step1.moto-auth-only.json, TD-TC-052299.step2.totals.json<br>TC-052311 → TD-TC-052311.step1.moto-auth-only.json, TD-TC-052311.step2.completion.json, TD-TC-052311.step3.totals.json<br>TC-052312 → TD-TC-052312.step1.moto-auth-only.json, TD-TC-052312.step2.totals.json<br>TC-052321 → TD-TC-052321.step1.return.json, TD-TC-052321.step2.void-return.json, TD-TC-052321.step3.totals.json<br>TC-052322 → TD-TC-052322.step1.return.json, TD-TC-052322.step2.totals.json<br>TC-052330 → TD-TC-052330.step1.return.json, TD-TC-052330.step2.void-return.json, TD-TC-052330.step3.totals.json<br>TC-052331 → TD-TC-052331.step1.return.json, TD-TC-052331.step2.totals.json<br>TC-052339 → TD-TC-052339.step1.return.json, TD-TC-052339.step2.void-return.json, TD-TC-052339.step3.totals.json<br>TC-052340 → TD-TC-052340.step1.return.json, TD-TC-052340.step2.totals.json<br>TC-052348 → TD-TC-052348.step1.return.json, TD-TC-052348.step2.void-return.json, TD-TC-052348.step3.totals.json<br>TC-052349 → TD-TC-052349.step1.return.json, TD-TC-052349.step2.totals.json<br>TC-052357 → TD-TC-052357.step1.return.json, TD-TC-052357.step2.void-return.json, TD-TC-052357.step3.totals.json<br>TC-052358 → TD-TC-052358.step1.return.json, TD-TC-052358.step2.totals.json<br>TC-052365 → TD-TC-052365.step1.return.json, TD-TC-052365.step2.void-return.json, TD-TC-052365.step3.totals.json<br>TC-052366 → TD-TC-052366.step1.return.json, TD-TC-052366.step2.totals.json<br>TC-052370 → TD-TC-052370.step1.account-verification.json, TD-TC-052370.step2.totals.json<br>TC-052374 → TD-TC-052374.step1.account-verification.json, TD-TC-052374.step2.totals.json<br>TC-052378 → TD-TC-052378.step1.account-verification.json, TD-TC-052378.step2.totals.json<br>TC-052382 → TD-TC-052382.step1.account-verification.json, TD-TC-052382.step2.totals.json<br>TC-052386 → TD-TC-052386.step1.account-verification.json, TD-TC-052386.step2.totals.json<br>TC-052389 → TD-TC-052389.step1.account-verification.json, TD-TC-052389.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052030** (BR99_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-052030.step1.purchase.json`, `TD-TC-052030.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-052030.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532652710921044`**<br>• **Card Discretionary Block Data** = **`28111019614066006010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520301`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-052030.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`OPE0QGHA`**<br>• **Software Version** = **`WWCR4OTF`**<br>• **Firmware Version** = **`PC6OHRTI`**<br>• **Sequence Number** = **`520302`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-052030.step2.totals.json line 20](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052030.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-052034 → TD-TC-052034.json<br>TC-052434 → TD-TC-052434.json<br>TC-052440 → TD-TC-052440.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052034** (BR99_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-052034.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5560897165627076`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520341`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-052034.json line 23](<../../../../30_11_11_full_run/optum_proprietary/test_data/TD-TC-052034.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-052022 → TD-TC-052022.step1.purchase.json, TD-TC-052022.step2.reversal.json<br>TC-052023 → TD-TC-052023.step1.purchase.json, TD-TC-052023.step2.timeout-reversal.json<br>TC-052024 → TD-TC-052024.step1.purchase.json, TD-TC-052024.step2.timeout-reversal.json, TD-TC-052024.step3.timeout-reversal.json<br>TC-052026 → TD-TC-052026.step1.purchase.json, TD-TC-052026.step2.timeout-reversal.json<br>TC-052027 → TD-TC-052027.step1.purchase.json, TD-TC-052027.step2.timeout-reversal.json<br>TC-052028 → TD-TC-052028.step1.purchase.json, TD-TC-052028.step2.timeout-reversal.json, TD-TC-052028.step3.timeout-reversal.json, TD-TC-052028.step4.timeout-reversal.json<br>TC-052029 → TD-TC-052029.step1.purchase.json, TD-TC-052029.step2.reversal.json, TD-TC-052029.step3.totals.json<br>TC-052034 → TD-TC-052034.json<br>TC-052054 → TD-TC-052054.step1.purchase.json, TD-TC-052054.step2.reversal.json<br>TC-052055 → TD-TC-052055.step1.purchase.json, TD-TC-052055.step2.timeout-reversal.json<br>TC-052056 → TD-TC-052056.step1.purchase.json, TD-TC-052056.step2.timeout-reversal.json, TD-TC-052056.step3.timeout-reversal.json<br>TC-052058 → TD-TC-052058.step1.purchase.json, TD-TC-052058.step2.timeout-reversal.json<br>TC-052059 → TD-TC-052059.step1.purchase.json, TD-TC-052059.step2.timeout-reversal.json<br>TC-052060 → TD-TC-052060.step1.purchase.json, TD-TC-052060.step2.timeout-reversal.json, TD-TC-052060.step3.timeout-reversal.json, TD-TC-052060.step4.timeout-reversal.json<br>TC-052061 → TD-TC-052061.step1.purchase.json, TD-TC-052061.step2.reversal.json, TD-TC-052061.step3.totals.json<br>TC-052084 → TD-TC-052084.step1.purchase.json, TD-TC-052084.step2.reversal.json<br>TC-052085 → TD-TC-052085.step1.purchase.json, TD-TC-052085.step2.timeout-reversal.json<br>TC-052086 → TD-TC-052086.step1.purchase.json, TD-TC-052086.step2.timeout-reversal.json, TD-TC-052086.step3.timeout-reversal.json<br>TC-052088 → TD-TC-052088.step1.purchase.json, TD-TC-052088.step2.timeout-reversal.json<br>TC-052089 → TD-TC-052089.step1.purchase.json, TD-TC-052089.step2.timeout-reversal.json<br>TC-052090 → TD-TC-052090.step1.purchase.json, TD-TC-052090.step2.timeout-reversal.json, TD-TC-052090.step3.timeout-reversal.json, TD-TC-052090.step4.timeout-reversal.json<br>TC-052091 → TD-TC-052091.step1.purchase.json, TD-TC-052091.step2.reversal.json, TD-TC-052091.step3.totals.json<br>TC-052114 → TD-TC-052114.step1.purchase.json, TD-TC-052114.step2.reversal.json<br>TC-052115 → TD-TC-052115.step1.purchase.json, TD-TC-052115.step2.timeout-reversal.json<br>TC-052116 → TD-TC-052116.step1.purchase.json, TD-TC-052116.step2.timeout-reversal.json, TD-TC-052116.step3.timeout-reversal.json<br>TC-052118 → TD-TC-052118.step1.purchase.json, TD-TC-052118.step2.timeout-reversal.json<br>TC-052119 → TD-TC-052119.step1.purchase.json, TD-TC-052119.step2.timeout-reversal.json<br>TC-052120 → TD-TC-052120.step1.purchase.json, TD-TC-052120.step2.timeout-reversal.json, TD-TC-052120.step3.timeout-reversal.json, TD-TC-052120.step4.timeout-reversal.json<br>TC-052121 → TD-TC-052121.step1.purchase.json, TD-TC-052121.step2.reversal.json, TD-TC-052121.step3.totals.json<br>TC-052142 → TD-TC-052142.step1.purchase.json, TD-TC-052142.step2.reversal.json<br>TC-052143 → TD-TC-052143.step1.purchase.json, TD-TC-052143.step2.timeout-reversal.json<br>TC-052144 → TD-TC-052144.step1.purchase.json, TD-TC-052144.step2.timeout-reversal.json, TD-TC-052144.step3.timeout-reversal.json<br>TC-052146 → TD-TC-052146.step1.purchase.json, TD-TC-052146.step2.timeout-reversal.json<br>TC-052147 → TD-TC-052147.step1.purchase.json, TD-TC-052147.step2.timeout-reversal.json<br>TC-052148 → TD-TC-052148.step1.purchase.json, TD-TC-052148.step2.timeout-reversal.json, TD-TC-052148.step3.timeout-reversal.json, TD-TC-052148.step4.timeout-reversal.json<br>TC-052149 → TD-TC-052149.step1.purchase.json, TD-TC-052149.step2.reversal.json, TD-TC-052149.step3.totals.json<br>TC-052174 → TD-TC-052174.step1.purchase.json, TD-TC-052174.step2.reversal.json<br>TC-052175 → TD-TC-052175.step1.purchase.json, TD-TC-052175.step2.timeout-reversal.json<br>TC-052176 → TD-TC-052176.step1.purchase.json, TD-TC-052176.step2.timeout-reversal.json, TD-TC-052176.step3.timeout-reversal.json<br>TC-052178 → TD-TC-052178.step1.purchase.json, TD-TC-052178.step2.timeout-reversal.json<br>TC-052179 → TD-TC-052179.step1.purchase.json, TD-TC-052179.step2.timeout-reversal.json<br>TC-052180 → TD-TC-052180.step1.purchase.json, TD-TC-052180.step2.timeout-reversal.json, TD-TC-052180.step3.timeout-reversal.json, TD-TC-052180.step4.timeout-reversal.json<br>TC-052181 → TD-TC-052181.step1.purchase.json, TD-TC-052181.step2.reversal.json, TD-TC-052181.step3.totals.json<br>TC-052186 → TD-TC-052186.step1.moto-purchase.json, TD-TC-052186.step2.moto-reversal.json<br>TC-052193 → TD-TC-052193.step1.moto-purchase.json, TD-TC-052193.step2.moto-reversal.json<br>TC-052194 → TD-TC-052194.step1.moto-purchase.json, TD-TC-052194.step2.timeout-reversal.json<br>TC-052195 → TD-TC-052195.step1.moto-purchase.json, TD-TC-052195.step2.moto-reversal.json, TD-TC-052195.step3.moto-reversal.json<br>TC-052196 → TD-TC-052196.step1.moto-purchase.json, TD-TC-052196.step2.timeout-reversal.json, TD-TC-052196.step3.timeout-reversal.json<br>TC-052197 → TD-TC-052197.step1.moto-purchase.json, TD-TC-052197.step2.timeout-reversal.json<br>TC-052198 → TD-TC-052198.step1.moto-purchase.json, TD-TC-052198.step2.moto-reversal.json, TD-TC-052198.step3.totals.json<br>TC-052208 → TD-TC-052208.step1.moto-purchase.json, TD-TC-052208.step2.moto-reversal.json<br>TC-052209 → TD-TC-052209.step1.moto-purchase.json, TD-TC-052209.step2.timeout-reversal.json<br>TC-052210 → TD-TC-052210.step1.moto-purchase.json, TD-TC-052210.step2.moto-reversal.json, TD-TC-052210.step3.moto-reversal.json<br>TC-052211 → TD-TC-052211.step1.moto-purchase.json, TD-TC-052211.step2.timeout-reversal.json, TD-TC-052211.step3.timeout-reversal.json<br>TC-052212 → TD-TC-052212.step1.moto-purchase.json, TD-TC-052212.step2.timeout-reversal.json<br>TC-052213 → TD-TC-052213.step1.moto-purchase.json, TD-TC-052213.step2.moto-reversal.json, TD-TC-052213.step3.totals.json<br>TC-052221 → TD-TC-052221.step1.auth-only.json, TD-TC-052221.step2.completion.json, TD-TC-052221.step3.reversal.json<br>TC-052222 → TD-TC-052222.step1.auth-only.json, TD-TC-052222.step2.completion.json, TD-TC-052222.step3.timeout-reversal.json<br>TC-052234 → TD-TC-052234.step1.auth-only.json, TD-TC-052234.step2.completion.json, TD-TC-052234.step3.reversal.json<br>TC-052235 → TD-TC-052235.step1.auth-only.json, TD-TC-052235.step2.completion.json, TD-TC-052235.step3.timeout-reversal.json<br>TC-052247 → TD-TC-052247.step1.auth-only.json, TD-TC-052247.step2.completion.json, TD-TC-052247.step3.reversal.json<br>TC-052248 → TD-TC-052248.step1.auth-only.json, TD-TC-052248.step2.completion.json, TD-TC-052248.step3.timeout-reversal.json<br>TC-052260 → TD-TC-052260.step1.auth-only.json, TD-TC-052260.step2.completion.json, TD-TC-052260.step3.reversal.json<br>TC-052261 → TD-TC-052261.step1.auth-only.json, TD-TC-052261.step2.completion.json, TD-TC-052261.step3.timeout-reversal.json<br>TC-052273 → TD-TC-052273.step1.auth-only.json, TD-TC-052273.step2.completion.json, TD-TC-052273.step3.reversal.json<br>TC-052274 → TD-TC-052274.step1.auth-only.json, TD-TC-052274.step2.completion.json, TD-TC-052274.step3.timeout-reversal.json<br>TC-052285 → TD-TC-052285.step1.auth-only.json, TD-TC-052285.step2.completion.json, TD-TC-052285.step3.reversal.json<br>TC-052286 → TD-TC-052286.step1.auth-only.json, TD-TC-052286.step2.completion.json, TD-TC-052286.step3.timeout-reversal.json<br>TC-052315 → TD-TC-052315.step1.return.json, TD-TC-052315.step2.void-return.json<br>TC-052316 → TD-TC-052316.json<br>TC-052317 → TD-TC-052317.step1.return.json, TD-TC-052317.step2.void-return.json<br>TC-052318 → TD-TC-052318.step1.return.json, TD-TC-052318.step2.void-return.json<br>TC-052319 → TD-TC-052319.step1.return.json, TD-TC-052319.step2.void-return.json<br>TC-052320 → TD-TC-052320.step1.return.json, TD-TC-052320.step2.void-return.json, TD-TC-052320.step3.void-return.json<br>TC-052321 → TD-TC-052321.step1.return.json, TD-TC-052321.step2.void-return.json, TD-TC-052321.step3.totals.json<br>TC-052322 → TD-TC-052322.step1.return.json, TD-TC-052322.step2.totals.json<br>TC-052325 → TD-TC-052325.json<br>TC-052326 → TD-TC-052326.step1.return.json, TD-TC-052326.step2.void-return.json<br>TC-052327 → TD-TC-052327.step1.return.json, TD-TC-052327.step2.void-return.json<br>TC-052328 → TD-TC-052328.step1.return.json, TD-TC-052328.step2.void-return.json<br>TC-052329 → TD-TC-052329.step1.return.json, TD-TC-052329.step2.void-return.json, TD-TC-052329.step3.void-return.json<br>TC-052330 → TD-TC-052330.step1.return.json, TD-TC-052330.step2.void-return.json, TD-TC-052330.step3.totals.json<br>TC-052331 → TD-TC-052331.step1.return.json, TD-TC-052331.step2.totals.json<br>TC-052334 → TD-TC-052334.json<br>TC-052335 → TD-TC-052335.step1.return.json, TD-TC-052335.step2.void-return.json<br>TC-052336 → TD-TC-052336.step1.return.json, TD-TC-052336.step2.void-return.json<br>TC-052337 → TD-TC-052337.step1.return.json, TD-TC-052337.step2.void-return.json<br>TC-052338 → TD-TC-052338.step1.return.json, TD-TC-052338.step2.void-return.json, TD-TC-052338.step3.void-return.json<br>TC-052339 → TD-TC-052339.step1.return.json, TD-TC-052339.step2.void-return.json, TD-TC-052339.step3.totals.json<br>TC-052340 → TD-TC-052340.step1.return.json, TD-TC-052340.step2.totals.json<br>TC-052343 → TD-TC-052343.json<br>TC-052344 → TD-TC-052344.step1.return.json, TD-TC-052344.step2.void-return.json<br>TC-052345 → TD-TC-052345.step1.return.json, TD-TC-052345.step2.void-return.json<br>TC-052346 → TD-TC-052346.step1.return.json, TD-TC-052346.step2.void-return.json<br>TC-052347 → TD-TC-052347.step1.return.json, TD-TC-052347.step2.void-return.json, TD-TC-052347.step3.void-return.json<br>TC-052348 → TD-TC-052348.step1.return.json, TD-TC-052348.step2.void-return.json, TD-TC-052348.step3.totals.json<br>TC-052349 → TD-TC-052349.step1.return.json, TD-TC-052349.step2.totals.json<br>TC-052352 → TD-TC-052352.json<br>TC-052353 → TD-TC-052353.step1.return.json, TD-TC-052353.step2.void-return.json<br>TC-052354 → TD-TC-052354.step1.return.json, TD-TC-052354.step2.void-return.json<br>TC-052355 → TD-TC-052355.step1.return.json, TD-TC-052355.step2.void-return.json<br>TC-052356 → TD-TC-052356.step1.return.json, TD-TC-052356.step2.void-return.json, TD-TC-052356.step3.void-return.json<br>TC-052357 → TD-TC-052357.step1.return.json, TD-TC-052357.step2.void-return.json, TD-TC-052357.step3.totals.json<br>TC-052358 → TD-TC-052358.step1.return.json, TD-TC-052358.step2.totals.json<br>TC-052360 → TD-TC-052360.json<br>TC-052361 → TD-TC-052361.step1.return.json, TD-TC-052361.step2.void-return.json<br>TC-052362 → TD-TC-052362.step1.return.json, TD-TC-052362.step2.void-return.json<br>TC-052363 → TD-TC-052363.step1.return.json, TD-TC-052363.step2.void-return.json<br>TC-052364 → TD-TC-052364.step1.return.json, TD-TC-052364.step2.void-return.json, TD-TC-052364.step3.void-return.json<br>TC-052365 → TD-TC-052365.step1.return.json, TD-TC-052365.step2.void-return.json, TD-TC-052365.step3.totals.json<br>TC-052366 → TD-TC-052366.step1.return.json, TD-TC-052366.step2.totals.json<br>TC-052369 → TD-TC-052369.json<br>TC-052370 → TD-TC-052370.step1.account-verification.json, TD-TC-052370.step2.totals.json<br>TC-052373 → TD-TC-052373.json<br>TC-052374 → TD-TC-052374.step1.account-verification.json, TD-TC-052374.step2.totals.json<br>TC-052377 → TD-TC-052377.json<br>TC-052378 → TD-TC-052378.step1.account-verification.json, TD-TC-052378.step2.totals.json<br>TC-052381 → TD-TC-052381.json<br>TC-052382 → TD-TC-052382.step1.account-verification.json, TD-TC-052382.step2.totals.json<br>TC-052385 → TD-TC-052385.json<br>TC-052386 → TD-TC-052386.step1.account-verification.json, TD-TC-052386.step2.totals.json<br>TC-052388 → TD-TC-052388.json<br>TC-052389 → TD-TC-052389.step1.account-verification.json, TD-TC-052389.step2.totals.json<br>TC-052398 → TD-TC-052398.step1.purchase.json, TD-TC-052398.step2.reversal.json, TD-TC-052398.step3.reversal.json<br>TC-052401 → TD-TC-052401.step1.purchase.json, TD-TC-052401.step2.reversal.json, TD-TC-052401.step3.reversal.json<br>TC-052404 → TD-TC-052404.step1.purchase.json, TD-TC-052404.step2.reversal.json, TD-TC-052404.step3.reversal.json<br>TC-052407 → TD-TC-052407.step1.purchase.json, TD-TC-052407.step2.reversal.json, TD-TC-052407.step3.reversal.json<br>TC-052410 → TD-TC-052410.step1.purchase.json, TD-TC-052410.step2.reversal.json, TD-TC-052410.step3.reversal.json<br>TC-052422 → TD-TC-052422.json<br>TC-052423 → TD-TC-052423.json<br>TC-052424 → TD-TC-052424.json<br>TC-052425 → TD-TC-052425.json<br>TC-052426 → TD-TC-052426.json<br>TC-052434 → TD-TC-052434.json<br>TC-052440 → TD-TC-052440.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-052003.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052022** (BR99_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-052022.step1.purchase.json`, `TD-TC-052022.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-052022.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5562235591818340`**<br>• **Card Discretionary Block Data** = **`27071019245636158910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520221`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-052022.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5562235591818340`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520221`**<br>• **Approval Number** = **`XQFMO8`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/optum_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-052004 → TD-TC-052004.json<br>TC-052010 → TD-TC-052010.json<br>TC-052018 → TD-TC-052018.json<br>TC-052036 → TD-TC-052036.json<br>TC-052042 → TD-TC-052042.json<br>TC-052050 → TD-TC-052050.json<br>TC-052066 → TD-TC-052066.json<br>TC-052072 → TD-TC-052072.json<br>TC-052080 → TD-TC-052080.json<br>TC-052096 → TD-TC-052096.json<br>TC-052102 → TD-TC-052102.json<br>TC-052110 → TD-TC-052110.json<br>TC-052126 → TD-TC-052126.json<br>TC-052132 → TD-TC-052132.json<br>TC-052140 → TD-TC-052140.json<br>TC-052156 → TD-TC-052156.json<br>TC-052162 → TD-TC-052162.json<br>TC-052170 → TD-TC-052170.json<br>TC-052427 → TD-TC-052427.json<br>TC-052428 → TD-TC-052428.json<br>TC-052429 → TD-TC-052429.json<br>TC-052430 → TD-TC-052430.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052004** (BR99_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052004.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5569341541392437`**<br>• **Card Discretionary Block Data** = **`29031014915410363810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`520041`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/optum_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-052126`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 18; response K-034.**<br><br>Worklist main A7 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-034 returned only under the rule's request gate<br><br>**Recorded review:** `773435a6`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-034 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-052126`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 22; response K-038.**<br><br>Worklist main A8 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-038 returned only under the rule's request gate<br><br>**Recorded review:** `2283d487`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-038 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-052126`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 26; response K-039.**<br><br>Worklist main A9 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-039 returned only under the rule's request gate<br><br>**Recorded review:** `d48ee690`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-039 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-052126`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 25; response K-044.**<br><br>Worklist main A10 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-044 returned only under the rule's request gate<br><br>**Recorded review:** `1a4b439d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-044 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-052126`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 27; response K-045.**<br><br>Worklist main A11 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-045 returned only under the rule's request gate<br><br>**Recorded review:** `9e1178a9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-045 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-052126`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 28; response K-046.**<br><br>Worklist main A12 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-046 returned only under the rule's request gate<br><br>**Recorded review:** `1e487be5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-046 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-052126`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of request Table 049 sub-table 30; response K-047.**<br><br>Worklist main A13 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request.<br><br>**Action:** K-047 returned only under the rule's request gate<br><br>**Recorded review:** `bfce5481`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `request Table 049 sub-table 30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `Table 049 L=004 = 021C (sub-table 02 only); no response in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-052126, TC-052127, TC-052128: Table 049 = 021C carries sub-table 02 only. The rule is about data returned in the response, which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** K-047 returned only under the rule's request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-052014`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened both legs of TC-052014: Prompt Code 0050 = Card Type 050, which 'code E-2b 050' gives as 'Valero Energy Corporation Proprietary' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit Optum Proprietary, but whether 050 is the right card type for it is not decided by the compendium.<br><br>**Action:** BUYPASS-confirmed card type for Optum Proprietary<br><br>**Recorded review:** `6babdd6a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052014** (BR99_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-052014.step1.purchase.json`, `TD-TC-052014.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened both legs of TC-052014: Prompt Code 0050 = Card Type 050, which 'code E-2b 050' gives as 'Valero Energy Corporation Proprietary' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit Optum Proprietary, but whether 050 is the right card type for it is not decided by the compendium. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for Optum Proprietary

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-052003`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): opened both legs of TC-052003: Prompt Code 0050 = Card Type 050, which 'code E-2b 050' gives as 'Valero Energy Corporation Proprietary' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit Optum Proprietary, but whether 050 is the right card type for it is not decided by the compendium.<br><br>**Action:** BUYPASS-confirmed card type for Optum Proprietary<br><br>**Recorded review:** `8909d6ea`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052003** (BR99_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-052003.step1.purchase.json`, `TD-TC-052003.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened both legs of TC-052003: Prompt Code 0050 = Card Type 050, which 'code E-2b 050' gives as 'Valero Energy Corporation Proprietary' (Appendix E, compendium p.274). The finding's basis (not 020 Credit) does not fit Optum Proprietary, but whether 050 is the right card type for it is not decided by the compendium. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for Optum Proprietary

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-052295`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): opened both legs of TC-052295: step 1 Transaction Type B (Mail/Phone Authorization Only), step 2 Transaction Type 6 ('code G 6' = Mail/Phone Purchase, compendium p.276) with the Approval Number; the test case's own SME_QUESTION says the spec does not state this completion or its code.<br><br>**Action:** BUYPASS-confirmed transaction code for completing a Mail/Phone Authorization Only<br><br>**Recorded review:** `492f0e31`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052295** (BR99_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-052295.step1.moto-auth-only.json`, `TD-TC-052295.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050 after Mail/Phone Authorization Only B050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both legs of TC-052295: step 1 Transaction Type B (Mail/Phone Authorization Only), step 2 Transaction Type 6 ('code G 6' = Mail/Phone Purchase, compendium p.276) with the Approval Number; the test case's own SME_QUESTION says the spec does not state this completion or its code. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed transaction code for completing a Mail/Phone Authorization Only

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-052003`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened the test case record of TC-052003: response_code tier INFER, value null, acceptable_values ['0','2'], note 'the spec names no single code for this transaction'. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** one BUYPASS-confirmed Response Code<br><br>**Recorded review:** `6492789e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052003** (BR99_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-052003.step1.purchase.json`, `TD-TC-052003.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable_values 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened the test case record of TC-052003: response_code tier INFER, value null, acceptable_values ['0','2'], note 'the spec names no single code for this transaction'. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** one BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-052126`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-052126: Table 005 = 101 (credential on file) with a 4-digit expiry 0932; the MMYY rule is conditional on manually keyed cards and does not decide the stored-credential layout.<br><br>**Action:** BUYPASS-confirmed expiry format for stored credentials<br><br>**Recorded review:** `9759095b`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052126** (BR99_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-052126.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0932; Table 005 = 101` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-052126: Table 005 = 101 (credential on file) with a 4-digit expiry 0932; the MMYY rule is conditional on manually keyed cards and does not decide the stored-credential layout. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-052225`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened the three legs of TC-052225: the totals send only a PR bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** BUYPASS to confirm AO bucket treatment after the completion<br><br>**Recorded review:** `1e1fd812`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052225** (BR99_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-052225.step1.auth-only.json`, `TD-TC-052225.step2.completion.json`, `TD-TC-052225.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only the PR bucket (count 00001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened the three legs of TC-052225: the totals send only a PR bucket. The rule excludes AO from the grand total but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm AO bucket treatment after the completion

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-052322`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened both legs of TC-052322: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `39c23657`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052322** (BR99_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-052322.step1.return.json`, `TD-TC-052322.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `PR count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both legs of TC-052322: a 1500 Merchandise Return gives +count/-amount, i.e. a negative net; ATL105 defines no sign for the totals amounts, so the expected value cannot be set from the rule. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-052017 → TD-TC-052017.step1.purchase.json, TD-TC-052017.step2.timeout-reversal.json<br>TC-052047 → TD-TC-052047.step1.purchase.json, TD-TC-052047.step2.reversal.json<br>TC-052049 → TD-TC-052049.step1.purchase.json, TD-TC-052049.step2.timeout-reversal.json<br>TC-052077 → TD-TC-052077.step1.purchase.json, TD-TC-052077.step2.reversal.json<br>TC-052079 → TD-TC-052079.step1.purchase.json, TD-TC-052079.step2.timeout-reversal.json<br>TC-052107 → TD-TC-052107.step1.purchase.json, TD-TC-052107.step2.reversal.json<br>TC-052109 → TD-TC-052109.step1.purchase.json, TD-TC-052109.step2.timeout-reversal.json<br>TC-052137 → TD-TC-052137.step1.purchase.json, TD-TC-052137.step2.reversal.json<br>TC-052139 → TD-TC-052139.step1.purchase.json, TD-TC-052139.step2.timeout-reversal.json<br>TC-052167 → TD-TC-052167.step1.purchase.json, TD-TC-052167.step2.reversal.json<br>TC-052169 → TD-TC-052169.step1.purchase.json, TD-TC-052169.step2.timeout-reversal.json<br>TC-052189 → TD-TC-052189.step1.moto-purchase.json, TD-TC-052189.step2.moto-reversal.json<br>TC-052191 → TD-TC-052191.step1.moto-purchase.json, TD-TC-052191.step2.timeout-reversal.json<br>TC-052204 → TD-TC-052204.step1.moto-purchase.json, TD-TC-052204.step2.moto-reversal.json<br>TC-052206 → TD-TC-052206.step1.moto-purchase.json, TD-TC-052206.step2.timeout-reversal.json<br>TC-052219 → TD-TC-052219.step1.auth-only.json, TD-TC-052219.step2.completion.json<br>TC-052232 → TD-TC-052232.step1.auth-only.json, TD-TC-052232.step2.completion.json<br>TC-052245 → TD-TC-052245.step1.auth-only.json, TD-TC-052245.step2.completion.json<br>TC-052258 → TD-TC-052258.step1.auth-only.json, TD-TC-052258.step2.completion.json<br>TC-052271 → TD-TC-052271.step1.auth-only.json, TD-TC-052271.step2.completion.json<br>TC-052283 → TD-TC-052283.step1.auth-only.json, TD-TC-052283.step2.completion.json<br>TC-052296 → TD-TC-052296.step1.moto-auth-only.json, TD-TC-052296.step2.completion.json<br>TC-052309 → TD-TC-052309.step1.moto-auth-only.json, TD-TC-052309.step2.completion.json<br>TC-052318 → TD-TC-052318.step1.return.json, TD-TC-052318.step2.void-return.json<br>TC-052327 → TD-TC-052327.step1.return.json, TD-TC-052327.step2.void-return.json<br>TC-052336 → TD-TC-052336.step1.return.json, TD-TC-052336.step2.void-return.json<br>TC-052345 → TD-TC-052345.step1.return.json, TD-TC-052345.step2.void-return.json<br>TC-052354 → TD-TC-052354.step1.return.json, TD-TC-052354.step2.void-return.json<br>TC-052362 → TD-TC-052362.step1.return.json, TD-TC-052362.step2.void-return.json<br>TC-052428 → TD-TC-052428.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052017** (BR99_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-052017.step1.purchase.json`, `TD-TC-052017.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-052017.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-052015`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): opened both legs of TC-052015: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** environment value assigned by BUYPASS at execution<br><br>**Recorded review:** `e389a7e5`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/optum_proprietary/Optum_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-052015** (BR99_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Optum Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-052015.step1.purchase.json`, `TD-TC-052015.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened both legs of TC-052015: the reversal deliberately uses a second generated terminal (the test's single broken rule). Per the recorded ba_dev_filter decision for C-07, the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** environment value assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
