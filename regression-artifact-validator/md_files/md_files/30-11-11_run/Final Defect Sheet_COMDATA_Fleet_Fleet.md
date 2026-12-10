# Run Set 30-11-2026: Defect Sheet (COMDATA Fleet Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_cases/test_cases.jsonl>) (368 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data>) (609 files)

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

**Main:** `atl105-full-generated-0bb9c86c01`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `comdata_fleet_fleet:main:20261130-222158-075a77` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 1 · FAIL 367

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md>) · easy-read: [COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md>)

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

10-12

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

13-22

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

23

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (9 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-22

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

2 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `comdata_fleet_fleet@20261130-222158-075a77`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-025125 → TD-TC-025125.step1.purchase.json, TD-TC-025125.step2.reversal.json<br>TC-025126 → TD-TC-025126.step1.purchase.json, TD-TC-025126.step2.reversal.json<br>TC-025127 → TD-TC-025127.step1.purchase.json, TD-TC-025127.step2.timeout-reversal.json<br>TC-025128 → TD-TC-025128.step1.purchase.json, TD-TC-025128.step2.timeout-reversal.json<br>TC-025135 → TD-TC-025135.step1.purchase.json, TD-TC-025135.step2.reversal.json<br>TC-025136 → TD-TC-025136.step1.purchase.json, TD-TC-025136.step2.timeout-reversal.json<br>TC-025137 → TD-TC-025137.step1.purchase.json, TD-TC-025137.step2.timeout-reversal.json, TD-TC-025137.step3.timeout-reversal.json<br>TC-025138 → TD-TC-025138.step1.purchase.json, TD-TC-025138.step2.timeout-reversal.json<br>TC-025139 → TD-TC-025139.step1.purchase.json, TD-TC-025139.step2.timeout-reversal.json<br>TC-025140 → TD-TC-025140.step1.purchase.json, TD-TC-025140.step2.timeout-reversal.json<br>TC-025141 → TD-TC-025141.step1.purchase.json, TD-TC-025141.step2.timeout-reversal.json, TD-TC-025141.step3.timeout-reversal.json, TD-TC-025141.step4.timeout-reversal.json<br>TC-025142 → TD-TC-025142.step1.purchase.json, TD-TC-025142.step2.reversal.json, TD-TC-025142.step3.totals.json<br>TC-025159 → TD-TC-025159.step1.purchase.json, TD-TC-025159.step2.reversal.json<br>TC-025160 → TD-TC-025160.step1.purchase.json, TD-TC-025160.step2.reversal.json<br>TC-025161 → TD-TC-025161.step1.purchase.json, TD-TC-025161.step2.timeout-reversal.json<br>TC-025162 → TD-TC-025162.step1.purchase.json, TD-TC-025162.step2.timeout-reversal.json<br>TC-025169 → TD-TC-025169.step1.purchase.json, TD-TC-025169.step2.reversal.json<br>TC-025170 → TD-TC-025170.step1.purchase.json, TD-TC-025170.step2.timeout-reversal.json<br>TC-025171 → TD-TC-025171.step1.purchase.json, TD-TC-025171.step2.timeout-reversal.json, TD-TC-025171.step3.timeout-reversal.json<br>TC-025172 → TD-TC-025172.step1.purchase.json, TD-TC-025172.step2.timeout-reversal.json<br>TC-025173 → TD-TC-025173.step1.purchase.json, TD-TC-025173.step2.timeout-reversal.json<br>TC-025174 → TD-TC-025174.step1.purchase.json, TD-TC-025174.step2.timeout-reversal.json<br>TC-025175 → TD-TC-025175.step1.purchase.json, TD-TC-025175.step2.timeout-reversal.json, TD-TC-025175.step3.timeout-reversal.json, TD-TC-025175.step4.timeout-reversal.json<br>TC-025176 → TD-TC-025176.step1.purchase.json, TD-TC-025176.step2.reversal.json, TD-TC-025176.step3.totals.json<br>TC-025193 → TD-TC-025193.step1.purchase.json, TD-TC-025193.step2.reversal.json<br>TC-025194 → TD-TC-025194.step1.purchase.json, TD-TC-025194.step2.reversal.json<br>TC-025195 → TD-TC-025195.step1.purchase.json, TD-TC-025195.step2.timeout-reversal.json<br>TC-025196 → TD-TC-025196.step1.purchase.json, TD-TC-025196.step2.timeout-reversal.json<br>TC-025201 → TD-TC-025201.step1.purchase.json, TD-TC-025201.step2.reversal.json<br>TC-025202 → TD-TC-025202.step1.purchase.json, TD-TC-025202.step2.timeout-reversal.json<br>TC-025203 → TD-TC-025203.step1.purchase.json, TD-TC-025203.step2.timeout-reversal.json, TD-TC-025203.step3.timeout-reversal.json<br>TC-025204 → TD-TC-025204.step1.purchase.json, TD-TC-025204.step2.timeout-reversal.json<br>TC-025205 → TD-TC-025205.step1.purchase.json, TD-TC-025205.step2.timeout-reversal.json<br>TC-025206 → TD-TC-025206.step1.purchase.json, TD-TC-025206.step2.timeout-reversal.json<br>TC-025207 → TD-TC-025207.step1.purchase.json, TD-TC-025207.step2.timeout-reversal.json, TD-TC-025207.step3.timeout-reversal.json, TD-TC-025207.step4.timeout-reversal.json<br>TC-025208 → TD-TC-025208.step1.purchase.json, TD-TC-025208.step2.reversal.json, TD-TC-025208.step3.totals.json<br>TC-025288 → TD-TC-025288.step1.auth-only.json, TD-TC-025288.step2.cancellation.json<br>TC-025289 → TD-TC-025289.step1.auth-only.json, TD-TC-025289.step2.cancellation.json<br>TC-025292 → TD-TC-025292.step1.auth-only.json, TD-TC-025292.step2.cancellation.json<br>TC-025294 → TD-TC-025294.step1.auth-only.json, TD-TC-025294.step2.completion.json, TD-TC-025294.step3.reversal.json<br>TC-025295 → TD-TC-025295.step1.auth-only.json, TD-TC-025295.step2.completion.json, TD-TC-025295.step3.timeout-reversal.json<br>TC-025298 → TD-TC-025298.step1.auth-only.json, TD-TC-025298.step2.cancellation.json, TD-TC-025298.step3.cancellation.json<br>TC-025299 → TD-TC-025299.step1.auth-only.json, TD-TC-025299.step2.cancellation.json, TD-TC-025299.step3.totals.json<br>TC-025306 → TD-TC-025306.step1.auth-only.json, TD-TC-025306.step2.cancellation.json<br>TC-025307 → TD-TC-025307.step1.auth-only.json, TD-TC-025307.step2.cancellation.json<br>TC-025310 → TD-TC-025310.step1.auth-only.json, TD-TC-025310.step2.cancellation.json<br>TC-025312 → TD-TC-025312.step1.auth-only.json, TD-TC-025312.step2.completion.json, TD-TC-025312.step3.reversal.json<br>TC-025313 → TD-TC-025313.step1.auth-only.json, TD-TC-025313.step2.completion.json, TD-TC-025313.step3.timeout-reversal.json<br>TC-025316 → TD-TC-025316.step1.auth-only.json, TD-TC-025316.step2.cancellation.json, TD-TC-025316.step3.cancellation.json<br>TC-025317 → TD-TC-025317.step1.auth-only.json, TD-TC-025317.step2.cancellation.json, TD-TC-025317.step3.totals.json<br>TC-025324 → TD-TC-025324.step1.auth-only.json, TD-TC-025324.step2.cancellation.json<br>TC-025325 → TD-TC-025325.step1.auth-only.json, TD-TC-025325.step2.cancellation.json<br>TC-025328 → TD-TC-025328.step1.auth-only.json, TD-TC-025328.step2.cancellation.json<br>TC-025330 → TD-TC-025330.step1.auth-only.json, TD-TC-025330.step2.completion.json, TD-TC-025330.step3.reversal.json<br>TC-025331 → TD-TC-025331.step1.auth-only.json, TD-TC-025331.step2.completion.json, TD-TC-025331.step3.timeout-reversal.json<br>TC-025334 → TD-TC-025334.step1.auth-only.json, TD-TC-025334.step2.cancellation.json, TD-TC-025334.step3.cancellation.json<br>TC-025335 → TD-TC-025335.step1.auth-only.json, TD-TC-025335.step2.cancellation.json, TD-TC-025335.step3.totals.json<br>TC-025394 → TD-TC-025394.step1.purchase.json, TD-TC-025394.step2.reversal.json, TD-TC-025394.step3.reversal.json<br>TC-025397 → TD-TC-025397.step1.purchase.json, TD-TC-025397.step2.reversal.json, TD-TC-025397.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1028' (October 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2810'; the file repeats '1028', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2810 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025125** (BR31_TS3_TC11)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025125.step1.purchase.json`, `TD-TC-025125.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025125.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532382818995829`**<br>• **Card Discretionary Block Data** = **`1028`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`251251`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025125.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532382818995829`**<br>• **Card Discretionary Block Data** = **`1028`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`2XZ8DJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1028' (October 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2810'; the file repeats '1028', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `1028` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2810` - the expiry as YYMM (the original's MMYY `1028` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2810 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-025125.step2.reversal.json line 15](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025125.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-025264 → TD-TC-025264.step1.auth-only.json, TD-TC-025264.step2.completion.json, TD-TC-025264.step3.totals.json<br>TC-025265 → TD-TC-025265.step1.auth-only.json, TD-TC-025265.step2.totals.json<br>TC-025282 → TD-TC-025282.step1.auth-only.json, TD-TC-025282.step2.completion.json, TD-TC-025282.step3.totals.json<br>TC-025283 → TD-TC-025283.step1.auth-only.json, TD-TC-025283.step2.totals.json<br>TC-025300 → TD-TC-025300.step1.auth-only.json, TD-TC-025300.step2.completion.json, TD-TC-025300.step3.totals.json<br>TC-025301 → TD-TC-025301.step1.auth-only.json, TD-TC-025301.step2.totals.json<br>TC-025318 → TD-TC-025318.step1.auth-only.json, TD-TC-025318.step2.completion.json, TD-TC-025318.step3.totals.json<br>TC-025319 → TD-TC-025319.step1.auth-only.json, TD-TC-025319.step2.totals.json<br>TC-025336 → TD-TC-025336.step1.auth-only.json, TD-TC-025336.step2.completion.json, TD-TC-025336.step3.totals.json<br>TC-025337 → TD-TC-025337.step1.auth-only.json, TD-TC-025337.step2.totals.json<br>TC-025353 → TD-TC-025353.step1.auth-only.json, TD-TC-025353.step2.completion.json, TD-TC-025353.step3.totals.json<br>TC-025354 → TD-TC-025354.step1.auth-only.json, TD-TC-025354.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025264** (BR31_TS7_TC16)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-025264.step1.auth-only.json`, `TD-TC-025264.step2.completion.json`, `TD-TC-025264.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025264.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5565185376275819`**<br>• **Card Discretionary Block Data** = **`30091012376243702412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`252641`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025264.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565185376275819`**<br>• **Card Discretionary Block Data** = **`3009`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`252641`**<br>• **Approval Number** = **`14ZAMI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-025264.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`ANM0O1XB`**<br>• **Software Version** = **`YVT8FWX8`**<br>• **Firmware Version** = **`W01SM1Y3`**<br>• **Sequence Number** = **`252642`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-025264.step3.totals.json line 5](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025264.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**114 TCs** (Main)<br>TC-025052 → TD-TC-025052.step1.purchase.json, TD-TC-025052.step2.reversal.json<br>TC-025053 → TD-TC-025053.step1.purchase.json, TD-TC-025053.step2.timeout-reversal.json<br>TC-025054 → TD-TC-025054.step1.purchase.json, TD-TC-025054.step2.timeout-reversal.json<br>TC-025063 → TD-TC-025063.step1.purchase.json, TD-TC-025063.step2.timeout-reversal.json, TD-TC-025063.step3.timeout-reversal.json<br>TC-025064 → TD-TC-025064.step1.purchase.json, TD-TC-025064.step2.timeout-reversal.json<br>TC-025076 → TD-TC-025076.json<br>TC-025077 → TD-TC-025077.json<br>TC-025078 → TD-TC-025078.json<br>TC-025091 → TD-TC-025091.step1.purchase.json, TD-TC-025091.step2.reversal.json<br>TC-025092 → TD-TC-025092.step1.purchase.json, TD-TC-025092.step2.reversal.json<br>TC-025093 → TD-TC-025093.step1.purchase.json, TD-TC-025093.step2.timeout-reversal.json<br>TC-025094 → TD-TC-025094.step1.purchase.json, TD-TC-025094.step2.timeout-reversal.json<br>TC-025103 → TD-TC-025103.step1.purchase.json, TD-TC-025103.step2.timeout-reversal.json, TD-TC-025103.step3.timeout-reversal.json<br>TC-025104 → TD-TC-025104.step1.purchase.json, TD-TC-025104.step2.timeout-reversal.json<br>TC-025125 → TD-TC-025125.step1.purchase.json, TD-TC-025125.step2.reversal.json<br>TC-025126 → TD-TC-025126.step1.purchase.json, TD-TC-025126.step2.reversal.json<br>TC-025127 → TD-TC-025127.step1.purchase.json, TD-TC-025127.step2.timeout-reversal.json<br>TC-025128 → TD-TC-025128.step1.purchase.json, TD-TC-025128.step2.timeout-reversal.json<br>TC-025137 → TD-TC-025137.step1.purchase.json, TD-TC-025137.step2.timeout-reversal.json, TD-TC-025137.step3.timeout-reversal.json<br>TC-025138 → TD-TC-025138.step1.purchase.json, TD-TC-025138.step2.timeout-reversal.json<br>TC-025159 → TD-TC-025159.step1.purchase.json, TD-TC-025159.step2.reversal.json<br>TC-025160 → TD-TC-025160.step1.purchase.json, TD-TC-025160.step2.reversal.json<br>TC-025161 → TD-TC-025161.step1.purchase.json, TD-TC-025161.step2.timeout-reversal.json<br>TC-025162 → TD-TC-025162.step1.purchase.json, TD-TC-025162.step2.timeout-reversal.json<br>TC-025171 → TD-TC-025171.step1.purchase.json, TD-TC-025171.step2.timeout-reversal.json, TD-TC-025171.step3.timeout-reversal.json<br>TC-025172 → TD-TC-025172.step1.purchase.json, TD-TC-025172.step2.timeout-reversal.json<br>TC-025193 → TD-TC-025193.step1.purchase.json, TD-TC-025193.step2.reversal.json<br>TC-025194 → TD-TC-025194.step1.purchase.json, TD-TC-025194.step2.reversal.json<br>TC-025195 → TD-TC-025195.step1.purchase.json, TD-TC-025195.step2.timeout-reversal.json<br>TC-025196 → TD-TC-025196.step1.purchase.json, TD-TC-025196.step2.timeout-reversal.json<br>TC-025203 → TD-TC-025203.step1.purchase.json, TD-TC-025203.step2.timeout-reversal.json, TD-TC-025203.step3.timeout-reversal.json<br>TC-025204 → TD-TC-025204.step1.purchase.json, TD-TC-025204.step2.timeout-reversal.json<br>TC-025227 → TD-TC-025227.step1.purchase.json, TD-TC-025227.step2.reversal.json<br>TC-025228 → TD-TC-025228.step1.purchase.json, TD-TC-025228.step2.reversal.json<br>TC-025229 → TD-TC-025229.step1.purchase.json, TD-TC-025229.step2.timeout-reversal.json<br>TC-025230 → TD-TC-025230.step1.purchase.json, TD-TC-025230.step2.timeout-reversal.json<br>TC-025239 → TD-TC-025239.step1.purchase.json, TD-TC-025239.step2.timeout-reversal.json, TD-TC-025239.step3.timeout-reversal.json<br>TC-025240 → TD-TC-025240.step1.purchase.json, TD-TC-025240.step2.timeout-reversal.json<br>TC-025252 → TD-TC-025252.step1.auth-only.json, TD-TC-025252.step2.cancellation.json<br>TC-025253 → TD-TC-025253.step1.auth-only.json, TD-TC-025253.step2.cancellation.json<br>TC-025254 → TD-TC-025254.step1.auth-only.json, TD-TC-025254.step2.completion.json<br>TC-025255 → TD-TC-025255.step1.auth-only.json, TD-TC-025255.step2.completion.json<br>TC-025262 → TD-TC-025262.step1.auth-only.json, TD-TC-025262.step2.cancellation.json, TD-TC-025262.step3.cancellation.json<br>TC-025267 → TD-TC-025267.step1.auth-only.json, TD-TC-025267.step2.completion.json<br>TC-025268 → TD-TC-025268.json<br>TC-025270 → TD-TC-025270.step1.auth-only.json, TD-TC-025270.step2.cancellation.json<br>TC-025271 → TD-TC-025271.step1.auth-only.json, TD-TC-025271.step2.cancellation.json<br>TC-025272 → TD-TC-025272.step1.auth-only.json, TD-TC-025272.step2.completion.json<br>TC-025273 → TD-TC-025273.step1.auth-only.json, TD-TC-025273.step2.completion.json<br>TC-025280 → TD-TC-025280.step1.auth-only.json, TD-TC-025280.step2.cancellation.json, TD-TC-025280.step3.cancellation.json<br>TC-025285 → TD-TC-025285.step1.auth-only.json, TD-TC-025285.step2.completion.json<br>TC-025286 → TD-TC-025286.json<br>TC-025288 → TD-TC-025288.step1.auth-only.json, TD-TC-025288.step2.cancellation.json<br>TC-025289 → TD-TC-025289.step1.auth-only.json, TD-TC-025289.step2.cancellation.json<br>TC-025290 → TD-TC-025290.step1.auth-only.json, TD-TC-025290.step2.completion.json<br>TC-025291 → TD-TC-025291.step1.auth-only.json, TD-TC-025291.step2.completion.json<br>TC-025298 → TD-TC-025298.step1.auth-only.json, TD-TC-025298.step2.cancellation.json, TD-TC-025298.step3.cancellation.json<br>TC-025303 → TD-TC-025303.step1.auth-only.json, TD-TC-025303.step2.completion.json<br>TC-025304 → TD-TC-025304.json<br>TC-025306 → TD-TC-025306.step1.auth-only.json, TD-TC-025306.step2.cancellation.json<br>TC-025307 → TD-TC-025307.step1.auth-only.json, TD-TC-025307.step2.cancellation.json<br>TC-025308 → TD-TC-025308.step1.auth-only.json, TD-TC-025308.step2.completion.json<br>TC-025309 → TD-TC-025309.step1.auth-only.json, TD-TC-025309.step2.completion.json<br>TC-025316 → TD-TC-025316.step1.auth-only.json, TD-TC-025316.step2.cancellation.json, TD-TC-025316.step3.cancellation.json<br>TC-025321 → TD-TC-025321.step1.auth-only.json, TD-TC-025321.step2.completion.json<br>TC-025322 → TD-TC-025322.json<br>TC-025324 → TD-TC-025324.step1.auth-only.json, TD-TC-025324.step2.cancellation.json<br>TC-025325 → TD-TC-025325.step1.auth-only.json, TD-TC-025325.step2.cancellation.json<br>TC-025326 → TD-TC-025326.step1.auth-only.json, TD-TC-025326.step2.completion.json<br>TC-025327 → TD-TC-025327.step1.auth-only.json, TD-TC-025327.step2.completion.json<br>TC-025334 → TD-TC-025334.step1.auth-only.json, TD-TC-025334.step2.cancellation.json, TD-TC-025334.step3.cancellation.json<br>TC-025338 → TD-TC-025338.step1.auth-only.json, TD-TC-025338.step2.completion.json<br>TC-025339 → TD-TC-025339.json<br>TC-025341 → TD-TC-025341.step1.auth-only.json, TD-TC-025341.step2.cancellation.json<br>TC-025342 → TD-TC-025342.step1.auth-only.json, TD-TC-025342.step2.cancellation.json<br>TC-025343 → TD-TC-025343.step1.auth-only.json, TD-TC-025343.step2.completion.json<br>TC-025344 → TD-TC-025344.step1.auth-only.json, TD-TC-025344.step2.completion.json<br>TC-025351 → TD-TC-025351.step1.auth-only.json, TD-TC-025351.step2.cancellation.json, TD-TC-025351.step3.cancellation.json<br>TC-025356 → TD-TC-025356.step1.auth-only.json, TD-TC-025356.step2.completion.json<br>TC-025357 → TD-TC-025357.json<br>TC-025361 → TD-TC-025361.json<br>TC-025365 → TD-TC-025365.json<br>TC-025369 → TD-TC-025369.json<br>TC-025373 → TD-TC-025373.json<br>TC-025376 → TD-TC-025376.json<br>TC-025380 → TD-TC-025380.json<br>TC-025388 → TD-TC-025388.step1.purchase.json, TD-TC-025388.step2.reversal.json, TD-TC-025388.step3.reversal.json<br>TC-025389 → TD-TC-025389.json<br>TC-025391 → TD-TC-025391.step1.purchase.json, TD-TC-025391.step2.reversal.json, TD-TC-025391.step3.reversal.json<br>TC-025392 → TD-TC-025392.json<br>TC-025394 → TD-TC-025394.step1.purchase.json, TD-TC-025394.step2.reversal.json, TD-TC-025394.step3.reversal.json<br>TC-025395 → TD-TC-025395.json<br>TC-025397 → TD-TC-025397.step1.purchase.json, TD-TC-025397.step2.reversal.json, TD-TC-025397.step3.reversal.json<br>TC-025398 → TD-TC-025398.json<br>TC-025400 → TD-TC-025400.step1.purchase.json, TD-TC-025400.step2.reversal.json, TD-TC-025400.step3.reversal.json<br>TC-025401 → TD-TC-025401.json<br>TC-025404 → TD-TC-025404.json<br>TC-025407 → TD-TC-025407.json<br>TC-025410 → TD-TC-025410.json<br>TC-025413 → TD-TC-025413.json<br>TC-025416 → TD-TC-025416.json<br>TC-025417 → TD-TC-025417.json<br>TC-025418 → TD-TC-025418.json<br>TC-025419 → TD-TC-025419.json<br>TC-025420 → TD-TC-025420.json<br>TC-025421 → TD-TC-025421.json<br>TC-025422 → TD-TC-025422.json<br>TC-025423 → TD-TC-025423.json<br>TC-025424 → TD-TC-025424.json<br>TC-025425 → TD-TC-025425.json<br>TC-025426 → TD-TC-025426.json<br>TC-025427 → TD-TC-025427.json<br>TC-025428 → TD-TC-025428.json<br>TC-025430 → TD-TC-025430.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-025051.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025052** (BR31_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025052.step1.purchase.json`, `TD-TC-025052.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025052.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5532310604004803`**<br>• **Card Discretionary Block Data** = **`28051017821816429412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`250521`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025052.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532310604004803`**<br>• **Card Discretionary Block Data** = **`2805`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`250521`**<br>• **Approval Number** = **`DBWU4D`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-025052.step1.purchase.json line 10](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025052.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-025193 → TD-TC-025193.step1.purchase.json, TD-TC-025193.step2.reversal.json<br>TC-025194 → TD-TC-025194.step1.purchase.json, TD-TC-025194.step2.reversal.json<br>TC-025195 → TD-TC-025195.step1.purchase.json, TD-TC-025195.step2.timeout-reversal.json<br>TC-025196 → TD-TC-025196.step1.purchase.json, TD-TC-025196.step2.timeout-reversal.json<br>TC-025203 → TD-TC-025203.step1.purchase.json, TD-TC-025203.step2.timeout-reversal.json, TD-TC-025203.step3.timeout-reversal.json<br>TC-025204 → TD-TC-025204.step1.purchase.json, TD-TC-025204.step2.timeout-reversal.json<br>TC-025324 → TD-TC-025324.step1.auth-only.json, TD-TC-025324.step2.cancellation.json<br>TC-025325 → TD-TC-025325.step1.auth-only.json, TD-TC-025325.step2.cancellation.json<br>TC-025326 → TD-TC-025326.step1.auth-only.json, TD-TC-025326.step2.completion.json<br>TC-025327 → TD-TC-025327.step1.auth-only.json, TD-TC-025327.step2.completion.json<br>TC-025334 → TD-TC-025334.step1.auth-only.json, TD-TC-025334.step2.cancellation.json, TD-TC-025334.step3.cancellation.json<br>TC-025338 → TD-TC-025338.step1.auth-only.json, TD-TC-025338.step2.completion.json<br>TC-025339 → TD-TC-025339.json<br>TC-025376 → TD-TC-025376.json<br>TC-025421 → TD-TC-025421.json<br>TC-025423 → TD-TC-025423.json<br>TC-025430 → TD-TC-025430.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025193** (BR31_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025193.step1.purchase.json`, `TD-TC-025193.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025193.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560936934377520`**<br>• **Card Discretionary Block Data** = **`0727`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`251931`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-025193.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560936934377520`**<br>• **Card Discretionary Block Data** = **`0727`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`PV6AQP`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-025193.step1.purchase.json line 58](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025193.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-025421 → TD-TC-025421.json<br>TC-025423 → TD-TC-025423.json<br>TC-025430 → TD-TC-025430.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025421** (BR31_TS17_TC1)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Account Verification Required field Sequence Number omitted → declined"*<br>**Goal:** Required field Sequence Number omitted<br>**File:** `TD-TC-025421.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `062`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `A` + `001`<br>• **Account Number** = **`5560840532060308`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `025`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`2000`**<br>• **Product Amount** = **`0`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-025421.json line 58](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025421.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-025419 → TD-TC-025419.json<br>TC-025425 → TD-TC-025425.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025419** (BR31_TS13_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Account Verification Approval Number one byte over its documented maximum length (6) → declined"*<br>**Goal:** Approval Number one byte over its documented maximum length (6)<br>**File:** `TD-TC-025419.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `091`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `A` + `001`<br>• **Account Number** = **`5562976189537772`**<br>• **Card Discretionary Block Data** = **`30041017276467162112`**<br>• **Sequence Number** = **`254191`**<br>• **Approval Number** = **`AAAAAAA`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `025`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`2000`**<br>• **Product Amount** = **`0`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-025419.json line 58](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025419.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**251 TCs** (Main)<br>TC-025039 → TD-TC-025039.json<br>TC-025040 → TD-TC-025040.json<br>TC-025041 → TD-TC-025041.json<br>TC-025042 → TD-TC-025042.json<br>TC-025043 → TD-TC-025043.json<br>TC-025044 → TD-TC-025044.json<br>TC-025046 → TD-TC-025046.json<br>TC-025047 → TD-TC-025047.json<br>TC-025048 → TD-TC-025048.json<br>TC-025049 → TD-TC-025049.json<br>TC-025055 → TD-TC-025055.json<br>TC-025057 → TD-TC-025057.json<br>TC-025058 → TD-TC-025058.json<br>TC-025059 → TD-TC-025059.json<br>TC-025061 → TD-TC-025061.step1.purchase.json, TD-TC-025061.step2.reversal.json<br>TC-025062 → TD-TC-025062.step1.purchase.json, TD-TC-025062.step2.timeout-reversal.json<br>TC-025065 → TD-TC-025065.step1.purchase.json, TD-TC-025065.step2.timeout-reversal.json<br>TC-025066 → TD-TC-025066.step1.purchase.json, TD-TC-025066.step2.timeout-reversal.json<br>TC-025067 → TD-TC-025067.step1.purchase.json, TD-TC-025067.step2.timeout-reversal.json, TD-TC-025067.step3.timeout-reversal.json, TD-TC-025067.step4.timeout-reversal.json<br>TC-025068 → TD-TC-025068.step1.purchase.json, TD-TC-025068.step2.reversal.json, TD-TC-025068.step3.totals.json<br>TC-025069 → TD-TC-025069.step1.purchase.json, TD-TC-025069.step2.totals.json<br>TC-025070 → TD-TC-025070.json<br>TC-025071 → TD-TC-025071.json<br>TC-025073 → TD-TC-025073.json<br>TC-025074 → TD-TC-025074.json<br>TC-025075 → TD-TC-025075.json<br>TC-025079 → TD-TC-025079.json<br>TC-025080 → TD-TC-025080.json<br>TC-025081 → TD-TC-025081.json<br>TC-025082 → TD-TC-025082.json<br>TC-025083 → TD-TC-025083.json<br>TC-025084 → TD-TC-025084.json<br>TC-025086 → TD-TC-025086.json<br>TC-025087 → TD-TC-025087.json<br>TC-025088 → TD-TC-025088.json<br>TC-025089 → TD-TC-025089.json<br>TC-025095 → TD-TC-025095.json<br>TC-025097 → TD-TC-025097.json<br>TC-025098 → TD-TC-025098.json<br>TC-025099 → TD-TC-025099.json<br>TC-025101 → TD-TC-025101.step1.purchase.json, TD-TC-025101.step2.reversal.json<br>TC-025102 → TD-TC-025102.step1.purchase.json, TD-TC-025102.step2.timeout-reversal.json<br>TC-025105 → TD-TC-025105.step1.purchase.json, TD-TC-025105.step2.timeout-reversal.json<br>TC-025106 → TD-TC-025106.step1.purchase.json, TD-TC-025106.step2.timeout-reversal.json<br>TC-025107 → TD-TC-025107.step1.purchase.json, TD-TC-025107.step2.timeout-reversal.json, TD-TC-025107.step3.timeout-reversal.json, TD-TC-025107.step4.timeout-reversal.json<br>TC-025108 → TD-TC-025108.step1.purchase.json, TD-TC-025108.step2.reversal.json, TD-TC-025108.step3.totals.json<br>TC-025109 → TD-TC-025109.step1.purchase.json, TD-TC-025109.step2.totals.json<br>TC-025110 → TD-TC-025110.json<br>TC-025111 → TD-TC-025111.json<br>TC-025113 → TD-TC-025113.json<br>TC-025114 → TD-TC-025114.json<br>TC-025115 → TD-TC-025115.json<br>TC-025116 → TD-TC-025116.json<br>TC-025117 → TD-TC-025117.json<br>TC-025118 → TD-TC-025118.json<br>TC-025120 → TD-TC-025120.json<br>TC-025121 → TD-TC-025121.json<br>TC-025122 → TD-TC-025122.json<br>TC-025123 → TD-TC-025123.json<br>TC-025129 → TD-TC-025129.json<br>TC-025131 → TD-TC-025131.json<br>TC-025132 → TD-TC-025132.json<br>TC-025133 → TD-TC-025133.json<br>TC-025135 → TD-TC-025135.step1.purchase.json, TD-TC-025135.step2.reversal.json<br>TC-025136 → TD-TC-025136.step1.purchase.json, TD-TC-025136.step2.timeout-reversal.json<br>TC-025139 → TD-TC-025139.step1.purchase.json, TD-TC-025139.step2.timeout-reversal.json<br>TC-025140 → TD-TC-025140.step1.purchase.json, TD-TC-025140.step2.timeout-reversal.json<br>TC-025141 → TD-TC-025141.step1.purchase.json, TD-TC-025141.step2.timeout-reversal.json, TD-TC-025141.step3.timeout-reversal.json, TD-TC-025141.step4.timeout-reversal.json<br>TC-025142 → TD-TC-025142.step1.purchase.json, TD-TC-025142.step2.reversal.json, TD-TC-025142.step3.totals.json<br>TC-025143 → TD-TC-025143.step1.purchase.json, TD-TC-025143.step2.totals.json<br>TC-025144 → TD-TC-025144.json<br>TC-025145 → TD-TC-025145.json<br>TC-025147 → TD-TC-025147.json<br>TC-025148 → TD-TC-025148.json<br>TC-025149 → TD-TC-025149.json<br>TC-025150 → TD-TC-025150.json<br>TC-025151 → TD-TC-025151.json<br>TC-025152 → TD-TC-025152.json<br>TC-025154 → TD-TC-025154.json<br>TC-025155 → TD-TC-025155.json<br>TC-025156 → TD-TC-025156.json<br>TC-025157 → TD-TC-025157.json<br>TC-025163 → TD-TC-025163.json<br>TC-025165 → TD-TC-025165.json<br>TC-025166 → TD-TC-025166.json<br>TC-025167 → TD-TC-025167.json<br>TC-025169 → TD-TC-025169.step1.purchase.json, TD-TC-025169.step2.reversal.json<br>TC-025170 → TD-TC-025170.step1.purchase.json, TD-TC-025170.step2.timeout-reversal.json<br>TC-025173 → TD-TC-025173.step1.purchase.json, TD-TC-025173.step2.timeout-reversal.json<br>TC-025174 → TD-TC-025174.step1.purchase.json, TD-TC-025174.step2.timeout-reversal.json<br>TC-025175 → TD-TC-025175.step1.purchase.json, TD-TC-025175.step2.timeout-reversal.json, TD-TC-025175.step3.timeout-reversal.json, TD-TC-025175.step4.timeout-reversal.json<br>TC-025176 → TD-TC-025176.step1.purchase.json, TD-TC-025176.step2.reversal.json, TD-TC-025176.step3.totals.json<br>TC-025177 → TD-TC-025177.step1.purchase.json, TD-TC-025177.step2.totals.json<br>TC-025178 → TD-TC-025178.json<br>TC-025179 → TD-TC-025179.json<br>TC-025181 → TD-TC-025181.json<br>TC-025182 → TD-TC-025182.json<br>TC-025183 → TD-TC-025183.json<br>TC-025184 → TD-TC-025184.json<br>TC-025185 → TD-TC-025185.json<br>TC-025186 → TD-TC-025186.json<br>TC-025188 → TD-TC-025188.json<br>TC-025189 → TD-TC-025189.json<br>TC-025190 → TD-TC-025190.json<br>TC-025191 → TD-TC-025191.json<br>TC-025197 → TD-TC-025197.json<br>TC-025198 → TD-TC-025198.json<br>TC-025199 → TD-TC-025199.json<br>TC-025201 → TD-TC-025201.step1.purchase.json, TD-TC-025201.step2.reversal.json<br>TC-025202 → TD-TC-025202.step1.purchase.json, TD-TC-025202.step2.timeout-reversal.json<br>TC-025205 → TD-TC-025205.step1.purchase.json, TD-TC-025205.step2.timeout-reversal.json<br>TC-025206 → TD-TC-025206.step1.purchase.json, TD-TC-025206.step2.timeout-reversal.json<br>TC-025207 → TD-TC-025207.step1.purchase.json, TD-TC-025207.step2.timeout-reversal.json, TD-TC-025207.step3.timeout-reversal.json, TD-TC-025207.step4.timeout-reversal.json<br>TC-025208 → TD-TC-025208.step1.purchase.json, TD-TC-025208.step2.reversal.json, TD-TC-025208.step3.totals.json<br>TC-025209 → TD-TC-025209.step1.purchase.json, TD-TC-025209.step2.totals.json<br>TC-025210 → TD-TC-025210.json<br>TC-025211 → TD-TC-025211.json<br>TC-025214 → TD-TC-025214.json<br>TC-025215 → TD-TC-025215.json<br>TC-025216 → TD-TC-025216.json<br>TC-025217 → TD-TC-025217.json<br>TC-025218 → TD-TC-025218.json<br>TC-025219 → TD-TC-025219.json<br>TC-025220 → TD-TC-025220.json<br>TC-025222 → TD-TC-025222.json<br>TC-025223 → TD-TC-025223.json<br>TC-025224 → TD-TC-025224.json<br>TC-025225 → TD-TC-025225.json<br>TC-025231 → TD-TC-025231.json<br>TC-025233 → TD-TC-025233.json<br>TC-025234 → TD-TC-025234.json<br>TC-025235 → TD-TC-025235.json<br>TC-025237 → TD-TC-025237.step1.purchase.json, TD-TC-025237.step2.reversal.json<br>TC-025238 → TD-TC-025238.step1.purchase.json, TD-TC-025238.step2.timeout-reversal.json<br>TC-025241 → TD-TC-025241.step1.purchase.json, TD-TC-025241.step2.timeout-reversal.json<br>TC-025242 → TD-TC-025242.step1.purchase.json, TD-TC-025242.step2.timeout-reversal.json<br>TC-025243 → TD-TC-025243.step1.purchase.json, TD-TC-025243.step2.timeout-reversal.json, TD-TC-025243.step3.timeout-reversal.json, TD-TC-025243.step4.timeout-reversal.json<br>TC-025244 → TD-TC-025244.step1.purchase.json, TD-TC-025244.step2.reversal.json, TD-TC-025244.step3.totals.json<br>TC-025245 → TD-TC-025245.step1.purchase.json, TD-TC-025245.step2.totals.json<br>TC-025246 → TD-TC-025246.json<br>TC-025247 → TD-TC-025247.json<br>TC-025249 → TD-TC-025249.step1.auth-only.json, TD-TC-025249.step2.cancellation.json<br>TC-025250 → TD-TC-025250.step1.auth-only.json, TD-TC-025250.step2.completion.json<br>TC-025251 → TD-TC-025251.json<br>TC-025256 → TD-TC-025256.step1.auth-only.json, TD-TC-025256.step2.cancellation.json<br>TC-025257 → TD-TC-025257.step1.auth-only.json, TD-TC-025257.step2.completion.json<br>TC-025258 → TD-TC-025258.step1.auth-only.json, TD-TC-025258.step2.completion.json, TD-TC-025258.step3.reversal.json<br>TC-025259 → TD-TC-025259.step1.auth-only.json, TD-TC-025259.step2.completion.json, TD-TC-025259.step3.timeout-reversal.json<br>TC-025260 → TD-TC-025260.step1.auth-only.json, TD-TC-025260.step2.completion.json<br>TC-025261 → TD-TC-025261.step1.auth-only.json, TD-TC-025261.step2.completion.json<br>TC-025263 → TD-TC-025263.step1.auth-only.json, TD-TC-025263.step2.cancellation.json, TD-TC-025263.step3.totals.json<br>TC-025264 → TD-TC-025264.step1.auth-only.json, TD-TC-025264.step2.completion.json, TD-TC-025264.step3.totals.json<br>TC-025265 → TD-TC-025265.step1.auth-only.json, TD-TC-025265.step2.totals.json<br>TC-025269 → TD-TC-025269.json<br>TC-025274 → TD-TC-025274.step1.auth-only.json, TD-TC-025274.step2.cancellation.json<br>TC-025275 → TD-TC-025275.step1.auth-only.json, TD-TC-025275.step2.completion.json<br>TC-025276 → TD-TC-025276.step1.auth-only.json, TD-TC-025276.step2.completion.json, TD-TC-025276.step3.reversal.json<br>TC-025277 → TD-TC-025277.step1.auth-only.json, TD-TC-025277.step2.completion.json, TD-TC-025277.step3.timeout-reversal.json<br>TC-025278 → TD-TC-025278.step1.auth-only.json, TD-TC-025278.step2.completion.json<br>TC-025279 → TD-TC-025279.step1.auth-only.json, TD-TC-025279.step2.completion.json<br>TC-025281 → TD-TC-025281.step1.auth-only.json, TD-TC-025281.step2.cancellation.json, TD-TC-025281.step3.totals.json<br>TC-025282 → TD-TC-025282.step1.auth-only.json, TD-TC-025282.step2.completion.json, TD-TC-025282.step3.totals.json<br>TC-025283 → TD-TC-025283.step1.auth-only.json, TD-TC-025283.step2.totals.json<br>TC-025287 → TD-TC-025287.json<br>TC-025292 → TD-TC-025292.step1.auth-only.json, TD-TC-025292.step2.cancellation.json<br>TC-025293 → TD-TC-025293.step1.auth-only.json, TD-TC-025293.step2.completion.json<br>TC-025294 → TD-TC-025294.step1.auth-only.json, TD-TC-025294.step2.completion.json, TD-TC-025294.step3.reversal.json<br>TC-025295 → TD-TC-025295.step1.auth-only.json, TD-TC-025295.step2.completion.json, TD-TC-025295.step3.timeout-reversal.json<br>TC-025296 → TD-TC-025296.step1.auth-only.json, TD-TC-025296.step2.completion.json<br>TC-025297 → TD-TC-025297.step1.auth-only.json, TD-TC-025297.step2.completion.json<br>TC-025299 → TD-TC-025299.step1.auth-only.json, TD-TC-025299.step2.cancellation.json, TD-TC-025299.step3.totals.json<br>TC-025300 → TD-TC-025300.step1.auth-only.json, TD-TC-025300.step2.completion.json, TD-TC-025300.step3.totals.json<br>TC-025301 → TD-TC-025301.step1.auth-only.json, TD-TC-025301.step2.totals.json<br>TC-025305 → TD-TC-025305.json<br>TC-025310 → TD-TC-025310.step1.auth-only.json, TD-TC-025310.step2.cancellation.json<br>TC-025311 → TD-TC-025311.step1.auth-only.json, TD-TC-025311.step2.completion.json<br>TC-025312 → TD-TC-025312.step1.auth-only.json, TD-TC-025312.step2.completion.json, TD-TC-025312.step3.reversal.json<br>TC-025313 → TD-TC-025313.step1.auth-only.json, TD-TC-025313.step2.completion.json, TD-TC-025313.step3.timeout-reversal.json<br>TC-025314 → TD-TC-025314.step1.auth-only.json, TD-TC-025314.step2.completion.json<br>TC-025315 → TD-TC-025315.step1.auth-only.json, TD-TC-025315.step2.completion.json<br>TC-025317 → TD-TC-025317.step1.auth-only.json, TD-TC-025317.step2.cancellation.json, TD-TC-025317.step3.totals.json<br>TC-025318 → TD-TC-025318.step1.auth-only.json, TD-TC-025318.step2.completion.json, TD-TC-025318.step3.totals.json<br>TC-025319 → TD-TC-025319.step1.auth-only.json, TD-TC-025319.step2.totals.json<br>TC-025323 → TD-TC-025323.json<br>TC-025328 → TD-TC-025328.step1.auth-only.json, TD-TC-025328.step2.cancellation.json<br>TC-025329 → TD-TC-025329.step1.auth-only.json, TD-TC-025329.step2.completion.json<br>TC-025330 → TD-TC-025330.step1.auth-only.json, TD-TC-025330.step2.completion.json, TD-TC-025330.step3.reversal.json<br>TC-025331 → TD-TC-025331.step1.auth-only.json, TD-TC-025331.step2.completion.json, TD-TC-025331.step3.timeout-reversal.json<br>TC-025332 → TD-TC-025332.step1.auth-only.json, TD-TC-025332.step2.completion.json<br>TC-025333 → TD-TC-025333.step1.auth-only.json, TD-TC-025333.step2.completion.json<br>TC-025335 → TD-TC-025335.step1.auth-only.json, TD-TC-025335.step2.cancellation.json, TD-TC-025335.step3.totals.json<br>TC-025336 → TD-TC-025336.step1.auth-only.json, TD-TC-025336.step2.completion.json, TD-TC-025336.step3.totals.json<br>TC-025337 → TD-TC-025337.step1.auth-only.json, TD-TC-025337.step2.totals.json<br>TC-025340 → TD-TC-025340.json<br>TC-025345 → TD-TC-025345.step1.auth-only.json, TD-TC-025345.step2.cancellation.json<br>TC-025346 → TD-TC-025346.step1.auth-only.json, TD-TC-025346.step2.completion.json<br>TC-025347 → TD-TC-025347.step1.auth-only.json, TD-TC-025347.step2.completion.json, TD-TC-025347.step3.reversal.json<br>TC-025348 → TD-TC-025348.step1.auth-only.json, TD-TC-025348.step2.completion.json, TD-TC-025348.step3.timeout-reversal.json<br>TC-025349 → TD-TC-025349.step1.auth-only.json, TD-TC-025349.step2.completion.json<br>TC-025350 → TD-TC-025350.step1.auth-only.json, TD-TC-025350.step2.completion.json<br>TC-025352 → TD-TC-025352.step1.auth-only.json, TD-TC-025352.step2.cancellation.json, TD-TC-025352.step3.totals.json<br>TC-025353 → TD-TC-025353.step1.auth-only.json, TD-TC-025353.step2.completion.json, TD-TC-025353.step3.totals.json<br>TC-025354 → TD-TC-025354.step1.auth-only.json, TD-TC-025354.step2.totals.json<br>TC-025358 → TD-TC-025358.json<br>TC-025359 → TD-TC-025359.step1.account-verification.json, TD-TC-025359.step2.totals.json<br>TC-025362 → TD-TC-025362.json<br>TC-025363 → TD-TC-025363.step1.account-verification.json, TD-TC-025363.step2.totals.json<br>TC-025366 → TD-TC-025366.json<br>TC-025367 → TD-TC-025367.step1.account-verification.json, TD-TC-025367.step2.totals.json<br>TC-025370 → TD-TC-025370.json<br>TC-025371 → TD-TC-025371.step1.account-verification.json, TD-TC-025371.step2.totals.json<br>TC-025374 → TD-TC-025374.json<br>TC-025375 → TD-TC-025375.step1.account-verification.json, TD-TC-025375.step2.totals.json<br>TC-025377 → TD-TC-025377.json<br>TC-025378 → TD-TC-025378.step1.account-verification.json, TD-TC-025378.step2.totals.json<br>TC-025381 → TD-TC-025381.json<br>TC-025382 → TD-TC-025382.json<br>TC-025383 → TD-TC-025383.json<br>TC-025384 → TD-TC-025384.json<br>TC-025385 → TD-TC-025385.json<br>TC-025386 → TD-TC-025386.json<br>TC-025390 → TD-TC-025390.json<br>TC-025393 → TD-TC-025393.json<br>TC-025396 → TD-TC-025396.json<br>TC-025399 → TD-TC-025399.json<br>TC-025402 → TD-TC-025402.json<br>TC-025403 → TD-TC-025403.json<br>TC-025405 → TD-TC-025405.json<br>TC-025406 → TD-TC-025406.json<br>TC-025408 → TD-TC-025408.json<br>TC-025409 → TD-TC-025409.json<br>TC-025411 → TD-TC-025411.json<br>TC-025412 → TD-TC-025412.json<br>TC-025414 → TD-TC-025414.json<br>TC-025415 → TD-TC-025415.json<br>TC-025431 → TD-TC-025431.json<br>TC-025432 → TD-TC-025432.json<br>TC-025433 → TD-TC-025433.json<br>TC-025434 → TD-TC-025434.json<br>TC-025435 → TD-TC-025435.json<br>TC-025436 → TD-TC-025436.json<br>TC-025437 → TD-TC-025437.json<br>TC-025438 → TD-TC-025438.json<br>TC-025439 → TD-TC-025439.json<br>TC-025440 → TD-TC-025440.json<br>TC-025441 → TD-TC-025441.json<br>TC-025442 → TD-TC-025442.json<br>TC-025443 → TD-TC-025443.json<br>TC-025444 → TD-TC-025444.json<br>TC-025445 → TD-TC-025445.json<br>TC-025446 → TD-TC-025446.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-025038.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025039** (BR31_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025039.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5567582477716485`**<br>• **Card Discretionary Block Data** = **`31111017448450713912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`250391`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-025039.json line 10](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025039.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-025181 → TD-TC-025181.json<br>TC-025182 → TD-TC-025182.json<br>TC-025183 → TD-TC-025183.json<br>TC-025184 → TD-TC-025184.json<br>TC-025185 → TD-TC-025185.json<br>TC-025186 → TD-TC-025186.json<br>TC-025188 → TD-TC-025188.json<br>TC-025189 → TD-TC-025189.json<br>TC-025190 → TD-TC-025190.json<br>TC-025191 → TD-TC-025191.json<br>TC-025197 → TD-TC-025197.json<br>TC-025198 → TD-TC-025198.json<br>TC-025199 → TD-TC-025199.json<br>TC-025201 → TD-TC-025201.step1.purchase.json, TD-TC-025201.step2.reversal.json<br>TC-025202 → TD-TC-025202.step1.purchase.json, TD-TC-025202.step2.timeout-reversal.json<br>TC-025205 → TD-TC-025205.step1.purchase.json, TD-TC-025205.step2.timeout-reversal.json<br>TC-025206 → TD-TC-025206.step1.purchase.json, TD-TC-025206.step2.timeout-reversal.json<br>TC-025207 → TD-TC-025207.step1.purchase.json, TD-TC-025207.step2.timeout-reversal.json, TD-TC-025207.step3.timeout-reversal.json, TD-TC-025207.step4.timeout-reversal.json<br>TC-025208 → TD-TC-025208.step1.purchase.json, TD-TC-025208.step2.reversal.json, TD-TC-025208.step3.totals.json<br>TC-025209 → TD-TC-025209.step1.purchase.json, TD-TC-025209.step2.totals.json<br>TC-025210 → TD-TC-025210.json<br>TC-025211 → TD-TC-025211.json<br>TC-025214 → TD-TC-025214.json<br>TC-025323 → TD-TC-025323.json<br>TC-025328 → TD-TC-025328.step1.auth-only.json, TD-TC-025328.step2.cancellation.json<br>TC-025329 → TD-TC-025329.step1.auth-only.json, TD-TC-025329.step2.completion.json<br>TC-025330 → TD-TC-025330.step1.auth-only.json, TD-TC-025330.step2.completion.json, TD-TC-025330.step3.reversal.json<br>TC-025331 → TD-TC-025331.step1.auth-only.json, TD-TC-025331.step2.completion.json, TD-TC-025331.step3.timeout-reversal.json<br>TC-025332 → TD-TC-025332.step1.auth-only.json, TD-TC-025332.step2.completion.json<br>TC-025333 → TD-TC-025333.step1.auth-only.json, TD-TC-025333.step2.completion.json<br>TC-025335 → TD-TC-025335.step1.auth-only.json, TD-TC-025335.step2.cancellation.json, TD-TC-025335.step3.totals.json<br>TC-025336 → TD-TC-025336.step1.auth-only.json, TD-TC-025336.step2.completion.json, TD-TC-025336.step3.totals.json<br>TC-025337 → TD-TC-025337.step1.auth-only.json, TD-TC-025337.step2.totals.json<br>TC-025374 → TD-TC-025374.json<br>TC-025375 → TD-TC-025375.step1.account-verification.json, TD-TC-025375.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025181** (BR31_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025181.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568665713277492`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`251811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-025181.json line 58](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025181.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-025069 → TD-TC-025069.step1.purchase.json, TD-TC-025069.step2.totals.json<br>TC-025109 → TD-TC-025109.step1.purchase.json, TD-TC-025109.step2.totals.json<br>TC-025143 → TD-TC-025143.step1.purchase.json, TD-TC-025143.step2.totals.json<br>TC-025177 → TD-TC-025177.step1.purchase.json, TD-TC-025177.step2.totals.json<br>TC-025209 → TD-TC-025209.step1.purchase.json, TD-TC-025209.step2.totals.json<br>TC-025245 → TD-TC-025245.step1.purchase.json, TD-TC-025245.step2.totals.json<br>TC-025264 → TD-TC-025264.step1.auth-only.json, TD-TC-025264.step2.completion.json, TD-TC-025264.step3.totals.json<br>TC-025265 → TD-TC-025265.step1.auth-only.json, TD-TC-025265.step2.totals.json<br>TC-025282 → TD-TC-025282.step1.auth-only.json, TD-TC-025282.step2.completion.json, TD-TC-025282.step3.totals.json<br>TC-025283 → TD-TC-025283.step1.auth-only.json, TD-TC-025283.step2.totals.json<br>TC-025300 → TD-TC-025300.step1.auth-only.json, TD-TC-025300.step2.completion.json, TD-TC-025300.step3.totals.json<br>TC-025301 → TD-TC-025301.step1.auth-only.json, TD-TC-025301.step2.totals.json<br>TC-025318 → TD-TC-025318.step1.auth-only.json, TD-TC-025318.step2.completion.json, TD-TC-025318.step3.totals.json<br>TC-025319 → TD-TC-025319.step1.auth-only.json, TD-TC-025319.step2.totals.json<br>TC-025336 → TD-TC-025336.step1.auth-only.json, TD-TC-025336.step2.completion.json, TD-TC-025336.step3.totals.json<br>TC-025337 → TD-TC-025337.step1.auth-only.json, TD-TC-025337.step2.totals.json<br>TC-025353 → TD-TC-025353.step1.auth-only.json, TD-TC-025353.step2.completion.json, TD-TC-025353.step3.totals.json<br>TC-025354 → TD-TC-025354.step1.auth-only.json, TD-TC-025354.step2.totals.json<br>TC-025359 → TD-TC-025359.step1.account-verification.json, TD-TC-025359.step2.totals.json<br>TC-025363 → TD-TC-025363.step1.account-verification.json, TD-TC-025363.step2.totals.json<br>TC-025367 → TD-TC-025367.step1.account-verification.json, TD-TC-025367.step2.totals.json<br>TC-025371 → TD-TC-025371.step1.account-verification.json, TD-TC-025371.step2.totals.json<br>TC-025375 → TD-TC-025375.step1.account-verification.json, TD-TC-025375.step2.totals.json<br>TC-025378 → TD-TC-025378.step1.account-verification.json, TD-TC-025378.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025069** (BR31_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-025069.step1.purchase.json`, `TD-TC-025069.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025069.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532730972759581`**<br>• **Card Discretionary Block Data** = **`27091018964424270612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`250691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025069.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`RPDV7XNB`**<br>• **Software Version** = **`VRNZUM8L`**<br>• **Firmware Version** = **`ZQZLK8G9`**<br>• **Sequence Number** = **`250692`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-025069.step2.totals.json line 20](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_data/TD-TC-025069.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-025418 → TD-TC-025418.json<br>TC-025430 → TD-TC-025430.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-025077.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025418** (BR31_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-025418.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532813036238121`**<br>• **Card Discretionary Block Data** = **`29101013410610959012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 340](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_cases/test_cases.jsonl#L340>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**93 TCs** (Main)<br>TC-025061 → TD-TC-025061.step1.purchase.json, TD-TC-025061.step2.reversal.json<br>TC-025062 → TD-TC-025062.step1.purchase.json, TD-TC-025062.step2.timeout-reversal.json<br>TC-025063 → TD-TC-025063.step1.purchase.json, TD-TC-025063.step2.timeout-reversal.json, TD-TC-025063.step3.timeout-reversal.json<br>TC-025065 → TD-TC-025065.step1.purchase.json, TD-TC-025065.step2.timeout-reversal.json<br>TC-025066 → TD-TC-025066.step1.purchase.json, TD-TC-025066.step2.timeout-reversal.json<br>TC-025067 → TD-TC-025067.step1.purchase.json, TD-TC-025067.step2.timeout-reversal.json, TD-TC-025067.step3.timeout-reversal.json, TD-TC-025067.step4.timeout-reversal.json<br>TC-025068 → TD-TC-025068.step1.purchase.json, TD-TC-025068.step2.reversal.json, TD-TC-025068.step3.totals.json<br>TC-025075 → TD-TC-025075.json<br>TC-025101 → TD-TC-025101.step1.purchase.json, TD-TC-025101.step2.reversal.json<br>TC-025102 → TD-TC-025102.step1.purchase.json, TD-TC-025102.step2.timeout-reversal.json<br>TC-025103 → TD-TC-025103.step1.purchase.json, TD-TC-025103.step2.timeout-reversal.json, TD-TC-025103.step3.timeout-reversal.json<br>TC-025105 → TD-TC-025105.step1.purchase.json, TD-TC-025105.step2.timeout-reversal.json<br>TC-025106 → TD-TC-025106.step1.purchase.json, TD-TC-025106.step2.timeout-reversal.json<br>TC-025107 → TD-TC-025107.step1.purchase.json, TD-TC-025107.step2.timeout-reversal.json, TD-TC-025107.step3.timeout-reversal.json, TD-TC-025107.step4.timeout-reversal.json<br>TC-025108 → TD-TC-025108.step1.purchase.json, TD-TC-025108.step2.reversal.json, TD-TC-025108.step3.totals.json<br>TC-025135 → TD-TC-025135.step1.purchase.json, TD-TC-025135.step2.reversal.json<br>TC-025136 → TD-TC-025136.step1.purchase.json, TD-TC-025136.step2.timeout-reversal.json<br>TC-025137 → TD-TC-025137.step1.purchase.json, TD-TC-025137.step2.timeout-reversal.json, TD-TC-025137.step3.timeout-reversal.json<br>TC-025139 → TD-TC-025139.step1.purchase.json, TD-TC-025139.step2.timeout-reversal.json<br>TC-025140 → TD-TC-025140.step1.purchase.json, TD-TC-025140.step2.timeout-reversal.json<br>TC-025141 → TD-TC-025141.step1.purchase.json, TD-TC-025141.step2.timeout-reversal.json, TD-TC-025141.step3.timeout-reversal.json, TD-TC-025141.step4.timeout-reversal.json<br>TC-025142 → TD-TC-025142.step1.purchase.json, TD-TC-025142.step2.reversal.json, TD-TC-025142.step3.totals.json<br>TC-025169 → TD-TC-025169.step1.purchase.json, TD-TC-025169.step2.reversal.json<br>TC-025170 → TD-TC-025170.step1.purchase.json, TD-TC-025170.step2.timeout-reversal.json<br>TC-025171 → TD-TC-025171.step1.purchase.json, TD-TC-025171.step2.timeout-reversal.json, TD-TC-025171.step3.timeout-reversal.json<br>TC-025173 → TD-TC-025173.step1.purchase.json, TD-TC-025173.step2.timeout-reversal.json<br>TC-025174 → TD-TC-025174.step1.purchase.json, TD-TC-025174.step2.timeout-reversal.json<br>TC-025175 → TD-TC-025175.step1.purchase.json, TD-TC-025175.step2.timeout-reversal.json, TD-TC-025175.step3.timeout-reversal.json, TD-TC-025175.step4.timeout-reversal.json<br>TC-025176 → TD-TC-025176.step1.purchase.json, TD-TC-025176.step2.reversal.json, TD-TC-025176.step3.totals.json<br>TC-025201 → TD-TC-025201.step1.purchase.json, TD-TC-025201.step2.reversal.json<br>TC-025202 → TD-TC-025202.step1.purchase.json, TD-TC-025202.step2.timeout-reversal.json<br>TC-025203 → TD-TC-025203.step1.purchase.json, TD-TC-025203.step2.timeout-reversal.json, TD-TC-025203.step3.timeout-reversal.json<br>TC-025205 → TD-TC-025205.step1.purchase.json, TD-TC-025205.step2.timeout-reversal.json<br>TC-025206 → TD-TC-025206.step1.purchase.json, TD-TC-025206.step2.timeout-reversal.json<br>TC-025207 → TD-TC-025207.step1.purchase.json, TD-TC-025207.step2.timeout-reversal.json, TD-TC-025207.step3.timeout-reversal.json, TD-TC-025207.step4.timeout-reversal.json<br>TC-025208 → TD-TC-025208.step1.purchase.json, TD-TC-025208.step2.reversal.json, TD-TC-025208.step3.totals.json<br>TC-025237 → TD-TC-025237.step1.purchase.json, TD-TC-025237.step2.reversal.json<br>TC-025238 → TD-TC-025238.step1.purchase.json, TD-TC-025238.step2.timeout-reversal.json<br>TC-025239 → TD-TC-025239.step1.purchase.json, TD-TC-025239.step2.timeout-reversal.json, TD-TC-025239.step3.timeout-reversal.json<br>TC-025241 → TD-TC-025241.step1.purchase.json, TD-TC-025241.step2.timeout-reversal.json<br>TC-025242 → TD-TC-025242.step1.purchase.json, TD-TC-025242.step2.timeout-reversal.json<br>TC-025243 → TD-TC-025243.step1.purchase.json, TD-TC-025243.step2.timeout-reversal.json, TD-TC-025243.step3.timeout-reversal.json, TD-TC-025243.step4.timeout-reversal.json<br>TC-025244 → TD-TC-025244.step1.purchase.json, TD-TC-025244.step2.reversal.json, TD-TC-025244.step3.totals.json<br>TC-025249 → TD-TC-025249.step1.auth-only.json, TD-TC-025249.step2.cancellation.json<br>TC-025256 → TD-TC-025256.step1.auth-only.json, TD-TC-025256.step2.cancellation.json<br>TC-025258 → TD-TC-025258.step1.auth-only.json, TD-TC-025258.step2.completion.json, TD-TC-025258.step3.reversal.json<br>TC-025259 → TD-TC-025259.step1.auth-only.json, TD-TC-025259.step2.completion.json, TD-TC-025259.step3.timeout-reversal.json<br>TC-025262 → TD-TC-025262.step1.auth-only.json, TD-TC-025262.step2.cancellation.json, TD-TC-025262.step3.cancellation.json<br>TC-025263 → TD-TC-025263.step1.auth-only.json, TD-TC-025263.step2.cancellation.json, TD-TC-025263.step3.totals.json<br>TC-025274 → TD-TC-025274.step1.auth-only.json, TD-TC-025274.step2.cancellation.json<br>TC-025276 → TD-TC-025276.step1.auth-only.json, TD-TC-025276.step2.completion.json, TD-TC-025276.step3.reversal.json<br>TC-025277 → TD-TC-025277.step1.auth-only.json, TD-TC-025277.step2.completion.json, TD-TC-025277.step3.timeout-reversal.json<br>TC-025280 → TD-TC-025280.step1.auth-only.json, TD-TC-025280.step2.cancellation.json, TD-TC-025280.step3.cancellation.json<br>TC-025281 → TD-TC-025281.step1.auth-only.json, TD-TC-025281.step2.cancellation.json, TD-TC-025281.step3.totals.json<br>TC-025292 → TD-TC-025292.step1.auth-only.json, TD-TC-025292.step2.cancellation.json<br>TC-025294 → TD-TC-025294.step1.auth-only.json, TD-TC-025294.step2.completion.json, TD-TC-025294.step3.reversal.json<br>TC-025295 → TD-TC-025295.step1.auth-only.json, TD-TC-025295.step2.completion.json, TD-TC-025295.step3.timeout-reversal.json<br>TC-025298 → TD-TC-025298.step1.auth-only.json, TD-TC-025298.step2.cancellation.json, TD-TC-025298.step3.cancellation.json<br>TC-025299 → TD-TC-025299.step1.auth-only.json, TD-TC-025299.step2.cancellation.json, TD-TC-025299.step3.totals.json<br>TC-025310 → TD-TC-025310.step1.auth-only.json, TD-TC-025310.step2.cancellation.json<br>TC-025312 → TD-TC-025312.step1.auth-only.json, TD-TC-025312.step2.completion.json, TD-TC-025312.step3.reversal.json<br>TC-025313 → TD-TC-025313.step1.auth-only.json, TD-TC-025313.step2.completion.json, TD-TC-025313.step3.timeout-reversal.json<br>TC-025316 → TD-TC-025316.step1.auth-only.json, TD-TC-025316.step2.cancellation.json, TD-TC-025316.step3.cancellation.json<br>TC-025317 → TD-TC-025317.step1.auth-only.json, TD-TC-025317.step2.cancellation.json, TD-TC-025317.step3.totals.json<br>TC-025328 → TD-TC-025328.step1.auth-only.json, TD-TC-025328.step2.cancellation.json<br>TC-025330 → TD-TC-025330.step1.auth-only.json, TD-TC-025330.step2.completion.json, TD-TC-025330.step3.reversal.json<br>TC-025331 → TD-TC-025331.step1.auth-only.json, TD-TC-025331.step2.completion.json, TD-TC-025331.step3.timeout-reversal.json<br>TC-025334 → TD-TC-025334.step1.auth-only.json, TD-TC-025334.step2.cancellation.json, TD-TC-025334.step3.cancellation.json<br>TC-025335 → TD-TC-025335.step1.auth-only.json, TD-TC-025335.step2.cancellation.json, TD-TC-025335.step3.totals.json<br>TC-025345 → TD-TC-025345.step1.auth-only.json, TD-TC-025345.step2.cancellation.json<br>TC-025347 → TD-TC-025347.step1.auth-only.json, TD-TC-025347.step2.completion.json, TD-TC-025347.step3.reversal.json<br>TC-025348 → TD-TC-025348.step1.auth-only.json, TD-TC-025348.step2.completion.json, TD-TC-025348.step3.timeout-reversal.json<br>TC-025351 → TD-TC-025351.step1.auth-only.json, TD-TC-025351.step2.cancellation.json, TD-TC-025351.step3.cancellation.json<br>TC-025352 → TD-TC-025352.step1.auth-only.json, TD-TC-025352.step2.cancellation.json, TD-TC-025352.step3.totals.json<br>TC-025358 → TD-TC-025358.json<br>TC-025359 → TD-TC-025359.step1.account-verification.json, TD-TC-025359.step2.totals.json<br>TC-025362 → TD-TC-025362.json<br>TC-025363 → TD-TC-025363.step1.account-verification.json, TD-TC-025363.step2.totals.json<br>TC-025366 → TD-TC-025366.json<br>TC-025367 → TD-TC-025367.step1.account-verification.json, TD-TC-025367.step2.totals.json<br>TC-025370 → TD-TC-025370.json<br>TC-025371 → TD-TC-025371.step1.account-verification.json, TD-TC-025371.step2.totals.json<br>TC-025374 → TD-TC-025374.json<br>TC-025375 → TD-TC-025375.step1.account-verification.json, TD-TC-025375.step2.totals.json<br>TC-025377 → TD-TC-025377.json<br>TC-025378 → TD-TC-025378.step1.account-verification.json, TD-TC-025378.step2.totals.json<br>TC-025388 → TD-TC-025388.step1.purchase.json, TD-TC-025388.step2.reversal.json, TD-TC-025388.step3.reversal.json<br>TC-025391 → TD-TC-025391.step1.purchase.json, TD-TC-025391.step2.reversal.json, TD-TC-025391.step3.reversal.json<br>TC-025394 → TD-TC-025394.step1.purchase.json, TD-TC-025394.step2.reversal.json, TD-TC-025394.step3.reversal.json<br>TC-025397 → TD-TC-025397.step1.purchase.json, TD-TC-025397.step2.reversal.json, TD-TC-025397.step3.reversal.json<br>TC-025400 → TD-TC-025400.step1.purchase.json, TD-TC-025400.step2.reversal.json, TD-TC-025400.step3.reversal.json<br>TC-025434 → TD-TC-025434.json<br>TC-025442 → TD-TC-025442.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-025038.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025061** (BR31_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-025061.step1.purchase.json`, `TD-TC-025061.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025061.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533442393408884`**<br>• **Card Discretionary Block Data** = **`31041011580264159812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`250611`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025061.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5533442393408884`**<br>• **Card Discretionary Block Data** = **`3104`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`250611`**<br>• **Approval Number** = **`FAIJLX`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-025039 → TD-TC-025039.json<br>TC-025046 → TD-TC-025046.json<br>TC-025055 → TD-TC-025055.json<br>TC-025079 → TD-TC-025079.json<br>TC-025086 → TD-TC-025086.json<br>TC-025095 → TD-TC-025095.json<br>TC-025113 → TD-TC-025113.json<br>TC-025120 → TD-TC-025120.json<br>TC-025129 → TD-TC-025129.json<br>TC-025147 → TD-TC-025147.json<br>TC-025154 → TD-TC-025154.json<br>TC-025163 → TD-TC-025163.json<br>TC-025181 → TD-TC-025181.json<br>TC-025188 → TD-TC-025188.json<br>TC-025197 → TD-TC-025197.json<br>TC-025215 → TD-TC-025215.json<br>TC-025222 → TD-TC-025222.json<br>TC-025231 → TD-TC-025231.json<br>TC-025417 → TD-TC-025417.json<br>TC-025418 → TD-TC-025418.json<br>TC-025419 → TD-TC-025419.json<br>TC-025420 → TD-TC-025420.json<br>TC-025421 → TD-TC-025421.json<br>TC-025422 → TD-TC-025422.json<br>TC-025423 → TD-TC-025423.json<br>TC-025424 → TD-TC-025424.json<br>TC-025425 → TD-TC-025425.json<br>TC-025426 → TD-TC-025426.json<br>TC-025427 → TD-TC-025427.json<br>TC-025428 → TD-TC-025428.json<br>TC-025429 → TD-TC-025429.json<br>TC-025430 → TD-TC-025430.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025039** (BR31_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025039.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567582477716485`**<br>• **Card Discretionary Block Data** = **`31111017448450713912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`250391`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/comdata_fleet_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-025058`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A2 (30-11): Opened TC-025058/025098/025132 and sidecars: each is a single request whose Table 082 value is a declared client stand-in; a single original cannot show uniqueness per terminal or retention across a series.<br><br>**Action:** unique per original and repeated on subsequent IA transactions<br><br>**Recorded review:** `28024c31`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025058** (BR31_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-025058.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `7704 / 9144 / 7955 (declared awaiting_client_value)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A2 (30-11): Opened TC-025058/025098/025132 and sidecars: each is a single request whose Table 082 value is a declared client stand-in; a single original cannot show uniqueness per terminal or retention across a series. ⚠️<br><br>**Step 4: Action.** unique per original and repeated on subsequent IA transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-025181`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 039.**<br><br>Worklist main A4 (30-11): Opened TC-025181/025182/025183: Table 049 carries only sub-table 02, no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 039 in the response per the rule<br><br>**Recorded review:** `acb6450c`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025181** (BR31_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025181.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 039`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-025181/025182/025183; no I-049/26` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TC-025181/025182/025183: Table 049 carries only sub-table 02, no I-049/26. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 039 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-025181`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 / Segment 112 → Table 045.**<br><br>Worklist main A5 (30-11): Opened TC-025181/025182/025183: Table 049 carries only sub-table 02, no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Table 045 in the response per the rule<br><br>**Recorded review:** `473850fd`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025181** (BR31_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025181.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 / Segment 112 → Table 045`<br><br>**Step 2: What the test data sends / setup.** `T049 D=021C (sub-table 02 only) in TC-025181/025182/025183; no I-049/27` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TC-025181/025182/025183: Table 049 carries only sub-table 02, no I-049/27. The rule is about returned response data; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Table 045 in the response per the rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-025051`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened both steps: Card Type 001 (BUYPASS fleet) is a valid Appendix E 2b financial code, so 020 Credit is not required by the rule; which card type a COMDATA fleet card uses is not decided by ATL105.<br><br>**Action:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `8f5d4256`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025051** (BR31_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025051.step1.purchase.json`, `TD-TC-025051.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 / 8001 (Card Type 001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened both steps: Card Type 001 (BUYPASS fleet) is a valid Appendix E 2b financial code, so 020 Credit is not required by the rule; which card type a COMDATA fleet card uses is not decided by ATL105. ⚠️<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-025077`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened TC-025077 and TD-TC-025077.json: the validator cites the credit-card list (PDF p.81), but this is a fleet card and Section 10.6 defers fleet requirements to other BUYPASS documents, so ATL105 neither supports nor rejects the premise.<br><br>**Action:** premise grounded in ATL105<br><br>**Recorded review:** `cc2dbae0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025077** (BR31_TS1_TC36)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 COMDATA Fleet Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-025077.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C001) on a COMDATA fleet card → declined` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TC-025077 and TD-TC-025077.json: the validator cites the credit-card list (PDF p.81), but this is a fleet card and Section 10.6 defers fleet requirements to other BUYPASS documents, so ATL105 neither supports nor rejects the premise. ⚠️<br><br>**Step 4: Action.** premise grounded in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-025038`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened both steps: Card Type 001 (BUYPASS fleet) is in Appendix E 2b, so the rule does not require 020 Credit; which card type this COMDATA fleet card uses is a BUYPASS setup question.<br><br>**Action:** validator: Card Type 020 (Credit)<br><br>**Recorded review:** `5acd626d`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025038** (BR31_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025038.step1.purchase.json`, `TD-TC-025038.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 / 8001 (Card Type 001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened both steps: Card Type 001 (BUYPASS fleet) is in Appendix E 2b, so the rule does not require 020 Credit; which card type this COMDATA fleet card uses is a BUYPASS setup question. ⚠️<br><br>**Step 4: Action.** validator: Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-025038`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the test case and both legs: no single asserted Response Code and no host setup stated; choosing one needs a BUYPASS oracle (precedent C-04).<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `e71c75c0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025038** (BR31_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025038.step1.purchase.json`, `TD-TC-025038.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response → response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the test case and both legs: no single asserted Response Code and no host setup stated; choosing one needs a BUYPASS oracle (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-025181`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-025181.json: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `4de2cac5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025181** (BR31_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025181.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `1129 with Table 005 = 101 (entry mode 10)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-025181.json: entry mode 10 (stored credential) with a 4-digit expiry; no compendium rule states the COF expiry layout (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-025264`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened the three legs: the totals send only an FL bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed.<br><br>**Action:** AO bucket after the completed Authorization Only (to confirm)<br><br>**Recorded review:** `84f601c2`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025264** (BR31_TS7_TC16)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-025264.step1.auth-only.json`, `TD-TC-025264.step2.completion.json`, `TD-TC-025264.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `FL only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the three legs: the totals send only an FL bucket. The rule says the grand total excludes AO but does not settle whether an AO bucket remains after the authorization is completed. ⚠️<br><br>**Step 4: Action.** AO bucket after the completed Authorization Only (to confirm)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-025054 → TD-TC-025054.step1.purchase.json, TD-TC-025054.step2.timeout-reversal.json<br>TC-025092 → TD-TC-025092.step1.purchase.json, TD-TC-025092.step2.reversal.json<br>TC-025094 → TD-TC-025094.step1.purchase.json, TD-TC-025094.step2.timeout-reversal.json<br>TC-025126 → TD-TC-025126.step1.purchase.json, TD-TC-025126.step2.reversal.json<br>TC-025128 → TD-TC-025128.step1.purchase.json, TD-TC-025128.step2.timeout-reversal.json<br>TC-025160 → TD-TC-025160.step1.purchase.json, TD-TC-025160.step2.reversal.json<br>TC-025162 → TD-TC-025162.step1.purchase.json, TD-TC-025162.step2.timeout-reversal.json<br>TC-025194 → TD-TC-025194.step1.purchase.json, TD-TC-025194.step2.reversal.json<br>TC-025196 → TD-TC-025196.step1.purchase.json, TD-TC-025196.step2.timeout-reversal.json<br>TC-025228 → TD-TC-025228.step1.purchase.json, TD-TC-025228.step2.reversal.json<br>TC-025230 → TD-TC-025230.step1.purchase.json, TD-TC-025230.step2.timeout-reversal.json<br>TC-025253 → TD-TC-025253.step1.auth-only.json, TD-TC-025253.step2.cancellation.json<br>TC-025255 → TD-TC-025255.step1.auth-only.json, TD-TC-025255.step2.completion.json<br>TC-025271 → TD-TC-025271.step1.auth-only.json, TD-TC-025271.step2.cancellation.json<br>TC-025273 → TD-TC-025273.step1.auth-only.json, TD-TC-025273.step2.completion.json<br>TC-025289 → TD-TC-025289.step1.auth-only.json, TD-TC-025289.step2.cancellation.json<br>TC-025291 → TD-TC-025291.step1.auth-only.json, TD-TC-025291.step2.completion.json<br>TC-025307 → TD-TC-025307.step1.auth-only.json, TD-TC-025307.step2.cancellation.json<br>TC-025309 → TD-TC-025309.step1.auth-only.json, TD-TC-025309.step2.completion.json<br>TC-025325 → TD-TC-025325.step1.auth-only.json, TD-TC-025325.step2.cancellation.json<br>TC-025327 → TD-TC-025327.step1.auth-only.json, TD-TC-025327.step2.completion.json<br>TC-025342 → TD-TC-025342.step1.auth-only.json, TD-TC-025342.step2.cancellation.json<br>TC-025344 → TD-TC-025344.step1.auth-only.json, TD-TC-025344.step2.completion.json<br>TC-025425 → TD-TC-025425.json<br>TC-025426 → TD-TC-025426.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025054** (BR31_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025054.step1.purchase.json`, `TD-TC-025054.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-025054.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-025052`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened both steps: the reversal deliberately uses a different generated Terminal Identifier as the single broken rule; the part D decision (ba_dev_filter C-07) classes this generated terminal as an environment value, not a test data defect.<br><br>**Conclusion:** second real terminal<br><br>**Recorded review:** `13347584`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/comdata_fleet_fleet/COMDATA_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025052** (BR31_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 COMDATA Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025052.step1.purchase.json`, `TD-TC-025052.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both steps: the reversal deliberately uses a different generated Terminal Identifier as the single broken rule; the part D decision (ba_dev_filter C-07) classes this generated terminal as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal

</td>
</tr>
</tbody>
</table>
