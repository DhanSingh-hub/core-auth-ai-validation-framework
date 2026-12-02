# Run Set 30-11-2026: Defect Sheet (Valero Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/valero_fleet/test_cases/test_cases.jsonl>) (378 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/valero_fleet/test_data>) (619 files)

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

**Main:** `atl105-full-generated-e62855b07d`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `valero_fleet:main:20261201-160003-2bba96` (status `finalized`)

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

**Main:** [Valero_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md>) · easy-read: [Valero_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md>)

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

11-14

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

15-28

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

29-31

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

§ Main: all 14 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-14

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

15-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

29-31

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `valero_fleet@20261201-160003-2bba96`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-014027 → TD-TC-014027.step1.purchase.json, TD-TC-014027.step2.reversal.json<br>TC-014028 → TD-TC-014028.step1.purchase.json, TD-TC-014028.step2.reversal.json<br>TC-014029 → TD-TC-014029.step1.purchase.json, TD-TC-014029.step2.timeout-reversal.json<br>TC-014030 → TD-TC-014030.step1.purchase.json, TD-TC-014030.step2.timeout-reversal.json<br>TC-014036 → TD-TC-014036.step1.purchase.json, TD-TC-014036.step2.reversal.json<br>TC-014037 → TD-TC-014037.step1.purchase.json, TD-TC-014037.step2.timeout-reversal.json<br>TC-014038 → TD-TC-014038.step1.purchase.json, TD-TC-014038.step2.timeout-reversal.json, TD-TC-014038.step3.timeout-reversal.json<br>TC-014039 → TD-TC-014039.step1.purchase.json, TD-TC-014039.step2.timeout-reversal.json<br>TC-014040 → TD-TC-014040.step1.purchase.json, TD-TC-014040.step2.timeout-reversal.json<br>TC-014041 → TD-TC-014041.step1.purchase.json, TD-TC-014041.step2.timeout-reversal.json<br>TC-014042 → TD-TC-014042.step1.purchase.json, TD-TC-014042.step2.timeout-reversal.json, TD-TC-014042.step3.timeout-reversal.json, TD-TC-014042.step4.timeout-reversal.json<br>TC-014043 → TD-TC-014043.step1.purchase.json, TD-TC-014043.step2.reversal.json, TD-TC-014043.step3.totals.json<br>TC-014060 → TD-TC-014060.step1.purchase.json, TD-TC-014060.step2.reversal.json<br>TC-014061 → TD-TC-014061.step1.purchase.json, TD-TC-014061.step2.reversal.json<br>TC-014062 → TD-TC-014062.step1.purchase.json, TD-TC-014062.step2.timeout-reversal.json<br>TC-014063 → TD-TC-014063.step1.purchase.json, TD-TC-014063.step2.timeout-reversal.json<br>TC-014069 → TD-TC-014069.step1.purchase.json, TD-TC-014069.step2.reversal.json<br>TC-014070 → TD-TC-014070.step1.purchase.json, TD-TC-014070.step2.timeout-reversal.json<br>TC-014071 → TD-TC-014071.step1.purchase.json, TD-TC-014071.step2.timeout-reversal.json, TD-TC-014071.step3.timeout-reversal.json<br>TC-014072 → TD-TC-014072.step1.purchase.json, TD-TC-014072.step2.timeout-reversal.json<br>TC-014073 → TD-TC-014073.step1.purchase.json, TD-TC-014073.step2.timeout-reversal.json<br>TC-014074 → TD-TC-014074.step1.purchase.json, TD-TC-014074.step2.timeout-reversal.json<br>TC-014075 → TD-TC-014075.step1.purchase.json, TD-TC-014075.step2.timeout-reversal.json, TD-TC-014075.step3.timeout-reversal.json, TD-TC-014075.step4.timeout-reversal.json<br>TC-014076 → TD-TC-014076.step1.purchase.json, TD-TC-014076.step2.reversal.json, TD-TC-014076.step3.totals.json<br>TC-014093 → TD-TC-014093.step1.purchase.json, TD-TC-014093.step2.reversal.json<br>TC-014094 → TD-TC-014094.step1.purchase.json, TD-TC-014094.step2.reversal.json<br>TC-014095 → TD-TC-014095.step1.purchase.json, TD-TC-014095.step2.timeout-reversal.json<br>TC-014096 → TD-TC-014096.step1.purchase.json, TD-TC-014096.step2.timeout-reversal.json<br>TC-014100 → TD-TC-014100.step1.purchase.json, TD-TC-014100.step2.reversal.json<br>TC-014101 → TD-TC-014101.step1.purchase.json, TD-TC-014101.step2.timeout-reversal.json<br>TC-014102 → TD-TC-014102.step1.purchase.json, TD-TC-014102.step2.timeout-reversal.json, TD-TC-014102.step3.timeout-reversal.json<br>TC-014103 → TD-TC-014103.step1.purchase.json, TD-TC-014103.step2.timeout-reversal.json<br>TC-014104 → TD-TC-014104.step1.purchase.json, TD-TC-014104.step2.timeout-reversal.json<br>TC-014105 → TD-TC-014105.step1.purchase.json, TD-TC-014105.step2.timeout-reversal.json<br>TC-014106 → TD-TC-014106.step1.purchase.json, TD-TC-014106.step2.timeout-reversal.json, TD-TC-014106.step3.timeout-reversal.json, TD-TC-014106.step4.timeout-reversal.json<br>TC-014107 → TD-TC-014107.step1.purchase.json, TD-TC-014107.step2.reversal.json, TD-TC-014107.step3.totals.json<br>TC-014178 → TD-TC-014178.step1.auth-only.json, TD-TC-014178.step2.completion.json, TD-TC-014178.step3.reversal.json<br>TC-014179 → TD-TC-014179.step1.auth-only.json, TD-TC-014179.step2.completion.json, TD-TC-014179.step3.timeout-reversal.json<br>TC-014191 → TD-TC-014191.step1.auth-only.json, TD-TC-014191.step2.completion.json, TD-TC-014191.step3.reversal.json<br>TC-014192 → TD-TC-014192.step1.auth-only.json, TD-TC-014192.step2.completion.json, TD-TC-014192.step3.timeout-reversal.json<br>TC-014204 → TD-TC-014204.step1.auth-only.json, TD-TC-014204.step2.completion.json, TD-TC-014204.step3.reversal.json<br>TC-014205 → TD-TC-014205.step1.auth-only.json, TD-TC-014205.step2.completion.json, TD-TC-014205.step3.timeout-reversal.json<br>TC-014245 → TD-TC-014245.step1.return.json, TD-TC-014245.step2.void-return.json<br>TC-014246 → TD-TC-014246.step1.return.json, TD-TC-014246.step2.void-return.json<br>TC-014247 → TD-TC-014247.step1.return.json, TD-TC-014247.step2.void-return.json<br>TC-014248 → TD-TC-014248.step1.return.json, TD-TC-014248.step2.void-return.json, TD-TC-014248.step3.void-return.json<br>TC-014249 → TD-TC-014249.step1.return.json, TD-TC-014249.step2.void-return.json, TD-TC-014249.step3.totals.json<br>TC-014254 → TD-TC-014254.step1.return.json, TD-TC-014254.step2.void-return.json<br>TC-014255 → TD-TC-014255.step1.return.json, TD-TC-014255.step2.void-return.json<br>TC-014256 → TD-TC-014256.step1.return.json, TD-TC-014256.step2.void-return.json<br>TC-014257 → TD-TC-014257.step1.return.json, TD-TC-014257.step2.void-return.json, TD-TC-014257.step3.void-return.json<br>TC-014258 → TD-TC-014258.step1.return.json, TD-TC-014258.step2.void-return.json, TD-TC-014258.step3.totals.json<br>TC-014263 → TD-TC-014263.step1.return.json, TD-TC-014263.step2.void-return.json<br>TC-014264 → TD-TC-014264.step1.return.json, TD-TC-014264.step2.void-return.json<br>TC-014265 → TD-TC-014265.step1.return.json, TD-TC-014265.step2.void-return.json<br>TC-014266 → TD-TC-014266.step1.return.json, TD-TC-014266.step2.void-return.json, TD-TC-014266.step3.void-return.json<br>TC-014267 → TD-TC-014267.step1.return.json, TD-TC-014267.step2.void-return.json, TD-TC-014267.step3.totals.json<br>TC-014292 → TD-TC-014292.step1.purchase.json, TD-TC-014292.step2.reversal.json, TD-TC-014292.step3.reversal.json<br>TC-014295 → TD-TC-014295.step1.purchase.json, TD-TC-014295.step2.reversal.json, TD-TC-014295.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1130' (November 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3011'; the file repeats '1130', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3011 (YYMM of keyed 1130)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014027** (BR6_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-014027.step1.purchase.json`, `TD-TC-014027.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014027.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5563922280293880`**<br>• **Card Discretionary Block Data** = **`1130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`140271`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-014027.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `070`<br>• **Account Number** = **`5563922280293880`**<br>• **Card Discretionary Block Data** = **`1130`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`3TYWTJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1130' (November 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3011'; the file repeats '1130', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `1130` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3011` - the expiry as YYMM (the original's MMYY `1130` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3011 (YYMM of keyed 1130)<br><br>**Check by hand:** step 2, [TD-TC-014027.step2.reversal.json line 15](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-014027.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-014156 → TD-TC-014156.step1.auth-only.json, TD-TC-014156.step2.completion.json, TD-TC-014156.step3.totals.json<br>TC-014157 → TD-TC-014157.step1.auth-only.json, TD-TC-014157.step2.totals.json<br>TC-014169 → TD-TC-014169.step1.auth-only.json, TD-TC-014169.step2.completion.json, TD-TC-014169.step3.totals.json<br>TC-014170 → TD-TC-014170.step1.auth-only.json, TD-TC-014170.step2.totals.json<br>TC-014182 → TD-TC-014182.step1.auth-only.json, TD-TC-014182.step2.completion.json, TD-TC-014182.step3.totals.json<br>TC-014183 → TD-TC-014183.step1.auth-only.json, TD-TC-014183.step2.totals.json<br>TC-014195 → TD-TC-014195.step1.auth-only.json, TD-TC-014195.step2.completion.json, TD-TC-014195.step3.totals.json<br>TC-014196 → TD-TC-014196.step1.auth-only.json, TD-TC-014196.step2.totals.json<br>TC-014208 → TD-TC-014208.step1.auth-only.json, TD-TC-014208.step2.completion.json, TD-TC-014208.step3.totals.json<br>TC-014209 → TD-TC-014209.step1.auth-only.json, TD-TC-014209.step2.totals.json<br>TC-014220 → TD-TC-014220.step1.auth-only.json, TD-TC-014220.step2.completion.json, TD-TC-014220.step3.totals.json<br>TC-014221 → TD-TC-014221.step1.auth-only.json, TD-TC-014221.step2.totals.json<br>TC-014231 → TD-TC-014231.step1.return.json, TD-TC-014231.step2.void-return.json, TD-TC-014231.step3.totals.json<br>TC-014240 → TD-TC-014240.step1.return.json, TD-TC-014240.step2.void-return.json, TD-TC-014240.step3.totals.json<br>TC-014249 → TD-TC-014249.step1.return.json, TD-TC-014249.step2.void-return.json, TD-TC-014249.step3.totals.json<br>TC-014258 → TD-TC-014258.step1.return.json, TD-TC-014258.step2.void-return.json, TD-TC-014258.step3.totals.json<br>TC-014267 → TD-TC-014267.step1.return.json, TD-TC-014267.step2.void-return.json, TD-TC-014267.step3.totals.json<br>TC-014275 → TD-TC-014275.step1.return.json, TD-TC-014275.step2.void-return.json, TD-TC-014275.step3.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014156** (BR6_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-014156.step1.auth-only.json`, `TD-TC-014156.step2.completion.json`, `TD-TC-014156.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014156.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `070`<br>• **Account Number** = **`5567176339105548`**<br>• **Card Discretionary Block Data** = **`29041018895825554612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`141561`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-014156.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5567176339105548`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`141561`**<br>• **Approval Number** = **`3CZK2G`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-014156.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`31ZX3Y28`**<br>• **Software Version** = **`30UY48NW`**<br>• **Firmware Version** = **`5T8HX2GA`**<br>• **Sequence Number** = **`141562`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-014156.step3.totals.json line 5](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-014156.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**115 TCs** (Main)<br>TC-013956 → TD-TC-013956.step1.purchase.json, TD-TC-013956.step2.reversal.json<br>TC-013957 → TD-TC-013957.step1.purchase.json, TD-TC-013957.step2.timeout-reversal.json<br>TC-013958 → TD-TC-013958.step1.purchase.json, TD-TC-013958.step2.timeout-reversal.json<br>TC-013966 → TD-TC-013966.step1.purchase.json, TD-TC-013966.step2.timeout-reversal.json, TD-TC-013966.step3.timeout-reversal.json<br>TC-013967 → TD-TC-013967.step1.purchase.json, TD-TC-013967.step2.timeout-reversal.json<br>TC-013978 → TD-TC-013978.json<br>TC-013980 → TD-TC-013980.json<br>TC-013994 → TD-TC-013994.step1.purchase.json, TD-TC-013994.step2.reversal.json<br>TC-013995 → TD-TC-013995.step1.purchase.json, TD-TC-013995.step2.reversal.json<br>TC-013996 → TD-TC-013996.step1.purchase.json, TD-TC-013996.step2.timeout-reversal.json<br>TC-013997 → TD-TC-013997.step1.purchase.json, TD-TC-013997.step2.timeout-reversal.json<br>TC-014005 → TD-TC-014005.step1.purchase.json, TD-TC-014005.step2.timeout-reversal.json, TD-TC-014005.step3.timeout-reversal.json<br>TC-014006 → TD-TC-014006.step1.purchase.json, TD-TC-014006.step2.timeout-reversal.json<br>TC-014027 → TD-TC-014027.step1.purchase.json, TD-TC-014027.step2.reversal.json<br>TC-014028 → TD-TC-014028.step1.purchase.json, TD-TC-014028.step2.reversal.json<br>TC-014029 → TD-TC-014029.step1.purchase.json, TD-TC-014029.step2.timeout-reversal.json<br>TC-014030 → TD-TC-014030.step1.purchase.json, TD-TC-014030.step2.timeout-reversal.json<br>TC-014038 → TD-TC-014038.step1.purchase.json, TD-TC-014038.step2.timeout-reversal.json, TD-TC-014038.step3.timeout-reversal.json<br>TC-014039 → TD-TC-014039.step1.purchase.json, TD-TC-014039.step2.timeout-reversal.json<br>TC-014060 → TD-TC-014060.step1.purchase.json, TD-TC-014060.step2.reversal.json<br>TC-014061 → TD-TC-014061.step1.purchase.json, TD-TC-014061.step2.reversal.json<br>TC-014062 → TD-TC-014062.step1.purchase.json, TD-TC-014062.step2.timeout-reversal.json<br>TC-014063 → TD-TC-014063.step1.purchase.json, TD-TC-014063.step2.timeout-reversal.json<br>TC-014071 → TD-TC-014071.step1.purchase.json, TD-TC-014071.step2.timeout-reversal.json, TD-TC-014071.step3.timeout-reversal.json<br>TC-014072 → TD-TC-014072.step1.purchase.json, TD-TC-014072.step2.timeout-reversal.json<br>TC-014093 → TD-TC-014093.step1.purchase.json, TD-TC-014093.step2.reversal.json<br>TC-014094 → TD-TC-014094.step1.purchase.json, TD-TC-014094.step2.reversal.json<br>TC-014095 → TD-TC-014095.step1.purchase.json, TD-TC-014095.step2.timeout-reversal.json<br>TC-014096 → TD-TC-014096.step1.purchase.json, TD-TC-014096.step2.timeout-reversal.json<br>TC-014102 → TD-TC-014102.step1.purchase.json, TD-TC-014102.step2.timeout-reversal.json, TD-TC-014102.step3.timeout-reversal.json<br>TC-014103 → TD-TC-014103.step1.purchase.json, TD-TC-014103.step2.timeout-reversal.json<br>TC-014126 → TD-TC-014126.step1.purchase.json, TD-TC-014126.step2.reversal.json<br>TC-014127 → TD-TC-014127.step1.purchase.json, TD-TC-014127.step2.reversal.json<br>TC-014128 → TD-TC-014128.step1.purchase.json, TD-TC-014128.step2.timeout-reversal.json<br>TC-014129 → TD-TC-014129.step1.purchase.json, TD-TC-014129.step2.timeout-reversal.json<br>TC-014137 → TD-TC-014137.step1.purchase.json, TD-TC-014137.step2.timeout-reversal.json, TD-TC-014137.step3.timeout-reversal.json<br>TC-014138 → TD-TC-014138.step1.purchase.json, TD-TC-014138.step2.timeout-reversal.json<br>TC-014149 → TD-TC-014149.step1.auth-only.json, TD-TC-014149.step2.completion.json<br>TC-014150 → TD-TC-014150.step1.auth-only.json, TD-TC-014150.step2.completion.json<br>TC-014159 → TD-TC-014159.step1.auth-only.json, TD-TC-014159.step2.completion.json<br>TC-014160 → TD-TC-014160.json<br>TC-014162 → TD-TC-014162.step1.auth-only.json, TD-TC-014162.step2.completion.json<br>TC-014163 → TD-TC-014163.step1.auth-only.json, TD-TC-014163.step2.completion.json<br>TC-014172 → TD-TC-014172.step1.auth-only.json, TD-TC-014172.step2.completion.json<br>TC-014173 → TD-TC-014173.json<br>TC-014175 → TD-TC-014175.step1.auth-only.json, TD-TC-014175.step2.completion.json<br>TC-014176 → TD-TC-014176.step1.auth-only.json, TD-TC-014176.step2.completion.json<br>TC-014185 → TD-TC-014185.step1.auth-only.json, TD-TC-014185.step2.completion.json<br>TC-014186 → TD-TC-014186.json<br>TC-014188 → TD-TC-014188.step1.auth-only.json, TD-TC-014188.step2.completion.json<br>TC-014189 → TD-TC-014189.step1.auth-only.json, TD-TC-014189.step2.completion.json<br>TC-014198 → TD-TC-014198.step1.auth-only.json, TD-TC-014198.step2.completion.json<br>TC-014199 → TD-TC-014199.json<br>TC-014201 → TD-TC-014201.step1.auth-only.json, TD-TC-014201.step2.completion.json<br>TC-014202 → TD-TC-014202.step1.auth-only.json, TD-TC-014202.step2.completion.json<br>TC-014210 → TD-TC-014210.step1.auth-only.json, TD-TC-014210.step2.completion.json<br>TC-014211 → TD-TC-014211.json<br>TC-014213 → TD-TC-014213.step1.auth-only.json, TD-TC-014213.step2.completion.json<br>TC-014214 → TD-TC-014214.step1.auth-only.json, TD-TC-014214.step2.completion.json<br>TC-014223 → TD-TC-014223.step1.auth-only.json, TD-TC-014223.step2.completion.json<br>TC-014224 → TD-TC-014224.json<br>TC-014227 → TD-TC-014227.step1.return.json, TD-TC-014227.step2.void-return.json<br>TC-014228 → TD-TC-014228.step1.return.json, TD-TC-014228.step2.void-return.json<br>TC-014230 → TD-TC-014230.step1.return.json, TD-TC-014230.step2.void-return.json, TD-TC-014230.step3.void-return.json<br>TC-014234 → TD-TC-014234.json<br>TC-014236 → TD-TC-014236.step1.return.json, TD-TC-014236.step2.void-return.json<br>TC-014237 → TD-TC-014237.step1.return.json, TD-TC-014237.step2.void-return.json<br>TC-014239 → TD-TC-014239.step1.return.json, TD-TC-014239.step2.void-return.json, TD-TC-014239.step3.void-return.json<br>TC-014243 → TD-TC-014243.json<br>TC-014245 → TD-TC-014245.step1.return.json, TD-TC-014245.step2.void-return.json<br>TC-014246 → TD-TC-014246.step1.return.json, TD-TC-014246.step2.void-return.json<br>TC-014248 → TD-TC-014248.step1.return.json, TD-TC-014248.step2.void-return.json, TD-TC-014248.step3.void-return.json<br>TC-014252 → TD-TC-014252.json<br>TC-014254 → TD-TC-014254.step1.return.json, TD-TC-014254.step2.void-return.json<br>TC-014255 → TD-TC-014255.step1.return.json, TD-TC-014255.step2.void-return.json<br>TC-014257 → TD-TC-014257.step1.return.json, TD-TC-014257.step2.void-return.json, TD-TC-014257.step3.void-return.json<br>TC-014261 → TD-TC-014261.json<br>TC-014263 → TD-TC-014263.step1.return.json, TD-TC-014263.step2.void-return.json<br>TC-014264 → TD-TC-014264.step1.return.json, TD-TC-014264.step2.void-return.json<br>TC-014266 → TD-TC-014266.step1.return.json, TD-TC-014266.step2.void-return.json, TD-TC-014266.step3.void-return.json<br>TC-014269 → TD-TC-014269.json<br>TC-014271 → TD-TC-014271.step1.return.json, TD-TC-014271.step2.void-return.json<br>TC-014272 → TD-TC-014272.step1.return.json, TD-TC-014272.step2.void-return.json<br>TC-014274 → TD-TC-014274.step1.return.json, TD-TC-014274.step2.void-return.json, TD-TC-014274.step3.void-return.json<br>TC-014278 → TD-TC-014278.json<br>TC-014286 → TD-TC-014286.step1.purchase.json, TD-TC-014286.step2.reversal.json, TD-TC-014286.step3.reversal.json<br>TC-014287 → TD-TC-014287.json<br>TC-014289 → TD-TC-014289.step1.purchase.json, TD-TC-014289.step2.reversal.json, TD-TC-014289.step3.reversal.json<br>TC-014290 → TD-TC-014290.json<br>TC-014292 → TD-TC-014292.step1.purchase.json, TD-TC-014292.step2.reversal.json, TD-TC-014292.step3.reversal.json<br>TC-014293 → TD-TC-014293.json<br>TC-014295 → TD-TC-014295.step1.purchase.json, TD-TC-014295.step2.reversal.json, TD-TC-014295.step3.reversal.json<br>TC-014296 → TD-TC-014296.json<br>TC-014298 → TD-TC-014298.step1.purchase.json, TD-TC-014298.step2.reversal.json, TD-TC-014298.step3.reversal.json<br>TC-014299 → TD-TC-014299.json<br>TC-014302 → TD-TC-014302.json<br>TC-014305 → TD-TC-014305.json<br>TC-014308 → TD-TC-014308.json<br>TC-014311 → TD-TC-014311.json<br>TC-014314 → TD-TC-014314.json<br>TC-014321 → TD-TC-014321.json<br>TC-014322 → TD-TC-014322.json<br>TC-014323 → TD-TC-014323.json<br>TC-014324 → TD-TC-014324.json<br>TC-014325 → TD-TC-014325.json<br>TC-014326 → TD-TC-014326.json<br>TC-014327 → TD-TC-014327.json<br>TC-014328 → TD-TC-014328.json<br>TC-014329 → TD-TC-014329.json<br>TC-014330 → TD-TC-014330.json<br>TC-014331 → TD-TC-014331.json<br>TC-014332 → TD-TC-014332.json<br>TC-014333 → TD-TC-014333.json<br>TC-014336 → TD-TC-014336.json<br>TC-014337 → TD-TC-014337.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0070' has Card Type '070', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-013955.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '070' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013956** (BR6_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-013956.step1.purchase.json`, `TD-TC-013956.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-013956.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070` ⚠️<br>• **Account Number** = **`5560988140921252`**<br>• **Card Discretionary Block Data** = **`31031014978030007812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139561`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-013956.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `070`<br>• **Account Number** = **`5560988140921252`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139561`**<br>• **Approval Number** = **`256FKD`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0070' has Card Type '070', not 020 (Credit). ⚠️<br>• **Actual** = `0070` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '070' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '070' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-013956.step1.purchase.json line 10](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-013956.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-014093 → TD-TC-014093.step1.purchase.json, TD-TC-014093.step2.reversal.json<br>TC-014094 → TD-TC-014094.step1.purchase.json, TD-TC-014094.step2.reversal.json<br>TC-014095 → TD-TC-014095.step1.purchase.json, TD-TC-014095.step2.timeout-reversal.json<br>TC-014096 → TD-TC-014096.step1.purchase.json, TD-TC-014096.step2.timeout-reversal.json<br>TC-014102 → TD-TC-014102.step1.purchase.json, TD-TC-014102.step2.timeout-reversal.json, TD-TC-014102.step3.timeout-reversal.json<br>TC-014103 → TD-TC-014103.step1.purchase.json, TD-TC-014103.step2.timeout-reversal.json<br>TC-014201 → TD-TC-014201.step1.auth-only.json, TD-TC-014201.step2.completion.json<br>TC-014202 → TD-TC-014202.step1.auth-only.json, TD-TC-014202.step2.completion.json<br>TC-014210 → TD-TC-014210.step1.auth-only.json, TD-TC-014210.step2.completion.json<br>TC-014211 → TD-TC-014211.json<br>TC-014263 → TD-TC-014263.step1.return.json, TD-TC-014263.step2.void-return.json<br>TC-014264 → TD-TC-014264.step1.return.json, TD-TC-014264.step2.void-return.json<br>TC-014266 → TD-TC-014266.step1.return.json, TD-TC-014266.step2.void-return.json, TD-TC-014266.step3.void-return.json<br>TC-014269 → TD-TC-014269.json<br>TC-014337 → TD-TC-014337.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014093** (BR6_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-014093.step1.purchase.json`, `TD-TC-014093.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-014093.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5568812250534501`**<br>• **Card Discretionary Block Data** = **`0429`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`140931`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-014093.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `070`<br>• **Account Number** = **`5568812250534501`**<br>• **Card Discretionary Block Data** = **`0429`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`VSL3IC`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-014093.step1.purchase.json line 58](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-014093.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-014327 → TD-TC-014327.json<br>TC-014333 → TD-TC-014333.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014327** (BR6_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-014327.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `070`<br>• **Account Number** = **`5568995094968405`**<br>• **Card Discretionary Block Data** = **`32061012583841279112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143271`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-014327.json line 58](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-014327.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-014337 → TD-TC-014337.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014337** (BR6_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-014337.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5560868099146392`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143371`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-014337.json line 58](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-014337.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**259 TCs** (Main)<br>TC-013943 → TD-TC-013943.json<br>TC-013944 → TD-TC-013944.json<br>TC-013945 → TD-TC-013945.json<br>TC-013946 → TD-TC-013946.json<br>TC-013947 → TD-TC-013947.json<br>TC-013948 → TD-TC-013948.json<br>TC-013950 → TD-TC-013950.json<br>TC-013951 → TD-TC-013951.json<br>TC-013952 → TD-TC-013952.json<br>TC-013953 → TD-TC-013953.json<br>TC-013959 → TD-TC-013959.json<br>TC-013961 → TD-TC-013961.json<br>TC-013962 → TD-TC-013962.json<br>TC-013963 → TD-TC-013963.json<br>TC-013964 → TD-TC-013964.step1.purchase.json, TD-TC-013964.step2.reversal.json<br>TC-013965 → TD-TC-013965.step1.purchase.json, TD-TC-013965.step2.timeout-reversal.json<br>TC-013968 → TD-TC-013968.step1.purchase.json, TD-TC-013968.step2.timeout-reversal.json<br>TC-013969 → TD-TC-013969.step1.purchase.json, TD-TC-013969.step2.timeout-reversal.json<br>TC-013970 → TD-TC-013970.step1.purchase.json, TD-TC-013970.step2.timeout-reversal.json, TD-TC-013970.step3.timeout-reversal.json, TD-TC-013970.step4.timeout-reversal.json<br>TC-013971 → TD-TC-013971.step1.purchase.json, TD-TC-013971.step2.reversal.json, TD-TC-013971.step3.totals.json<br>TC-013972 → TD-TC-013972.step1.purchase.json, TD-TC-013972.step2.totals.json<br>TC-013973 → TD-TC-013973.json<br>TC-013974 → TD-TC-013974.json<br>TC-013976 → TD-TC-013976.json<br>TC-013977 → TD-TC-013977.json<br>TC-013979 → TD-TC-013979.json<br>TC-013981 → TD-TC-013981.json<br>TC-013982 → TD-TC-013982.json<br>TC-013983 → TD-TC-013983.json<br>TC-013984 → TD-TC-013984.json<br>TC-013985 → TD-TC-013985.json<br>TC-013986 → TD-TC-013986.json<br>TC-013987 → TD-TC-013987.json<br>TC-013989 → TD-TC-013989.json<br>TC-013990 → TD-TC-013990.json<br>TC-013991 → TD-TC-013991.json<br>TC-013992 → TD-TC-013992.json<br>TC-013998 → TD-TC-013998.json<br>TC-014000 → TD-TC-014000.json<br>TC-014001 → TD-TC-014001.json<br>TC-014002 → TD-TC-014002.json<br>TC-014003 → TD-TC-014003.step1.purchase.json, TD-TC-014003.step2.reversal.json<br>TC-014004 → TD-TC-014004.step1.purchase.json, TD-TC-014004.step2.timeout-reversal.json<br>TC-014007 → TD-TC-014007.step1.purchase.json, TD-TC-014007.step2.timeout-reversal.json<br>TC-014008 → TD-TC-014008.step1.purchase.json, TD-TC-014008.step2.timeout-reversal.json<br>TC-014009 → TD-TC-014009.step1.purchase.json, TD-TC-014009.step2.timeout-reversal.json, TD-TC-014009.step3.timeout-reversal.json, TD-TC-014009.step4.timeout-reversal.json<br>TC-014010 → TD-TC-014010.step1.purchase.json, TD-TC-014010.step2.reversal.json, TD-TC-014010.step3.totals.json<br>TC-014011 → TD-TC-014011.step1.purchase.json, TD-TC-014011.step2.totals.json<br>TC-014012 → TD-TC-014012.json<br>TC-014013 → TD-TC-014013.json<br>TC-014015 → TD-TC-014015.json<br>TC-014016 → TD-TC-014016.json<br>TC-014017 → TD-TC-014017.json<br>TC-014018 → TD-TC-014018.json<br>TC-014019 → TD-TC-014019.json<br>TC-014020 → TD-TC-014020.json<br>TC-014022 → TD-TC-014022.json<br>TC-014023 → TD-TC-014023.json<br>TC-014024 → TD-TC-014024.json<br>TC-014025 → TD-TC-014025.json<br>TC-014031 → TD-TC-014031.json<br>TC-014033 → TD-TC-014033.json<br>TC-014034 → TD-TC-014034.json<br>TC-014035 → TD-TC-014035.json<br>TC-014036 → TD-TC-014036.step1.purchase.json, TD-TC-014036.step2.reversal.json<br>TC-014037 → TD-TC-014037.step1.purchase.json, TD-TC-014037.step2.timeout-reversal.json<br>TC-014040 → TD-TC-014040.step1.purchase.json, TD-TC-014040.step2.timeout-reversal.json<br>TC-014041 → TD-TC-014041.step1.purchase.json, TD-TC-014041.step2.timeout-reversal.json<br>TC-014042 → TD-TC-014042.step1.purchase.json, TD-TC-014042.step2.timeout-reversal.json, TD-TC-014042.step3.timeout-reversal.json, TD-TC-014042.step4.timeout-reversal.json<br>TC-014043 → TD-TC-014043.step1.purchase.json, TD-TC-014043.step2.reversal.json, TD-TC-014043.step3.totals.json<br>TC-014044 → TD-TC-014044.step1.purchase.json, TD-TC-014044.step2.totals.json<br>TC-014045 → TD-TC-014045.json<br>TC-014046 → TD-TC-014046.json<br>TC-014048 → TD-TC-014048.json<br>TC-014049 → TD-TC-014049.json<br>TC-014050 → TD-TC-014050.json<br>TC-014051 → TD-TC-014051.json<br>TC-014052 → TD-TC-014052.json<br>TC-014053 → TD-TC-014053.json<br>TC-014055 → TD-TC-014055.json<br>TC-014056 → TD-TC-014056.json<br>TC-014057 → TD-TC-014057.json<br>TC-014058 → TD-TC-014058.json<br>TC-014064 → TD-TC-014064.json<br>TC-014066 → TD-TC-014066.json<br>TC-014067 → TD-TC-014067.json<br>TC-014068 → TD-TC-014068.json<br>TC-014069 → TD-TC-014069.step1.purchase.json, TD-TC-014069.step2.reversal.json<br>TC-014070 → TD-TC-014070.step1.purchase.json, TD-TC-014070.step2.timeout-reversal.json<br>TC-014073 → TD-TC-014073.step1.purchase.json, TD-TC-014073.step2.timeout-reversal.json<br>TC-014074 → TD-TC-014074.step1.purchase.json, TD-TC-014074.step2.timeout-reversal.json<br>TC-014075 → TD-TC-014075.step1.purchase.json, TD-TC-014075.step2.timeout-reversal.json, TD-TC-014075.step3.timeout-reversal.json, TD-TC-014075.step4.timeout-reversal.json<br>TC-014076 → TD-TC-014076.step1.purchase.json, TD-TC-014076.step2.reversal.json, TD-TC-014076.step3.totals.json<br>TC-014077 → TD-TC-014077.step1.purchase.json, TD-TC-014077.step2.totals.json<br>TC-014078 → TD-TC-014078.json<br>TC-014079 → TD-TC-014079.json<br>TC-014081 → TD-TC-014081.json<br>TC-014082 → TD-TC-014082.json<br>TC-014083 → TD-TC-014083.json<br>TC-014084 → TD-TC-014084.json<br>TC-014085 → TD-TC-014085.json<br>TC-014086 → TD-TC-014086.json<br>TC-014088 → TD-TC-014088.json<br>TC-014089 → TD-TC-014089.json<br>TC-014090 → TD-TC-014090.json<br>TC-014091 → TD-TC-014091.json<br>TC-014097 → TD-TC-014097.json<br>TC-014098 → TD-TC-014098.json<br>TC-014099 → TD-TC-014099.json<br>TC-014100 → TD-TC-014100.step1.purchase.json, TD-TC-014100.step2.reversal.json<br>TC-014101 → TD-TC-014101.step1.purchase.json, TD-TC-014101.step2.timeout-reversal.json<br>TC-014104 → TD-TC-014104.step1.purchase.json, TD-TC-014104.step2.timeout-reversal.json<br>TC-014105 → TD-TC-014105.step1.purchase.json, TD-TC-014105.step2.timeout-reversal.json<br>TC-014106 → TD-TC-014106.step1.purchase.json, TD-TC-014106.step2.timeout-reversal.json, TD-TC-014106.step3.timeout-reversal.json, TD-TC-014106.step4.timeout-reversal.json<br>TC-014107 → TD-TC-014107.step1.purchase.json, TD-TC-014107.step2.reversal.json, TD-TC-014107.step3.totals.json<br>TC-014108 → TD-TC-014108.step1.purchase.json, TD-TC-014108.step2.totals.json<br>TC-014109 → TD-TC-014109.json<br>TC-014110 → TD-TC-014110.json<br>TC-014113 → TD-TC-014113.json<br>TC-014114 → TD-TC-014114.json<br>TC-014115 → TD-TC-014115.json<br>TC-014116 → TD-TC-014116.json<br>TC-014117 → TD-TC-014117.json<br>TC-014118 → TD-TC-014118.json<br>TC-014119 → TD-TC-014119.json<br>TC-014121 → TD-TC-014121.json<br>TC-014122 → TD-TC-014122.json<br>TC-014123 → TD-TC-014123.json<br>TC-014124 → TD-TC-014124.json<br>TC-014130 → TD-TC-014130.json<br>TC-014132 → TD-TC-014132.json<br>TC-014133 → TD-TC-014133.json<br>TC-014134 → TD-TC-014134.json<br>TC-014135 → TD-TC-014135.step1.purchase.json, TD-TC-014135.step2.reversal.json<br>TC-014136 → TD-TC-014136.step1.purchase.json, TD-TC-014136.step2.timeout-reversal.json<br>TC-014139 → TD-TC-014139.step1.purchase.json, TD-TC-014139.step2.timeout-reversal.json<br>TC-014140 → TD-TC-014140.step1.purchase.json, TD-TC-014140.step2.timeout-reversal.json<br>TC-014141 → TD-TC-014141.step1.purchase.json, TD-TC-014141.step2.timeout-reversal.json, TD-TC-014141.step3.timeout-reversal.json, TD-TC-014141.step4.timeout-reversal.json<br>TC-014142 → TD-TC-014142.step1.purchase.json, TD-TC-014142.step2.reversal.json, TD-TC-014142.step3.totals.json<br>TC-014143 → TD-TC-014143.step1.purchase.json, TD-TC-014143.step2.totals.json<br>TC-014144 → TD-TC-014144.json<br>TC-014145 → TD-TC-014145.json<br>TC-014147 → TD-TC-014147.step1.auth-only.json, TD-TC-014147.step2.completion.json<br>TC-014148 → TD-TC-014148.json<br>TC-014151 → TD-TC-014151.step1.auth-only.json, TD-TC-014151.step2.completion.json<br>TC-014152 → TD-TC-014152.step1.auth-only.json, TD-TC-014152.step2.completion.json, TD-TC-014152.step3.reversal.json<br>TC-014153 → TD-TC-014153.step1.auth-only.json, TD-TC-014153.step2.completion.json, TD-TC-014153.step3.timeout-reversal.json<br>TC-014154 → TD-TC-014154.step1.auth-only.json, TD-TC-014154.step2.completion.json<br>TC-014155 → TD-TC-014155.step1.auth-only.json, TD-TC-014155.step2.completion.json<br>TC-014156 → TD-TC-014156.step1.auth-only.json, TD-TC-014156.step2.completion.json, TD-TC-014156.step3.totals.json<br>TC-014157 → TD-TC-014157.step1.auth-only.json, TD-TC-014157.step2.totals.json<br>TC-014161 → TD-TC-014161.json<br>TC-014164 → TD-TC-014164.step1.auth-only.json, TD-TC-014164.step2.completion.json<br>TC-014165 → TD-TC-014165.step1.auth-only.json, TD-TC-014165.step2.completion.json, TD-TC-014165.step3.reversal.json<br>TC-014166 → TD-TC-014166.step1.auth-only.json, TD-TC-014166.step2.completion.json, TD-TC-014166.step3.timeout-reversal.json<br>TC-014167 → TD-TC-014167.step1.auth-only.json, TD-TC-014167.step2.completion.json<br>TC-014168 → TD-TC-014168.step1.auth-only.json, TD-TC-014168.step2.completion.json<br>TC-014169 → TD-TC-014169.step1.auth-only.json, TD-TC-014169.step2.completion.json, TD-TC-014169.step3.totals.json<br>TC-014170 → TD-TC-014170.step1.auth-only.json, TD-TC-014170.step2.totals.json<br>TC-014174 → TD-TC-014174.json<br>TC-014177 → TD-TC-014177.step1.auth-only.json, TD-TC-014177.step2.completion.json<br>TC-014178 → TD-TC-014178.step1.auth-only.json, TD-TC-014178.step2.completion.json, TD-TC-014178.step3.reversal.json<br>TC-014179 → TD-TC-014179.step1.auth-only.json, TD-TC-014179.step2.completion.json, TD-TC-014179.step3.timeout-reversal.json<br>TC-014180 → TD-TC-014180.step1.auth-only.json, TD-TC-014180.step2.completion.json<br>TC-014181 → TD-TC-014181.step1.auth-only.json, TD-TC-014181.step2.completion.json<br>TC-014182 → TD-TC-014182.step1.auth-only.json, TD-TC-014182.step2.completion.json, TD-TC-014182.step3.totals.json<br>TC-014183 → TD-TC-014183.step1.auth-only.json, TD-TC-014183.step2.totals.json<br>TC-014187 → TD-TC-014187.json<br>TC-014190 → TD-TC-014190.step1.auth-only.json, TD-TC-014190.step2.completion.json<br>TC-014191 → TD-TC-014191.step1.auth-only.json, TD-TC-014191.step2.completion.json, TD-TC-014191.step3.reversal.json<br>TC-014192 → TD-TC-014192.step1.auth-only.json, TD-TC-014192.step2.completion.json, TD-TC-014192.step3.timeout-reversal.json<br>TC-014193 → TD-TC-014193.step1.auth-only.json, TD-TC-014193.step2.completion.json<br>TC-014194 → TD-TC-014194.step1.auth-only.json, TD-TC-014194.step2.completion.json<br>TC-014195 → TD-TC-014195.step1.auth-only.json, TD-TC-014195.step2.completion.json, TD-TC-014195.step3.totals.json<br>TC-014196 → TD-TC-014196.step1.auth-only.json, TD-TC-014196.step2.totals.json<br>TC-014200 → TD-TC-014200.json<br>TC-014203 → TD-TC-014203.step1.auth-only.json, TD-TC-014203.step2.completion.json<br>TC-014204 → TD-TC-014204.step1.auth-only.json, TD-TC-014204.step2.completion.json, TD-TC-014204.step3.reversal.json<br>TC-014205 → TD-TC-014205.step1.auth-only.json, TD-TC-014205.step2.completion.json, TD-TC-014205.step3.timeout-reversal.json<br>TC-014206 → TD-TC-014206.step1.auth-only.json, TD-TC-014206.step2.completion.json<br>TC-014207 → TD-TC-014207.step1.auth-only.json, TD-TC-014207.step2.completion.json<br>TC-014208 → TD-TC-014208.step1.auth-only.json, TD-TC-014208.step2.completion.json, TD-TC-014208.step3.totals.json<br>TC-014209 → TD-TC-014209.step1.auth-only.json, TD-TC-014209.step2.totals.json<br>TC-014212 → TD-TC-014212.json<br>TC-014215 → TD-TC-014215.step1.auth-only.json, TD-TC-014215.step2.completion.json<br>TC-014216 → TD-TC-014216.step1.auth-only.json, TD-TC-014216.step2.completion.json, TD-TC-014216.step3.reversal.json<br>TC-014217 → TD-TC-014217.step1.auth-only.json, TD-TC-014217.step2.completion.json, TD-TC-014217.step3.timeout-reversal.json<br>TC-014218 → TD-TC-014218.step1.auth-only.json, TD-TC-014218.step2.completion.json<br>TC-014219 → TD-TC-014219.step1.auth-only.json, TD-TC-014219.step2.completion.json<br>TC-014220 → TD-TC-014220.step1.auth-only.json, TD-TC-014220.step2.completion.json, TD-TC-014220.step3.totals.json<br>TC-014221 → TD-TC-014221.step1.auth-only.json, TD-TC-014221.step2.totals.json<br>TC-014225 → TD-TC-014225.step1.return.json, TD-TC-014225.step2.void-return.json<br>TC-014226 → TD-TC-014226.json<br>TC-014229 → TD-TC-014229.step1.return.json, TD-TC-014229.step2.void-return.json<br>TC-014231 → TD-TC-014231.step1.return.json, TD-TC-014231.step2.void-return.json, TD-TC-014231.step3.totals.json<br>TC-014232 → TD-TC-014232.step1.return.json, TD-TC-014232.step2.totals.json<br>TC-014235 → TD-TC-014235.json<br>TC-014238 → TD-TC-014238.step1.return.json, TD-TC-014238.step2.void-return.json<br>TC-014240 → TD-TC-014240.step1.return.json, TD-TC-014240.step2.void-return.json, TD-TC-014240.step3.totals.json<br>TC-014241 → TD-TC-014241.step1.return.json, TD-TC-014241.step2.totals.json<br>TC-014244 → TD-TC-014244.json<br>TC-014247 → TD-TC-014247.step1.return.json, TD-TC-014247.step2.void-return.json<br>TC-014249 → TD-TC-014249.step1.return.json, TD-TC-014249.step2.void-return.json, TD-TC-014249.step3.totals.json<br>TC-014250 → TD-TC-014250.step1.return.json, TD-TC-014250.step2.totals.json<br>TC-014253 → TD-TC-014253.json<br>TC-014256 → TD-TC-014256.step1.return.json, TD-TC-014256.step2.void-return.json<br>TC-014258 → TD-TC-014258.step1.return.json, TD-TC-014258.step2.void-return.json, TD-TC-014258.step3.totals.json<br>TC-014259 → TD-TC-014259.step1.return.json, TD-TC-014259.step2.totals.json<br>TC-014262 → TD-TC-014262.json<br>TC-014265 → TD-TC-014265.step1.return.json, TD-TC-014265.step2.void-return.json<br>TC-014267 → TD-TC-014267.step1.return.json, TD-TC-014267.step2.void-return.json, TD-TC-014267.step3.totals.json<br>TC-014268 → TD-TC-014268.step1.return.json, TD-TC-014268.step2.totals.json<br>TC-014270 → TD-TC-014270.json<br>TC-014273 → TD-TC-014273.step1.return.json, TD-TC-014273.step2.void-return.json<br>TC-014275 → TD-TC-014275.step1.return.json, TD-TC-014275.step2.void-return.json, TD-TC-014275.step3.totals.json<br>TC-014276 → TD-TC-014276.step1.return.json, TD-TC-014276.step2.totals.json<br>TC-014279 → TD-TC-014279.json<br>TC-014280 → TD-TC-014280.json<br>TC-014281 → TD-TC-014281.json<br>TC-014282 → TD-TC-014282.json<br>TC-014283 → TD-TC-014283.json<br>TC-014284 → TD-TC-014284.json<br>TC-014288 → TD-TC-014288.json<br>TC-014291 → TD-TC-014291.json<br>TC-014294 → TD-TC-014294.json<br>TC-014297 → TD-TC-014297.json<br>TC-014300 → TD-TC-014300.json<br>TC-014301 → TD-TC-014301.json<br>TC-014303 → TD-TC-014303.json<br>TC-014304 → TD-TC-014304.json<br>TC-014306 → TD-TC-014306.json<br>TC-014307 → TD-TC-014307.json<br>TC-014309 → TD-TC-014309.json<br>TC-014310 → TD-TC-014310.json<br>TC-014312 → TD-TC-014312.json<br>TC-014313 → TD-TC-014313.json<br>TC-014315 → TD-TC-014315.json<br>TC-014316 → TD-TC-014316.json<br>TC-014317 → TD-TC-014317.json<br>TC-014318 → TD-TC-014318.json<br>TC-014319 → TD-TC-014319.json<br>TC-014338 → TD-TC-014338.json<br>TC-014339 → TD-TC-014339.json<br>TC-014340 → TD-TC-014340.json<br>TC-014341 → TD-TC-014341.json<br>TC-014342 → TD-TC-014342.json<br>TC-014343 → TD-TC-014343.json<br>TC-014344 → TD-TC-014344.json<br>TC-014345 → TD-TC-014345.json<br>TC-014346 → TD-TC-014346.json<br>TC-014347 → TD-TC-014347.json<br>TC-014348 → TD-TC-014348.json<br>TC-014349 → TD-TC-014349.json<br>TC-014350 → TD-TC-014350.json<br>TC-014351 → TD-TC-014351.json<br>TC-014352 → TD-TC-014352.json<br>TC-014353 → TD-TC-014353.json<br>TC-014354 → TD-TC-014354.json<br>TC-014355 → TD-TC-014355.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0070' has Card Type '070', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-013942.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '070' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013943** (BR6_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013943.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070` ⚠️<br>• **Account Number** = **`5565619745973605`**<br>• **Card Discretionary Block Data** = **`27061012924898189012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139431`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0070' has Card Type '070', not 020 (Credit). ⚠️<br>• **Actual** = `0070` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '070' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '070' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-013943.json line 10](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-013943.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-014081 → TD-TC-014081.json<br>TC-014082 → TD-TC-014082.json<br>TC-014083 → TD-TC-014083.json<br>TC-014084 → TD-TC-014084.json<br>TC-014085 → TD-TC-014085.json<br>TC-014086 → TD-TC-014086.json<br>TC-014088 → TD-TC-014088.json<br>TC-014089 → TD-TC-014089.json<br>TC-014090 → TD-TC-014090.json<br>TC-014091 → TD-TC-014091.json<br>TC-014097 → TD-TC-014097.json<br>TC-014098 → TD-TC-014098.json<br>TC-014099 → TD-TC-014099.json<br>TC-014100 → TD-TC-014100.step1.purchase.json, TD-TC-014100.step2.reversal.json<br>TC-014101 → TD-TC-014101.step1.purchase.json, TD-TC-014101.step2.timeout-reversal.json<br>TC-014104 → TD-TC-014104.step1.purchase.json, TD-TC-014104.step2.timeout-reversal.json<br>TC-014105 → TD-TC-014105.step1.purchase.json, TD-TC-014105.step2.timeout-reversal.json<br>TC-014106 → TD-TC-014106.step1.purchase.json, TD-TC-014106.step2.timeout-reversal.json, TD-TC-014106.step3.timeout-reversal.json, TD-TC-014106.step4.timeout-reversal.json<br>TC-014107 → TD-TC-014107.step1.purchase.json, TD-TC-014107.step2.reversal.json, TD-TC-014107.step3.totals.json<br>TC-014108 → TD-TC-014108.step1.purchase.json, TD-TC-014108.step2.totals.json<br>TC-014109 → TD-TC-014109.json<br>TC-014110 → TD-TC-014110.json<br>TC-014113 → TD-TC-014113.json<br>TC-014200 → TD-TC-014200.json<br>TC-014203 → TD-TC-014203.step1.auth-only.json, TD-TC-014203.step2.completion.json<br>TC-014204 → TD-TC-014204.step1.auth-only.json, TD-TC-014204.step2.completion.json, TD-TC-014204.step3.reversal.json<br>TC-014205 → TD-TC-014205.step1.auth-only.json, TD-TC-014205.step2.completion.json, TD-TC-014205.step3.timeout-reversal.json<br>TC-014206 → TD-TC-014206.step1.auth-only.json, TD-TC-014206.step2.completion.json<br>TC-014207 → TD-TC-014207.step1.auth-only.json, TD-TC-014207.step2.completion.json<br>TC-014208 → TD-TC-014208.step1.auth-only.json, TD-TC-014208.step2.completion.json, TD-TC-014208.step3.totals.json<br>TC-014209 → TD-TC-014209.step1.auth-only.json, TD-TC-014209.step2.totals.json<br>TC-014262 → TD-TC-014262.json<br>TC-014265 → TD-TC-014265.step1.return.json, TD-TC-014265.step2.void-return.json<br>TC-014267 → TD-TC-014267.step1.return.json, TD-TC-014267.step2.void-return.json, TD-TC-014267.step3.totals.json<br>TC-014268 → TD-TC-014268.step1.return.json, TD-TC-014268.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014081** (BR6_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014081.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5533134702435472`**<br>• **Card Discretionary Block Data** = **`0428`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`140811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-014081.json line 58](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-014081.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-013972 → TD-TC-013972.step1.purchase.json, TD-TC-013972.step2.totals.json<br>TC-014011 → TD-TC-014011.step1.purchase.json, TD-TC-014011.step2.totals.json<br>TC-014044 → TD-TC-014044.step1.purchase.json, TD-TC-014044.step2.totals.json<br>TC-014077 → TD-TC-014077.step1.purchase.json, TD-TC-014077.step2.totals.json<br>TC-014108 → TD-TC-014108.step1.purchase.json, TD-TC-014108.step2.totals.json<br>TC-014143 → TD-TC-014143.step1.purchase.json, TD-TC-014143.step2.totals.json<br>TC-014156 → TD-TC-014156.step1.auth-only.json, TD-TC-014156.step2.completion.json, TD-TC-014156.step3.totals.json<br>TC-014157 → TD-TC-014157.step1.auth-only.json, TD-TC-014157.step2.totals.json<br>TC-014169 → TD-TC-014169.step1.auth-only.json, TD-TC-014169.step2.completion.json, TD-TC-014169.step3.totals.json<br>TC-014170 → TD-TC-014170.step1.auth-only.json, TD-TC-014170.step2.totals.json<br>TC-014182 → TD-TC-014182.step1.auth-only.json, TD-TC-014182.step2.completion.json, TD-TC-014182.step3.totals.json<br>TC-014183 → TD-TC-014183.step1.auth-only.json, TD-TC-014183.step2.totals.json<br>TC-014195 → TD-TC-014195.step1.auth-only.json, TD-TC-014195.step2.completion.json, TD-TC-014195.step3.totals.json<br>TC-014196 → TD-TC-014196.step1.auth-only.json, TD-TC-014196.step2.totals.json<br>TC-014208 → TD-TC-014208.step1.auth-only.json, TD-TC-014208.step2.completion.json, TD-TC-014208.step3.totals.json<br>TC-014209 → TD-TC-014209.step1.auth-only.json, TD-TC-014209.step2.totals.json<br>TC-014220 → TD-TC-014220.step1.auth-only.json, TD-TC-014220.step2.completion.json, TD-TC-014220.step3.totals.json<br>TC-014221 → TD-TC-014221.step1.auth-only.json, TD-TC-014221.step2.totals.json<br>TC-014231 → TD-TC-014231.step1.return.json, TD-TC-014231.step2.void-return.json, TD-TC-014231.step3.totals.json<br>TC-014232 → TD-TC-014232.step1.return.json, TD-TC-014232.step2.totals.json<br>TC-014240 → TD-TC-014240.step1.return.json, TD-TC-014240.step2.void-return.json, TD-TC-014240.step3.totals.json<br>TC-014241 → TD-TC-014241.step1.return.json, TD-TC-014241.step2.totals.json<br>TC-014249 → TD-TC-014249.step1.return.json, TD-TC-014249.step2.void-return.json, TD-TC-014249.step3.totals.json<br>TC-014250 → TD-TC-014250.step1.return.json, TD-TC-014250.step2.totals.json<br>TC-014258 → TD-TC-014258.step1.return.json, TD-TC-014258.step2.void-return.json, TD-TC-014258.step3.totals.json<br>TC-014259 → TD-TC-014259.step1.return.json, TD-TC-014259.step2.totals.json<br>TC-014267 → TD-TC-014267.step1.return.json, TD-TC-014267.step2.void-return.json, TD-TC-014267.step3.totals.json<br>TC-014268 → TD-TC-014268.step1.return.json, TD-TC-014268.step2.totals.json<br>TC-014275 → TD-TC-014275.step1.return.json, TD-TC-014275.step2.void-return.json, TD-TC-014275.step3.totals.json<br>TC-014276 → TD-TC-014276.step1.return.json, TD-TC-014276.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013972** (BR6_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-013972.step1.purchase.json`, `TD-TC-013972.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-013972.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5533163714195139`**<br>• **Card Discretionary Block Data** = **`28011012475817106712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-013972.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`XW7OZI7Z`**<br>• **Software Version** = **`6TGF913Q`**<br>• **Firmware Version** = **`A70RV6DJ`**<br>• **Sequence Number** = **`139722`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-013972.step2.totals.json line 20](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-013972.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-013979 → TD-TC-013979.json<br>TC-014341 → TD-TC-014341.json<br>TC-014350 → TD-TC-014350.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013979** (BR6_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-013979.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `070`<br>• **Account Number** = **`5560942469221273`**<br>• **Card Discretionary Block Data** = **`3101`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139791`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-013979.json line 23](<../../../../30_11_11_full_run/valero_fleet/test_data/TD-TC-013979.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-014321 → TD-TC-014321.json<br>TC-014337 → TD-TC-014337.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-013978.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014321** (BR6_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-014321.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5564650322025726`**<br>• **Card Discretionary Block Data** = **`32051017863393029212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`143211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 344](<../../../../30_11_11_full_run/valero_fleet/test_cases/test_cases.jsonl#L344>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**113 TCs** (Main)<br>TC-013964 → TD-TC-013964.step1.purchase.json, TD-TC-013964.step2.reversal.json<br>TC-013965 → TD-TC-013965.step1.purchase.json, TD-TC-013965.step2.timeout-reversal.json<br>TC-013966 → TD-TC-013966.step1.purchase.json, TD-TC-013966.step2.timeout-reversal.json, TD-TC-013966.step3.timeout-reversal.json<br>TC-013968 → TD-TC-013968.step1.purchase.json, TD-TC-013968.step2.timeout-reversal.json<br>TC-013969 → TD-TC-013969.step1.purchase.json, TD-TC-013969.step2.timeout-reversal.json<br>TC-013970 → TD-TC-013970.step1.purchase.json, TD-TC-013970.step2.timeout-reversal.json, TD-TC-013970.step3.timeout-reversal.json, TD-TC-013970.step4.timeout-reversal.json<br>TC-013971 → TD-TC-013971.step1.purchase.json, TD-TC-013971.step2.reversal.json, TD-TC-013971.step3.totals.json<br>TC-013979 → TD-TC-013979.json<br>TC-013981 → TD-TC-013981.json<br>TC-014003 → TD-TC-014003.step1.purchase.json, TD-TC-014003.step2.reversal.json<br>TC-014004 → TD-TC-014004.step1.purchase.json, TD-TC-014004.step2.timeout-reversal.json<br>TC-014005 → TD-TC-014005.step1.purchase.json, TD-TC-014005.step2.timeout-reversal.json, TD-TC-014005.step3.timeout-reversal.json<br>TC-014007 → TD-TC-014007.step1.purchase.json, TD-TC-014007.step2.timeout-reversal.json<br>TC-014008 → TD-TC-014008.step1.purchase.json, TD-TC-014008.step2.timeout-reversal.json<br>TC-014009 → TD-TC-014009.step1.purchase.json, TD-TC-014009.step2.timeout-reversal.json, TD-TC-014009.step3.timeout-reversal.json, TD-TC-014009.step4.timeout-reversal.json<br>TC-014010 → TD-TC-014010.step1.purchase.json, TD-TC-014010.step2.reversal.json, TD-TC-014010.step3.totals.json<br>TC-014036 → TD-TC-014036.step1.purchase.json, TD-TC-014036.step2.reversal.json<br>TC-014037 → TD-TC-014037.step1.purchase.json, TD-TC-014037.step2.timeout-reversal.json<br>TC-014038 → TD-TC-014038.step1.purchase.json, TD-TC-014038.step2.timeout-reversal.json, TD-TC-014038.step3.timeout-reversal.json<br>TC-014040 → TD-TC-014040.step1.purchase.json, TD-TC-014040.step2.timeout-reversal.json<br>TC-014041 → TD-TC-014041.step1.purchase.json, TD-TC-014041.step2.timeout-reversal.json<br>TC-014042 → TD-TC-014042.step1.purchase.json, TD-TC-014042.step2.timeout-reversal.json, TD-TC-014042.step3.timeout-reversal.json, TD-TC-014042.step4.timeout-reversal.json<br>TC-014043 → TD-TC-014043.step1.purchase.json, TD-TC-014043.step2.reversal.json, TD-TC-014043.step3.totals.json<br>TC-014069 → TD-TC-014069.step1.purchase.json, TD-TC-014069.step2.reversal.json<br>TC-014070 → TD-TC-014070.step1.purchase.json, TD-TC-014070.step2.timeout-reversal.json<br>TC-014071 → TD-TC-014071.step1.purchase.json, TD-TC-014071.step2.timeout-reversal.json, TD-TC-014071.step3.timeout-reversal.json<br>TC-014073 → TD-TC-014073.step1.purchase.json, TD-TC-014073.step2.timeout-reversal.json<br>TC-014074 → TD-TC-014074.step1.purchase.json, TD-TC-014074.step2.timeout-reversal.json<br>TC-014075 → TD-TC-014075.step1.purchase.json, TD-TC-014075.step2.timeout-reversal.json, TD-TC-014075.step3.timeout-reversal.json, TD-TC-014075.step4.timeout-reversal.json<br>TC-014076 → TD-TC-014076.step1.purchase.json, TD-TC-014076.step2.reversal.json, TD-TC-014076.step3.totals.json<br>TC-014100 → TD-TC-014100.step1.purchase.json, TD-TC-014100.step2.reversal.json<br>TC-014101 → TD-TC-014101.step1.purchase.json, TD-TC-014101.step2.timeout-reversal.json<br>TC-014102 → TD-TC-014102.step1.purchase.json, TD-TC-014102.step2.timeout-reversal.json, TD-TC-014102.step3.timeout-reversal.json<br>TC-014104 → TD-TC-014104.step1.purchase.json, TD-TC-014104.step2.timeout-reversal.json<br>TC-014105 → TD-TC-014105.step1.purchase.json, TD-TC-014105.step2.timeout-reversal.json<br>TC-014106 → TD-TC-014106.step1.purchase.json, TD-TC-014106.step2.timeout-reversal.json, TD-TC-014106.step3.timeout-reversal.json, TD-TC-014106.step4.timeout-reversal.json<br>TC-014107 → TD-TC-014107.step1.purchase.json, TD-TC-014107.step2.reversal.json, TD-TC-014107.step3.totals.json<br>TC-014135 → TD-TC-014135.step1.purchase.json, TD-TC-014135.step2.reversal.json<br>TC-014136 → TD-TC-014136.step1.purchase.json, TD-TC-014136.step2.timeout-reversal.json<br>TC-014137 → TD-TC-014137.step1.purchase.json, TD-TC-014137.step2.timeout-reversal.json, TD-TC-014137.step3.timeout-reversal.json<br>TC-014139 → TD-TC-014139.step1.purchase.json, TD-TC-014139.step2.timeout-reversal.json<br>TC-014140 → TD-TC-014140.step1.purchase.json, TD-TC-014140.step2.timeout-reversal.json<br>TC-014141 → TD-TC-014141.step1.purchase.json, TD-TC-014141.step2.timeout-reversal.json, TD-TC-014141.step3.timeout-reversal.json, TD-TC-014141.step4.timeout-reversal.json<br>TC-014142 → TD-TC-014142.step1.purchase.json, TD-TC-014142.step2.reversal.json, TD-TC-014142.step3.totals.json<br>TC-014152 → TD-TC-014152.step1.auth-only.json, TD-TC-014152.step2.completion.json, TD-TC-014152.step3.reversal.json<br>TC-014153 → TD-TC-014153.step1.auth-only.json, TD-TC-014153.step2.completion.json, TD-TC-014153.step3.timeout-reversal.json<br>TC-014165 → TD-TC-014165.step1.auth-only.json, TD-TC-014165.step2.completion.json, TD-TC-014165.step3.reversal.json<br>TC-014166 → TD-TC-014166.step1.auth-only.json, TD-TC-014166.step2.completion.json, TD-TC-014166.step3.timeout-reversal.json<br>TC-014178 → TD-TC-014178.step1.auth-only.json, TD-TC-014178.step2.completion.json, TD-TC-014178.step3.reversal.json<br>TC-014179 → TD-TC-014179.step1.auth-only.json, TD-TC-014179.step2.completion.json, TD-TC-014179.step3.timeout-reversal.json<br>TC-014191 → TD-TC-014191.step1.auth-only.json, TD-TC-014191.step2.completion.json, TD-TC-014191.step3.reversal.json<br>TC-014192 → TD-TC-014192.step1.auth-only.json, TD-TC-014192.step2.completion.json, TD-TC-014192.step3.timeout-reversal.json<br>TC-014204 → TD-TC-014204.step1.auth-only.json, TD-TC-014204.step2.completion.json, TD-TC-014204.step3.reversal.json<br>TC-014205 → TD-TC-014205.step1.auth-only.json, TD-TC-014205.step2.completion.json, TD-TC-014205.step3.timeout-reversal.json<br>TC-014216 → TD-TC-014216.step1.auth-only.json, TD-TC-014216.step2.completion.json, TD-TC-014216.step3.reversal.json<br>TC-014217 → TD-TC-014217.step1.auth-only.json, TD-TC-014217.step2.completion.json, TD-TC-014217.step3.timeout-reversal.json<br>TC-014225 → TD-TC-014225.step1.return.json, TD-TC-014225.step2.void-return.json<br>TC-014226 → TD-TC-014226.json<br>TC-014227 → TD-TC-014227.step1.return.json, TD-TC-014227.step2.void-return.json<br>TC-014228 → TD-TC-014228.step1.return.json, TD-TC-014228.step2.void-return.json<br>TC-014229 → TD-TC-014229.step1.return.json, TD-TC-014229.step2.void-return.json<br>TC-014230 → TD-TC-014230.step1.return.json, TD-TC-014230.step2.void-return.json, TD-TC-014230.step3.void-return.json<br>TC-014231 → TD-TC-014231.step1.return.json, TD-TC-014231.step2.void-return.json, TD-TC-014231.step3.totals.json<br>TC-014232 → TD-TC-014232.step1.return.json, TD-TC-014232.step2.totals.json<br>TC-014235 → TD-TC-014235.json<br>TC-014236 → TD-TC-014236.step1.return.json, TD-TC-014236.step2.void-return.json<br>TC-014237 → TD-TC-014237.step1.return.json, TD-TC-014237.step2.void-return.json<br>TC-014238 → TD-TC-014238.step1.return.json, TD-TC-014238.step2.void-return.json<br>TC-014239 → TD-TC-014239.step1.return.json, TD-TC-014239.step2.void-return.json, TD-TC-014239.step3.void-return.json<br>TC-014240 → TD-TC-014240.step1.return.json, TD-TC-014240.step2.void-return.json, TD-TC-014240.step3.totals.json<br>TC-014241 → TD-TC-014241.step1.return.json, TD-TC-014241.step2.totals.json<br>TC-014244 → TD-TC-014244.json<br>TC-014245 → TD-TC-014245.step1.return.json, TD-TC-014245.step2.void-return.json<br>TC-014246 → TD-TC-014246.step1.return.json, TD-TC-014246.step2.void-return.json<br>TC-014247 → TD-TC-014247.step1.return.json, TD-TC-014247.step2.void-return.json<br>TC-014248 → TD-TC-014248.step1.return.json, TD-TC-014248.step2.void-return.json, TD-TC-014248.step3.void-return.json<br>TC-014249 → TD-TC-014249.step1.return.json, TD-TC-014249.step2.void-return.json, TD-TC-014249.step3.totals.json<br>TC-014250 → TD-TC-014250.step1.return.json, TD-TC-014250.step2.totals.json<br>TC-014253 → TD-TC-014253.json<br>TC-014254 → TD-TC-014254.step1.return.json, TD-TC-014254.step2.void-return.json<br>TC-014255 → TD-TC-014255.step1.return.json, TD-TC-014255.step2.void-return.json<br>TC-014256 → TD-TC-014256.step1.return.json, TD-TC-014256.step2.void-return.json<br>TC-014257 → TD-TC-014257.step1.return.json, TD-TC-014257.step2.void-return.json, TD-TC-014257.step3.void-return.json<br>TC-014258 → TD-TC-014258.step1.return.json, TD-TC-014258.step2.void-return.json, TD-TC-014258.step3.totals.json<br>TC-014259 → TD-TC-014259.step1.return.json, TD-TC-014259.step2.totals.json<br>TC-014262 → TD-TC-014262.json<br>TC-014263 → TD-TC-014263.step1.return.json, TD-TC-014263.step2.void-return.json<br>TC-014264 → TD-TC-014264.step1.return.json, TD-TC-014264.step2.void-return.json<br>TC-014265 → TD-TC-014265.step1.return.json, TD-TC-014265.step2.void-return.json<br>TC-014266 → TD-TC-014266.step1.return.json, TD-TC-014266.step2.void-return.json, TD-TC-014266.step3.void-return.json<br>TC-014267 → TD-TC-014267.step1.return.json, TD-TC-014267.step2.void-return.json, TD-TC-014267.step3.totals.json<br>TC-014268 → TD-TC-014268.step1.return.json, TD-TC-014268.step2.totals.json<br>TC-014270 → TD-TC-014270.json<br>TC-014271 → TD-TC-014271.step1.return.json, TD-TC-014271.step2.void-return.json<br>TC-014272 → TD-TC-014272.step1.return.json, TD-TC-014272.step2.void-return.json<br>TC-014273 → TD-TC-014273.step1.return.json, TD-TC-014273.step2.void-return.json<br>TC-014274 → TD-TC-014274.step1.return.json, TD-TC-014274.step2.void-return.json, TD-TC-014274.step3.void-return.json<br>TC-014275 → TD-TC-014275.step1.return.json, TD-TC-014275.step2.void-return.json, TD-TC-014275.step3.totals.json<br>TC-014276 → TD-TC-014276.step1.return.json, TD-TC-014276.step2.totals.json<br>TC-014286 → TD-TC-014286.step1.purchase.json, TD-TC-014286.step2.reversal.json, TD-TC-014286.step3.reversal.json<br>TC-014289 → TD-TC-014289.step1.purchase.json, TD-TC-014289.step2.reversal.json, TD-TC-014289.step3.reversal.json<br>TC-014292 → TD-TC-014292.step1.purchase.json, TD-TC-014292.step2.reversal.json, TD-TC-014292.step3.reversal.json<br>TC-014295 → TD-TC-014295.step1.purchase.json, TD-TC-014295.step2.reversal.json, TD-TC-014295.step3.reversal.json<br>TC-014298 → TD-TC-014298.step1.purchase.json, TD-TC-014298.step2.reversal.json, TD-TC-014298.step3.reversal.json<br>TC-014315 → TD-TC-014315.json<br>TC-014316 → TD-TC-014316.json<br>TC-014317 → TD-TC-014317.json<br>TC-014318 → TD-TC-014318.json<br>TC-014319 → TD-TC-014319.json<br>TC-014341 → TD-TC-014341.json<br>TC-014342 → TD-TC-014342.json<br>TC-014350 → TD-TC-014350.json<br>TC-014351 → TD-TC-014351.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-013942.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013964** (BR6_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-013964.step1.purchase.json`, `TD-TC-013964.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-013964.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5560857203398536`**<br>• **Card Discretionary Block Data** = **`27071019507142106312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139641`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-013964.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `070`<br>• **Account Number** = **`5560857203398536`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139641`**<br>• **Approval Number** = **`JU9TXK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/valero_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**40 TCs** (Main)<br>TC-013943 → TD-TC-013943.json<br>TC-013950 → TD-TC-013950.json<br>TC-013959 → TD-TC-013959.json<br>TC-013982 → TD-TC-013982.json<br>TC-013989 → TD-TC-013989.json<br>TC-013990 → TD-TC-013990.json<br>TC-013998 → TD-TC-013998.json<br>TC-014015 → TD-TC-014015.json<br>TC-014022 → TD-TC-014022.json<br>TC-014023 → TD-TC-014023.json<br>TC-014031 → TD-TC-014031.json<br>TC-014048 → TD-TC-014048.json<br>TC-014055 → TD-TC-014055.json<br>TC-014056 → TD-TC-014056.json<br>TC-014064 → TD-TC-014064.json<br>TC-014081 → TD-TC-014081.json<br>TC-014088 → TD-TC-014088.json<br>TC-014089 → TD-TC-014089.json<br>TC-014097 → TD-TC-014097.json<br>TC-014114 → TD-TC-014114.json<br>TC-014121 → TD-TC-014121.json<br>TC-014122 → TD-TC-014122.json<br>TC-014130 → TD-TC-014130.json<br>TC-014321 → TD-TC-014321.json<br>TC-014322 → TD-TC-014322.json<br>TC-014323 → TD-TC-014323.json<br>TC-014324 → TD-TC-014324.json<br>TC-014325 → TD-TC-014325.json<br>TC-014326 → TD-TC-014326.json<br>TC-014327 → TD-TC-014327.json<br>TC-014328 → TD-TC-014328.json<br>TC-014329 → TD-TC-014329.json<br>TC-014330 → TD-TC-014330.json<br>TC-014331 → TD-TC-014331.json<br>TC-014332 → TD-TC-014332.json<br>TC-014333 → TD-TC-014333.json<br>TC-014334 → TD-TC-014334.json<br>TC-014335 → TD-TC-014335.json<br>TC-014336 → TD-TC-014336.json<br>TC-014337 → TD-TC-014337.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013943** (BR6_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-013943.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5565619745973605`**<br>• **Card Discretionary Block Data** = **`27061012924898189012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139431`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/valero_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**5 TCs** (Main)<br>TC-013990 → TD-TC-013990.json<br>TC-014023 → TD-TC-014023.json<br>TC-014056 → TD-TC-014056.json<br>TC-014089 → TD-TC-014089.json<br>TC-014122 → TD-TC-014122.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-02`

</td>
<td align="left" valign="top">

**The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite p.584 instead of p.583.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 14](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013990** (BR6_TS2_TC8)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 042 Cardholder Language<br>**File:** `TD-TC-013990.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `070`<br>• **Account Number** = **`5532841881609963`**<br>• **Card Discretionary Block Data** = **`32082013994944006212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`139901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `035`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `042` **Cardholder Language**: Length = **`003`**, Data = **`eng`**<br><br>**The question.** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). ⚠️<br>• **Actual** = `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." ⚠️<br>• **Expected** = Cite p.584 instead of p.583.<br><br>**Corrected version.** Cite p.584 instead of p.583.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 44](<../../../../30_11_11_full_run/valero_fleet/test_cases/test_cases.jsonl#L44>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-013942`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 → Table 078/14.**<br><br>Worklist main A1 (30-11): rule ELEM-B-RULE-140 read; opened TD-TC-013942/43/44: Segment 102 carries Non-Fuel product 400 (App. F General merchandise) on card type 070 Valero Fleet and no Table 078 is sent; the rule targets 'especially MasterCard Enhanced Fleet EMV', so whether it applies to Valero Fleet is not decided.<br><br>**Action:** Table 078 sub-table 14 for Non-Fuel products (especially MC Enhanced Fleet EMV)<br><br>**Recorded review:** `d3bb2893`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013942** (BR6_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-013942.step1.purchase.json`, `TD-TC-013942.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 → Table 078/14`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 product 400 (General merchandise), no Table 078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): rule ELEM-B-RULE-140 read; opened TD-TC-013942/43/44: Segment 102 carries Non-Fuel product 400 (App. F General merchandise) on card type 070 Valero Fleet and no Table 078 is sent; the rule targets 'especially MasterCard Enhanced Fleet EMV', so whether it applies to Valero Fleet is not decided. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 for Non-Fuel products (especially MC Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A8 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `385e9066`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A9 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `52238baa`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A10 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `e14e34ac`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A11 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `b8de9c13`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A12 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `a9bd05b1`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A13 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `ef7a06fc`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A14 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `2559e150`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-014081/82/83: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-013978`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-013978 (Txn Type C, card 070). The validator cites the credit list (10.1.2, p.81); for fleet cards ATL105 2026-3 PDF p.121 (10.6) only refers to the Petroleum Industry Processing Specifications, so ATL105 neither states nor denies the premise.<br><br>**Action:** premise stated in ATL105<br><br>**Recorded review:** `9dfba190`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013978** (BR6_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Valero Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-013978.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C070`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on Valero Fleet 'not supported'` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-013978 (Txn Type C, card 070). The validator cites the credit list (10.1.2, p.81); for fleet cards ATL105 2026-3 PDF p.121 (10.6) only refers to the Petroleum Industry Processing Specifications, so ATL105 neither states nor denies the premise. ⚠️<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-013942`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-013942 record: response_code tier INFER, value null, acceptable_values 0/2, note 'the spec names no single code for this transaction' - several codes without a stated host setup (precedent C-04).<br><br>**Action:** one Response Code<br><br>**Recorded review:** `a802d2ac`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013942** (BR6_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-013942.step1.purchase.json`, `TD-TC-013942.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `INFER, value null, acceptable 0/2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-013942 record: response_code tier INFER, value null, acceptable_values 0/2, note 'the spec names no single code for this transaction' - several codes without a stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-014081`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-014081.json: COF purchase (Table 005 = 101, Table 032 08001C) sends expiry 0428; ATL105 does not state the expiry format for stored credentials (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `ee4917f1`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014081** (BR6_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-014081.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0428` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-014081.json: COF purchase (Table 005 = 101, Table 032 08001C) sends expiry 0428; ATL105 does not state the expiry format for stored credentials (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-014156`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened TD-TC-014156 steps 1-3 (auth only, completion, totals with FL only); no rule opened decides whether the AO bucket is still sent after the authorization is completed (precedent S-xx).<br><br>**Action:** AO bucket rule after completion<br><br>**Recorded review:** `4665a36f`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014156** (BR6_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-014156.step1.auth-only.json`, `TD-TC-014156.step2.completion.json`, `TD-TC-014156.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only FL bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-014156 steps 1-3 (auth only, completion, totals with FL only); no rule opened decides whether the AO bucket is still sent after the authorization is completed (precedent S-xx). ⚠️<br><br>**Step 4: Action.** AO bucket rule after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-014232`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened TD-TC-014232 steps 1-2: Merchandise Return 1500 then totals; CODE-RULE-052 gives a return -amount so the net is negative, but ATL105 defines no sign for totals amounts (precedent S-xx).<br><br>**Action:** sign of negative net totals<br><br>**Recorded review:** `1edc39fe`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-014232** (BR6_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-014232.step1.return.json`, `TD-TC-014232.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `FL count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-014232 steps 1-2: Merchandise Return 1500 then totals; CODE-RULE-052 gives a return -amount so the net is negative, but ATL105 defines no sign for totals amounts (precedent S-xx). ⚠️<br><br>**Step 4: Action.** sign of negative net totals

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-013958 → TD-TC-013958.step1.purchase.json, TD-TC-013958.step2.timeout-reversal.json<br>TC-013995 → TD-TC-013995.step1.purchase.json, TD-TC-013995.step2.reversal.json<br>TC-013997 → TD-TC-013997.step1.purchase.json, TD-TC-013997.step2.timeout-reversal.json<br>TC-014028 → TD-TC-014028.step1.purchase.json, TD-TC-014028.step2.reversal.json<br>TC-014030 → TD-TC-014030.step1.purchase.json, TD-TC-014030.step2.timeout-reversal.json<br>TC-014061 → TD-TC-014061.step1.purchase.json, TD-TC-014061.step2.reversal.json<br>TC-014063 → TD-TC-014063.step1.purchase.json, TD-TC-014063.step2.timeout-reversal.json<br>TC-014094 → TD-TC-014094.step1.purchase.json, TD-TC-014094.step2.reversal.json<br>TC-014096 → TD-TC-014096.step1.purchase.json, TD-TC-014096.step2.timeout-reversal.json<br>TC-014127 → TD-TC-014127.step1.purchase.json, TD-TC-014127.step2.reversal.json<br>TC-014129 → TD-TC-014129.step1.purchase.json, TD-TC-014129.step2.timeout-reversal.json<br>TC-014150 → TD-TC-014150.step1.auth-only.json, TD-TC-014150.step2.completion.json<br>TC-014163 → TD-TC-014163.step1.auth-only.json, TD-TC-014163.step2.completion.json<br>TC-014176 → TD-TC-014176.step1.auth-only.json, TD-TC-014176.step2.completion.json<br>TC-014189 → TD-TC-014189.step1.auth-only.json, TD-TC-014189.step2.completion.json<br>TC-014202 → TD-TC-014202.step1.auth-only.json, TD-TC-014202.step2.completion.json<br>TC-014214 → TD-TC-014214.step1.auth-only.json, TD-TC-014214.step2.completion.json<br>TC-014228 → TD-TC-014228.step1.return.json, TD-TC-014228.step2.void-return.json<br>TC-014237 → TD-TC-014237.step1.return.json, TD-TC-014237.step2.void-return.json<br>TC-014246 → TD-TC-014246.step1.return.json, TD-TC-014246.step2.void-return.json<br>TC-014255 → TD-TC-014255.step1.return.json, TD-TC-014255.step2.void-return.json<br>TC-014264 → TD-TC-014264.step1.return.json, TD-TC-014264.step2.void-return.json<br>TC-014272 → TD-TC-014272.step1.return.json, TD-TC-014272.step2.void-return.json<br>TC-014331 → TD-TC-014331.json<br>TC-014332 → TD-TC-014332.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013958** (BR6_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-013958.step1.purchase.json`, `TD-TC-013958.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-013958.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-013955`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-013955 steps 1-2: Prompt Codes 0070 and 8070 use card type 070, listed in Appendix E-2b as 'Valero Fleet Fleet' (code E-2b, compendium p.274); the validator expects 020 Credit, which does not apply to a Valero Fleet card.<br><br>**Conclusion:** valid: Txn Type 0/8 + card type 070<br><br>**Recorded review:** `14d19d83`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013955** (BR6_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-013955.step1.purchase.json`, `TD-TC-013955.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0070 / 8070` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-013955 steps 1-2: Prompt Codes 0070 and 8070 use card type 070, listed in Appendix E-2b as 'Valero Fleet Fleet' (code E-2b, compendium p.274); the validator expects 020 Credit, which does not apply to a Valero Fleet card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** valid: Txn Type 0/8 + card type 070

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-013942`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-013942 steps 1-2: Prompt Codes 0070/8070 combine valid Transaction Types with card type 070 'Valero Fleet Fleet' from Appendix E-2b (compendium p.274); the 'not 020 Credit' reason does not apply to this card.<br><br>**Conclusion:** valid: Txn Type 0/8 + card type 070<br><br>**Recorded review:** `718ea78b`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013942** (BR6_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-013942.step1.purchase.json`, `TD-TC-013942.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0070 / 8070` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-013942 steps 1-2: Prompt Codes 0070/8070 combine valid Transaction Types with card type 070 'Valero Fleet Fleet' from Appendix E-2b (compendium p.274); the 'not 020 Credit' reason does not apply to this card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** valid: Txn Type 0/8 + card type 070

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**Main**<br>`TC-013956`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-013956 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br><br>**Conclusion:** second terminal of the merchant<br><br>**Recorded review:** `54959f6e`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/valero_fleet/Valero_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-013956** (BR6_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Valero Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-013956.step1.purchase.json`, `TD-TC-013956.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-013956 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second terminal of the merchant

</td>
</tr>
</tbody>
</table>
