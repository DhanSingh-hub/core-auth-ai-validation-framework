# Run Set 30-11-2026: Defect Sheet (WEX ISO Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/wex_iso_fleet/test_cases/test_cases.jsonl>) (379 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/wex_iso_fleet/test_data>) (620 files)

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

**Main:** `atl105-full-generated-565ef97687`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `wex_iso_fleet:main:20261201-160746-76bbe7` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 377

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [WEX_ISO_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md>) · easy-read: [WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md>)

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

15-24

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

25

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (9 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

15-24

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

25

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 4 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `wex_iso_fleet@20261201-160746-76bbe7`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-037805 → TD-TC-037805.step1.purchase.json, TD-TC-037805.step2.reversal.json<br>TC-037806 → TD-TC-037806.step1.purchase.json, TD-TC-037806.step2.reversal.json<br>TC-037807 → TD-TC-037807.step1.purchase.json, TD-TC-037807.step2.timeout-reversal.json<br>TC-037808 → TD-TC-037808.step1.purchase.json, TD-TC-037808.step2.timeout-reversal.json<br>TC-037814 → TD-TC-037814.step1.purchase.json, TD-TC-037814.step2.reversal.json<br>TC-037815 → TD-TC-037815.step1.purchase.json, TD-TC-037815.step2.timeout-reversal.json<br>TC-037816 → TD-TC-037816.step1.purchase.json, TD-TC-037816.step2.timeout-reversal.json, TD-TC-037816.step3.timeout-reversal.json<br>TC-037817 → TD-TC-037817.step1.purchase.json, TD-TC-037817.step2.timeout-reversal.json<br>TC-037818 → TD-TC-037818.step1.purchase.json, TD-TC-037818.step2.timeout-reversal.json<br>TC-037819 → TD-TC-037819.step1.purchase.json, TD-TC-037819.step2.timeout-reversal.json<br>TC-037820 → TD-TC-037820.step1.purchase.json, TD-TC-037820.step2.timeout-reversal.json, TD-TC-037820.step3.timeout-reversal.json, TD-TC-037820.step4.timeout-reversal.json<br>TC-037821 → TD-TC-037821.step1.purchase.json, TD-TC-037821.step2.reversal.json, TD-TC-037821.step3.totals.json<br>TC-037838 → TD-TC-037838.step1.purchase.json, TD-TC-037838.step2.reversal.json<br>TC-037839 → TD-TC-037839.step1.purchase.json, TD-TC-037839.step2.reversal.json<br>TC-037840 → TD-TC-037840.step1.purchase.json, TD-TC-037840.step2.timeout-reversal.json<br>TC-037841 → TD-TC-037841.step1.purchase.json, TD-TC-037841.step2.timeout-reversal.json<br>TC-037847 → TD-TC-037847.step1.purchase.json, TD-TC-037847.step2.reversal.json<br>TC-037848 → TD-TC-037848.step1.purchase.json, TD-TC-037848.step2.timeout-reversal.json<br>TC-037849 → TD-TC-037849.step1.purchase.json, TD-TC-037849.step2.timeout-reversal.json, TD-TC-037849.step3.timeout-reversal.json<br>TC-037850 → TD-TC-037850.step1.purchase.json, TD-TC-037850.step2.timeout-reversal.json<br>TC-037851 → TD-TC-037851.step1.purchase.json, TD-TC-037851.step2.timeout-reversal.json<br>TC-037852 → TD-TC-037852.step1.purchase.json, TD-TC-037852.step2.timeout-reversal.json<br>TC-037853 → TD-TC-037853.step1.purchase.json, TD-TC-037853.step2.timeout-reversal.json, TD-TC-037853.step3.timeout-reversal.json, TD-TC-037853.step4.timeout-reversal.json<br>TC-037854 → TD-TC-037854.step1.purchase.json, TD-TC-037854.step2.reversal.json, TD-TC-037854.step3.totals.json<br>TC-037871 → TD-TC-037871.step1.purchase.json, TD-TC-037871.step2.reversal.json<br>TC-037872 → TD-TC-037872.step1.purchase.json, TD-TC-037872.step2.reversal.json<br>TC-037873 → TD-TC-037873.step1.purchase.json, TD-TC-037873.step2.timeout-reversal.json<br>TC-037874 → TD-TC-037874.step1.purchase.json, TD-TC-037874.step2.timeout-reversal.json<br>TC-037878 → TD-TC-037878.step1.purchase.json, TD-TC-037878.step2.reversal.json<br>TC-037879 → TD-TC-037879.step1.purchase.json, TD-TC-037879.step2.timeout-reversal.json<br>TC-037880 → TD-TC-037880.step1.purchase.json, TD-TC-037880.step2.timeout-reversal.json, TD-TC-037880.step3.timeout-reversal.json<br>TC-037881 → TD-TC-037881.step1.purchase.json, TD-TC-037881.step2.timeout-reversal.json<br>TC-037882 → TD-TC-037882.step1.purchase.json, TD-TC-037882.step2.timeout-reversal.json<br>TC-037883 → TD-TC-037883.step1.purchase.json, TD-TC-037883.step2.timeout-reversal.json<br>TC-037884 → TD-TC-037884.step1.purchase.json, TD-TC-037884.step2.timeout-reversal.json, TD-TC-037884.step3.timeout-reversal.json, TD-TC-037884.step4.timeout-reversal.json<br>TC-037885 → TD-TC-037885.step1.purchase.json, TD-TC-037885.step2.reversal.json, TD-TC-037885.step3.totals.json<br>TC-037956 → TD-TC-037956.step1.auth-only.json, TD-TC-037956.step2.completion.json, TD-TC-037956.step3.reversal.json<br>TC-037957 → TD-TC-037957.step1.auth-only.json, TD-TC-037957.step2.completion.json, TD-TC-037957.step3.timeout-reversal.json<br>TC-037969 → TD-TC-037969.step1.auth-only.json, TD-TC-037969.step2.completion.json, TD-TC-037969.step3.reversal.json<br>TC-037970 → TD-TC-037970.step1.auth-only.json, TD-TC-037970.step2.completion.json, TD-TC-037970.step3.timeout-reversal.json<br>TC-037982 → TD-TC-037982.step1.auth-only.json, TD-TC-037982.step2.completion.json, TD-TC-037982.step3.reversal.json<br>TC-037983 → TD-TC-037983.step1.auth-only.json, TD-TC-037983.step2.completion.json, TD-TC-037983.step3.timeout-reversal.json<br>TC-038023 → TD-TC-038023.step1.return.json, TD-TC-038023.step2.void-return.json<br>TC-038024 → TD-TC-038024.step1.return.json, TD-TC-038024.step2.void-return.json<br>TC-038025 → TD-TC-038025.step1.return.json, TD-TC-038025.step2.void-return.json<br>TC-038026 → TD-TC-038026.step1.return.json, TD-TC-038026.step2.void-return.json, TD-TC-038026.step3.void-return.json<br>TC-038027 → TD-TC-038027.step1.return.json, TD-TC-038027.step2.void-return.json, TD-TC-038027.step3.totals.json<br>TC-038032 → TD-TC-038032.step1.return.json, TD-TC-038032.step2.void-return.json<br>TC-038033 → TD-TC-038033.step1.return.json, TD-TC-038033.step2.void-return.json<br>TC-038034 → TD-TC-038034.step1.return.json, TD-TC-038034.step2.void-return.json<br>TC-038035 → TD-TC-038035.step1.return.json, TD-TC-038035.step2.void-return.json, TD-TC-038035.step3.void-return.json<br>TC-038036 → TD-TC-038036.step1.return.json, TD-TC-038036.step2.void-return.json, TD-TC-038036.step3.totals.json<br>TC-038041 → TD-TC-038041.step1.return.json, TD-TC-038041.step2.void-return.json<br>TC-038042 → TD-TC-038042.step1.return.json, TD-TC-038042.step2.void-return.json<br>TC-038043 → TD-TC-038043.step1.return.json, TD-TC-038043.step2.void-return.json<br>TC-038044 → TD-TC-038044.step1.return.json, TD-TC-038044.step2.void-return.json, TD-TC-038044.step3.void-return.json<br>TC-038045 → TD-TC-038045.step1.return.json, TD-TC-038045.step2.void-return.json, TD-TC-038045.step3.totals.json<br>TC-038070 → TD-TC-038070.step1.purchase.json, TD-TC-038070.step2.reversal.json, TD-TC-038070.step3.reversal.json<br>TC-038073 → TD-TC-038073.step1.purchase.json, TD-TC-038073.step2.reversal.json, TD-TC-038073.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0130' (January 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3001'; the file repeats '0130', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3001 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037805** (BR63_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-037805.step1.purchase.json`, `TD-TC-037805.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037805.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532686890672894`**<br>• **Card Discretionary Block Data** = **`0130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`378051`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037805.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532686890672894`**<br>• **Card Discretionary Block Data** = **`0130`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`LJQQW4`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0130' (January 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3001'; the file repeats '0130', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `0130` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3001` - the expiry as YYMM (the original's MMYY `0130` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3001 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-037805.step2.reversal.json line 15](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-037805.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-037934 → TD-TC-037934.step1.auth-only.json, TD-TC-037934.step2.completion.json, TD-TC-037934.step3.totals.json<br>TC-037935 → TD-TC-037935.step1.auth-only.json, TD-TC-037935.step2.totals.json<br>TC-037947 → TD-TC-037947.step1.auth-only.json, TD-TC-037947.step2.completion.json, TD-TC-037947.step3.totals.json<br>TC-037948 → TD-TC-037948.step1.auth-only.json, TD-TC-037948.step2.totals.json<br>TC-037960 → TD-TC-037960.step1.auth-only.json, TD-TC-037960.step2.completion.json, TD-TC-037960.step3.totals.json<br>TC-037961 → TD-TC-037961.step1.auth-only.json, TD-TC-037961.step2.totals.json<br>TC-037973 → TD-TC-037973.step1.auth-only.json, TD-TC-037973.step2.completion.json, TD-TC-037973.step3.totals.json<br>TC-037974 → TD-TC-037974.step1.auth-only.json, TD-TC-037974.step2.totals.json<br>TC-037986 → TD-TC-037986.step1.auth-only.json, TD-TC-037986.step2.completion.json, TD-TC-037986.step3.totals.json<br>TC-037987 → TD-TC-037987.step1.auth-only.json, TD-TC-037987.step2.totals.json<br>TC-037998 → TD-TC-037998.step1.auth-only.json, TD-TC-037998.step2.completion.json, TD-TC-037998.step3.totals.json<br>TC-037999 → TD-TC-037999.step1.auth-only.json, TD-TC-037999.step2.totals.json<br>TC-038009 → TD-TC-038009.step1.return.json, TD-TC-038009.step2.void-return.json, TD-TC-038009.step3.totals.json<br>TC-038018 → TD-TC-038018.step1.return.json, TD-TC-038018.step2.void-return.json, TD-TC-038018.step3.totals.json<br>TC-038027 → TD-TC-038027.step1.return.json, TD-TC-038027.step2.void-return.json, TD-TC-038027.step3.totals.json<br>TC-038036 → TD-TC-038036.step1.return.json, TD-TC-038036.step2.void-return.json, TD-TC-038036.step3.totals.json<br>TC-038045 → TD-TC-038045.step1.return.json, TD-TC-038045.step2.void-return.json, TD-TC-038045.step3.totals.json<br>TC-038053 → TD-TC-038053.step1.return.json, TD-TC-038053.step2.void-return.json, TD-TC-038053.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037934** (BR63_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-037934.step1.auth-only.json`, `TD-TC-037934.step2.completion.json`, `TD-TC-037934.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037934.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5560907262179101`**<br>• **Card Discretionary Block Data** = **`30031011852202206512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`379341`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037934.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560907262179101`**<br>• **Card Discretionary Block Data** = **`3003`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`379341`**<br>• **Approval Number** = **`OAWCLA`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-037934.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4W4XFJQT`**<br>• **Software Version** = **`T4ABVN0E`**<br>• **Firmware Version** = **`OWYYJQTN`**<br>• **Sequence Number** = **`379342`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-037934.step3.totals.json line 5](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-037934.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**116 TCs** (Main)<br>TC-037734 → TD-TC-037734.step1.purchase.json, TD-TC-037734.step2.reversal.json<br>TC-037735 → TD-TC-037735.step1.purchase.json, TD-TC-037735.step2.timeout-reversal.json<br>TC-037736 → TD-TC-037736.step1.purchase.json, TD-TC-037736.step2.timeout-reversal.json<br>TC-037744 → TD-TC-037744.step1.purchase.json, TD-TC-037744.step2.timeout-reversal.json, TD-TC-037744.step3.timeout-reversal.json<br>TC-037745 → TD-TC-037745.step1.purchase.json, TD-TC-037745.step2.timeout-reversal.json<br>TC-037756 → TD-TC-037756.json<br>TC-037758 → TD-TC-037758.json<br>TC-037772 → TD-TC-037772.step1.purchase.json, TD-TC-037772.step2.reversal.json<br>TC-037773 → TD-TC-037773.step1.purchase.json, TD-TC-037773.step2.reversal.json<br>TC-037774 → TD-TC-037774.step1.purchase.json, TD-TC-037774.step2.timeout-reversal.json<br>TC-037775 → TD-TC-037775.step1.purchase.json, TD-TC-037775.step2.timeout-reversal.json<br>TC-037783 → TD-TC-037783.step1.purchase.json, TD-TC-037783.step2.timeout-reversal.json, TD-TC-037783.step3.timeout-reversal.json<br>TC-037784 → TD-TC-037784.step1.purchase.json, TD-TC-037784.step2.timeout-reversal.json<br>TC-037805 → TD-TC-037805.step1.purchase.json, TD-TC-037805.step2.reversal.json<br>TC-037806 → TD-TC-037806.step1.purchase.json, TD-TC-037806.step2.reversal.json<br>TC-037807 → TD-TC-037807.step1.purchase.json, TD-TC-037807.step2.timeout-reversal.json<br>TC-037808 → TD-TC-037808.step1.purchase.json, TD-TC-037808.step2.timeout-reversal.json<br>TC-037816 → TD-TC-037816.step1.purchase.json, TD-TC-037816.step2.timeout-reversal.json, TD-TC-037816.step3.timeout-reversal.json<br>TC-037817 → TD-TC-037817.step1.purchase.json, TD-TC-037817.step2.timeout-reversal.json<br>TC-037838 → TD-TC-037838.step1.purchase.json, TD-TC-037838.step2.reversal.json<br>TC-037839 → TD-TC-037839.step1.purchase.json, TD-TC-037839.step2.reversal.json<br>TC-037840 → TD-TC-037840.step1.purchase.json, TD-TC-037840.step2.timeout-reversal.json<br>TC-037841 → TD-TC-037841.step1.purchase.json, TD-TC-037841.step2.timeout-reversal.json<br>TC-037849 → TD-TC-037849.step1.purchase.json, TD-TC-037849.step2.timeout-reversal.json, TD-TC-037849.step3.timeout-reversal.json<br>TC-037850 → TD-TC-037850.step1.purchase.json, TD-TC-037850.step2.timeout-reversal.json<br>TC-037871 → TD-TC-037871.step1.purchase.json, TD-TC-037871.step2.reversal.json<br>TC-037872 → TD-TC-037872.step1.purchase.json, TD-TC-037872.step2.reversal.json<br>TC-037873 → TD-TC-037873.step1.purchase.json, TD-TC-037873.step2.timeout-reversal.json<br>TC-037874 → TD-TC-037874.step1.purchase.json, TD-TC-037874.step2.timeout-reversal.json<br>TC-037880 → TD-TC-037880.step1.purchase.json, TD-TC-037880.step2.timeout-reversal.json, TD-TC-037880.step3.timeout-reversal.json<br>TC-037881 → TD-TC-037881.step1.purchase.json, TD-TC-037881.step2.timeout-reversal.json<br>TC-037904 → TD-TC-037904.step1.purchase.json, TD-TC-037904.step2.reversal.json<br>TC-037905 → TD-TC-037905.step1.purchase.json, TD-TC-037905.step2.reversal.json<br>TC-037906 → TD-TC-037906.step1.purchase.json, TD-TC-037906.step2.timeout-reversal.json<br>TC-037907 → TD-TC-037907.step1.purchase.json, TD-TC-037907.step2.timeout-reversal.json<br>TC-037915 → TD-TC-037915.step1.purchase.json, TD-TC-037915.step2.timeout-reversal.json, TD-TC-037915.step3.timeout-reversal.json<br>TC-037916 → TD-TC-037916.step1.purchase.json, TD-TC-037916.step2.timeout-reversal.json<br>TC-037927 → TD-TC-037927.step1.auth-only.json, TD-TC-037927.step2.completion.json<br>TC-037928 → TD-TC-037928.step1.auth-only.json, TD-TC-037928.step2.completion.json<br>TC-037937 → TD-TC-037937.step1.auth-only.json, TD-TC-037937.step2.completion.json<br>TC-037938 → TD-TC-037938.json<br>TC-037940 → TD-TC-037940.step1.auth-only.json, TD-TC-037940.step2.completion.json<br>TC-037941 → TD-TC-037941.step1.auth-only.json, TD-TC-037941.step2.completion.json<br>TC-037950 → TD-TC-037950.step1.auth-only.json, TD-TC-037950.step2.completion.json<br>TC-037951 → TD-TC-037951.json<br>TC-037953 → TD-TC-037953.step1.auth-only.json, TD-TC-037953.step2.completion.json<br>TC-037954 → TD-TC-037954.step1.auth-only.json, TD-TC-037954.step2.completion.json<br>TC-037963 → TD-TC-037963.step1.auth-only.json, TD-TC-037963.step2.completion.json<br>TC-037964 → TD-TC-037964.json<br>TC-037966 → TD-TC-037966.step1.auth-only.json, TD-TC-037966.step2.completion.json<br>TC-037967 → TD-TC-037967.step1.auth-only.json, TD-TC-037967.step2.completion.json<br>TC-037976 → TD-TC-037976.step1.auth-only.json, TD-TC-037976.step2.completion.json<br>TC-037977 → TD-TC-037977.json<br>TC-037979 → TD-TC-037979.step1.auth-only.json, TD-TC-037979.step2.completion.json<br>TC-037980 → TD-TC-037980.step1.auth-only.json, TD-TC-037980.step2.completion.json<br>TC-037988 → TD-TC-037988.step1.auth-only.json, TD-TC-037988.step2.completion.json<br>TC-037989 → TD-TC-037989.json<br>TC-037991 → TD-TC-037991.step1.auth-only.json, TD-TC-037991.step2.completion.json<br>TC-037992 → TD-TC-037992.step1.auth-only.json, TD-TC-037992.step2.completion.json<br>TC-038001 → TD-TC-038001.step1.auth-only.json, TD-TC-038001.step2.completion.json<br>TC-038002 → TD-TC-038002.json<br>TC-038005 → TD-TC-038005.step1.return.json, TD-TC-038005.step2.void-return.json<br>TC-038006 → TD-TC-038006.step1.return.json, TD-TC-038006.step2.void-return.json<br>TC-038008 → TD-TC-038008.step1.return.json, TD-TC-038008.step2.void-return.json, TD-TC-038008.step3.void-return.json<br>TC-038012 → TD-TC-038012.json<br>TC-038014 → TD-TC-038014.step1.return.json, TD-TC-038014.step2.void-return.json<br>TC-038015 → TD-TC-038015.step1.return.json, TD-TC-038015.step2.void-return.json<br>TC-038017 → TD-TC-038017.step1.return.json, TD-TC-038017.step2.void-return.json, TD-TC-038017.step3.void-return.json<br>TC-038021 → TD-TC-038021.json<br>TC-038023 → TD-TC-038023.step1.return.json, TD-TC-038023.step2.void-return.json<br>TC-038024 → TD-TC-038024.step1.return.json, TD-TC-038024.step2.void-return.json<br>TC-038026 → TD-TC-038026.step1.return.json, TD-TC-038026.step2.void-return.json, TD-TC-038026.step3.void-return.json<br>TC-038030 → TD-TC-038030.json<br>TC-038032 → TD-TC-038032.step1.return.json, TD-TC-038032.step2.void-return.json<br>TC-038033 → TD-TC-038033.step1.return.json, TD-TC-038033.step2.void-return.json<br>TC-038035 → TD-TC-038035.step1.return.json, TD-TC-038035.step2.void-return.json, TD-TC-038035.step3.void-return.json<br>TC-038039 → TD-TC-038039.json<br>TC-038041 → TD-TC-038041.step1.return.json, TD-TC-038041.step2.void-return.json<br>TC-038042 → TD-TC-038042.step1.return.json, TD-TC-038042.step2.void-return.json<br>TC-038044 → TD-TC-038044.step1.return.json, TD-TC-038044.step2.void-return.json, TD-TC-038044.step3.void-return.json<br>TC-038047 → TD-TC-038047.json<br>TC-038049 → TD-TC-038049.step1.return.json, TD-TC-038049.step2.void-return.json<br>TC-038050 → TD-TC-038050.step1.return.json, TD-TC-038050.step2.void-return.json<br>TC-038052 → TD-TC-038052.step1.return.json, TD-TC-038052.step2.void-return.json, TD-TC-038052.step3.void-return.json<br>TC-038056 → TD-TC-038056.json<br>TC-038064 → TD-TC-038064.step1.purchase.json, TD-TC-038064.step2.reversal.json, TD-TC-038064.step3.reversal.json<br>TC-038065 → TD-TC-038065.json<br>TC-038067 → TD-TC-038067.step1.purchase.json, TD-TC-038067.step2.reversal.json, TD-TC-038067.step3.reversal.json<br>TC-038068 → TD-TC-038068.json<br>TC-038070 → TD-TC-038070.step1.purchase.json, TD-TC-038070.step2.reversal.json, TD-TC-038070.step3.reversal.json<br>TC-038071 → TD-TC-038071.json<br>TC-038073 → TD-TC-038073.step1.purchase.json, TD-TC-038073.step2.reversal.json, TD-TC-038073.step3.reversal.json<br>TC-038074 → TD-TC-038074.json<br>TC-038076 → TD-TC-038076.step1.purchase.json, TD-TC-038076.step2.reversal.json, TD-TC-038076.step3.reversal.json<br>TC-038077 → TD-TC-038077.json<br>TC-038080 → TD-TC-038080.json<br>TC-038083 → TD-TC-038083.json<br>TC-038086 → TD-TC-038086.json<br>TC-038089 → TD-TC-038089.json<br>TC-038092 → TD-TC-038092.json<br>TC-038099 → TD-TC-038099.json<br>TC-038100 → TD-TC-038100.json<br>TC-038101 → TD-TC-038101.json<br>TC-038102 → TD-TC-038102.json<br>TC-038103 → TD-TC-038103.json<br>TC-038104 → TD-TC-038104.json<br>TC-038105 → TD-TC-038105.json<br>TC-038106 → TD-TC-038106.json<br>TC-038107 → TD-TC-038107.json<br>TC-038108 → TD-TC-038108.json<br>TC-038109 → TD-TC-038109.json<br>TC-038110 → TD-TC-038110.json<br>TC-038111 → TD-TC-038111.json<br>TC-038112 → TD-TC-038112.json<br>TC-038115 → TD-TC-038115.json<br>TC-038116 → TD-TC-038116.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-037733.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037734** (BR63_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-037734.step1.purchase.json`, `TD-TC-037734.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037734.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5563633503822351`**<br>• **Card Discretionary Block Data** = **`32091011831217793112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377341`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037734.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5563633503822351`**<br>• **Card Discretionary Block Data** = **`3209`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377341`**<br>• **Approval Number** = **`5C9IYM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-037734.step1.purchase.json line 10](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-037734.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-037871 → TD-TC-037871.step1.purchase.json, TD-TC-037871.step2.reversal.json<br>TC-037872 → TD-TC-037872.step1.purchase.json, TD-TC-037872.step2.reversal.json<br>TC-037873 → TD-TC-037873.step1.purchase.json, TD-TC-037873.step2.timeout-reversal.json<br>TC-037874 → TD-TC-037874.step1.purchase.json, TD-TC-037874.step2.timeout-reversal.json<br>TC-037880 → TD-TC-037880.step1.purchase.json, TD-TC-037880.step2.timeout-reversal.json, TD-TC-037880.step3.timeout-reversal.json<br>TC-037881 → TD-TC-037881.step1.purchase.json, TD-TC-037881.step2.timeout-reversal.json<br>TC-037979 → TD-TC-037979.step1.auth-only.json, TD-TC-037979.step2.completion.json<br>TC-037980 → TD-TC-037980.step1.auth-only.json, TD-TC-037980.step2.completion.json<br>TC-037988 → TD-TC-037988.step1.auth-only.json, TD-TC-037988.step2.completion.json<br>TC-037989 → TD-TC-037989.json<br>TC-038041 → TD-TC-038041.step1.return.json, TD-TC-038041.step2.void-return.json<br>TC-038042 → TD-TC-038042.step1.return.json, TD-TC-038042.step2.void-return.json<br>TC-038044 → TD-TC-038044.step1.return.json, TD-TC-038044.step2.void-return.json, TD-TC-038044.step3.void-return.json<br>TC-038047 → TD-TC-038047.json<br>TC-038116 → TD-TC-038116.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037871** (BR63_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-037871.step1.purchase.json`, `TD-TC-037871.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037871.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5563604910798856`**<br>• **Card Discretionary Block Data** = **`0129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`378711`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-037871.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5563604910798856`**<br>• **Card Discretionary Block Data** = **`0129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`1V4YUH`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-037871.step1.purchase.json line 58](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-037871.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-038105 → TD-TC-038105.json<br>TC-038112 → TD-TC-038112.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038105** (BR63_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-038105.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5560898430160174`**<br>• **Card Discretionary Block Data** = **`27091019678960910912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`381051`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-038105.json line 58](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-038105.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-038116 → TD-TC-038116.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038116** (BR63_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-038116.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532439413339066`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`381161`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-038116.json line 58](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-038116.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**259 TCs** (Main)<br>TC-037721 → TD-TC-037721.json<br>TC-037722 → TD-TC-037722.json<br>TC-037723 → TD-TC-037723.json<br>TC-037724 → TD-TC-037724.json<br>TC-037725 → TD-TC-037725.json<br>TC-037726 → TD-TC-037726.json<br>TC-037728 → TD-TC-037728.json<br>TC-037729 → TD-TC-037729.json<br>TC-037730 → TD-TC-037730.json<br>TC-037731 → TD-TC-037731.json<br>TC-037737 → TD-TC-037737.json<br>TC-037739 → TD-TC-037739.json<br>TC-037740 → TD-TC-037740.json<br>TC-037741 → TD-TC-037741.json<br>TC-037742 → TD-TC-037742.step1.purchase.json, TD-TC-037742.step2.reversal.json<br>TC-037743 → TD-TC-037743.step1.purchase.json, TD-TC-037743.step2.timeout-reversal.json<br>TC-037746 → TD-TC-037746.step1.purchase.json, TD-TC-037746.step2.timeout-reversal.json<br>TC-037747 → TD-TC-037747.step1.purchase.json, TD-TC-037747.step2.timeout-reversal.json<br>TC-037748 → TD-TC-037748.step1.purchase.json, TD-TC-037748.step2.timeout-reversal.json, TD-TC-037748.step3.timeout-reversal.json, TD-TC-037748.step4.timeout-reversal.json<br>TC-037749 → TD-TC-037749.step1.purchase.json, TD-TC-037749.step2.reversal.json, TD-TC-037749.step3.totals.json<br>TC-037750 → TD-TC-037750.step1.purchase.json, TD-TC-037750.step2.totals.json<br>TC-037751 → TD-TC-037751.json<br>TC-037752 → TD-TC-037752.json<br>TC-037754 → TD-TC-037754.json<br>TC-037755 → TD-TC-037755.json<br>TC-037757 → TD-TC-037757.json<br>TC-037759 → TD-TC-037759.json<br>TC-037760 → TD-TC-037760.json<br>TC-037761 → TD-TC-037761.json<br>TC-037762 → TD-TC-037762.json<br>TC-037763 → TD-TC-037763.json<br>TC-037764 → TD-TC-037764.json<br>TC-037765 → TD-TC-037765.json<br>TC-037767 → TD-TC-037767.json<br>TC-037768 → TD-TC-037768.json<br>TC-037769 → TD-TC-037769.json<br>TC-037770 → TD-TC-037770.json<br>TC-037776 → TD-TC-037776.json<br>TC-037778 → TD-TC-037778.json<br>TC-037779 → TD-TC-037779.json<br>TC-037780 → TD-TC-037780.json<br>TC-037781 → TD-TC-037781.step1.purchase.json, TD-TC-037781.step2.reversal.json<br>TC-037782 → TD-TC-037782.step1.purchase.json, TD-TC-037782.step2.timeout-reversal.json<br>TC-037785 → TD-TC-037785.step1.purchase.json, TD-TC-037785.step2.timeout-reversal.json<br>TC-037786 → TD-TC-037786.step1.purchase.json, TD-TC-037786.step2.timeout-reversal.json<br>TC-037787 → TD-TC-037787.step1.purchase.json, TD-TC-037787.step2.timeout-reversal.json, TD-TC-037787.step3.timeout-reversal.json, TD-TC-037787.step4.timeout-reversal.json<br>TC-037788 → TD-TC-037788.step1.purchase.json, TD-TC-037788.step2.reversal.json, TD-TC-037788.step3.totals.json<br>TC-037789 → TD-TC-037789.step1.purchase.json, TD-TC-037789.step2.totals.json<br>TC-037790 → TD-TC-037790.json<br>TC-037791 → TD-TC-037791.json<br>TC-037793 → TD-TC-037793.json<br>TC-037794 → TD-TC-037794.json<br>TC-037795 → TD-TC-037795.json<br>TC-037796 → TD-TC-037796.json<br>TC-037797 → TD-TC-037797.json<br>TC-037798 → TD-TC-037798.json<br>TC-037800 → TD-TC-037800.json<br>TC-037801 → TD-TC-037801.json<br>TC-037802 → TD-TC-037802.json<br>TC-037803 → TD-TC-037803.json<br>TC-037809 → TD-TC-037809.json<br>TC-037811 → TD-TC-037811.json<br>TC-037812 → TD-TC-037812.json<br>TC-037813 → TD-TC-037813.json<br>TC-037814 → TD-TC-037814.step1.purchase.json, TD-TC-037814.step2.reversal.json<br>TC-037815 → TD-TC-037815.step1.purchase.json, TD-TC-037815.step2.timeout-reversal.json<br>TC-037818 → TD-TC-037818.step1.purchase.json, TD-TC-037818.step2.timeout-reversal.json<br>TC-037819 → TD-TC-037819.step1.purchase.json, TD-TC-037819.step2.timeout-reversal.json<br>TC-037820 → TD-TC-037820.step1.purchase.json, TD-TC-037820.step2.timeout-reversal.json, TD-TC-037820.step3.timeout-reversal.json, TD-TC-037820.step4.timeout-reversal.json<br>TC-037821 → TD-TC-037821.step1.purchase.json, TD-TC-037821.step2.reversal.json, TD-TC-037821.step3.totals.json<br>TC-037822 → TD-TC-037822.step1.purchase.json, TD-TC-037822.step2.totals.json<br>TC-037823 → TD-TC-037823.json<br>TC-037824 → TD-TC-037824.json<br>TC-037826 → TD-TC-037826.json<br>TC-037827 → TD-TC-037827.json<br>TC-037828 → TD-TC-037828.json<br>TC-037829 → TD-TC-037829.json<br>TC-037830 → TD-TC-037830.json<br>TC-037831 → TD-TC-037831.json<br>TC-037833 → TD-TC-037833.json<br>TC-037834 → TD-TC-037834.json<br>TC-037835 → TD-TC-037835.json<br>TC-037836 → TD-TC-037836.json<br>TC-037842 → TD-TC-037842.json<br>TC-037844 → TD-TC-037844.json<br>TC-037845 → TD-TC-037845.json<br>TC-037846 → TD-TC-037846.json<br>TC-037847 → TD-TC-037847.step1.purchase.json, TD-TC-037847.step2.reversal.json<br>TC-037848 → TD-TC-037848.step1.purchase.json, TD-TC-037848.step2.timeout-reversal.json<br>TC-037851 → TD-TC-037851.step1.purchase.json, TD-TC-037851.step2.timeout-reversal.json<br>TC-037852 → TD-TC-037852.step1.purchase.json, TD-TC-037852.step2.timeout-reversal.json<br>TC-037853 → TD-TC-037853.step1.purchase.json, TD-TC-037853.step2.timeout-reversal.json, TD-TC-037853.step3.timeout-reversal.json, TD-TC-037853.step4.timeout-reversal.json<br>TC-037854 → TD-TC-037854.step1.purchase.json, TD-TC-037854.step2.reversal.json, TD-TC-037854.step3.totals.json<br>TC-037855 → TD-TC-037855.step1.purchase.json, TD-TC-037855.step2.totals.json<br>TC-037856 → TD-TC-037856.json<br>TC-037857 → TD-TC-037857.json<br>TC-037859 → TD-TC-037859.json<br>TC-037860 → TD-TC-037860.json<br>TC-037861 → TD-TC-037861.json<br>TC-037862 → TD-TC-037862.json<br>TC-037863 → TD-TC-037863.json<br>TC-037864 → TD-TC-037864.json<br>TC-037866 → TD-TC-037866.json<br>TC-037867 → TD-TC-037867.json<br>TC-037868 → TD-TC-037868.json<br>TC-037869 → TD-TC-037869.json<br>TC-037875 → TD-TC-037875.json<br>TC-037876 → TD-TC-037876.json<br>TC-037877 → TD-TC-037877.json<br>TC-037878 → TD-TC-037878.step1.purchase.json, TD-TC-037878.step2.reversal.json<br>TC-037879 → TD-TC-037879.step1.purchase.json, TD-TC-037879.step2.timeout-reversal.json<br>TC-037882 → TD-TC-037882.step1.purchase.json, TD-TC-037882.step2.timeout-reversal.json<br>TC-037883 → TD-TC-037883.step1.purchase.json, TD-TC-037883.step2.timeout-reversal.json<br>TC-037884 → TD-TC-037884.step1.purchase.json, TD-TC-037884.step2.timeout-reversal.json, TD-TC-037884.step3.timeout-reversal.json, TD-TC-037884.step4.timeout-reversal.json<br>TC-037885 → TD-TC-037885.step1.purchase.json, TD-TC-037885.step2.reversal.json, TD-TC-037885.step3.totals.json<br>TC-037886 → TD-TC-037886.step1.purchase.json, TD-TC-037886.step2.totals.json<br>TC-037887 → TD-TC-037887.json<br>TC-037888 → TD-TC-037888.json<br>TC-037891 → TD-TC-037891.json<br>TC-037892 → TD-TC-037892.json<br>TC-037893 → TD-TC-037893.json<br>TC-037894 → TD-TC-037894.json<br>TC-037895 → TD-TC-037895.json<br>TC-037896 → TD-TC-037896.json<br>TC-037897 → TD-TC-037897.json<br>TC-037899 → TD-TC-037899.json<br>TC-037900 → TD-TC-037900.json<br>TC-037901 → TD-TC-037901.json<br>TC-037902 → TD-TC-037902.json<br>TC-037908 → TD-TC-037908.json<br>TC-037910 → TD-TC-037910.json<br>TC-037911 → TD-TC-037911.json<br>TC-037912 → TD-TC-037912.json<br>TC-037913 → TD-TC-037913.step1.purchase.json, TD-TC-037913.step2.reversal.json<br>TC-037914 → TD-TC-037914.step1.purchase.json, TD-TC-037914.step2.timeout-reversal.json<br>TC-037917 → TD-TC-037917.step1.purchase.json, TD-TC-037917.step2.timeout-reversal.json<br>TC-037918 → TD-TC-037918.step1.purchase.json, TD-TC-037918.step2.timeout-reversal.json<br>TC-037919 → TD-TC-037919.step1.purchase.json, TD-TC-037919.step2.timeout-reversal.json, TD-TC-037919.step3.timeout-reversal.json, TD-TC-037919.step4.timeout-reversal.json<br>TC-037920 → TD-TC-037920.step1.purchase.json, TD-TC-037920.step2.reversal.json, TD-TC-037920.step3.totals.json<br>TC-037921 → TD-TC-037921.step1.purchase.json, TD-TC-037921.step2.totals.json<br>TC-037922 → TD-TC-037922.json<br>TC-037923 → TD-TC-037923.json<br>TC-037925 → TD-TC-037925.step1.auth-only.json, TD-TC-037925.step2.completion.json<br>TC-037926 → TD-TC-037926.json<br>TC-037929 → TD-TC-037929.step1.auth-only.json, TD-TC-037929.step2.completion.json<br>TC-037930 → TD-TC-037930.step1.auth-only.json, TD-TC-037930.step2.completion.json, TD-TC-037930.step3.reversal.json<br>TC-037931 → TD-TC-037931.step1.auth-only.json, TD-TC-037931.step2.completion.json, TD-TC-037931.step3.timeout-reversal.json<br>TC-037932 → TD-TC-037932.step1.auth-only.json, TD-TC-037932.step2.completion.json<br>TC-037933 → TD-TC-037933.step1.auth-only.json, TD-TC-037933.step2.completion.json<br>TC-037934 → TD-TC-037934.step1.auth-only.json, TD-TC-037934.step2.completion.json, TD-TC-037934.step3.totals.json<br>TC-037935 → TD-TC-037935.step1.auth-only.json, TD-TC-037935.step2.totals.json<br>TC-037939 → TD-TC-037939.json<br>TC-037942 → TD-TC-037942.step1.auth-only.json, TD-TC-037942.step2.completion.json<br>TC-037943 → TD-TC-037943.step1.auth-only.json, TD-TC-037943.step2.completion.json, TD-TC-037943.step3.reversal.json<br>TC-037944 → TD-TC-037944.step1.auth-only.json, TD-TC-037944.step2.completion.json, TD-TC-037944.step3.timeout-reversal.json<br>TC-037945 → TD-TC-037945.step1.auth-only.json, TD-TC-037945.step2.completion.json<br>TC-037946 → TD-TC-037946.step1.auth-only.json, TD-TC-037946.step2.completion.json<br>TC-037947 → TD-TC-037947.step1.auth-only.json, TD-TC-037947.step2.completion.json, TD-TC-037947.step3.totals.json<br>TC-037948 → TD-TC-037948.step1.auth-only.json, TD-TC-037948.step2.totals.json<br>TC-037952 → TD-TC-037952.json<br>TC-037955 → TD-TC-037955.step1.auth-only.json, TD-TC-037955.step2.completion.json<br>TC-037956 → TD-TC-037956.step1.auth-only.json, TD-TC-037956.step2.completion.json, TD-TC-037956.step3.reversal.json<br>TC-037957 → TD-TC-037957.step1.auth-only.json, TD-TC-037957.step2.completion.json, TD-TC-037957.step3.timeout-reversal.json<br>TC-037958 → TD-TC-037958.step1.auth-only.json, TD-TC-037958.step2.completion.json<br>TC-037959 → TD-TC-037959.step1.auth-only.json, TD-TC-037959.step2.completion.json<br>TC-037960 → TD-TC-037960.step1.auth-only.json, TD-TC-037960.step2.completion.json, TD-TC-037960.step3.totals.json<br>TC-037961 → TD-TC-037961.step1.auth-only.json, TD-TC-037961.step2.totals.json<br>TC-037965 → TD-TC-037965.json<br>TC-037968 → TD-TC-037968.step1.auth-only.json, TD-TC-037968.step2.completion.json<br>TC-037969 → TD-TC-037969.step1.auth-only.json, TD-TC-037969.step2.completion.json, TD-TC-037969.step3.reversal.json<br>TC-037970 → TD-TC-037970.step1.auth-only.json, TD-TC-037970.step2.completion.json, TD-TC-037970.step3.timeout-reversal.json<br>TC-037971 → TD-TC-037971.step1.auth-only.json, TD-TC-037971.step2.completion.json<br>TC-037972 → TD-TC-037972.step1.auth-only.json, TD-TC-037972.step2.completion.json<br>TC-037973 → TD-TC-037973.step1.auth-only.json, TD-TC-037973.step2.completion.json, TD-TC-037973.step3.totals.json<br>TC-037974 → TD-TC-037974.step1.auth-only.json, TD-TC-037974.step2.totals.json<br>TC-037978 → TD-TC-037978.json<br>TC-037981 → TD-TC-037981.step1.auth-only.json, TD-TC-037981.step2.completion.json<br>TC-037982 → TD-TC-037982.step1.auth-only.json, TD-TC-037982.step2.completion.json, TD-TC-037982.step3.reversal.json<br>TC-037983 → TD-TC-037983.step1.auth-only.json, TD-TC-037983.step2.completion.json, TD-TC-037983.step3.timeout-reversal.json<br>TC-037984 → TD-TC-037984.step1.auth-only.json, TD-TC-037984.step2.completion.json<br>TC-037985 → TD-TC-037985.step1.auth-only.json, TD-TC-037985.step2.completion.json<br>TC-037986 → TD-TC-037986.step1.auth-only.json, TD-TC-037986.step2.completion.json, TD-TC-037986.step3.totals.json<br>TC-037987 → TD-TC-037987.step1.auth-only.json, TD-TC-037987.step2.totals.json<br>TC-037990 → TD-TC-037990.json<br>TC-037993 → TD-TC-037993.step1.auth-only.json, TD-TC-037993.step2.completion.json<br>TC-037994 → TD-TC-037994.step1.auth-only.json, TD-TC-037994.step2.completion.json, TD-TC-037994.step3.reversal.json<br>TC-037995 → TD-TC-037995.step1.auth-only.json, TD-TC-037995.step2.completion.json, TD-TC-037995.step3.timeout-reversal.json<br>TC-037996 → TD-TC-037996.step1.auth-only.json, TD-TC-037996.step2.completion.json<br>TC-037997 → TD-TC-037997.step1.auth-only.json, TD-TC-037997.step2.completion.json<br>TC-037998 → TD-TC-037998.step1.auth-only.json, TD-TC-037998.step2.completion.json, TD-TC-037998.step3.totals.json<br>TC-037999 → TD-TC-037999.step1.auth-only.json, TD-TC-037999.step2.totals.json<br>TC-038003 → TD-TC-038003.step1.return.json, TD-TC-038003.step2.void-return.json<br>TC-038004 → TD-TC-038004.json<br>TC-038007 → TD-TC-038007.step1.return.json, TD-TC-038007.step2.void-return.json<br>TC-038009 → TD-TC-038009.step1.return.json, TD-TC-038009.step2.void-return.json, TD-TC-038009.step3.totals.json<br>TC-038010 → TD-TC-038010.step1.return.json, TD-TC-038010.step2.totals.json<br>TC-038013 → TD-TC-038013.json<br>TC-038016 → TD-TC-038016.step1.return.json, TD-TC-038016.step2.void-return.json<br>TC-038018 → TD-TC-038018.step1.return.json, TD-TC-038018.step2.void-return.json, TD-TC-038018.step3.totals.json<br>TC-038019 → TD-TC-038019.step1.return.json, TD-TC-038019.step2.totals.json<br>TC-038022 → TD-TC-038022.json<br>TC-038025 → TD-TC-038025.step1.return.json, TD-TC-038025.step2.void-return.json<br>TC-038027 → TD-TC-038027.step1.return.json, TD-TC-038027.step2.void-return.json, TD-TC-038027.step3.totals.json<br>TC-038028 → TD-TC-038028.step1.return.json, TD-TC-038028.step2.totals.json<br>TC-038031 → TD-TC-038031.json<br>TC-038034 → TD-TC-038034.step1.return.json, TD-TC-038034.step2.void-return.json<br>TC-038036 → TD-TC-038036.step1.return.json, TD-TC-038036.step2.void-return.json, TD-TC-038036.step3.totals.json<br>TC-038037 → TD-TC-038037.step1.return.json, TD-TC-038037.step2.totals.json<br>TC-038040 → TD-TC-038040.json<br>TC-038043 → TD-TC-038043.step1.return.json, TD-TC-038043.step2.void-return.json<br>TC-038045 → TD-TC-038045.step1.return.json, TD-TC-038045.step2.void-return.json, TD-TC-038045.step3.totals.json<br>TC-038046 → TD-TC-038046.step1.return.json, TD-TC-038046.step2.totals.json<br>TC-038048 → TD-TC-038048.json<br>TC-038051 → TD-TC-038051.step1.return.json, TD-TC-038051.step2.void-return.json<br>TC-038053 → TD-TC-038053.step1.return.json, TD-TC-038053.step2.void-return.json, TD-TC-038053.step3.totals.json<br>TC-038054 → TD-TC-038054.step1.return.json, TD-TC-038054.step2.totals.json<br>TC-038057 → TD-TC-038057.json<br>TC-038058 → TD-TC-038058.json<br>TC-038059 → TD-TC-038059.json<br>TC-038060 → TD-TC-038060.json<br>TC-038061 → TD-TC-038061.json<br>TC-038062 → TD-TC-038062.json<br>TC-038066 → TD-TC-038066.json<br>TC-038069 → TD-TC-038069.json<br>TC-038072 → TD-TC-038072.json<br>TC-038075 → TD-TC-038075.json<br>TC-038078 → TD-TC-038078.json<br>TC-038079 → TD-TC-038079.json<br>TC-038081 → TD-TC-038081.json<br>TC-038082 → TD-TC-038082.json<br>TC-038084 → TD-TC-038084.json<br>TC-038085 → TD-TC-038085.json<br>TC-038087 → TD-TC-038087.json<br>TC-038088 → TD-TC-038088.json<br>TC-038090 → TD-TC-038090.json<br>TC-038091 → TD-TC-038091.json<br>TC-038093 → TD-TC-038093.json<br>TC-038094 → TD-TC-038094.json<br>TC-038095 → TD-TC-038095.json<br>TC-038096 → TD-TC-038096.json<br>TC-038097 → TD-TC-038097.json<br>TC-038117 → TD-TC-038117.json<br>TC-038118 → TD-TC-038118.json<br>TC-038119 → TD-TC-038119.json<br>TC-038120 → TD-TC-038120.json<br>TC-038121 → TD-TC-038121.json<br>TC-038122 → TD-TC-038122.json<br>TC-038123 → TD-TC-038123.json<br>TC-038124 → TD-TC-038124.json<br>TC-038125 → TD-TC-038125.json<br>TC-038126 → TD-TC-038126.json<br>TC-038127 → TD-TC-038127.json<br>TC-038128 → TD-TC-038128.json<br>TC-038129 → TD-TC-038129.json<br>TC-038130 → TD-TC-038130.json<br>TC-038131 → TD-TC-038131.json<br>TC-038132 → TD-TC-038132.json<br>TC-038133 → TD-TC-038133.json<br>TC-038134 → TD-TC-038134.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-037720.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037721** (BR63_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037721.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5532423762048916`**<br>• **Card Discretionary Block Data** = **`28031010108702798012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-037721.json line 10](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-037721.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-037859 → TD-TC-037859.json<br>TC-037860 → TD-TC-037860.json<br>TC-037861 → TD-TC-037861.json<br>TC-037862 → TD-TC-037862.json<br>TC-037863 → TD-TC-037863.json<br>TC-037864 → TD-TC-037864.json<br>TC-037866 → TD-TC-037866.json<br>TC-037867 → TD-TC-037867.json<br>TC-037868 → TD-TC-037868.json<br>TC-037869 → TD-TC-037869.json<br>TC-037875 → TD-TC-037875.json<br>TC-037876 → TD-TC-037876.json<br>TC-037877 → TD-TC-037877.json<br>TC-037878 → TD-TC-037878.step1.purchase.json, TD-TC-037878.step2.reversal.json<br>TC-037879 → TD-TC-037879.step1.purchase.json, TD-TC-037879.step2.timeout-reversal.json<br>TC-037882 → TD-TC-037882.step1.purchase.json, TD-TC-037882.step2.timeout-reversal.json<br>TC-037883 → TD-TC-037883.step1.purchase.json, TD-TC-037883.step2.timeout-reversal.json<br>TC-037884 → TD-TC-037884.step1.purchase.json, TD-TC-037884.step2.timeout-reversal.json, TD-TC-037884.step3.timeout-reversal.json, TD-TC-037884.step4.timeout-reversal.json<br>TC-037885 → TD-TC-037885.step1.purchase.json, TD-TC-037885.step2.reversal.json, TD-TC-037885.step3.totals.json<br>TC-037886 → TD-TC-037886.step1.purchase.json, TD-TC-037886.step2.totals.json<br>TC-037887 → TD-TC-037887.json<br>TC-037888 → TD-TC-037888.json<br>TC-037891 → TD-TC-037891.json<br>TC-037978 → TD-TC-037978.json<br>TC-037981 → TD-TC-037981.step1.auth-only.json, TD-TC-037981.step2.completion.json<br>TC-037982 → TD-TC-037982.step1.auth-only.json, TD-TC-037982.step2.completion.json, TD-TC-037982.step3.reversal.json<br>TC-037983 → TD-TC-037983.step1.auth-only.json, TD-TC-037983.step2.completion.json, TD-TC-037983.step3.timeout-reversal.json<br>TC-037984 → TD-TC-037984.step1.auth-only.json, TD-TC-037984.step2.completion.json<br>TC-037985 → TD-TC-037985.step1.auth-only.json, TD-TC-037985.step2.completion.json<br>TC-037986 → TD-TC-037986.step1.auth-only.json, TD-TC-037986.step2.completion.json, TD-TC-037986.step3.totals.json<br>TC-037987 → TD-TC-037987.step1.auth-only.json, TD-TC-037987.step2.totals.json<br>TC-038040 → TD-TC-038040.json<br>TC-038043 → TD-TC-038043.step1.return.json, TD-TC-038043.step2.void-return.json<br>TC-038045 → TD-TC-038045.step1.return.json, TD-TC-038045.step2.void-return.json, TD-TC-038045.step3.totals.json<br>TC-038046 → TD-TC-038046.step1.return.json, TD-TC-038046.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037859** (BR63_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037859.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533131865426454`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`378591`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-037859.json line 58](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-037859.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-037750 → TD-TC-037750.step1.purchase.json, TD-TC-037750.step2.totals.json<br>TC-037789 → TD-TC-037789.step1.purchase.json, TD-TC-037789.step2.totals.json<br>TC-037822 → TD-TC-037822.step1.purchase.json, TD-TC-037822.step2.totals.json<br>TC-037855 → TD-TC-037855.step1.purchase.json, TD-TC-037855.step2.totals.json<br>TC-037886 → TD-TC-037886.step1.purchase.json, TD-TC-037886.step2.totals.json<br>TC-037921 → TD-TC-037921.step1.purchase.json, TD-TC-037921.step2.totals.json<br>TC-037934 → TD-TC-037934.step1.auth-only.json, TD-TC-037934.step2.completion.json, TD-TC-037934.step3.totals.json<br>TC-037935 → TD-TC-037935.step1.auth-only.json, TD-TC-037935.step2.totals.json<br>TC-037947 → TD-TC-037947.step1.auth-only.json, TD-TC-037947.step2.completion.json, TD-TC-037947.step3.totals.json<br>TC-037948 → TD-TC-037948.step1.auth-only.json, TD-TC-037948.step2.totals.json<br>TC-037960 → TD-TC-037960.step1.auth-only.json, TD-TC-037960.step2.completion.json, TD-TC-037960.step3.totals.json<br>TC-037961 → TD-TC-037961.step1.auth-only.json, TD-TC-037961.step2.totals.json<br>TC-037973 → TD-TC-037973.step1.auth-only.json, TD-TC-037973.step2.completion.json, TD-TC-037973.step3.totals.json<br>TC-037974 → TD-TC-037974.step1.auth-only.json, TD-TC-037974.step2.totals.json<br>TC-037986 → TD-TC-037986.step1.auth-only.json, TD-TC-037986.step2.completion.json, TD-TC-037986.step3.totals.json<br>TC-037987 → TD-TC-037987.step1.auth-only.json, TD-TC-037987.step2.totals.json<br>TC-037998 → TD-TC-037998.step1.auth-only.json, TD-TC-037998.step2.completion.json, TD-TC-037998.step3.totals.json<br>TC-037999 → TD-TC-037999.step1.auth-only.json, TD-TC-037999.step2.totals.json<br>TC-038009 → TD-TC-038009.step1.return.json, TD-TC-038009.step2.void-return.json, TD-TC-038009.step3.totals.json<br>TC-038010 → TD-TC-038010.step1.return.json, TD-TC-038010.step2.totals.json<br>TC-038018 → TD-TC-038018.step1.return.json, TD-TC-038018.step2.void-return.json, TD-TC-038018.step3.totals.json<br>TC-038019 → TD-TC-038019.step1.return.json, TD-TC-038019.step2.totals.json<br>TC-038027 → TD-TC-038027.step1.return.json, TD-TC-038027.step2.void-return.json, TD-TC-038027.step3.totals.json<br>TC-038028 → TD-TC-038028.step1.return.json, TD-TC-038028.step2.totals.json<br>TC-038036 → TD-TC-038036.step1.return.json, TD-TC-038036.step2.void-return.json, TD-TC-038036.step3.totals.json<br>TC-038037 → TD-TC-038037.step1.return.json, TD-TC-038037.step2.totals.json<br>TC-038045 → TD-TC-038045.step1.return.json, TD-TC-038045.step2.void-return.json, TD-TC-038045.step3.totals.json<br>TC-038046 → TD-TC-038046.step1.return.json, TD-TC-038046.step2.totals.json<br>TC-038053 → TD-TC-038053.step1.return.json, TD-TC-038053.step2.void-return.json, TD-TC-038053.step3.totals.json<br>TC-038054 → TD-TC-038054.step1.return.json, TD-TC-038054.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037750** (BR63_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-037750.step1.purchase.json`, `TD-TC-037750.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037750.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533152130543741`**<br>• **Card Discretionary Block Data** = **`29011013849532575312`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377501`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037750.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`MVDT4AYC`**<br>• **Software Version** = **`29H47OMX`**<br>• **Firmware Version** = **`6GQE1FR4`**<br>• **Sequence Number** = **`377502`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-037750.step2.totals.json line 20](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-037750.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-037757 → TD-TC-037757.json<br>TC-038120 → TD-TC-038120.json<br>TC-038129 → TD-TC-038129.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037757** (BR63_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-037757.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5568976707343434`**<br>• **Card Discretionary Block Data** = **`2810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377571`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-037757.json line 23](<../../../../30_11_11_full_run/wex_iso_fleet/test_data/TD-TC-037757.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-038099 → TD-TC-038099.json<br>TC-038111 → TD-TC-038111.json<br>TC-038116 → TD-TC-038116.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-037756.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038099** (BR63_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-038099.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562038101449063`**<br>• **Card Discretionary Block Data** = **`27041012251079193912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`380991`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 344](<../../../../30_11_11_full_run/wex_iso_fleet/test_cases/test_cases.jsonl#L344>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**113 TCs** (Main)<br>TC-037742 → TD-TC-037742.step1.purchase.json, TD-TC-037742.step2.reversal.json<br>TC-037743 → TD-TC-037743.step1.purchase.json, TD-TC-037743.step2.timeout-reversal.json<br>TC-037744 → TD-TC-037744.step1.purchase.json, TD-TC-037744.step2.timeout-reversal.json, TD-TC-037744.step3.timeout-reversal.json<br>TC-037746 → TD-TC-037746.step1.purchase.json, TD-TC-037746.step2.timeout-reversal.json<br>TC-037747 → TD-TC-037747.step1.purchase.json, TD-TC-037747.step2.timeout-reversal.json<br>TC-037748 → TD-TC-037748.step1.purchase.json, TD-TC-037748.step2.timeout-reversal.json, TD-TC-037748.step3.timeout-reversal.json, TD-TC-037748.step4.timeout-reversal.json<br>TC-037749 → TD-TC-037749.step1.purchase.json, TD-TC-037749.step2.reversal.json, TD-TC-037749.step3.totals.json<br>TC-037757 → TD-TC-037757.json<br>TC-037759 → TD-TC-037759.json<br>TC-037781 → TD-TC-037781.step1.purchase.json, TD-TC-037781.step2.reversal.json<br>TC-037782 → TD-TC-037782.step1.purchase.json, TD-TC-037782.step2.timeout-reversal.json<br>TC-037783 → TD-TC-037783.step1.purchase.json, TD-TC-037783.step2.timeout-reversal.json, TD-TC-037783.step3.timeout-reversal.json<br>TC-037785 → TD-TC-037785.step1.purchase.json, TD-TC-037785.step2.timeout-reversal.json<br>TC-037786 → TD-TC-037786.step1.purchase.json, TD-TC-037786.step2.timeout-reversal.json<br>TC-037787 → TD-TC-037787.step1.purchase.json, TD-TC-037787.step2.timeout-reversal.json, TD-TC-037787.step3.timeout-reversal.json, TD-TC-037787.step4.timeout-reversal.json<br>TC-037788 → TD-TC-037788.step1.purchase.json, TD-TC-037788.step2.reversal.json, TD-TC-037788.step3.totals.json<br>TC-037814 → TD-TC-037814.step1.purchase.json, TD-TC-037814.step2.reversal.json<br>TC-037815 → TD-TC-037815.step1.purchase.json, TD-TC-037815.step2.timeout-reversal.json<br>TC-037816 → TD-TC-037816.step1.purchase.json, TD-TC-037816.step2.timeout-reversal.json, TD-TC-037816.step3.timeout-reversal.json<br>TC-037818 → TD-TC-037818.step1.purchase.json, TD-TC-037818.step2.timeout-reversal.json<br>TC-037819 → TD-TC-037819.step1.purchase.json, TD-TC-037819.step2.timeout-reversal.json<br>TC-037820 → TD-TC-037820.step1.purchase.json, TD-TC-037820.step2.timeout-reversal.json, TD-TC-037820.step3.timeout-reversal.json, TD-TC-037820.step4.timeout-reversal.json<br>TC-037821 → TD-TC-037821.step1.purchase.json, TD-TC-037821.step2.reversal.json, TD-TC-037821.step3.totals.json<br>TC-037847 → TD-TC-037847.step1.purchase.json, TD-TC-037847.step2.reversal.json<br>TC-037848 → TD-TC-037848.step1.purchase.json, TD-TC-037848.step2.timeout-reversal.json<br>TC-037849 → TD-TC-037849.step1.purchase.json, TD-TC-037849.step2.timeout-reversal.json, TD-TC-037849.step3.timeout-reversal.json<br>TC-037851 → TD-TC-037851.step1.purchase.json, TD-TC-037851.step2.timeout-reversal.json<br>TC-037852 → TD-TC-037852.step1.purchase.json, TD-TC-037852.step2.timeout-reversal.json<br>TC-037853 → TD-TC-037853.step1.purchase.json, TD-TC-037853.step2.timeout-reversal.json, TD-TC-037853.step3.timeout-reversal.json, TD-TC-037853.step4.timeout-reversal.json<br>TC-037854 → TD-TC-037854.step1.purchase.json, TD-TC-037854.step2.reversal.json, TD-TC-037854.step3.totals.json<br>TC-037878 → TD-TC-037878.step1.purchase.json, TD-TC-037878.step2.reversal.json<br>TC-037879 → TD-TC-037879.step1.purchase.json, TD-TC-037879.step2.timeout-reversal.json<br>TC-037880 → TD-TC-037880.step1.purchase.json, TD-TC-037880.step2.timeout-reversal.json, TD-TC-037880.step3.timeout-reversal.json<br>TC-037882 → TD-TC-037882.step1.purchase.json, TD-TC-037882.step2.timeout-reversal.json<br>TC-037883 → TD-TC-037883.step1.purchase.json, TD-TC-037883.step2.timeout-reversal.json<br>TC-037884 → TD-TC-037884.step1.purchase.json, TD-TC-037884.step2.timeout-reversal.json, TD-TC-037884.step3.timeout-reversal.json, TD-TC-037884.step4.timeout-reversal.json<br>TC-037885 → TD-TC-037885.step1.purchase.json, TD-TC-037885.step2.reversal.json, TD-TC-037885.step3.totals.json<br>TC-037913 → TD-TC-037913.step1.purchase.json, TD-TC-037913.step2.reversal.json<br>TC-037914 → TD-TC-037914.step1.purchase.json, TD-TC-037914.step2.timeout-reversal.json<br>TC-037915 → TD-TC-037915.step1.purchase.json, TD-TC-037915.step2.timeout-reversal.json, TD-TC-037915.step3.timeout-reversal.json<br>TC-037917 → TD-TC-037917.step1.purchase.json, TD-TC-037917.step2.timeout-reversal.json<br>TC-037918 → TD-TC-037918.step1.purchase.json, TD-TC-037918.step2.timeout-reversal.json<br>TC-037919 → TD-TC-037919.step1.purchase.json, TD-TC-037919.step2.timeout-reversal.json, TD-TC-037919.step3.timeout-reversal.json, TD-TC-037919.step4.timeout-reversal.json<br>TC-037920 → TD-TC-037920.step1.purchase.json, TD-TC-037920.step2.reversal.json, TD-TC-037920.step3.totals.json<br>TC-037930 → TD-TC-037930.step1.auth-only.json, TD-TC-037930.step2.completion.json, TD-TC-037930.step3.reversal.json<br>TC-037931 → TD-TC-037931.step1.auth-only.json, TD-TC-037931.step2.completion.json, TD-TC-037931.step3.timeout-reversal.json<br>TC-037943 → TD-TC-037943.step1.auth-only.json, TD-TC-037943.step2.completion.json, TD-TC-037943.step3.reversal.json<br>TC-037944 → TD-TC-037944.step1.auth-only.json, TD-TC-037944.step2.completion.json, TD-TC-037944.step3.timeout-reversal.json<br>TC-037956 → TD-TC-037956.step1.auth-only.json, TD-TC-037956.step2.completion.json, TD-TC-037956.step3.reversal.json<br>TC-037957 → TD-TC-037957.step1.auth-only.json, TD-TC-037957.step2.completion.json, TD-TC-037957.step3.timeout-reversal.json<br>TC-037969 → TD-TC-037969.step1.auth-only.json, TD-TC-037969.step2.completion.json, TD-TC-037969.step3.reversal.json<br>TC-037970 → TD-TC-037970.step1.auth-only.json, TD-TC-037970.step2.completion.json, TD-TC-037970.step3.timeout-reversal.json<br>TC-037982 → TD-TC-037982.step1.auth-only.json, TD-TC-037982.step2.completion.json, TD-TC-037982.step3.reversal.json<br>TC-037983 → TD-TC-037983.step1.auth-only.json, TD-TC-037983.step2.completion.json, TD-TC-037983.step3.timeout-reversal.json<br>TC-037994 → TD-TC-037994.step1.auth-only.json, TD-TC-037994.step2.completion.json, TD-TC-037994.step3.reversal.json<br>TC-037995 → TD-TC-037995.step1.auth-only.json, TD-TC-037995.step2.completion.json, TD-TC-037995.step3.timeout-reversal.json<br>TC-038003 → TD-TC-038003.step1.return.json, TD-TC-038003.step2.void-return.json<br>TC-038004 → TD-TC-038004.json<br>TC-038005 → TD-TC-038005.step1.return.json, TD-TC-038005.step2.void-return.json<br>TC-038006 → TD-TC-038006.step1.return.json, TD-TC-038006.step2.void-return.json<br>TC-038007 → TD-TC-038007.step1.return.json, TD-TC-038007.step2.void-return.json<br>TC-038008 → TD-TC-038008.step1.return.json, TD-TC-038008.step2.void-return.json, TD-TC-038008.step3.void-return.json<br>TC-038009 → TD-TC-038009.step1.return.json, TD-TC-038009.step2.void-return.json, TD-TC-038009.step3.totals.json<br>TC-038010 → TD-TC-038010.step1.return.json, TD-TC-038010.step2.totals.json<br>TC-038013 → TD-TC-038013.json<br>TC-038014 → TD-TC-038014.step1.return.json, TD-TC-038014.step2.void-return.json<br>TC-038015 → TD-TC-038015.step1.return.json, TD-TC-038015.step2.void-return.json<br>TC-038016 → TD-TC-038016.step1.return.json, TD-TC-038016.step2.void-return.json<br>TC-038017 → TD-TC-038017.step1.return.json, TD-TC-038017.step2.void-return.json, TD-TC-038017.step3.void-return.json<br>TC-038018 → TD-TC-038018.step1.return.json, TD-TC-038018.step2.void-return.json, TD-TC-038018.step3.totals.json<br>TC-038019 → TD-TC-038019.step1.return.json, TD-TC-038019.step2.totals.json<br>TC-038022 → TD-TC-038022.json<br>TC-038023 → TD-TC-038023.step1.return.json, TD-TC-038023.step2.void-return.json<br>TC-038024 → TD-TC-038024.step1.return.json, TD-TC-038024.step2.void-return.json<br>TC-038025 → TD-TC-038025.step1.return.json, TD-TC-038025.step2.void-return.json<br>TC-038026 → TD-TC-038026.step1.return.json, TD-TC-038026.step2.void-return.json, TD-TC-038026.step3.void-return.json<br>TC-038027 → TD-TC-038027.step1.return.json, TD-TC-038027.step2.void-return.json, TD-TC-038027.step3.totals.json<br>TC-038028 → TD-TC-038028.step1.return.json, TD-TC-038028.step2.totals.json<br>TC-038031 → TD-TC-038031.json<br>TC-038032 → TD-TC-038032.step1.return.json, TD-TC-038032.step2.void-return.json<br>TC-038033 → TD-TC-038033.step1.return.json, TD-TC-038033.step2.void-return.json<br>TC-038034 → TD-TC-038034.step1.return.json, TD-TC-038034.step2.void-return.json<br>TC-038035 → TD-TC-038035.step1.return.json, TD-TC-038035.step2.void-return.json, TD-TC-038035.step3.void-return.json<br>TC-038036 → TD-TC-038036.step1.return.json, TD-TC-038036.step2.void-return.json, TD-TC-038036.step3.totals.json<br>TC-038037 → TD-TC-038037.step1.return.json, TD-TC-038037.step2.totals.json<br>TC-038040 → TD-TC-038040.json<br>TC-038041 → TD-TC-038041.step1.return.json, TD-TC-038041.step2.void-return.json<br>TC-038042 → TD-TC-038042.step1.return.json, TD-TC-038042.step2.void-return.json<br>TC-038043 → TD-TC-038043.step1.return.json, TD-TC-038043.step2.void-return.json<br>TC-038044 → TD-TC-038044.step1.return.json, TD-TC-038044.step2.void-return.json, TD-TC-038044.step3.void-return.json<br>TC-038045 → TD-TC-038045.step1.return.json, TD-TC-038045.step2.void-return.json, TD-TC-038045.step3.totals.json<br>TC-038046 → TD-TC-038046.step1.return.json, TD-TC-038046.step2.totals.json<br>TC-038048 → TD-TC-038048.json<br>TC-038049 → TD-TC-038049.step1.return.json, TD-TC-038049.step2.void-return.json<br>TC-038050 → TD-TC-038050.step1.return.json, TD-TC-038050.step2.void-return.json<br>TC-038051 → TD-TC-038051.step1.return.json, TD-TC-038051.step2.void-return.json<br>TC-038052 → TD-TC-038052.step1.return.json, TD-TC-038052.step2.void-return.json, TD-TC-038052.step3.void-return.json<br>TC-038053 → TD-TC-038053.step1.return.json, TD-TC-038053.step2.void-return.json, TD-TC-038053.step3.totals.json<br>TC-038054 → TD-TC-038054.step1.return.json, TD-TC-038054.step2.totals.json<br>TC-038064 → TD-TC-038064.step1.purchase.json, TD-TC-038064.step2.reversal.json, TD-TC-038064.step3.reversal.json<br>TC-038067 → TD-TC-038067.step1.purchase.json, TD-TC-038067.step2.reversal.json, TD-TC-038067.step3.reversal.json<br>TC-038070 → TD-TC-038070.step1.purchase.json, TD-TC-038070.step2.reversal.json, TD-TC-038070.step3.reversal.json<br>TC-038073 → TD-TC-038073.step1.purchase.json, TD-TC-038073.step2.reversal.json, TD-TC-038073.step3.reversal.json<br>TC-038076 → TD-TC-038076.step1.purchase.json, TD-TC-038076.step2.reversal.json, TD-TC-038076.step3.reversal.json<br>TC-038093 → TD-TC-038093.json<br>TC-038094 → TD-TC-038094.json<br>TC-038095 → TD-TC-038095.json<br>TC-038096 → TD-TC-038096.json<br>TC-038097 → TD-TC-038097.json<br>TC-038120 → TD-TC-038120.json<br>TC-038121 → TD-TC-038121.json<br>TC-038129 → TD-TC-038129.json<br>TC-038130 → TD-TC-038130.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-037720.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037742** (BR63_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-037742.step1.purchase.json`, `TD-TC-037742.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-037742.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5562907267865777`**<br>• **Card Discretionary Block Data** = **`27021019724053540712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377421`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-037742.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5562907267865777`**<br>• **Card Discretionary Block Data** = **`2702`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377421`**<br>• **Approval Number** = **`UWVD94`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/wex_iso_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**40 TCs** (Main)<br>TC-037721 → TD-TC-037721.json<br>TC-037728 → TD-TC-037728.json<br>TC-037737 → TD-TC-037737.json<br>TC-037760 → TD-TC-037760.json<br>TC-037767 → TD-TC-037767.json<br>TC-037768 → TD-TC-037768.json<br>TC-037776 → TD-TC-037776.json<br>TC-037793 → TD-TC-037793.json<br>TC-037800 → TD-TC-037800.json<br>TC-037801 → TD-TC-037801.json<br>TC-037809 → TD-TC-037809.json<br>TC-037826 → TD-TC-037826.json<br>TC-037833 → TD-TC-037833.json<br>TC-037834 → TD-TC-037834.json<br>TC-037842 → TD-TC-037842.json<br>TC-037859 → TD-TC-037859.json<br>TC-037866 → TD-TC-037866.json<br>TC-037867 → TD-TC-037867.json<br>TC-037875 → TD-TC-037875.json<br>TC-037892 → TD-TC-037892.json<br>TC-037899 → TD-TC-037899.json<br>TC-037900 → TD-TC-037900.json<br>TC-037908 → TD-TC-037908.json<br>TC-038099 → TD-TC-038099.json<br>TC-038100 → TD-TC-038100.json<br>TC-038101 → TD-TC-038101.json<br>TC-038102 → TD-TC-038102.json<br>TC-038103 → TD-TC-038103.json<br>TC-038104 → TD-TC-038104.json<br>TC-038105 → TD-TC-038105.json<br>TC-038106 → TD-TC-038106.json<br>TC-038107 → TD-TC-038107.json<br>TC-038108 → TD-TC-038108.json<br>TC-038109 → TD-TC-038109.json<br>TC-038110 → TD-TC-038110.json<br>TC-038112 → TD-TC-038112.json<br>TC-038113 → TD-TC-038113.json<br>TC-038114 → TD-TC-038114.json<br>TC-038115 → TD-TC-038115.json<br>TC-038116 → TD-TC-038116.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037721** (BR63_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037721.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532423762048916`**<br>• **Card Discretionary Block Data** = **`28031010108702798012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/wex_iso_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**5 TCs** (Main)<br>TC-037768 → TD-TC-037768.json<br>TC-037801 → TD-TC-037801.json<br>TC-037834 → TD-TC-037834.json<br>TC-037867 → TD-TC-037867.json<br>TC-037900 → TD-TC-037900.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-02`

</td>
<td align="left" valign="top">

**The quote cited for p.583 is on the neighbouring page (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite p.584 instead of p.583.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 14](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Sheet_Easy_Read.md#p14>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037768** (BR63_TS2_TC8)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 042 Cardholder Language<br>**File:** `TD-TC-037768.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560888957285819`**<br>• **Card Discretionary Block Data** = **`31012016629732909212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`377681`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `035`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `042` **Cardholder Language**: Length = **`003`**, Data = **`eng`**<br><br>**The question.** The test case quotes "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." for p.583. Found on a neighbouring page, not the cited one (p.584). ⚠️<br>• **Actual** = `spec_basis[0]` = p.583: "Cardholder Language from the ISO 639-2 standard (e.g. - eng = English, fre = French)." ⚠️<br>• **Expected** = Cite p.584 instead of p.583.<br><br>**Corrected version.** Cite p.584 instead of p.583.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 44](<../../../../30_11_11_full_run/wex_iso_fleet/test_cases/test_cases.jsonl#L44>)) → `spec_basis[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-037859`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A4 (30-11): ran 'rule ADDINFO-RULE-058' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `def8a330`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037859** (BR63_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037859.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): ran 'rule ADDINFO-RULE-058' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-037859`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A5 (30-11): ran 'rule ADDINFO-RULE-061' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `86d7fc4e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037859** (BR63_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037859.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): ran 'rule ADDINFO-RULE-061' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-037733`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-037733 step1/step2 and ran 'code E-2b 001' / page 274 - the validator expects 020 Credit, which does not fit a WEX ISO fleet card, but whether 001 BUYPASS fleet or 059 Wright Express is the right Appendix E code is not decided by the files.<br><br>**Action:** Transaction Type 0 + the card type BUYPASS assigns this program (001 BUYPASS fleet or 059 Wright Express)<br><br>**Recorded review:** `f852a165`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037733** (BR63_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-037733.step1.purchase.json`, `TD-TC-037733.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-037733 step1 purchase → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-037733 step1/step2 and ran 'code E-2b 001' / page 274 - the validator expects 020 Credit, which does not fit a WEX ISO fleet card, but whether 001 BUYPASS fleet or 059 Wright Express is the right Appendix E code is not decided by the files. ⚠️<br><br>**Step 4: Action.** Transaction Type 0 + the card type BUYPASS assigns this program (001 BUYPASS fleet or 059 Wright Express)

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-037756`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-037756 and its TD and ran spec-find - I found no ATL105 list of supported transactions for this fleet program that excludes Mail/Phone Reversal (only EBT 10.5.3 has one), so whether the decline premise holds needs BUYPASS.<br><br>**Action:** premise stated in ATL105<br><br>**Recorded review:** `e395ec11`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037756** (BR63_TS1_TC34)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 WEX ISO Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-037756.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C001) on the fleet card → declined (to confirm)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-037756 and its TD and ran spec-find - I found no ATL105 list of supported transactions for this fleet program that excludes Mail/Phone Reversal (only EBT 10.5.3 has one), so whether the decline premise holds needs BUYPASS. ⚠️<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-037720`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-037720 TD and checked Appendix E (001 BUYPASS fleet, 059 Wright Express) - the expected 020 Credit is not supported, but which fleet card type applies is a BUYPASS/client setup question.<br><br>**Action:** valid Appendix E card type for this program<br><br>**Recorded review:** `affae5e6`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037720** (BR63_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-037720.step1.purchase.json`, `TD-TC-037720.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-037720 → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-037720 TD and checked Appendix E (001 BUYPASS fleet, 059 Wright Express) - the expected 020 Credit is not supported, but which fleet card type applies is a BUYPASS/client setup question. ⚠️<br><br>**Step 4: Action.** valid Appendix E card type for this program

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-037720`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-037720 (Purchase/Capture then Purchase Reversal with UUID) - several approval codes are accepted with no stated host setup (precedent C-04).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `7df30c99`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037720** (BR63_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-037720.step1.purchase.json`, `TD-TC-037720.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-037720 (Purchase/Capture then Purchase Reversal with UUID) - several approval codes are accepted with no stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-037859`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-037859 TD (T005 101, T032 08001C) - no rule opened states the expiry format for entry mode 10; to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `19132510`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037859** (BR63_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-037859.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0627` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-037859 TD (T005 101, T032 08001C) - no rule opened states the expiry format for entry mode 10; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-037934`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened the auth-only, completion and totals TD of TC-037934 - whether an AO bucket remains after the authorization is completed is not decided by a rule I opened; to confirm with BUYPASS.<br><br>**Action:** AO bucket after completion?<br><br>**Recorded review:** `a5e0c05c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037934** (BR63_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-037934.step1.auth-only.json`, `TD-TC-037934.step2.completion.json`, `TD-TC-037934.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-037934 step3 totals → Segment 105`<br><br>**Step 2: What the test data sends / setup.** `only FL bucket after Authorization Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened the auth-only, completion and totals TD of TC-037934 - whether an AO bucket remains after the authorization is completed is not decided by a rule I opened; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** AO bucket after completion?

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-038010`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened the return and totals TD of TC-038010 and the sidecar - ATL105 defines no sign for a negative bucket amount; to confirm with BUYPASS.<br><br>**Action:** sign of a negative net totals amount<br><br>**Recorded review:** `911a3fb7`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-038010** (BR63_TS13_TC8)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-038010.step1.return.json`, `TD-TC-038010.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-038010 step2 totals → Segment 105 → FL bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened the return and totals TD of TC-038010 and the sidecar - ATL105 defines no sign for a negative bucket amount; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** sign of a negative net totals amount

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-037736 → TD-TC-037736.step1.purchase.json, TD-TC-037736.step2.timeout-reversal.json<br>TC-037773 → TD-TC-037773.step1.purchase.json, TD-TC-037773.step2.reversal.json<br>TC-037775 → TD-TC-037775.step1.purchase.json, TD-TC-037775.step2.timeout-reversal.json<br>TC-037806 → TD-TC-037806.step1.purchase.json, TD-TC-037806.step2.reversal.json<br>TC-037808 → TD-TC-037808.step1.purchase.json, TD-TC-037808.step2.timeout-reversal.json<br>TC-037839 → TD-TC-037839.step1.purchase.json, TD-TC-037839.step2.reversal.json<br>TC-037841 → TD-TC-037841.step1.purchase.json, TD-TC-037841.step2.timeout-reversal.json<br>TC-037872 → TD-TC-037872.step1.purchase.json, TD-TC-037872.step2.reversal.json<br>TC-037874 → TD-TC-037874.step1.purchase.json, TD-TC-037874.step2.timeout-reversal.json<br>TC-037905 → TD-TC-037905.step1.purchase.json, TD-TC-037905.step2.reversal.json<br>TC-037907 → TD-TC-037907.step1.purchase.json, TD-TC-037907.step2.timeout-reversal.json<br>TC-037928 → TD-TC-037928.step1.auth-only.json, TD-TC-037928.step2.completion.json<br>TC-037941 → TD-TC-037941.step1.auth-only.json, TD-TC-037941.step2.completion.json<br>TC-037954 → TD-TC-037954.step1.auth-only.json, TD-TC-037954.step2.completion.json<br>TC-037967 → TD-TC-037967.step1.auth-only.json, TD-TC-037967.step2.completion.json<br>TC-037980 → TD-TC-037980.step1.auth-only.json, TD-TC-037980.step2.completion.json<br>TC-037992 → TD-TC-037992.step1.auth-only.json, TD-TC-037992.step2.completion.json<br>TC-038006 → TD-TC-038006.step1.return.json, TD-TC-038006.step2.void-return.json<br>TC-038015 → TD-TC-038015.step1.return.json, TD-TC-038015.step2.void-return.json<br>TC-038024 → TD-TC-038024.step1.return.json, TD-TC-038024.step2.void-return.json<br>TC-038033 → TD-TC-038033.step1.return.json, TD-TC-038033.step2.void-return.json<br>TC-038042 → TD-TC-038042.step1.return.json, TD-TC-038042.step2.void-return.json<br>TC-038050 → TD-TC-038050.step1.return.json, TD-TC-038050.step2.void-return.json<br>TC-038109 → TD-TC-038109.json<br>TC-038110 → TD-TC-038110.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037736** (BR63_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-037736.step1.purchase.json`, `TD-TC-037736.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-037736.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-037734`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both steps of TC-037734 - step 2 deliberately uses a different Terminal Identifier (the single broken rule); per the recorded BA/dev decision (part D, C-07) the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** second terminal assigned by BUYPASS at execution<br><br>**Recorded review:** `cdf59c31`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_iso_fleet/WEX_ISO_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037734** (BR63_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 WEX ISO Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-037734.step1.purchase.json`, `TD-TC-037734.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-037734 step2 reversal → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps of TC-037734 - step 2 deliberately uses a different Terminal Identifier (the single broken rule); per the recorded BA/dev decision (part D, C-07) the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second terminal assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
