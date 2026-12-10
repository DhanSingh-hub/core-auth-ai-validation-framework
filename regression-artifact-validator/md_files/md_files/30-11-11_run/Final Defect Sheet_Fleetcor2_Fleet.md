# Run Set 30-11-2026: Defect Sheet (Fleetcor2 Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/fleetcor2_fleet/test_cases/test_cases.jsonl>) (378 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data>) (619 files)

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

**Main:** `atl105-full-generated-d9490f426b`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `fleetcor2_fleet:main:20261201-153738-9c1988` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 376

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Fleetcor2_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md>) · easy-read: [Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md>)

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

9 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `fleetcor2_fleet@20261201-153738-9c1988`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-017848 → TD-TC-017848.step1.purchase.json, TD-TC-017848.step2.reversal.json<br>TC-017849 → TD-TC-017849.step1.purchase.json, TD-TC-017849.step2.reversal.json<br>TC-017850 → TD-TC-017850.step1.purchase.json, TD-TC-017850.step2.timeout-reversal.json<br>TC-017851 → TD-TC-017851.step1.purchase.json, TD-TC-017851.step2.timeout-reversal.json<br>TC-017857 → TD-TC-017857.step1.purchase.json, TD-TC-017857.step2.reversal.json<br>TC-017858 → TD-TC-017858.step1.purchase.json, TD-TC-017858.step2.timeout-reversal.json<br>TC-017859 → TD-TC-017859.step1.purchase.json, TD-TC-017859.step2.timeout-reversal.json, TD-TC-017859.step3.timeout-reversal.json<br>TC-017860 → TD-TC-017860.step1.purchase.json, TD-TC-017860.step2.timeout-reversal.json<br>TC-017861 → TD-TC-017861.step1.purchase.json, TD-TC-017861.step2.timeout-reversal.json<br>TC-017862 → TD-TC-017862.step1.purchase.json, TD-TC-017862.step2.timeout-reversal.json<br>TC-017863 → TD-TC-017863.step1.purchase.json, TD-TC-017863.step2.timeout-reversal.json, TD-TC-017863.step3.timeout-reversal.json, TD-TC-017863.step4.timeout-reversal.json<br>TC-017864 → TD-TC-017864.step1.purchase.json, TD-TC-017864.step2.reversal.json, TD-TC-017864.step3.totals.json<br>TC-017881 → TD-TC-017881.step1.purchase.json, TD-TC-017881.step2.reversal.json<br>TC-017882 → TD-TC-017882.step1.purchase.json, TD-TC-017882.step2.reversal.json<br>TC-017883 → TD-TC-017883.step1.purchase.json, TD-TC-017883.step2.timeout-reversal.json<br>TC-017884 → TD-TC-017884.step1.purchase.json, TD-TC-017884.step2.timeout-reversal.json<br>TC-017890 → TD-TC-017890.step1.purchase.json, TD-TC-017890.step2.reversal.json<br>TC-017891 → TD-TC-017891.step1.purchase.json, TD-TC-017891.step2.timeout-reversal.json<br>TC-017892 → TD-TC-017892.step1.purchase.json, TD-TC-017892.step2.timeout-reversal.json, TD-TC-017892.step3.timeout-reversal.json<br>TC-017893 → TD-TC-017893.step1.purchase.json, TD-TC-017893.step2.timeout-reversal.json<br>TC-017894 → TD-TC-017894.step1.purchase.json, TD-TC-017894.step2.timeout-reversal.json<br>TC-017895 → TD-TC-017895.step1.purchase.json, TD-TC-017895.step2.timeout-reversal.json<br>TC-017896 → TD-TC-017896.step1.purchase.json, TD-TC-017896.step2.timeout-reversal.json, TD-TC-017896.step3.timeout-reversal.json, TD-TC-017896.step4.timeout-reversal.json<br>TC-017897 → TD-TC-017897.step1.purchase.json, TD-TC-017897.step2.reversal.json, TD-TC-017897.step3.totals.json<br>TC-017914 → TD-TC-017914.step1.purchase.json, TD-TC-017914.step2.reversal.json<br>TC-017915 → TD-TC-017915.step1.purchase.json, TD-TC-017915.step2.reversal.json<br>TC-017916 → TD-TC-017916.step1.purchase.json, TD-TC-017916.step2.timeout-reversal.json<br>TC-017917 → TD-TC-017917.step1.purchase.json, TD-TC-017917.step2.timeout-reversal.json<br>TC-017921 → TD-TC-017921.step1.purchase.json, TD-TC-017921.step2.reversal.json<br>TC-017922 → TD-TC-017922.step1.purchase.json, TD-TC-017922.step2.timeout-reversal.json<br>TC-017923 → TD-TC-017923.step1.purchase.json, TD-TC-017923.step2.timeout-reversal.json, TD-TC-017923.step3.timeout-reversal.json<br>TC-017924 → TD-TC-017924.step1.purchase.json, TD-TC-017924.step2.timeout-reversal.json<br>TC-017925 → TD-TC-017925.step1.purchase.json, TD-TC-017925.step2.timeout-reversal.json<br>TC-017926 → TD-TC-017926.step1.purchase.json, TD-TC-017926.step2.timeout-reversal.json<br>TC-017927 → TD-TC-017927.step1.purchase.json, TD-TC-017927.step2.timeout-reversal.json, TD-TC-017927.step3.timeout-reversal.json, TD-TC-017927.step4.timeout-reversal.json<br>TC-017928 → TD-TC-017928.step1.purchase.json, TD-TC-017928.step2.reversal.json, TD-TC-017928.step3.totals.json<br>TC-017999 → TD-TC-017999.step1.auth-only.json, TD-TC-017999.step2.completion.json, TD-TC-017999.step3.reversal.json<br>TC-018000 → TD-TC-018000.step1.auth-only.json, TD-TC-018000.step2.completion.json, TD-TC-018000.step3.timeout-reversal.json<br>TC-018012 → TD-TC-018012.step1.auth-only.json, TD-TC-018012.step2.completion.json, TD-TC-018012.step3.reversal.json<br>TC-018013 → TD-TC-018013.step1.auth-only.json, TD-TC-018013.step2.completion.json, TD-TC-018013.step3.timeout-reversal.json<br>TC-018025 → TD-TC-018025.step1.auth-only.json, TD-TC-018025.step2.completion.json, TD-TC-018025.step3.reversal.json<br>TC-018026 → TD-TC-018026.step1.auth-only.json, TD-TC-018026.step2.completion.json, TD-TC-018026.step3.timeout-reversal.json<br>TC-018066 → TD-TC-018066.step1.return.json, TD-TC-018066.step2.void-return.json<br>TC-018067 → TD-TC-018067.step1.return.json, TD-TC-018067.step2.void-return.json<br>TC-018068 → TD-TC-018068.step1.return.json, TD-TC-018068.step2.void-return.json<br>TC-018069 → TD-TC-018069.step1.return.json, TD-TC-018069.step2.void-return.json, TD-TC-018069.step3.void-return.json<br>TC-018070 → TD-TC-018070.step1.return.json, TD-TC-018070.step2.void-return.json, TD-TC-018070.step3.totals.json<br>TC-018075 → TD-TC-018075.step1.return.json, TD-TC-018075.step2.void-return.json<br>TC-018076 → TD-TC-018076.step1.return.json, TD-TC-018076.step2.void-return.json<br>TC-018077 → TD-TC-018077.step1.return.json, TD-TC-018077.step2.void-return.json<br>TC-018078 → TD-TC-018078.step1.return.json, TD-TC-018078.step2.void-return.json, TD-TC-018078.step3.void-return.json<br>TC-018079 → TD-TC-018079.step1.return.json, TD-TC-018079.step2.void-return.json, TD-TC-018079.step3.totals.json<br>TC-018084 → TD-TC-018084.step1.return.json, TD-TC-018084.step2.void-return.json<br>TC-018085 → TD-TC-018085.step1.return.json, TD-TC-018085.step2.void-return.json<br>TC-018086 → TD-TC-018086.step1.return.json, TD-TC-018086.step2.void-return.json<br>TC-018087 → TD-TC-018087.step1.return.json, TD-TC-018087.step2.void-return.json, TD-TC-018087.step3.void-return.json<br>TC-018088 → TD-TC-018088.step1.return.json, TD-TC-018088.step2.void-return.json, TD-TC-018088.step3.totals.json<br>TC-018113 → TD-TC-018113.step1.purchase.json, TD-TC-018113.step2.reversal.json, TD-TC-018113.step3.reversal.json<br>TC-018116 → TD-TC-018116.step1.purchase.json, TD-TC-018116.step2.reversal.json, TD-TC-018116.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0829' (August 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2908'; the file repeats '0829', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (2908)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017848** (BR16_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017848.step1.purchase.json`, `TD-TC-017848.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017848.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568836593405913`**<br>• **Card Discretionary Block Data** = **`0829`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`178481`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017848.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568836593405913`**<br>• **Card Discretionary Block Data** = **`0829`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`Z2KH64`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0829' (August 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2908'; the file repeats '0829', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0829` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2908` - the expiry as YYMM (the original's MMYY `0829` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (2908)<br><br>**Check by hand:** step 2, [TD-TC-017848.step2.reversal.json line 15](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-017848.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-017977 → TD-TC-017977.step1.auth-only.json, TD-TC-017977.step2.completion.json, TD-TC-017977.step3.totals.json<br>TC-017978 → TD-TC-017978.step1.auth-only.json, TD-TC-017978.step2.totals.json<br>TC-017990 → TD-TC-017990.step1.auth-only.json, TD-TC-017990.step2.completion.json, TD-TC-017990.step3.totals.json<br>TC-017991 → TD-TC-017991.step1.auth-only.json, TD-TC-017991.step2.totals.json<br>TC-018003 → TD-TC-018003.step1.auth-only.json, TD-TC-018003.step2.completion.json, TD-TC-018003.step3.totals.json<br>TC-018004 → TD-TC-018004.step1.auth-only.json, TD-TC-018004.step2.totals.json<br>TC-018016 → TD-TC-018016.step1.auth-only.json, TD-TC-018016.step2.completion.json, TD-TC-018016.step3.totals.json<br>TC-018017 → TD-TC-018017.step1.auth-only.json, TD-TC-018017.step2.totals.json<br>TC-018029 → TD-TC-018029.step1.auth-only.json, TD-TC-018029.step2.completion.json, TD-TC-018029.step3.totals.json<br>TC-018030 → TD-TC-018030.step1.auth-only.json, TD-TC-018030.step2.totals.json<br>TC-018041 → TD-TC-018041.step1.auth-only.json, TD-TC-018041.step2.completion.json, TD-TC-018041.step3.totals.json<br>TC-018042 → TD-TC-018042.step1.auth-only.json, TD-TC-018042.step2.totals.json<br>TC-018052 → TD-TC-018052.step1.return.json, TD-TC-018052.step2.void-return.json, TD-TC-018052.step3.totals.json<br>TC-018061 → TD-TC-018061.step1.return.json, TD-TC-018061.step2.void-return.json, TD-TC-018061.step3.totals.json<br>TC-018070 → TD-TC-018070.step1.return.json, TD-TC-018070.step2.void-return.json, TD-TC-018070.step3.totals.json<br>TC-018079 → TD-TC-018079.step1.return.json, TD-TC-018079.step2.void-return.json, TD-TC-018079.step3.totals.json<br>TC-018088 → TD-TC-018088.step1.return.json, TD-TC-018088.step2.void-return.json, TD-TC-018088.step3.totals.json<br>TC-018096 → TD-TC-018096.step1.return.json, TD-TC-018096.step2.void-return.json, TD-TC-018096.step3.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017977** (BR16_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017977.step1.auth-only.json`, `TD-TC-017977.step2.completion.json`, `TD-TC-017977.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017977.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5568308352703441`**<br>• **Card Discretionary Block Data** = **`31041014308309363312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`179771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017977.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568308352703441`**<br>• **Card Discretionary Block Data** = **`3104`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`179771`**<br>• **Approval Number** = **`OHYYLY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-017977.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`DOH1L33R`**<br>• **Software Version** = **`X8DFT10L`**<br>• **Firmware Version** = **`SIQ3MSLC`**<br>• **Sequence Number** = **`179772`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-017977.step3.totals.json line 5](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-017977.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**115 TCs** (Main)<br>TC-017777 → TD-TC-017777.step1.purchase.json, TD-TC-017777.step2.reversal.json<br>TC-017778 → TD-TC-017778.step1.purchase.json, TD-TC-017778.step2.timeout-reversal.json<br>TC-017779 → TD-TC-017779.step1.purchase.json, TD-TC-017779.step2.timeout-reversal.json<br>TC-017787 → TD-TC-017787.step1.purchase.json, TD-TC-017787.step2.timeout-reversal.json, TD-TC-017787.step3.timeout-reversal.json<br>TC-017788 → TD-TC-017788.step1.purchase.json, TD-TC-017788.step2.timeout-reversal.json<br>TC-017799 → TD-TC-017799.json<br>TC-017801 → TD-TC-017801.json<br>TC-017815 → TD-TC-017815.step1.purchase.json, TD-TC-017815.step2.reversal.json<br>TC-017816 → TD-TC-017816.step1.purchase.json, TD-TC-017816.step2.reversal.json<br>TC-017817 → TD-TC-017817.step1.purchase.json, TD-TC-017817.step2.timeout-reversal.json<br>TC-017818 → TD-TC-017818.step1.purchase.json, TD-TC-017818.step2.timeout-reversal.json<br>TC-017826 → TD-TC-017826.step1.purchase.json, TD-TC-017826.step2.timeout-reversal.json, TD-TC-017826.step3.timeout-reversal.json<br>TC-017827 → TD-TC-017827.step1.purchase.json, TD-TC-017827.step2.timeout-reversal.json<br>TC-017848 → TD-TC-017848.step1.purchase.json, TD-TC-017848.step2.reversal.json<br>TC-017849 → TD-TC-017849.step1.purchase.json, TD-TC-017849.step2.reversal.json<br>TC-017850 → TD-TC-017850.step1.purchase.json, TD-TC-017850.step2.timeout-reversal.json<br>TC-017851 → TD-TC-017851.step1.purchase.json, TD-TC-017851.step2.timeout-reversal.json<br>TC-017859 → TD-TC-017859.step1.purchase.json, TD-TC-017859.step2.timeout-reversal.json, TD-TC-017859.step3.timeout-reversal.json<br>TC-017860 → TD-TC-017860.step1.purchase.json, TD-TC-017860.step2.timeout-reversal.json<br>TC-017881 → TD-TC-017881.step1.purchase.json, TD-TC-017881.step2.reversal.json<br>TC-017882 → TD-TC-017882.step1.purchase.json, TD-TC-017882.step2.reversal.json<br>TC-017883 → TD-TC-017883.step1.purchase.json, TD-TC-017883.step2.timeout-reversal.json<br>TC-017884 → TD-TC-017884.step1.purchase.json, TD-TC-017884.step2.timeout-reversal.json<br>TC-017892 → TD-TC-017892.step1.purchase.json, TD-TC-017892.step2.timeout-reversal.json, TD-TC-017892.step3.timeout-reversal.json<br>TC-017893 → TD-TC-017893.step1.purchase.json, TD-TC-017893.step2.timeout-reversal.json<br>TC-017914 → TD-TC-017914.step1.purchase.json, TD-TC-017914.step2.reversal.json<br>TC-017915 → TD-TC-017915.step1.purchase.json, TD-TC-017915.step2.reversal.json<br>TC-017916 → TD-TC-017916.step1.purchase.json, TD-TC-017916.step2.timeout-reversal.json<br>TC-017917 → TD-TC-017917.step1.purchase.json, TD-TC-017917.step2.timeout-reversal.json<br>TC-017923 → TD-TC-017923.step1.purchase.json, TD-TC-017923.step2.timeout-reversal.json, TD-TC-017923.step3.timeout-reversal.json<br>TC-017924 → TD-TC-017924.step1.purchase.json, TD-TC-017924.step2.timeout-reversal.json<br>TC-017947 → TD-TC-017947.step1.purchase.json, TD-TC-017947.step2.reversal.json<br>TC-017948 → TD-TC-017948.step1.purchase.json, TD-TC-017948.step2.reversal.json<br>TC-017949 → TD-TC-017949.step1.purchase.json, TD-TC-017949.step2.timeout-reversal.json<br>TC-017950 → TD-TC-017950.step1.purchase.json, TD-TC-017950.step2.timeout-reversal.json<br>TC-017958 → TD-TC-017958.step1.purchase.json, TD-TC-017958.step2.timeout-reversal.json, TD-TC-017958.step3.timeout-reversal.json<br>TC-017959 → TD-TC-017959.step1.purchase.json, TD-TC-017959.step2.timeout-reversal.json<br>TC-017970 → TD-TC-017970.step1.auth-only.json, TD-TC-017970.step2.completion.json<br>TC-017971 → TD-TC-017971.step1.auth-only.json, TD-TC-017971.step2.completion.json<br>TC-017980 → TD-TC-017980.step1.auth-only.json, TD-TC-017980.step2.completion.json<br>TC-017981 → TD-TC-017981.json<br>TC-017983 → TD-TC-017983.step1.auth-only.json, TD-TC-017983.step2.completion.json<br>TC-017984 → TD-TC-017984.step1.auth-only.json, TD-TC-017984.step2.completion.json<br>TC-017993 → TD-TC-017993.step1.auth-only.json, TD-TC-017993.step2.completion.json<br>TC-017994 → TD-TC-017994.json<br>TC-017996 → TD-TC-017996.step1.auth-only.json, TD-TC-017996.step2.completion.json<br>TC-017997 → TD-TC-017997.step1.auth-only.json, TD-TC-017997.step2.completion.json<br>TC-018006 → TD-TC-018006.step1.auth-only.json, TD-TC-018006.step2.completion.json<br>TC-018007 → TD-TC-018007.json<br>TC-018009 → TD-TC-018009.step1.auth-only.json, TD-TC-018009.step2.completion.json<br>TC-018010 → TD-TC-018010.step1.auth-only.json, TD-TC-018010.step2.completion.json<br>TC-018019 → TD-TC-018019.step1.auth-only.json, TD-TC-018019.step2.completion.json<br>TC-018020 → TD-TC-018020.json<br>TC-018022 → TD-TC-018022.step1.auth-only.json, TD-TC-018022.step2.completion.json<br>TC-018023 → TD-TC-018023.step1.auth-only.json, TD-TC-018023.step2.completion.json<br>TC-018031 → TD-TC-018031.step1.auth-only.json, TD-TC-018031.step2.completion.json<br>TC-018032 → TD-TC-018032.json<br>TC-018034 → TD-TC-018034.step1.auth-only.json, TD-TC-018034.step2.completion.json<br>TC-018035 → TD-TC-018035.step1.auth-only.json, TD-TC-018035.step2.completion.json<br>TC-018044 → TD-TC-018044.step1.auth-only.json, TD-TC-018044.step2.completion.json<br>TC-018045 → TD-TC-018045.json<br>TC-018048 → TD-TC-018048.step1.return.json, TD-TC-018048.step2.void-return.json<br>TC-018049 → TD-TC-018049.step1.return.json, TD-TC-018049.step2.void-return.json<br>TC-018051 → TD-TC-018051.step1.return.json, TD-TC-018051.step2.void-return.json, TD-TC-018051.step3.void-return.json<br>TC-018055 → TD-TC-018055.json<br>TC-018057 → TD-TC-018057.step1.return.json, TD-TC-018057.step2.void-return.json<br>TC-018058 → TD-TC-018058.step1.return.json, TD-TC-018058.step2.void-return.json<br>TC-018060 → TD-TC-018060.step1.return.json, TD-TC-018060.step2.void-return.json, TD-TC-018060.step3.void-return.json<br>TC-018064 → TD-TC-018064.json<br>TC-018066 → TD-TC-018066.step1.return.json, TD-TC-018066.step2.void-return.json<br>TC-018067 → TD-TC-018067.step1.return.json, TD-TC-018067.step2.void-return.json<br>TC-018069 → TD-TC-018069.step1.return.json, TD-TC-018069.step2.void-return.json, TD-TC-018069.step3.void-return.json<br>TC-018073 → TD-TC-018073.json<br>TC-018075 → TD-TC-018075.step1.return.json, TD-TC-018075.step2.void-return.json<br>TC-018076 → TD-TC-018076.step1.return.json, TD-TC-018076.step2.void-return.json<br>TC-018078 → TD-TC-018078.step1.return.json, TD-TC-018078.step2.void-return.json, TD-TC-018078.step3.void-return.json<br>TC-018082 → TD-TC-018082.json<br>TC-018084 → TD-TC-018084.step1.return.json, TD-TC-018084.step2.void-return.json<br>TC-018085 → TD-TC-018085.step1.return.json, TD-TC-018085.step2.void-return.json<br>TC-018087 → TD-TC-018087.step1.return.json, TD-TC-018087.step2.void-return.json, TD-TC-018087.step3.void-return.json<br>TC-018090 → TD-TC-018090.json<br>TC-018092 → TD-TC-018092.step1.return.json, TD-TC-018092.step2.void-return.json<br>TC-018093 → TD-TC-018093.step1.return.json, TD-TC-018093.step2.void-return.json<br>TC-018095 → TD-TC-018095.step1.return.json, TD-TC-018095.step2.void-return.json, TD-TC-018095.step3.void-return.json<br>TC-018099 → TD-TC-018099.json<br>TC-018107 → TD-TC-018107.step1.purchase.json, TD-TC-018107.step2.reversal.json, TD-TC-018107.step3.reversal.json<br>TC-018108 → TD-TC-018108.json<br>TC-018110 → TD-TC-018110.step1.purchase.json, TD-TC-018110.step2.reversal.json, TD-TC-018110.step3.reversal.json<br>TC-018111 → TD-TC-018111.json<br>TC-018113 → TD-TC-018113.step1.purchase.json, TD-TC-018113.step2.reversal.json, TD-TC-018113.step3.reversal.json<br>TC-018114 → TD-TC-018114.json<br>TC-018116 → TD-TC-018116.step1.purchase.json, TD-TC-018116.step2.reversal.json, TD-TC-018116.step3.reversal.json<br>TC-018117 → TD-TC-018117.json<br>TC-018119 → TD-TC-018119.step1.purchase.json, TD-TC-018119.step2.reversal.json, TD-TC-018119.step3.reversal.json<br>TC-018120 → TD-TC-018120.json<br>TC-018123 → TD-TC-018123.json<br>TC-018126 → TD-TC-018126.json<br>TC-018129 → TD-TC-018129.json<br>TC-018132 → TD-TC-018132.json<br>TC-018135 → TD-TC-018135.json<br>TC-018142 → TD-TC-018142.json<br>TC-018143 → TD-TC-018143.json<br>TC-018144 → TD-TC-018144.json<br>TC-018145 → TD-TC-018145.json<br>TC-018146 → TD-TC-018146.json<br>TC-018147 → TD-TC-018147.json<br>TC-018148 → TD-TC-018148.json<br>TC-018149 → TD-TC-018149.json<br>TC-018150 → TD-TC-018150.json<br>TC-018151 → TD-TC-018151.json<br>TC-018152 → TD-TC-018152.json<br>TC-018153 → TD-TC-018153.json<br>TC-018154 → TD-TC-018154.json<br>TC-018157 → TD-TC-018157.json<br>TC-018158 → TD-TC-018158.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-017776.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017777** (BR16_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-017777.step1.purchase.json`, `TD-TC-017777.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017777.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5568204503154008`**<br>• **Card Discretionary Block Data** = **`31031014607016795112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177771`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017777.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568204503154008`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177771`**<br>• **Approval Number** = **`LD9UXO`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-017777.step1.purchase.json line 10](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-017777.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-017914 → TD-TC-017914.step1.purchase.json, TD-TC-017914.step2.reversal.json<br>TC-017915 → TD-TC-017915.step1.purchase.json, TD-TC-017915.step2.reversal.json<br>TC-017916 → TD-TC-017916.step1.purchase.json, TD-TC-017916.step2.timeout-reversal.json<br>TC-017917 → TD-TC-017917.step1.purchase.json, TD-TC-017917.step2.timeout-reversal.json<br>TC-017923 → TD-TC-017923.step1.purchase.json, TD-TC-017923.step2.timeout-reversal.json, TD-TC-017923.step3.timeout-reversal.json<br>TC-017924 → TD-TC-017924.step1.purchase.json, TD-TC-017924.step2.timeout-reversal.json<br>TC-018022 → TD-TC-018022.step1.auth-only.json, TD-TC-018022.step2.completion.json<br>TC-018023 → TD-TC-018023.step1.auth-only.json, TD-TC-018023.step2.completion.json<br>TC-018031 → TD-TC-018031.step1.auth-only.json, TD-TC-018031.step2.completion.json<br>TC-018032 → TD-TC-018032.json<br>TC-018084 → TD-TC-018084.step1.return.json, TD-TC-018084.step2.void-return.json<br>TC-018085 → TD-TC-018085.step1.return.json, TD-TC-018085.step2.void-return.json<br>TC-018087 → TD-TC-018087.step1.return.json, TD-TC-018087.step2.void-return.json, TD-TC-018087.step3.void-return.json<br>TC-018090 → TD-TC-018090.json<br>TC-018158 → TD-TC-018158.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017914** (BR16_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017914.step1.purchase.json`, `TD-TC-017914.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017914.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560970267785751`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`179141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-017914.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560970267785751`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`9KSNDG`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-017914.step1.purchase.json line 58](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-017914.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-018148 → TD-TC-018148.json<br>TC-018154 → TD-TC-018154.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018148** (BR16_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-018148.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5533685368752864`**<br>• **Card Discretionary Block Data** = **`28111019265294661612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181481`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-018148.json line 58](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-018148.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-018158 → TD-TC-018158.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018158** (BR16_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-018158.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533007307768614`**<br>• **Card Discretionary Block Data** = **`1227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181581`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-018158.json line 58](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-018158.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**259 TCs** (Main)<br>TC-017764 → TD-TC-017764.json<br>TC-017765 → TD-TC-017765.json<br>TC-017766 → TD-TC-017766.json<br>TC-017767 → TD-TC-017767.json<br>TC-017768 → TD-TC-017768.json<br>TC-017769 → TD-TC-017769.json<br>TC-017771 → TD-TC-017771.json<br>TC-017772 → TD-TC-017772.json<br>TC-017773 → TD-TC-017773.json<br>TC-017774 → TD-TC-017774.json<br>TC-017780 → TD-TC-017780.json<br>TC-017782 → TD-TC-017782.json<br>TC-017783 → TD-TC-017783.json<br>TC-017784 → TD-TC-017784.json<br>TC-017785 → TD-TC-017785.step1.purchase.json, TD-TC-017785.step2.reversal.json<br>TC-017786 → TD-TC-017786.step1.purchase.json, TD-TC-017786.step2.timeout-reversal.json<br>TC-017789 → TD-TC-017789.step1.purchase.json, TD-TC-017789.step2.timeout-reversal.json<br>TC-017790 → TD-TC-017790.step1.purchase.json, TD-TC-017790.step2.timeout-reversal.json<br>TC-017791 → TD-TC-017791.step1.purchase.json, TD-TC-017791.step2.timeout-reversal.json, TD-TC-017791.step3.timeout-reversal.json, TD-TC-017791.step4.timeout-reversal.json<br>TC-017792 → TD-TC-017792.step1.purchase.json, TD-TC-017792.step2.reversal.json, TD-TC-017792.step3.totals.json<br>TC-017793 → TD-TC-017793.step1.purchase.json, TD-TC-017793.step2.totals.json<br>TC-017794 → TD-TC-017794.json<br>TC-017795 → TD-TC-017795.json<br>TC-017797 → TD-TC-017797.json<br>TC-017798 → TD-TC-017798.json<br>TC-017800 → TD-TC-017800.json<br>TC-017802 → TD-TC-017802.json<br>TC-017803 → TD-TC-017803.json<br>TC-017804 → TD-TC-017804.json<br>TC-017805 → TD-TC-017805.json<br>TC-017806 → TD-TC-017806.json<br>TC-017807 → TD-TC-017807.json<br>TC-017808 → TD-TC-017808.json<br>TC-017810 → TD-TC-017810.json<br>TC-017811 → TD-TC-017811.json<br>TC-017812 → TD-TC-017812.json<br>TC-017813 → TD-TC-017813.json<br>TC-017819 → TD-TC-017819.json<br>TC-017821 → TD-TC-017821.json<br>TC-017822 → TD-TC-017822.json<br>TC-017823 → TD-TC-017823.json<br>TC-017824 → TD-TC-017824.step1.purchase.json, TD-TC-017824.step2.reversal.json<br>TC-017825 → TD-TC-017825.step1.purchase.json, TD-TC-017825.step2.timeout-reversal.json<br>TC-017828 → TD-TC-017828.step1.purchase.json, TD-TC-017828.step2.timeout-reversal.json<br>TC-017829 → TD-TC-017829.step1.purchase.json, TD-TC-017829.step2.timeout-reversal.json<br>TC-017830 → TD-TC-017830.step1.purchase.json, TD-TC-017830.step2.timeout-reversal.json, TD-TC-017830.step3.timeout-reversal.json, TD-TC-017830.step4.timeout-reversal.json<br>TC-017831 → TD-TC-017831.step1.purchase.json, TD-TC-017831.step2.reversal.json, TD-TC-017831.step3.totals.json<br>TC-017832 → TD-TC-017832.step1.purchase.json, TD-TC-017832.step2.totals.json<br>TC-017833 → TD-TC-017833.json<br>TC-017834 → TD-TC-017834.json<br>TC-017836 → TD-TC-017836.json<br>TC-017837 → TD-TC-017837.json<br>TC-017838 → TD-TC-017838.json<br>TC-017839 → TD-TC-017839.json<br>TC-017840 → TD-TC-017840.json<br>TC-017841 → TD-TC-017841.json<br>TC-017843 → TD-TC-017843.json<br>TC-017844 → TD-TC-017844.json<br>TC-017845 → TD-TC-017845.json<br>TC-017846 → TD-TC-017846.json<br>TC-017852 → TD-TC-017852.json<br>TC-017854 → TD-TC-017854.json<br>TC-017855 → TD-TC-017855.json<br>TC-017856 → TD-TC-017856.json<br>TC-017857 → TD-TC-017857.step1.purchase.json, TD-TC-017857.step2.reversal.json<br>TC-017858 → TD-TC-017858.step1.purchase.json, TD-TC-017858.step2.timeout-reversal.json<br>TC-017861 → TD-TC-017861.step1.purchase.json, TD-TC-017861.step2.timeout-reversal.json<br>TC-017862 → TD-TC-017862.step1.purchase.json, TD-TC-017862.step2.timeout-reversal.json<br>TC-017863 → TD-TC-017863.step1.purchase.json, TD-TC-017863.step2.timeout-reversal.json, TD-TC-017863.step3.timeout-reversal.json, TD-TC-017863.step4.timeout-reversal.json<br>TC-017864 → TD-TC-017864.step1.purchase.json, TD-TC-017864.step2.reversal.json, TD-TC-017864.step3.totals.json<br>TC-017865 → TD-TC-017865.step1.purchase.json, TD-TC-017865.step2.totals.json<br>TC-017866 → TD-TC-017866.json<br>TC-017867 → TD-TC-017867.json<br>TC-017869 → TD-TC-017869.json<br>TC-017870 → TD-TC-017870.json<br>TC-017871 → TD-TC-017871.json<br>TC-017872 → TD-TC-017872.json<br>TC-017873 → TD-TC-017873.json<br>TC-017874 → TD-TC-017874.json<br>TC-017876 → TD-TC-017876.json<br>TC-017877 → TD-TC-017877.json<br>TC-017878 → TD-TC-017878.json<br>TC-017879 → TD-TC-017879.json<br>TC-017885 → TD-TC-017885.json<br>TC-017887 → TD-TC-017887.json<br>TC-017888 → TD-TC-017888.json<br>TC-017889 → TD-TC-017889.json<br>TC-017890 → TD-TC-017890.step1.purchase.json, TD-TC-017890.step2.reversal.json<br>TC-017891 → TD-TC-017891.step1.purchase.json, TD-TC-017891.step2.timeout-reversal.json<br>TC-017894 → TD-TC-017894.step1.purchase.json, TD-TC-017894.step2.timeout-reversal.json<br>TC-017895 → TD-TC-017895.step1.purchase.json, TD-TC-017895.step2.timeout-reversal.json<br>TC-017896 → TD-TC-017896.step1.purchase.json, TD-TC-017896.step2.timeout-reversal.json, TD-TC-017896.step3.timeout-reversal.json, TD-TC-017896.step4.timeout-reversal.json<br>TC-017897 → TD-TC-017897.step1.purchase.json, TD-TC-017897.step2.reversal.json, TD-TC-017897.step3.totals.json<br>TC-017898 → TD-TC-017898.step1.purchase.json, TD-TC-017898.step2.totals.json<br>TC-017899 → TD-TC-017899.json<br>TC-017900 → TD-TC-017900.json<br>TC-017902 → TD-TC-017902.json<br>TC-017903 → TD-TC-017903.json<br>TC-017904 → TD-TC-017904.json<br>TC-017905 → TD-TC-017905.json<br>TC-017906 → TD-TC-017906.json<br>TC-017907 → TD-TC-017907.json<br>TC-017909 → TD-TC-017909.json<br>TC-017910 → TD-TC-017910.json<br>TC-017911 → TD-TC-017911.json<br>TC-017912 → TD-TC-017912.json<br>TC-017918 → TD-TC-017918.json<br>TC-017919 → TD-TC-017919.json<br>TC-017920 → TD-TC-017920.json<br>TC-017921 → TD-TC-017921.step1.purchase.json, TD-TC-017921.step2.reversal.json<br>TC-017922 → TD-TC-017922.step1.purchase.json, TD-TC-017922.step2.timeout-reversal.json<br>TC-017925 → TD-TC-017925.step1.purchase.json, TD-TC-017925.step2.timeout-reversal.json<br>TC-017926 → TD-TC-017926.step1.purchase.json, TD-TC-017926.step2.timeout-reversal.json<br>TC-017927 → TD-TC-017927.step1.purchase.json, TD-TC-017927.step2.timeout-reversal.json, TD-TC-017927.step3.timeout-reversal.json, TD-TC-017927.step4.timeout-reversal.json<br>TC-017928 → TD-TC-017928.step1.purchase.json, TD-TC-017928.step2.reversal.json, TD-TC-017928.step3.totals.json<br>TC-017929 → TD-TC-017929.step1.purchase.json, TD-TC-017929.step2.totals.json<br>TC-017930 → TD-TC-017930.json<br>TC-017931 → TD-TC-017931.json<br>TC-017934 → TD-TC-017934.json<br>TC-017935 → TD-TC-017935.json<br>TC-017936 → TD-TC-017936.json<br>TC-017937 → TD-TC-017937.json<br>TC-017938 → TD-TC-017938.json<br>TC-017939 → TD-TC-017939.json<br>TC-017940 → TD-TC-017940.json<br>TC-017942 → TD-TC-017942.json<br>TC-017943 → TD-TC-017943.json<br>TC-017944 → TD-TC-017944.json<br>TC-017945 → TD-TC-017945.json<br>TC-017951 → TD-TC-017951.json<br>TC-017953 → TD-TC-017953.json<br>TC-017954 → TD-TC-017954.json<br>TC-017955 → TD-TC-017955.json<br>TC-017956 → TD-TC-017956.step1.purchase.json, TD-TC-017956.step2.reversal.json<br>TC-017957 → TD-TC-017957.step1.purchase.json, TD-TC-017957.step2.timeout-reversal.json<br>TC-017960 → TD-TC-017960.step1.purchase.json, TD-TC-017960.step2.timeout-reversal.json<br>TC-017961 → TD-TC-017961.step1.purchase.json, TD-TC-017961.step2.timeout-reversal.json<br>TC-017962 → TD-TC-017962.step1.purchase.json, TD-TC-017962.step2.timeout-reversal.json, TD-TC-017962.step3.timeout-reversal.json, TD-TC-017962.step4.timeout-reversal.json<br>TC-017963 → TD-TC-017963.step1.purchase.json, TD-TC-017963.step2.reversal.json, TD-TC-017963.step3.totals.json<br>TC-017964 → TD-TC-017964.step1.purchase.json, TD-TC-017964.step2.totals.json<br>TC-017965 → TD-TC-017965.json<br>TC-017966 → TD-TC-017966.json<br>TC-017968 → TD-TC-017968.step1.auth-only.json, TD-TC-017968.step2.completion.json<br>TC-017969 → TD-TC-017969.json<br>TC-017972 → TD-TC-017972.step1.auth-only.json, TD-TC-017972.step2.completion.json<br>TC-017973 → TD-TC-017973.step1.auth-only.json, TD-TC-017973.step2.completion.json, TD-TC-017973.step3.reversal.json<br>TC-017974 → TD-TC-017974.step1.auth-only.json, TD-TC-017974.step2.completion.json, TD-TC-017974.step3.timeout-reversal.json<br>TC-017975 → TD-TC-017975.step1.auth-only.json, TD-TC-017975.step2.completion.json<br>TC-017976 → TD-TC-017976.step1.auth-only.json, TD-TC-017976.step2.completion.json<br>TC-017977 → TD-TC-017977.step1.auth-only.json, TD-TC-017977.step2.completion.json, TD-TC-017977.step3.totals.json<br>TC-017978 → TD-TC-017978.step1.auth-only.json, TD-TC-017978.step2.totals.json<br>TC-017982 → TD-TC-017982.json<br>TC-017985 → TD-TC-017985.step1.auth-only.json, TD-TC-017985.step2.completion.json<br>TC-017986 → TD-TC-017986.step1.auth-only.json, TD-TC-017986.step2.completion.json, TD-TC-017986.step3.reversal.json<br>TC-017987 → TD-TC-017987.step1.auth-only.json, TD-TC-017987.step2.completion.json, TD-TC-017987.step3.timeout-reversal.json<br>TC-017988 → TD-TC-017988.step1.auth-only.json, TD-TC-017988.step2.completion.json<br>TC-017989 → TD-TC-017989.step1.auth-only.json, TD-TC-017989.step2.completion.json<br>TC-017990 → TD-TC-017990.step1.auth-only.json, TD-TC-017990.step2.completion.json, TD-TC-017990.step3.totals.json<br>TC-017991 → TD-TC-017991.step1.auth-only.json, TD-TC-017991.step2.totals.json<br>TC-017995 → TD-TC-017995.json<br>TC-017998 → TD-TC-017998.step1.auth-only.json, TD-TC-017998.step2.completion.json<br>TC-017999 → TD-TC-017999.step1.auth-only.json, TD-TC-017999.step2.completion.json, TD-TC-017999.step3.reversal.json<br>TC-018000 → TD-TC-018000.step1.auth-only.json, TD-TC-018000.step2.completion.json, TD-TC-018000.step3.timeout-reversal.json<br>TC-018001 → TD-TC-018001.step1.auth-only.json, TD-TC-018001.step2.completion.json<br>TC-018002 → TD-TC-018002.step1.auth-only.json, TD-TC-018002.step2.completion.json<br>TC-018003 → TD-TC-018003.step1.auth-only.json, TD-TC-018003.step2.completion.json, TD-TC-018003.step3.totals.json<br>TC-018004 → TD-TC-018004.step1.auth-only.json, TD-TC-018004.step2.totals.json<br>TC-018008 → TD-TC-018008.json<br>TC-018011 → TD-TC-018011.step1.auth-only.json, TD-TC-018011.step2.completion.json<br>TC-018012 → TD-TC-018012.step1.auth-only.json, TD-TC-018012.step2.completion.json, TD-TC-018012.step3.reversal.json<br>TC-018013 → TD-TC-018013.step1.auth-only.json, TD-TC-018013.step2.completion.json, TD-TC-018013.step3.timeout-reversal.json<br>TC-018014 → TD-TC-018014.step1.auth-only.json, TD-TC-018014.step2.completion.json<br>TC-018015 → TD-TC-018015.step1.auth-only.json, TD-TC-018015.step2.completion.json<br>TC-018016 → TD-TC-018016.step1.auth-only.json, TD-TC-018016.step2.completion.json, TD-TC-018016.step3.totals.json<br>TC-018017 → TD-TC-018017.step1.auth-only.json, TD-TC-018017.step2.totals.json<br>TC-018021 → TD-TC-018021.json<br>TC-018024 → TD-TC-018024.step1.auth-only.json, TD-TC-018024.step2.completion.json<br>TC-018025 → TD-TC-018025.step1.auth-only.json, TD-TC-018025.step2.completion.json, TD-TC-018025.step3.reversal.json<br>TC-018026 → TD-TC-018026.step1.auth-only.json, TD-TC-018026.step2.completion.json, TD-TC-018026.step3.timeout-reversal.json<br>TC-018027 → TD-TC-018027.step1.auth-only.json, TD-TC-018027.step2.completion.json<br>TC-018028 → TD-TC-018028.step1.auth-only.json, TD-TC-018028.step2.completion.json<br>TC-018029 → TD-TC-018029.step1.auth-only.json, TD-TC-018029.step2.completion.json, TD-TC-018029.step3.totals.json<br>TC-018030 → TD-TC-018030.step1.auth-only.json, TD-TC-018030.step2.totals.json<br>TC-018033 → TD-TC-018033.json<br>TC-018036 → TD-TC-018036.step1.auth-only.json, TD-TC-018036.step2.completion.json<br>TC-018037 → TD-TC-018037.step1.auth-only.json, TD-TC-018037.step2.completion.json, TD-TC-018037.step3.reversal.json<br>TC-018038 → TD-TC-018038.step1.auth-only.json, TD-TC-018038.step2.completion.json, TD-TC-018038.step3.timeout-reversal.json<br>TC-018039 → TD-TC-018039.step1.auth-only.json, TD-TC-018039.step2.completion.json<br>TC-018040 → TD-TC-018040.step1.auth-only.json, TD-TC-018040.step2.completion.json<br>TC-018041 → TD-TC-018041.step1.auth-only.json, TD-TC-018041.step2.completion.json, TD-TC-018041.step3.totals.json<br>TC-018042 → TD-TC-018042.step1.auth-only.json, TD-TC-018042.step2.totals.json<br>TC-018046 → TD-TC-018046.step1.return.json, TD-TC-018046.step2.void-return.json<br>TC-018047 → TD-TC-018047.json<br>TC-018050 → TD-TC-018050.step1.return.json, TD-TC-018050.step2.void-return.json<br>TC-018052 → TD-TC-018052.step1.return.json, TD-TC-018052.step2.void-return.json, TD-TC-018052.step3.totals.json<br>TC-018053 → TD-TC-018053.step1.return.json, TD-TC-018053.step2.totals.json<br>TC-018056 → TD-TC-018056.json<br>TC-018059 → TD-TC-018059.step1.return.json, TD-TC-018059.step2.void-return.json<br>TC-018061 → TD-TC-018061.step1.return.json, TD-TC-018061.step2.void-return.json, TD-TC-018061.step3.totals.json<br>TC-018062 → TD-TC-018062.step1.return.json, TD-TC-018062.step2.totals.json<br>TC-018065 → TD-TC-018065.json<br>TC-018068 → TD-TC-018068.step1.return.json, TD-TC-018068.step2.void-return.json<br>TC-018070 → TD-TC-018070.step1.return.json, TD-TC-018070.step2.void-return.json, TD-TC-018070.step3.totals.json<br>TC-018071 → TD-TC-018071.step1.return.json, TD-TC-018071.step2.totals.json<br>TC-018074 → TD-TC-018074.json<br>TC-018077 → TD-TC-018077.step1.return.json, TD-TC-018077.step2.void-return.json<br>TC-018079 → TD-TC-018079.step1.return.json, TD-TC-018079.step2.void-return.json, TD-TC-018079.step3.totals.json<br>TC-018080 → TD-TC-018080.step1.return.json, TD-TC-018080.step2.totals.json<br>TC-018083 → TD-TC-018083.json<br>TC-018086 → TD-TC-018086.step1.return.json, TD-TC-018086.step2.void-return.json<br>TC-018088 → TD-TC-018088.step1.return.json, TD-TC-018088.step2.void-return.json, TD-TC-018088.step3.totals.json<br>TC-018089 → TD-TC-018089.step1.return.json, TD-TC-018089.step2.totals.json<br>TC-018091 → TD-TC-018091.json<br>TC-018094 → TD-TC-018094.step1.return.json, TD-TC-018094.step2.void-return.json<br>TC-018096 → TD-TC-018096.step1.return.json, TD-TC-018096.step2.void-return.json, TD-TC-018096.step3.totals.json<br>TC-018097 → TD-TC-018097.step1.return.json, TD-TC-018097.step2.totals.json<br>TC-018100 → TD-TC-018100.json<br>TC-018101 → TD-TC-018101.json<br>TC-018102 → TD-TC-018102.json<br>TC-018103 → TD-TC-018103.json<br>TC-018104 → TD-TC-018104.json<br>TC-018105 → TD-TC-018105.json<br>TC-018109 → TD-TC-018109.json<br>TC-018112 → TD-TC-018112.json<br>TC-018115 → TD-TC-018115.json<br>TC-018118 → TD-TC-018118.json<br>TC-018121 → TD-TC-018121.json<br>TC-018122 → TD-TC-018122.json<br>TC-018124 → TD-TC-018124.json<br>TC-018125 → TD-TC-018125.json<br>TC-018127 → TD-TC-018127.json<br>TC-018128 → TD-TC-018128.json<br>TC-018130 → TD-TC-018130.json<br>TC-018131 → TD-TC-018131.json<br>TC-018133 → TD-TC-018133.json<br>TC-018134 → TD-TC-018134.json<br>TC-018136 → TD-TC-018136.json<br>TC-018137 → TD-TC-018137.json<br>TC-018138 → TD-TC-018138.json<br>TC-018139 → TD-TC-018139.json<br>TC-018140 → TD-TC-018140.json<br>TC-018159 → TD-TC-018159.json<br>TC-018160 → TD-TC-018160.json<br>TC-018161 → TD-TC-018161.json<br>TC-018162 → TD-TC-018162.json<br>TC-018163 → TD-TC-018163.json<br>TC-018164 → TD-TC-018164.json<br>TC-018165 → TD-TC-018165.json<br>TC-018166 → TD-TC-018166.json<br>TC-018167 → TD-TC-018167.json<br>TC-018168 → TD-TC-018168.json<br>TC-018169 → TD-TC-018169.json<br>TC-018170 → TD-TC-018170.json<br>TC-018171 → TD-TC-018171.json<br>TC-018172 → TD-TC-018172.json<br>TC-018173 → TD-TC-018173.json<br>TC-018174 → TD-TC-018174.json<br>TC-018175 → TD-TC-018175.json<br>TC-018176 → TD-TC-018176.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-017763.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017764** (BR16_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017764.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5560924122873021`**<br>• **Card Discretionary Block Data** = **`30071014091158853112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177641`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-017764.json line 10](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-017764.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-017902 → TD-TC-017902.json<br>TC-017903 → TD-TC-017903.json<br>TC-017904 → TD-TC-017904.json<br>TC-017905 → TD-TC-017905.json<br>TC-017906 → TD-TC-017906.json<br>TC-017907 → TD-TC-017907.json<br>TC-017909 → TD-TC-017909.json<br>TC-017910 → TD-TC-017910.json<br>TC-017911 → TD-TC-017911.json<br>TC-017912 → TD-TC-017912.json<br>TC-017918 → TD-TC-017918.json<br>TC-017919 → TD-TC-017919.json<br>TC-017920 → TD-TC-017920.json<br>TC-017921 → TD-TC-017921.step1.purchase.json, TD-TC-017921.step2.reversal.json<br>TC-017922 → TD-TC-017922.step1.purchase.json, TD-TC-017922.step2.timeout-reversal.json<br>TC-017925 → TD-TC-017925.step1.purchase.json, TD-TC-017925.step2.timeout-reversal.json<br>TC-017926 → TD-TC-017926.step1.purchase.json, TD-TC-017926.step2.timeout-reversal.json<br>TC-017927 → TD-TC-017927.step1.purchase.json, TD-TC-017927.step2.timeout-reversal.json, TD-TC-017927.step3.timeout-reversal.json, TD-TC-017927.step4.timeout-reversal.json<br>TC-017928 → TD-TC-017928.step1.purchase.json, TD-TC-017928.step2.reversal.json, TD-TC-017928.step3.totals.json<br>TC-017929 → TD-TC-017929.step1.purchase.json, TD-TC-017929.step2.totals.json<br>TC-017930 → TD-TC-017930.json<br>TC-017931 → TD-TC-017931.json<br>TC-017934 → TD-TC-017934.json<br>TC-018021 → TD-TC-018021.json<br>TC-018024 → TD-TC-018024.step1.auth-only.json, TD-TC-018024.step2.completion.json<br>TC-018025 → TD-TC-018025.step1.auth-only.json, TD-TC-018025.step2.completion.json, TD-TC-018025.step3.reversal.json<br>TC-018026 → TD-TC-018026.step1.auth-only.json, TD-TC-018026.step2.completion.json, TD-TC-018026.step3.timeout-reversal.json<br>TC-018027 → TD-TC-018027.step1.auth-only.json, TD-TC-018027.step2.completion.json<br>TC-018028 → TD-TC-018028.step1.auth-only.json, TD-TC-018028.step2.completion.json<br>TC-018029 → TD-TC-018029.step1.auth-only.json, TD-TC-018029.step2.completion.json, TD-TC-018029.step3.totals.json<br>TC-018030 → TD-TC-018030.step1.auth-only.json, TD-TC-018030.step2.totals.json<br>TC-018083 → TD-TC-018083.json<br>TC-018086 → TD-TC-018086.step1.return.json, TD-TC-018086.step2.void-return.json<br>TC-018088 → TD-TC-018088.step1.return.json, TD-TC-018088.step2.void-return.json, TD-TC-018088.step3.totals.json<br>TC-018089 → TD-TC-018089.step1.return.json, TD-TC-018089.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017902** (BR16_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017902.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568728476420400`**<br>• **Card Discretionary Block Data** = **`0428`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`179021`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-017902.json line 58](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-017902.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-017793 → TD-TC-017793.step1.purchase.json, TD-TC-017793.step2.totals.json<br>TC-017832 → TD-TC-017832.step1.purchase.json, TD-TC-017832.step2.totals.json<br>TC-017865 → TD-TC-017865.step1.purchase.json, TD-TC-017865.step2.totals.json<br>TC-017898 → TD-TC-017898.step1.purchase.json, TD-TC-017898.step2.totals.json<br>TC-017929 → TD-TC-017929.step1.purchase.json, TD-TC-017929.step2.totals.json<br>TC-017964 → TD-TC-017964.step1.purchase.json, TD-TC-017964.step2.totals.json<br>TC-017977 → TD-TC-017977.step1.auth-only.json, TD-TC-017977.step2.completion.json, TD-TC-017977.step3.totals.json<br>TC-017978 → TD-TC-017978.step1.auth-only.json, TD-TC-017978.step2.totals.json<br>TC-017990 → TD-TC-017990.step1.auth-only.json, TD-TC-017990.step2.completion.json, TD-TC-017990.step3.totals.json<br>TC-017991 → TD-TC-017991.step1.auth-only.json, TD-TC-017991.step2.totals.json<br>TC-018003 → TD-TC-018003.step1.auth-only.json, TD-TC-018003.step2.completion.json, TD-TC-018003.step3.totals.json<br>TC-018004 → TD-TC-018004.step1.auth-only.json, TD-TC-018004.step2.totals.json<br>TC-018016 → TD-TC-018016.step1.auth-only.json, TD-TC-018016.step2.completion.json, TD-TC-018016.step3.totals.json<br>TC-018017 → TD-TC-018017.step1.auth-only.json, TD-TC-018017.step2.totals.json<br>TC-018029 → TD-TC-018029.step1.auth-only.json, TD-TC-018029.step2.completion.json, TD-TC-018029.step3.totals.json<br>TC-018030 → TD-TC-018030.step1.auth-only.json, TD-TC-018030.step2.totals.json<br>TC-018041 → TD-TC-018041.step1.auth-only.json, TD-TC-018041.step2.completion.json, TD-TC-018041.step3.totals.json<br>TC-018042 → TD-TC-018042.step1.auth-only.json, TD-TC-018042.step2.totals.json<br>TC-018052 → TD-TC-018052.step1.return.json, TD-TC-018052.step2.void-return.json, TD-TC-018052.step3.totals.json<br>TC-018053 → TD-TC-018053.step1.return.json, TD-TC-018053.step2.totals.json<br>TC-018061 → TD-TC-018061.step1.return.json, TD-TC-018061.step2.void-return.json, TD-TC-018061.step3.totals.json<br>TC-018062 → TD-TC-018062.step1.return.json, TD-TC-018062.step2.totals.json<br>TC-018070 → TD-TC-018070.step1.return.json, TD-TC-018070.step2.void-return.json, TD-TC-018070.step3.totals.json<br>TC-018071 → TD-TC-018071.step1.return.json, TD-TC-018071.step2.totals.json<br>TC-018079 → TD-TC-018079.step1.return.json, TD-TC-018079.step2.void-return.json, TD-TC-018079.step3.totals.json<br>TC-018080 → TD-TC-018080.step1.return.json, TD-TC-018080.step2.totals.json<br>TC-018088 → TD-TC-018088.step1.return.json, TD-TC-018088.step2.void-return.json, TD-TC-018088.step3.totals.json<br>TC-018089 → TD-TC-018089.step1.return.json, TD-TC-018089.step2.totals.json<br>TC-018096 → TD-TC-018096.step1.return.json, TD-TC-018096.step2.void-return.json, TD-TC-018096.step3.totals.json<br>TC-018097 → TD-TC-018097.step1.return.json, TD-TC-018097.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017793** (BR16_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-017793.step1.purchase.json`, `TD-TC-017793.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017793.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568364162978509`**<br>• **Card Discretionary Block Data** = **`29021018323637007512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177931`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017793.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`2YU1GRLV`**<br>• **Software Version** = **`9ETONDGF`**<br>• **Firmware Version** = **`TLBWWHUI`**<br>• **Sequence Number** = **`177932`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-017793.step2.totals.json line 20](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-017793.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-017800 → TD-TC-017800.json<br>TC-018162 → TD-TC-018162.json<br>TC-018171 → TD-TC-018171.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017800** (BR16_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-017800.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5533174473651832`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`178001`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-017800.json line 23](<../../../../30_11_11_full_run/fleetcor2_fleet/test_data/TD-TC-017800.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-018142 → TD-TC-018142.json<br>TC-018158 → TD-TC-018158.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-017799.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018142** (BR16_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-018142.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562653209898027`**<br>• **Card Discretionary Block Data** = **`27011019572646673112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`181421`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 344](<../../../../30_11_11_full_run/fleetcor2_fleet/test_cases/test_cases.jsonl#L344>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**113 TCs** (Main)<br>TC-017785 → TD-TC-017785.step1.purchase.json, TD-TC-017785.step2.reversal.json<br>TC-017786 → TD-TC-017786.step1.purchase.json, TD-TC-017786.step2.timeout-reversal.json<br>TC-017787 → TD-TC-017787.step1.purchase.json, TD-TC-017787.step2.timeout-reversal.json, TD-TC-017787.step3.timeout-reversal.json<br>TC-017789 → TD-TC-017789.step1.purchase.json, TD-TC-017789.step2.timeout-reversal.json<br>TC-017790 → TD-TC-017790.step1.purchase.json, TD-TC-017790.step2.timeout-reversal.json<br>TC-017791 → TD-TC-017791.step1.purchase.json, TD-TC-017791.step2.timeout-reversal.json, TD-TC-017791.step3.timeout-reversal.json, TD-TC-017791.step4.timeout-reversal.json<br>TC-017792 → TD-TC-017792.step1.purchase.json, TD-TC-017792.step2.reversal.json, TD-TC-017792.step3.totals.json<br>TC-017800 → TD-TC-017800.json<br>TC-017802 → TD-TC-017802.json<br>TC-017824 → TD-TC-017824.step1.purchase.json, TD-TC-017824.step2.reversal.json<br>TC-017825 → TD-TC-017825.step1.purchase.json, TD-TC-017825.step2.timeout-reversal.json<br>TC-017826 → TD-TC-017826.step1.purchase.json, TD-TC-017826.step2.timeout-reversal.json, TD-TC-017826.step3.timeout-reversal.json<br>TC-017828 → TD-TC-017828.step1.purchase.json, TD-TC-017828.step2.timeout-reversal.json<br>TC-017829 → TD-TC-017829.step1.purchase.json, TD-TC-017829.step2.timeout-reversal.json<br>TC-017830 → TD-TC-017830.step1.purchase.json, TD-TC-017830.step2.timeout-reversal.json, TD-TC-017830.step3.timeout-reversal.json, TD-TC-017830.step4.timeout-reversal.json<br>TC-017831 → TD-TC-017831.step1.purchase.json, TD-TC-017831.step2.reversal.json, TD-TC-017831.step3.totals.json<br>TC-017857 → TD-TC-017857.step1.purchase.json, TD-TC-017857.step2.reversal.json<br>TC-017858 → TD-TC-017858.step1.purchase.json, TD-TC-017858.step2.timeout-reversal.json<br>TC-017859 → TD-TC-017859.step1.purchase.json, TD-TC-017859.step2.timeout-reversal.json, TD-TC-017859.step3.timeout-reversal.json<br>TC-017861 → TD-TC-017861.step1.purchase.json, TD-TC-017861.step2.timeout-reversal.json<br>TC-017862 → TD-TC-017862.step1.purchase.json, TD-TC-017862.step2.timeout-reversal.json<br>TC-017863 → TD-TC-017863.step1.purchase.json, TD-TC-017863.step2.timeout-reversal.json, TD-TC-017863.step3.timeout-reversal.json, TD-TC-017863.step4.timeout-reversal.json<br>TC-017864 → TD-TC-017864.step1.purchase.json, TD-TC-017864.step2.reversal.json, TD-TC-017864.step3.totals.json<br>TC-017890 → TD-TC-017890.step1.purchase.json, TD-TC-017890.step2.reversal.json<br>TC-017891 → TD-TC-017891.step1.purchase.json, TD-TC-017891.step2.timeout-reversal.json<br>TC-017892 → TD-TC-017892.step1.purchase.json, TD-TC-017892.step2.timeout-reversal.json, TD-TC-017892.step3.timeout-reversal.json<br>TC-017894 → TD-TC-017894.step1.purchase.json, TD-TC-017894.step2.timeout-reversal.json<br>TC-017895 → TD-TC-017895.step1.purchase.json, TD-TC-017895.step2.timeout-reversal.json<br>TC-017896 → TD-TC-017896.step1.purchase.json, TD-TC-017896.step2.timeout-reversal.json, TD-TC-017896.step3.timeout-reversal.json, TD-TC-017896.step4.timeout-reversal.json<br>TC-017897 → TD-TC-017897.step1.purchase.json, TD-TC-017897.step2.reversal.json, TD-TC-017897.step3.totals.json<br>TC-017921 → TD-TC-017921.step1.purchase.json, TD-TC-017921.step2.reversal.json<br>TC-017922 → TD-TC-017922.step1.purchase.json, TD-TC-017922.step2.timeout-reversal.json<br>TC-017923 → TD-TC-017923.step1.purchase.json, TD-TC-017923.step2.timeout-reversal.json, TD-TC-017923.step3.timeout-reversal.json<br>TC-017925 → TD-TC-017925.step1.purchase.json, TD-TC-017925.step2.timeout-reversal.json<br>TC-017926 → TD-TC-017926.step1.purchase.json, TD-TC-017926.step2.timeout-reversal.json<br>TC-017927 → TD-TC-017927.step1.purchase.json, TD-TC-017927.step2.timeout-reversal.json, TD-TC-017927.step3.timeout-reversal.json, TD-TC-017927.step4.timeout-reversal.json<br>TC-017928 → TD-TC-017928.step1.purchase.json, TD-TC-017928.step2.reversal.json, TD-TC-017928.step3.totals.json<br>TC-017956 → TD-TC-017956.step1.purchase.json, TD-TC-017956.step2.reversal.json<br>TC-017957 → TD-TC-017957.step1.purchase.json, TD-TC-017957.step2.timeout-reversal.json<br>TC-017958 → TD-TC-017958.step1.purchase.json, TD-TC-017958.step2.timeout-reversal.json, TD-TC-017958.step3.timeout-reversal.json<br>TC-017960 → TD-TC-017960.step1.purchase.json, TD-TC-017960.step2.timeout-reversal.json<br>TC-017961 → TD-TC-017961.step1.purchase.json, TD-TC-017961.step2.timeout-reversal.json<br>TC-017962 → TD-TC-017962.step1.purchase.json, TD-TC-017962.step2.timeout-reversal.json, TD-TC-017962.step3.timeout-reversal.json, TD-TC-017962.step4.timeout-reversal.json<br>TC-017963 → TD-TC-017963.step1.purchase.json, TD-TC-017963.step2.reversal.json, TD-TC-017963.step3.totals.json<br>TC-017973 → TD-TC-017973.step1.auth-only.json, TD-TC-017973.step2.completion.json, TD-TC-017973.step3.reversal.json<br>TC-017974 → TD-TC-017974.step1.auth-only.json, TD-TC-017974.step2.completion.json, TD-TC-017974.step3.timeout-reversal.json<br>TC-017986 → TD-TC-017986.step1.auth-only.json, TD-TC-017986.step2.completion.json, TD-TC-017986.step3.reversal.json<br>TC-017987 → TD-TC-017987.step1.auth-only.json, TD-TC-017987.step2.completion.json, TD-TC-017987.step3.timeout-reversal.json<br>TC-017999 → TD-TC-017999.step1.auth-only.json, TD-TC-017999.step2.completion.json, TD-TC-017999.step3.reversal.json<br>TC-018000 → TD-TC-018000.step1.auth-only.json, TD-TC-018000.step2.completion.json, TD-TC-018000.step3.timeout-reversal.json<br>TC-018012 → TD-TC-018012.step1.auth-only.json, TD-TC-018012.step2.completion.json, TD-TC-018012.step3.reversal.json<br>TC-018013 → TD-TC-018013.step1.auth-only.json, TD-TC-018013.step2.completion.json, TD-TC-018013.step3.timeout-reversal.json<br>TC-018025 → TD-TC-018025.step1.auth-only.json, TD-TC-018025.step2.completion.json, TD-TC-018025.step3.reversal.json<br>TC-018026 → TD-TC-018026.step1.auth-only.json, TD-TC-018026.step2.completion.json, TD-TC-018026.step3.timeout-reversal.json<br>TC-018037 → TD-TC-018037.step1.auth-only.json, TD-TC-018037.step2.completion.json, TD-TC-018037.step3.reversal.json<br>TC-018038 → TD-TC-018038.step1.auth-only.json, TD-TC-018038.step2.completion.json, TD-TC-018038.step3.timeout-reversal.json<br>TC-018046 → TD-TC-018046.step1.return.json, TD-TC-018046.step2.void-return.json<br>TC-018047 → TD-TC-018047.json<br>TC-018048 → TD-TC-018048.step1.return.json, TD-TC-018048.step2.void-return.json<br>TC-018049 → TD-TC-018049.step1.return.json, TD-TC-018049.step2.void-return.json<br>TC-018050 → TD-TC-018050.step1.return.json, TD-TC-018050.step2.void-return.json<br>TC-018051 → TD-TC-018051.step1.return.json, TD-TC-018051.step2.void-return.json, TD-TC-018051.step3.void-return.json<br>TC-018052 → TD-TC-018052.step1.return.json, TD-TC-018052.step2.void-return.json, TD-TC-018052.step3.totals.json<br>TC-018053 → TD-TC-018053.step1.return.json, TD-TC-018053.step2.totals.json<br>TC-018056 → TD-TC-018056.json<br>TC-018057 → TD-TC-018057.step1.return.json, TD-TC-018057.step2.void-return.json<br>TC-018058 → TD-TC-018058.step1.return.json, TD-TC-018058.step2.void-return.json<br>TC-018059 → TD-TC-018059.step1.return.json, TD-TC-018059.step2.void-return.json<br>TC-018060 → TD-TC-018060.step1.return.json, TD-TC-018060.step2.void-return.json, TD-TC-018060.step3.void-return.json<br>TC-018061 → TD-TC-018061.step1.return.json, TD-TC-018061.step2.void-return.json, TD-TC-018061.step3.totals.json<br>TC-018062 → TD-TC-018062.step1.return.json, TD-TC-018062.step2.totals.json<br>TC-018065 → TD-TC-018065.json<br>TC-018066 → TD-TC-018066.step1.return.json, TD-TC-018066.step2.void-return.json<br>TC-018067 → TD-TC-018067.step1.return.json, TD-TC-018067.step2.void-return.json<br>TC-018068 → TD-TC-018068.step1.return.json, TD-TC-018068.step2.void-return.json<br>TC-018069 → TD-TC-018069.step1.return.json, TD-TC-018069.step2.void-return.json, TD-TC-018069.step3.void-return.json<br>TC-018070 → TD-TC-018070.step1.return.json, TD-TC-018070.step2.void-return.json, TD-TC-018070.step3.totals.json<br>TC-018071 → TD-TC-018071.step1.return.json, TD-TC-018071.step2.totals.json<br>TC-018074 → TD-TC-018074.json<br>TC-018075 → TD-TC-018075.step1.return.json, TD-TC-018075.step2.void-return.json<br>TC-018076 → TD-TC-018076.step1.return.json, TD-TC-018076.step2.void-return.json<br>TC-018077 → TD-TC-018077.step1.return.json, TD-TC-018077.step2.void-return.json<br>TC-018078 → TD-TC-018078.step1.return.json, TD-TC-018078.step2.void-return.json, TD-TC-018078.step3.void-return.json<br>TC-018079 → TD-TC-018079.step1.return.json, TD-TC-018079.step2.void-return.json, TD-TC-018079.step3.totals.json<br>TC-018080 → TD-TC-018080.step1.return.json, TD-TC-018080.step2.totals.json<br>TC-018083 → TD-TC-018083.json<br>TC-018084 → TD-TC-018084.step1.return.json, TD-TC-018084.step2.void-return.json<br>TC-018085 → TD-TC-018085.step1.return.json, TD-TC-018085.step2.void-return.json<br>TC-018086 → TD-TC-018086.step1.return.json, TD-TC-018086.step2.void-return.json<br>TC-018087 → TD-TC-018087.step1.return.json, TD-TC-018087.step2.void-return.json, TD-TC-018087.step3.void-return.json<br>TC-018088 → TD-TC-018088.step1.return.json, TD-TC-018088.step2.void-return.json, TD-TC-018088.step3.totals.json<br>TC-018089 → TD-TC-018089.step1.return.json, TD-TC-018089.step2.totals.json<br>TC-018091 → TD-TC-018091.json<br>TC-018092 → TD-TC-018092.step1.return.json, TD-TC-018092.step2.void-return.json<br>TC-018093 → TD-TC-018093.step1.return.json, TD-TC-018093.step2.void-return.json<br>TC-018094 → TD-TC-018094.step1.return.json, TD-TC-018094.step2.void-return.json<br>TC-018095 → TD-TC-018095.step1.return.json, TD-TC-018095.step2.void-return.json, TD-TC-018095.step3.void-return.json<br>TC-018096 → TD-TC-018096.step1.return.json, TD-TC-018096.step2.void-return.json, TD-TC-018096.step3.totals.json<br>TC-018097 → TD-TC-018097.step1.return.json, TD-TC-018097.step2.totals.json<br>TC-018107 → TD-TC-018107.step1.purchase.json, TD-TC-018107.step2.reversal.json, TD-TC-018107.step3.reversal.json<br>TC-018110 → TD-TC-018110.step1.purchase.json, TD-TC-018110.step2.reversal.json, TD-TC-018110.step3.reversal.json<br>TC-018113 → TD-TC-018113.step1.purchase.json, TD-TC-018113.step2.reversal.json, TD-TC-018113.step3.reversal.json<br>TC-018116 → TD-TC-018116.step1.purchase.json, TD-TC-018116.step2.reversal.json, TD-TC-018116.step3.reversal.json<br>TC-018119 → TD-TC-018119.step1.purchase.json, TD-TC-018119.step2.reversal.json, TD-TC-018119.step3.reversal.json<br>TC-018136 → TD-TC-018136.json<br>TC-018137 → TD-TC-018137.json<br>TC-018138 → TD-TC-018138.json<br>TC-018139 → TD-TC-018139.json<br>TC-018140 → TD-TC-018140.json<br>TC-018162 → TD-TC-018162.json<br>TC-018163 → TD-TC-018163.json<br>TC-018171 → TD-TC-018171.json<br>TC-018172 → TD-TC-018172.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-017763.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017785** (BR16_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-017785.step1.purchase.json`, `TD-TC-017785.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-017785.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562127689797835`**<br>• **Card Discretionary Block Data** = **`27101010731547014012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177851`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-017785.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562127689797835`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177851`**<br>• **Approval Number** = **`7J1O3O`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/fleetcor2_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-017764 → TD-TC-017764.json<br>TC-017771 → TD-TC-017771.json<br>TC-017780 → TD-TC-017780.json<br>TC-017803 → TD-TC-017803.json<br>TC-017810 → TD-TC-017810.json<br>TC-017819 → TD-TC-017819.json<br>TC-017836 → TD-TC-017836.json<br>TC-017843 → TD-TC-017843.json<br>TC-017852 → TD-TC-017852.json<br>TC-017869 → TD-TC-017869.json<br>TC-017876 → TD-TC-017876.json<br>TC-017885 → TD-TC-017885.json<br>TC-017902 → TD-TC-017902.json<br>TC-017909 → TD-TC-017909.json<br>TC-017918 → TD-TC-017918.json<br>TC-017935 → TD-TC-017935.json<br>TC-017942 → TD-TC-017942.json<br>TC-017951 → TD-TC-017951.json<br>TC-018142 → TD-TC-018142.json<br>TC-018143 → TD-TC-018143.json<br>TC-018144 → TD-TC-018144.json<br>TC-018145 → TD-TC-018145.json<br>TC-018146 → TD-TC-018146.json<br>TC-018147 → TD-TC-018147.json<br>TC-018148 → TD-TC-018148.json<br>TC-018149 → TD-TC-018149.json<br>TC-018150 → TD-TC-018150.json<br>TC-018151 → TD-TC-018151.json<br>TC-018152 → TD-TC-018152.json<br>TC-018153 → TD-TC-018153.json<br>TC-018154 → TD-TC-018154.json<br>TC-018155 → TD-TC-018155.json<br>TC-018156 → TD-TC-018156.json<br>TC-018157 → TD-TC-018157.json<br>TC-018158 → TD-TC-018158.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017764** (BR16_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017764.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560924122873021`**<br>• **Card Discretionary Block Data** = **`30071014091158853112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`177641`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/fleetcor2_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-017902`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A4 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `6d91b53b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017902** (BR16_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017902.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-017903`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-017902: Worklist main A4 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `8224025b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017903** (BR16_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-017903.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-017902: Worklist main A4 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-017904`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-017902: Worklist main A4 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `0276c812`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017904** (BR16_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-017904.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-017902: Worklist main A4 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-017902`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Worklist main A5 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `a2bc1b72`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017902** (BR16_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017902.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `requests send T049 '021C' (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-017903`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-017902: Worklist main A5 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `906644ad`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017903** (BR16_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 006 Currency Code Information<br>**File:** `TD-TC-017903.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-017902: Worklist main A5 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-017904`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Seg 111 Table 049 (request) / Seg 112 K-table (response).**<br><br>Same as TC-017902: Worklist main A5 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone<br><br>**Action:** response K-table content per rule<br><br>**Recorded review:** `2989c9d1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017904** (BR16_TS5_TC4)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 009 Partial Approval Indicator Information<br>**File:** `TD-TC-017904.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 049 (request) / Seg 112 K-table (response)`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-017902: Worklist main A5 (30-11): opened TD-TC-017902/903/904 and sidecars; the rule governs a K-table returned in the response, which cannot be certified from the request alone ⚠️<br><br>**Step 4: Action.** response K-table content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-017776`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-017776 steps 1-2 and `code E-2b` (compendium p.274): Credit does not fit a fleet card, and 001 BUYPASS fleet is a fleet code, but Appendix E names no Fleetcor code and ATL105 10.6 refers fleet requirements to other documents - BUYPASS to confirm<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `ee98097a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017776** (BR16_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017776.step1.purchase.json`, `TD-TC-017776.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0001 / 8001 (card type 001 = BUYPASS fleet)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-017776 steps 1-2 and `code E-2b` (compendium p.274): Credit does not fit a fleet card, and 001 BUYPASS fleet is a fleet code, but Appendix E names no Fleetcor code and ATL105 10.6 refers fleet requirements to other documents - BUYPASS to confirm ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-017799`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-017799.json and spec p.121: Section 10.6 refers fleet card processing requirements to other BUYPASS documents, so ATL105 neither lists nor excludes Mail/Phone Reversal for this fleet card<br><br>**Action:** validator premise relies on the credit list (10.1.2)<br><br>**Recorded review:** `838370c4`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017799** (BR16_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Fleetcor2 Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-017799.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C (Mail/Phone Reversal)`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (TT C) on Fleetcor2 fleet card 001, expected decline` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-017799.json and spec p.121: Section 10.6 refers fleet card processing requirements to other BUYPASS documents, so ATL105 neither lists nor excludes Mail/Phone Reversal for this fleet card ⚠️<br><br>**Step 4: Action.** validator premise relies on the credit list (10.1.2)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-017763`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-017763 steps 1-2 (Fleet Data Segment 101 and Product Code Segment 102 present) and `code E-2b` (compendium p.274): Credit does not fit a fleet card, but Appendix E names no Fleetcor code - BUYPASS to confirm<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `89c83ac0`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017763** (BR16_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017763.step1.purchase.json`, `TD-TC-017763.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0001 / 8001 (card type 001 = BUYPASS fleet)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-017763 steps 1-2 (Fleet Data Segment 101 and Product Code Segment 102 present) and `code E-2b` (compendium p.274): Credit does not fit a fleet card, but Appendix E names no Fleetcor code - BUYPASS to confirm ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-017763`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-017763 and its test data (Purchase then Purchase Reversal with Table 029); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `129c8403`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017763** (BR16_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-017763.step1.purchase.json`, `TD-TC-017763.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-017763 and its test data (Purchase then Purchase Reversal with Table 029); several acceptable codes without a stated host setup (precedent C-04: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-017902`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-017902.json (Table 005 = 101, T032 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent)<br><br>**Action:** BUYPASS to confirm expiry format for stored credentials<br><br>**Recorded review:** `b4738a06`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017902** (BR16_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-017902.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0428` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-017902.json (Table 005 = 101, T032 08001C); no rule found that states the expiry format for entry mode 10 (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-017977`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened TD-TC-017977.step3.totals.json; CODE-RULE-053 only says the grand total excludes AO, it does not say whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `6de62ece`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017977** (BR16_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017977.step1.auth-only.json`, `TD-TC-017977.step2.completion.json`, `TD-TC-017977.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only FL bucket after Auth Only + Purchase/Capture` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-017977.step3.totals.json; CODE-RULE-053 only says the grand total excludes AO, it does not say whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-018053`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened TD-TC-018053 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign of a negative net<br><br>**Recorded review:** `a36c078c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-018053** (BR16_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-018053.step1.return.json`, `TD-TC-018053.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `FL count 00001, amount 00000000, grand total 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-018053 steps 1-2; a Merchandise Return gives a negative amount and ATL105 defines no sign for the totals amount fields (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign of a negative net

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-017779 → TD-TC-017779.step1.purchase.json, TD-TC-017779.step2.timeout-reversal.json<br>TC-017816 → TD-TC-017816.step1.purchase.json, TD-TC-017816.step2.reversal.json<br>TC-017818 → TD-TC-017818.step1.purchase.json, TD-TC-017818.step2.timeout-reversal.json<br>TC-017849 → TD-TC-017849.step1.purchase.json, TD-TC-017849.step2.reversal.json<br>TC-017851 → TD-TC-017851.step1.purchase.json, TD-TC-017851.step2.timeout-reversal.json<br>TC-017882 → TD-TC-017882.step1.purchase.json, TD-TC-017882.step2.reversal.json<br>TC-017884 → TD-TC-017884.step1.purchase.json, TD-TC-017884.step2.timeout-reversal.json<br>TC-017915 → TD-TC-017915.step1.purchase.json, TD-TC-017915.step2.reversal.json<br>TC-017917 → TD-TC-017917.step1.purchase.json, TD-TC-017917.step2.timeout-reversal.json<br>TC-017948 → TD-TC-017948.step1.purchase.json, TD-TC-017948.step2.reversal.json<br>TC-017950 → TD-TC-017950.step1.purchase.json, TD-TC-017950.step2.timeout-reversal.json<br>TC-017971 → TD-TC-017971.step1.auth-only.json, TD-TC-017971.step2.completion.json<br>TC-017984 → TD-TC-017984.step1.auth-only.json, TD-TC-017984.step2.completion.json<br>TC-017997 → TD-TC-017997.step1.auth-only.json, TD-TC-017997.step2.completion.json<br>TC-018010 → TD-TC-018010.step1.auth-only.json, TD-TC-018010.step2.completion.json<br>TC-018023 → TD-TC-018023.step1.auth-only.json, TD-TC-018023.step2.completion.json<br>TC-018035 → TD-TC-018035.step1.auth-only.json, TD-TC-018035.step2.completion.json<br>TC-018049 → TD-TC-018049.step1.return.json, TD-TC-018049.step2.void-return.json<br>TC-018058 → TD-TC-018058.step1.return.json, TD-TC-018058.step2.void-return.json<br>TC-018067 → TD-TC-018067.step1.return.json, TD-TC-018067.step2.void-return.json<br>TC-018076 → TD-TC-018076.step1.return.json, TD-TC-018076.step2.void-return.json<br>TC-018085 → TD-TC-018085.step1.return.json, TD-TC-018085.step2.void-return.json<br>TC-018093 → TD-TC-018093.step1.return.json, TD-TC-018093.step2.void-return.json<br>TC-018152 → TD-TC-018152.json<br>TC-018153 → TD-TC-018153.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017779** (BR16_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-017779.step1.purchase.json`, `TD-TC-017779.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-017779.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-017777`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-017777 steps 1-2: the 'different terminal' of the reversal is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br><br>**Conclusion:** second real terminal (environment value)<br><br>**Recorded review:** `912f0df1`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor2_fleet/Fleetcor2_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017777** (BR16_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-017777.step1.purchase.json`, `TD-TC-017777.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-017777 steps 1-2: the 'different terminal' of the reversal is a generated environment value; part D decision [ba_dev_filter] C-07 says this is not a test data defect<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal (environment value)

</td>
</tr>
</tbody>
</table>
