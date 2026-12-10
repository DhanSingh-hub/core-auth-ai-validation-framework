# Run Set 30-11-2026: Defect Sheet (WEX OTR Fleet Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_cases/test_cases.jsonl>) (349 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data>) (547 files)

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

**Main:** `atl105-full-generated-79262bfd2f`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `wex_otr_fleet_fleet:main:20261201-160828-a6d049` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 347

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md>) · easy-read: [WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md>)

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

14-23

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

24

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (9 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

24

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

Generated from the finalized batch(es) `wex_otr_fleet_fleet@20261201-160828-a6d049`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**44 TCs** (Main)<br>TC-046722 → TD-TC-046722.step1.purchase.json, TD-TC-046722.step2.reversal.json<br>TC-046723 → TD-TC-046723.step1.purchase.json, TD-TC-046723.step2.reversal.json<br>TC-046724 → TD-TC-046724.step1.purchase.json, TD-TC-046724.step2.timeout-reversal.json<br>TC-046725 → TD-TC-046725.step1.purchase.json, TD-TC-046725.step2.timeout-reversal.json<br>TC-046731 → TD-TC-046731.step1.purchase.json, TD-TC-046731.step2.reversal.json<br>TC-046732 → TD-TC-046732.step1.purchase.json, TD-TC-046732.step2.timeout-reversal.json<br>TC-046733 → TD-TC-046733.step1.purchase.json, TD-TC-046733.step2.timeout-reversal.json, TD-TC-046733.step3.timeout-reversal.json<br>TC-046734 → TD-TC-046734.step1.purchase.json, TD-TC-046734.step2.timeout-reversal.json<br>TC-046735 → TD-TC-046735.step1.purchase.json, TD-TC-046735.step2.timeout-reversal.json<br>TC-046736 → TD-TC-046736.step1.purchase.json, TD-TC-046736.step2.timeout-reversal.json<br>TC-046737 → TD-TC-046737.step1.purchase.json, TD-TC-046737.step2.timeout-reversal.json, TD-TC-046737.step3.timeout-reversal.json, TD-TC-046737.step4.timeout-reversal.json<br>TC-046738 → TD-TC-046738.step1.purchase.json, TD-TC-046738.step2.reversal.json, TD-TC-046738.step3.totals.json<br>TC-046755 → TD-TC-046755.step1.purchase.json, TD-TC-046755.step2.reversal.json<br>TC-046756 → TD-TC-046756.step1.purchase.json, TD-TC-046756.step2.reversal.json<br>TC-046757 → TD-TC-046757.step1.purchase.json, TD-TC-046757.step2.timeout-reversal.json<br>TC-046758 → TD-TC-046758.step1.purchase.json, TD-TC-046758.step2.timeout-reversal.json<br>TC-046764 → TD-TC-046764.step1.purchase.json, TD-TC-046764.step2.reversal.json<br>TC-046765 → TD-TC-046765.step1.purchase.json, TD-TC-046765.step2.timeout-reversal.json<br>TC-046766 → TD-TC-046766.step1.purchase.json, TD-TC-046766.step2.timeout-reversal.json, TD-TC-046766.step3.timeout-reversal.json<br>TC-046767 → TD-TC-046767.step1.purchase.json, TD-TC-046767.step2.timeout-reversal.json<br>TC-046768 → TD-TC-046768.step1.purchase.json, TD-TC-046768.step2.timeout-reversal.json<br>TC-046769 → TD-TC-046769.step1.purchase.json, TD-TC-046769.step2.timeout-reversal.json<br>TC-046770 → TD-TC-046770.step1.purchase.json, TD-TC-046770.step2.timeout-reversal.json, TD-TC-046770.step3.timeout-reversal.json, TD-TC-046770.step4.timeout-reversal.json<br>TC-046771 → TD-TC-046771.step1.purchase.json, TD-TC-046771.step2.reversal.json, TD-TC-046771.step3.totals.json<br>TC-046788 → TD-TC-046788.step1.purchase.json, TD-TC-046788.step2.reversal.json<br>TC-046789 → TD-TC-046789.step1.purchase.json, TD-TC-046789.step2.reversal.json<br>TC-046790 → TD-TC-046790.step1.purchase.json, TD-TC-046790.step2.timeout-reversal.json<br>TC-046791 → TD-TC-046791.step1.purchase.json, TD-TC-046791.step2.timeout-reversal.json<br>TC-046795 → TD-TC-046795.step1.purchase.json, TD-TC-046795.step2.reversal.json<br>TC-046796 → TD-TC-046796.step1.purchase.json, TD-TC-046796.step2.timeout-reversal.json<br>TC-046797 → TD-TC-046797.step1.purchase.json, TD-TC-046797.step2.timeout-reversal.json, TD-TC-046797.step3.timeout-reversal.json<br>TC-046798 → TD-TC-046798.step1.purchase.json, TD-TC-046798.step2.timeout-reversal.json<br>TC-046799 → TD-TC-046799.step1.purchase.json, TD-TC-046799.step2.timeout-reversal.json<br>TC-046800 → TD-TC-046800.step1.purchase.json, TD-TC-046800.step2.timeout-reversal.json<br>TC-046801 → TD-TC-046801.step1.purchase.json, TD-TC-046801.step2.timeout-reversal.json, TD-TC-046801.step3.timeout-reversal.json, TD-TC-046801.step4.timeout-reversal.json<br>TC-046802 → TD-TC-046802.step1.purchase.json, TD-TC-046802.step2.reversal.json, TD-TC-046802.step3.totals.json<br>TC-046873 → TD-TC-046873.step1.auth-only.json, TD-TC-046873.step2.completion.json, TD-TC-046873.step3.reversal.json<br>TC-046874 → TD-TC-046874.step1.auth-only.json, TD-TC-046874.step2.completion.json, TD-TC-046874.step3.timeout-reversal.json<br>TC-046886 → TD-TC-046886.step1.auth-only.json, TD-TC-046886.step2.completion.json, TD-TC-046886.step3.reversal.json<br>TC-046887 → TD-TC-046887.step1.auth-only.json, TD-TC-046887.step2.completion.json, TD-TC-046887.step3.timeout-reversal.json<br>TC-046899 → TD-TC-046899.step1.auth-only.json, TD-TC-046899.step2.completion.json, TD-TC-046899.step3.reversal.json<br>TC-046900 → TD-TC-046900.step1.auth-only.json, TD-TC-046900.step2.completion.json, TD-TC-046900.step3.timeout-reversal.json<br>TC-046959 → TD-TC-046959.step1.purchase.json, TD-TC-046959.step2.reversal.json, TD-TC-046959.step3.reversal.json<br>TC-046963 → TD-TC-046963.step1.purchase.json, TD-TC-046963.step2.reversal.json, TD-TC-046963.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0228' (February 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2802'; the file repeats '0228', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2802 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046722** (BR85_TS3_TC12)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-046722.step1.purchase.json`, `TD-TC-046722.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046722.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565887796658306`**<br>• **Card Discretionary Block Data** = **`0228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`467221`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-046722.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5565887796658306`**<br>• **Card Discretionary Block Data** = **`0228`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`HMAFJJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0228' (February 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2802'; the file repeats '0228', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0228` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2802` - the expiry as YYMM (the original's MMYY `0228` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2802 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-046722.step2.reversal.json line 15](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046722.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-046851 → TD-TC-046851.step1.auth-only.json, TD-TC-046851.step2.completion.json, TD-TC-046851.step3.totals.json<br>TC-046852 → TD-TC-046852.step1.auth-only.json, TD-TC-046852.step2.totals.json<br>TC-046864 → TD-TC-046864.step1.auth-only.json, TD-TC-046864.step2.completion.json, TD-TC-046864.step3.totals.json<br>TC-046865 → TD-TC-046865.step1.auth-only.json, TD-TC-046865.step2.totals.json<br>TC-046877 → TD-TC-046877.step1.auth-only.json, TD-TC-046877.step2.completion.json, TD-TC-046877.step3.totals.json<br>TC-046878 → TD-TC-046878.step1.auth-only.json, TD-TC-046878.step2.totals.json<br>TC-046890 → TD-TC-046890.step1.auth-only.json, TD-TC-046890.step2.completion.json, TD-TC-046890.step3.totals.json<br>TC-046891 → TD-TC-046891.step1.auth-only.json, TD-TC-046891.step2.totals.json<br>TC-046903 → TD-TC-046903.step1.auth-only.json, TD-TC-046903.step2.completion.json, TD-TC-046903.step3.totals.json<br>TC-046904 → TD-TC-046904.step1.auth-only.json, TD-TC-046904.step2.totals.json<br>TC-046915 → TD-TC-046915.step1.auth-only.json, TD-TC-046915.step2.completion.json, TD-TC-046915.step3.totals.json<br>TC-046916 → TD-TC-046916.step1.auth-only.json, TD-TC-046916.step2.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046851** (BR85_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-046851.step1.auth-only.json`, `TD-TC-046851.step2.completion.json`, `TD-TC-046851.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046851.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5568050561610187`**<br>• **Card Discretionary Block Data** = **`29011015238934545712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`468511`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-046851.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568050561610187`**<br>• **Card Discretionary Block Data** = **`2901`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`468511`**<br>• **Approval Number** = **`ONI7HD`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-046851.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`5RECG46I`**<br>• **Software Version** = **`W14CMWCD`**<br>• **Firmware Version** = **`9LTICSTB`**<br>• **Sequence Number** = **`468512`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-046851.step3.totals.json line 5](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046851.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**99 TCs** (Main)<br>TC-046650 → TD-TC-046650.step1.purchase.json, TD-TC-046650.step2.reversal.json<br>TC-046651 → TD-TC-046651.step1.purchase.json, TD-TC-046651.step2.timeout-reversal.json<br>TC-046652 → TD-TC-046652.step1.purchase.json, TD-TC-046652.step2.timeout-reversal.json<br>TC-046660 → TD-TC-046660.step1.purchase.json, TD-TC-046660.step2.timeout-reversal.json, TD-TC-046660.step3.timeout-reversal.json<br>TC-046661 → TD-TC-046661.step1.purchase.json, TD-TC-046661.step2.timeout-reversal.json<br>TC-046672 → TD-TC-046672.json<br>TC-046673 → TD-TC-046673.json<br>TC-046675 → TD-TC-046675.json<br>TC-046689 → TD-TC-046689.step1.purchase.json, TD-TC-046689.step2.reversal.json<br>TC-046690 → TD-TC-046690.step1.purchase.json, TD-TC-046690.step2.reversal.json<br>TC-046691 → TD-TC-046691.step1.purchase.json, TD-TC-046691.step2.timeout-reversal.json<br>TC-046692 → TD-TC-046692.step1.purchase.json, TD-TC-046692.step2.timeout-reversal.json<br>TC-046700 → TD-TC-046700.step1.purchase.json, TD-TC-046700.step2.timeout-reversal.json, TD-TC-046700.step3.timeout-reversal.json<br>TC-046701 → TD-TC-046701.step1.purchase.json, TD-TC-046701.step2.timeout-reversal.json<br>TC-046722 → TD-TC-046722.step1.purchase.json, TD-TC-046722.step2.reversal.json<br>TC-046723 → TD-TC-046723.step1.purchase.json, TD-TC-046723.step2.reversal.json<br>TC-046724 → TD-TC-046724.step1.purchase.json, TD-TC-046724.step2.timeout-reversal.json<br>TC-046725 → TD-TC-046725.step1.purchase.json, TD-TC-046725.step2.timeout-reversal.json<br>TC-046733 → TD-TC-046733.step1.purchase.json, TD-TC-046733.step2.timeout-reversal.json, TD-TC-046733.step3.timeout-reversal.json<br>TC-046734 → TD-TC-046734.step1.purchase.json, TD-TC-046734.step2.timeout-reversal.json<br>TC-046755 → TD-TC-046755.step1.purchase.json, TD-TC-046755.step2.reversal.json<br>TC-046756 → TD-TC-046756.step1.purchase.json, TD-TC-046756.step2.reversal.json<br>TC-046757 → TD-TC-046757.step1.purchase.json, TD-TC-046757.step2.timeout-reversal.json<br>TC-046758 → TD-TC-046758.step1.purchase.json, TD-TC-046758.step2.timeout-reversal.json<br>TC-046766 → TD-TC-046766.step1.purchase.json, TD-TC-046766.step2.timeout-reversal.json, TD-TC-046766.step3.timeout-reversal.json<br>TC-046767 → TD-TC-046767.step1.purchase.json, TD-TC-046767.step2.timeout-reversal.json<br>TC-046788 → TD-TC-046788.step1.purchase.json, TD-TC-046788.step2.reversal.json<br>TC-046789 → TD-TC-046789.step1.purchase.json, TD-TC-046789.step2.reversal.json<br>TC-046790 → TD-TC-046790.step1.purchase.json, TD-TC-046790.step2.timeout-reversal.json<br>TC-046791 → TD-TC-046791.step1.purchase.json, TD-TC-046791.step2.timeout-reversal.json<br>TC-046797 → TD-TC-046797.step1.purchase.json, TD-TC-046797.step2.timeout-reversal.json, TD-TC-046797.step3.timeout-reversal.json<br>TC-046798 → TD-TC-046798.step1.purchase.json, TD-TC-046798.step2.timeout-reversal.json<br>TC-046821 → TD-TC-046821.step1.purchase.json, TD-TC-046821.step2.reversal.json<br>TC-046822 → TD-TC-046822.step1.purchase.json, TD-TC-046822.step2.reversal.json<br>TC-046823 → TD-TC-046823.step1.purchase.json, TD-TC-046823.step2.timeout-reversal.json<br>TC-046824 → TD-TC-046824.step1.purchase.json, TD-TC-046824.step2.timeout-reversal.json<br>TC-046832 → TD-TC-046832.step1.purchase.json, TD-TC-046832.step2.timeout-reversal.json, TD-TC-046832.step3.timeout-reversal.json<br>TC-046833 → TD-TC-046833.step1.purchase.json, TD-TC-046833.step2.timeout-reversal.json<br>TC-046844 → TD-TC-046844.step1.auth-only.json, TD-TC-046844.step2.completion.json<br>TC-046845 → TD-TC-046845.step1.auth-only.json, TD-TC-046845.step2.completion.json<br>TC-046854 → TD-TC-046854.step1.auth-only.json, TD-TC-046854.step2.completion.json<br>TC-046855 → TD-TC-046855.json<br>TC-046857 → TD-TC-046857.step1.auth-only.json, TD-TC-046857.step2.completion.json<br>TC-046858 → TD-TC-046858.step1.auth-only.json, TD-TC-046858.step2.completion.json<br>TC-046867 → TD-TC-046867.step1.auth-only.json, TD-TC-046867.step2.completion.json<br>TC-046868 → TD-TC-046868.json<br>TC-046870 → TD-TC-046870.step1.auth-only.json, TD-TC-046870.step2.completion.json<br>TC-046871 → TD-TC-046871.step1.auth-only.json, TD-TC-046871.step2.completion.json<br>TC-046880 → TD-TC-046880.step1.auth-only.json, TD-TC-046880.step2.completion.json<br>TC-046881 → TD-TC-046881.json<br>TC-046883 → TD-TC-046883.step1.auth-only.json, TD-TC-046883.step2.completion.json<br>TC-046884 → TD-TC-046884.step1.auth-only.json, TD-TC-046884.step2.completion.json<br>TC-046893 → TD-TC-046893.step1.auth-only.json, TD-TC-046893.step2.completion.json<br>TC-046894 → TD-TC-046894.json<br>TC-046896 → TD-TC-046896.step1.auth-only.json, TD-TC-046896.step2.completion.json<br>TC-046897 → TD-TC-046897.step1.auth-only.json, TD-TC-046897.step2.completion.json<br>TC-046905 → TD-TC-046905.step1.auth-only.json, TD-TC-046905.step2.completion.json<br>TC-046906 → TD-TC-046906.json<br>TC-046908 → TD-TC-046908.step1.auth-only.json, TD-TC-046908.step2.completion.json<br>TC-046909 → TD-TC-046909.step1.auth-only.json, TD-TC-046909.step2.completion.json<br>TC-046918 → TD-TC-046918.step1.auth-only.json, TD-TC-046918.step2.completion.json<br>TC-046919 → TD-TC-046919.json<br>TC-046923 → TD-TC-046923.json<br>TC-046927 → TD-TC-046927.json<br>TC-046931 → TD-TC-046931.json<br>TC-046935 → TD-TC-046935.json<br>TC-046938 → TD-TC-046938.json<br>TC-046942 → TD-TC-046942.json<br>TC-046951 → TD-TC-046951.step1.purchase.json, TD-TC-046951.step2.reversal.json, TD-TC-046951.step3.reversal.json<br>TC-046952 → TD-TC-046952.json<br>TC-046955 → TD-TC-046955.step1.purchase.json, TD-TC-046955.step2.reversal.json, TD-TC-046955.step3.reversal.json<br>TC-046956 → TD-TC-046956.json<br>TC-046959 → TD-TC-046959.step1.purchase.json, TD-TC-046959.step2.reversal.json, TD-TC-046959.step3.reversal.json<br>TC-046960 → TD-TC-046960.json<br>TC-046963 → TD-TC-046963.step1.purchase.json, TD-TC-046963.step2.reversal.json, TD-TC-046963.step3.reversal.json<br>TC-046964 → TD-TC-046964.json<br>TC-046967 → TD-TC-046967.step1.purchase.json, TD-TC-046967.step2.reversal.json, TD-TC-046967.step3.reversal.json<br>TC-046968 → TD-TC-046968.json<br>TC-046971 → TD-TC-046971.json<br>TC-046974 → TD-TC-046974.json<br>TC-046977 → TD-TC-046977.json<br>TC-046980 → TD-TC-046980.json<br>TC-046983 → TD-TC-046983.json<br>TC-046990 → TD-TC-046990.json<br>TC-046991 → TD-TC-046991.json<br>TC-046992 → TD-TC-046992.json<br>TC-046993 → TD-TC-046993.json<br>TC-046994 → TD-TC-046994.json<br>TC-046995 → TD-TC-046995.json<br>TC-046996 → TD-TC-046996.json<br>TC-046997 → TD-TC-046997.json<br>TC-046998 → TD-TC-046998.json<br>TC-046999 → TD-TC-046999.json<br>TC-047000 → TD-TC-047000.json<br>TC-047001 → TD-TC-047001.json<br>TC-047002 → TD-TC-047002.json<br>TC-047003 → TD-TC-047003.json<br>TC-047006 → TD-TC-047006.json<br>TC-047007 → TD-TC-047007.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-046649.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046650** (BR85_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-046650.step1.purchase.json`, `TD-TC-046650.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046650.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5533450984503534`**<br>• **Card Discretionary Block Data** = **`30051011928924879012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466501`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-046650.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5533450984503534`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466501`**<br>• **Approval Number** = **`HTABDE`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-046650.step1.purchase.json line 10](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046650.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-046788 → TD-TC-046788.step1.purchase.json, TD-TC-046788.step2.reversal.json<br>TC-046789 → TD-TC-046789.step1.purchase.json, TD-TC-046789.step2.reversal.json<br>TC-046790 → TD-TC-046790.step1.purchase.json, TD-TC-046790.step2.timeout-reversal.json<br>TC-046791 → TD-TC-046791.step1.purchase.json, TD-TC-046791.step2.timeout-reversal.json<br>TC-046797 → TD-TC-046797.step1.purchase.json, TD-TC-046797.step2.timeout-reversal.json, TD-TC-046797.step3.timeout-reversal.json<br>TC-046798 → TD-TC-046798.step1.purchase.json, TD-TC-046798.step2.timeout-reversal.json<br>TC-046896 → TD-TC-046896.step1.auth-only.json, TD-TC-046896.step2.completion.json<br>TC-046897 → TD-TC-046897.step1.auth-only.json, TD-TC-046897.step2.completion.json<br>TC-046905 → TD-TC-046905.step1.auth-only.json, TD-TC-046905.step2.completion.json<br>TC-046906 → TD-TC-046906.json<br>TC-046938 → TD-TC-046938.json<br>TC-047007 → TD-TC-047007.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046788** (BR85_TS5_TC12)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-046788.step1.purchase.json`, `TD-TC-046788.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046788.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561883051400256`**<br>• **Card Discretionary Block Data** = **`0932`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`467881`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-046788.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5561883051400256`**<br>• **Card Discretionary Block Data** = **`0932`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`CJNLFC`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-046788.step1.purchase.json line 58](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046788.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-046996 → TD-TC-046996.json<br>TC-047003 → TD-TC-047003.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046996** (BR85_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-046996.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `089`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5560953830482197`**<br>• **Card Discretionary Block Data** = **`29021012017027153712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`469961`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-046996.json line 58](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046996.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-047007 → TD-TC-047007.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047007** (BR85_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.561 requires it<br>**File:** `TD-TC-047007.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532849461471035`**<br>• **Card Discretionary Block Data** = **`0129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`470071`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-047007.json line 58](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-047007.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**246 TCs** (Main)<br>TC-046637 → TD-TC-046637.json<br>TC-046638 → TD-TC-046638.json<br>TC-046639 → TD-TC-046639.json<br>TC-046640 → TD-TC-046640.json<br>TC-046641 → TD-TC-046641.json<br>TC-046642 → TD-TC-046642.json<br>TC-046644 → TD-TC-046644.json<br>TC-046645 → TD-TC-046645.json<br>TC-046646 → TD-TC-046646.json<br>TC-046647 → TD-TC-046647.json<br>TC-046653 → TD-TC-046653.json<br>TC-046655 → TD-TC-046655.json<br>TC-046656 → TD-TC-046656.json<br>TC-046657 → TD-TC-046657.json<br>TC-046658 → TD-TC-046658.step1.purchase.json, TD-TC-046658.step2.reversal.json<br>TC-046659 → TD-TC-046659.step1.purchase.json, TD-TC-046659.step2.timeout-reversal.json<br>TC-046662 → TD-TC-046662.step1.purchase.json, TD-TC-046662.step2.timeout-reversal.json<br>TC-046663 → TD-TC-046663.step1.purchase.json, TD-TC-046663.step2.timeout-reversal.json<br>TC-046664 → TD-TC-046664.step1.purchase.json, TD-TC-046664.step2.timeout-reversal.json, TD-TC-046664.step3.timeout-reversal.json, TD-TC-046664.step4.timeout-reversal.json<br>TC-046665 → TD-TC-046665.step1.purchase.json, TD-TC-046665.step2.reversal.json, TD-TC-046665.step3.totals.json<br>TC-046666 → TD-TC-046666.step1.purchase.json, TD-TC-046666.step2.totals.json<br>TC-046667 → TD-TC-046667.json<br>TC-046668 → TD-TC-046668.json<br>TC-046670 → TD-TC-046670.json<br>TC-046671 → TD-TC-046671.json<br>TC-046674 → TD-TC-046674.json<br>TC-046676 → TD-TC-046676.json<br>TC-046677 → TD-TC-046677.json<br>TC-046678 → TD-TC-046678.json<br>TC-046679 → TD-TC-046679.json<br>TC-046680 → TD-TC-046680.json<br>TC-046681 → TD-TC-046681.json<br>TC-046682 → TD-TC-046682.json<br>TC-046684 → TD-TC-046684.json<br>TC-046685 → TD-TC-046685.json<br>TC-046686 → TD-TC-046686.json<br>TC-046687 → TD-TC-046687.json<br>TC-046693 → TD-TC-046693.json<br>TC-046695 → TD-TC-046695.json<br>TC-046696 → TD-TC-046696.json<br>TC-046697 → TD-TC-046697.json<br>TC-046698 → TD-TC-046698.step1.purchase.json, TD-TC-046698.step2.reversal.json<br>TC-046699 → TD-TC-046699.step1.purchase.json, TD-TC-046699.step2.timeout-reversal.json<br>TC-046702 → TD-TC-046702.step1.purchase.json, TD-TC-046702.step2.timeout-reversal.json<br>TC-046703 → TD-TC-046703.step1.purchase.json, TD-TC-046703.step2.timeout-reversal.json<br>TC-046704 → TD-TC-046704.step1.purchase.json, TD-TC-046704.step2.timeout-reversal.json, TD-TC-046704.step3.timeout-reversal.json, TD-TC-046704.step4.timeout-reversal.json<br>TC-046705 → TD-TC-046705.step1.purchase.json, TD-TC-046705.step2.reversal.json, TD-TC-046705.step3.totals.json<br>TC-046706 → TD-TC-046706.step1.purchase.json, TD-TC-046706.step2.totals.json<br>TC-046707 → TD-TC-046707.json<br>TC-046708 → TD-TC-046708.json<br>TC-046710 → TD-TC-046710.json<br>TC-046711 → TD-TC-046711.json<br>TC-046712 → TD-TC-046712.json<br>TC-046713 → TD-TC-046713.json<br>TC-046714 → TD-TC-046714.json<br>TC-046715 → TD-TC-046715.json<br>TC-046717 → TD-TC-046717.json<br>TC-046718 → TD-TC-046718.json<br>TC-046719 → TD-TC-046719.json<br>TC-046720 → TD-TC-046720.json<br>TC-046726 → TD-TC-046726.json<br>TC-046728 → TD-TC-046728.json<br>TC-046729 → TD-TC-046729.json<br>TC-046730 → TD-TC-046730.json<br>TC-046731 → TD-TC-046731.step1.purchase.json, TD-TC-046731.step2.reversal.json<br>TC-046732 → TD-TC-046732.step1.purchase.json, TD-TC-046732.step2.timeout-reversal.json<br>TC-046735 → TD-TC-046735.step1.purchase.json, TD-TC-046735.step2.timeout-reversal.json<br>TC-046736 → TD-TC-046736.step1.purchase.json, TD-TC-046736.step2.timeout-reversal.json<br>TC-046737 → TD-TC-046737.step1.purchase.json, TD-TC-046737.step2.timeout-reversal.json, TD-TC-046737.step3.timeout-reversal.json, TD-TC-046737.step4.timeout-reversal.json<br>TC-046738 → TD-TC-046738.step1.purchase.json, TD-TC-046738.step2.reversal.json, TD-TC-046738.step3.totals.json<br>TC-046739 → TD-TC-046739.step1.purchase.json, TD-TC-046739.step2.totals.json<br>TC-046740 → TD-TC-046740.json<br>TC-046741 → TD-TC-046741.json<br>TC-046743 → TD-TC-046743.json<br>TC-046744 → TD-TC-046744.json<br>TC-046745 → TD-TC-046745.json<br>TC-046746 → TD-TC-046746.json<br>TC-046747 → TD-TC-046747.json<br>TC-046748 → TD-TC-046748.json<br>TC-046750 → TD-TC-046750.json<br>TC-046751 → TD-TC-046751.json<br>TC-046752 → TD-TC-046752.json<br>TC-046753 → TD-TC-046753.json<br>TC-046759 → TD-TC-046759.json<br>TC-046761 → TD-TC-046761.json<br>TC-046762 → TD-TC-046762.json<br>TC-046763 → TD-TC-046763.json<br>TC-046764 → TD-TC-046764.step1.purchase.json, TD-TC-046764.step2.reversal.json<br>TC-046765 → TD-TC-046765.step1.purchase.json, TD-TC-046765.step2.timeout-reversal.json<br>TC-046768 → TD-TC-046768.step1.purchase.json, TD-TC-046768.step2.timeout-reversal.json<br>TC-046769 → TD-TC-046769.step1.purchase.json, TD-TC-046769.step2.timeout-reversal.json<br>TC-046770 → TD-TC-046770.step1.purchase.json, TD-TC-046770.step2.timeout-reversal.json, TD-TC-046770.step3.timeout-reversal.json, TD-TC-046770.step4.timeout-reversal.json<br>TC-046771 → TD-TC-046771.step1.purchase.json, TD-TC-046771.step2.reversal.json, TD-TC-046771.step3.totals.json<br>TC-046772 → TD-TC-046772.step1.purchase.json, TD-TC-046772.step2.totals.json<br>TC-046773 → TD-TC-046773.json<br>TC-046774 → TD-TC-046774.json<br>TC-046776 → TD-TC-046776.json<br>TC-046777 → TD-TC-046777.json<br>TC-046778 → TD-TC-046778.json<br>TC-046779 → TD-TC-046779.json<br>TC-046780 → TD-TC-046780.json<br>TC-046781 → TD-TC-046781.json<br>TC-046783 → TD-TC-046783.json<br>TC-046784 → TD-TC-046784.json<br>TC-046785 → TD-TC-046785.json<br>TC-046786 → TD-TC-046786.json<br>TC-046792 → TD-TC-046792.json<br>TC-046793 → TD-TC-046793.json<br>TC-046794 → TD-TC-046794.json<br>TC-046795 → TD-TC-046795.step1.purchase.json, TD-TC-046795.step2.reversal.json<br>TC-046796 → TD-TC-046796.step1.purchase.json, TD-TC-046796.step2.timeout-reversal.json<br>TC-046799 → TD-TC-046799.step1.purchase.json, TD-TC-046799.step2.timeout-reversal.json<br>TC-046800 → TD-TC-046800.step1.purchase.json, TD-TC-046800.step2.timeout-reversal.json<br>TC-046801 → TD-TC-046801.step1.purchase.json, TD-TC-046801.step2.timeout-reversal.json, TD-TC-046801.step3.timeout-reversal.json, TD-TC-046801.step4.timeout-reversal.json<br>TC-046802 → TD-TC-046802.step1.purchase.json, TD-TC-046802.step2.reversal.json, TD-TC-046802.step3.totals.json<br>TC-046803 → TD-TC-046803.step1.purchase.json, TD-TC-046803.step2.totals.json<br>TC-046804 → TD-TC-046804.json<br>TC-046805 → TD-TC-046805.json<br>TC-046808 → TD-TC-046808.json<br>TC-046809 → TD-TC-046809.json<br>TC-046810 → TD-TC-046810.json<br>TC-046811 → TD-TC-046811.json<br>TC-046812 → TD-TC-046812.json<br>TC-046813 → TD-TC-046813.json<br>TC-046814 → TD-TC-046814.json<br>TC-046816 → TD-TC-046816.json<br>TC-046817 → TD-TC-046817.json<br>TC-046818 → TD-TC-046818.json<br>TC-046819 → TD-TC-046819.json<br>TC-046825 → TD-TC-046825.json<br>TC-046827 → TD-TC-046827.json<br>TC-046828 → TD-TC-046828.json<br>TC-046829 → TD-TC-046829.json<br>TC-046830 → TD-TC-046830.step1.purchase.json, TD-TC-046830.step2.reversal.json<br>TC-046831 → TD-TC-046831.step1.purchase.json, TD-TC-046831.step2.timeout-reversal.json<br>TC-046834 → TD-TC-046834.step1.purchase.json, TD-TC-046834.step2.timeout-reversal.json<br>TC-046835 → TD-TC-046835.step1.purchase.json, TD-TC-046835.step2.timeout-reversal.json<br>TC-046836 → TD-TC-046836.step1.purchase.json, TD-TC-046836.step2.timeout-reversal.json, TD-TC-046836.step3.timeout-reversal.json, TD-TC-046836.step4.timeout-reversal.json<br>TC-046837 → TD-TC-046837.step1.purchase.json, TD-TC-046837.step2.reversal.json, TD-TC-046837.step3.totals.json<br>TC-046838 → TD-TC-046838.step1.purchase.json, TD-TC-046838.step2.totals.json<br>TC-046839 → TD-TC-046839.json<br>TC-046840 → TD-TC-046840.json<br>TC-046842 → TD-TC-046842.step1.auth-only.json, TD-TC-046842.step2.completion.json<br>TC-046843 → TD-TC-046843.json<br>TC-046846 → TD-TC-046846.step1.auth-only.json, TD-TC-046846.step2.completion.json<br>TC-046847 → TD-TC-046847.step1.auth-only.json, TD-TC-046847.step2.completion.json, TD-TC-046847.step3.reversal.json<br>TC-046848 → TD-TC-046848.step1.auth-only.json, TD-TC-046848.step2.completion.json, TD-TC-046848.step3.timeout-reversal.json<br>TC-046849 → TD-TC-046849.step1.auth-only.json, TD-TC-046849.step2.completion.json<br>TC-046850 → TD-TC-046850.step1.auth-only.json, TD-TC-046850.step2.completion.json<br>TC-046851 → TD-TC-046851.step1.auth-only.json, TD-TC-046851.step2.completion.json, TD-TC-046851.step3.totals.json<br>TC-046852 → TD-TC-046852.step1.auth-only.json, TD-TC-046852.step2.totals.json<br>TC-046856 → TD-TC-046856.json<br>TC-046859 → TD-TC-046859.step1.auth-only.json, TD-TC-046859.step2.completion.json<br>TC-046860 → TD-TC-046860.step1.auth-only.json, TD-TC-046860.step2.completion.json, TD-TC-046860.step3.reversal.json<br>TC-046861 → TD-TC-046861.step1.auth-only.json, TD-TC-046861.step2.completion.json, TD-TC-046861.step3.timeout-reversal.json<br>TC-046862 → TD-TC-046862.step1.auth-only.json, TD-TC-046862.step2.completion.json<br>TC-046863 → TD-TC-046863.step1.auth-only.json, TD-TC-046863.step2.completion.json<br>TC-046864 → TD-TC-046864.step1.auth-only.json, TD-TC-046864.step2.completion.json, TD-TC-046864.step3.totals.json<br>TC-046865 → TD-TC-046865.step1.auth-only.json, TD-TC-046865.step2.totals.json<br>TC-046869 → TD-TC-046869.json<br>TC-046872 → TD-TC-046872.step1.auth-only.json, TD-TC-046872.step2.completion.json<br>TC-046873 → TD-TC-046873.step1.auth-only.json, TD-TC-046873.step2.completion.json, TD-TC-046873.step3.reversal.json<br>TC-046874 → TD-TC-046874.step1.auth-only.json, TD-TC-046874.step2.completion.json, TD-TC-046874.step3.timeout-reversal.json<br>TC-046875 → TD-TC-046875.step1.auth-only.json, TD-TC-046875.step2.completion.json<br>TC-046876 → TD-TC-046876.step1.auth-only.json, TD-TC-046876.step2.completion.json<br>TC-046877 → TD-TC-046877.step1.auth-only.json, TD-TC-046877.step2.completion.json, TD-TC-046877.step3.totals.json<br>TC-046878 → TD-TC-046878.step1.auth-only.json, TD-TC-046878.step2.totals.json<br>TC-046882 → TD-TC-046882.json<br>TC-046885 → TD-TC-046885.step1.auth-only.json, TD-TC-046885.step2.completion.json<br>TC-046886 → TD-TC-046886.step1.auth-only.json, TD-TC-046886.step2.completion.json, TD-TC-046886.step3.reversal.json<br>TC-046887 → TD-TC-046887.step1.auth-only.json, TD-TC-046887.step2.completion.json, TD-TC-046887.step3.timeout-reversal.json<br>TC-046888 → TD-TC-046888.step1.auth-only.json, TD-TC-046888.step2.completion.json<br>TC-046889 → TD-TC-046889.step1.auth-only.json, TD-TC-046889.step2.completion.json<br>TC-046890 → TD-TC-046890.step1.auth-only.json, TD-TC-046890.step2.completion.json, TD-TC-046890.step3.totals.json<br>TC-046891 → TD-TC-046891.step1.auth-only.json, TD-TC-046891.step2.totals.json<br>TC-046895 → TD-TC-046895.json<br>TC-046898 → TD-TC-046898.step1.auth-only.json, TD-TC-046898.step2.completion.json<br>TC-046899 → TD-TC-046899.step1.auth-only.json, TD-TC-046899.step2.completion.json, TD-TC-046899.step3.reversal.json<br>TC-046900 → TD-TC-046900.step1.auth-only.json, TD-TC-046900.step2.completion.json, TD-TC-046900.step3.timeout-reversal.json<br>TC-046901 → TD-TC-046901.step1.auth-only.json, TD-TC-046901.step2.completion.json<br>TC-046902 → TD-TC-046902.step1.auth-only.json, TD-TC-046902.step2.completion.json<br>TC-046903 → TD-TC-046903.step1.auth-only.json, TD-TC-046903.step2.completion.json, TD-TC-046903.step3.totals.json<br>TC-046904 → TD-TC-046904.step1.auth-only.json, TD-TC-046904.step2.totals.json<br>TC-046907 → TD-TC-046907.json<br>TC-046910 → TD-TC-046910.step1.auth-only.json, TD-TC-046910.step2.completion.json<br>TC-046911 → TD-TC-046911.step1.auth-only.json, TD-TC-046911.step2.completion.json, TD-TC-046911.step3.reversal.json<br>TC-046912 → TD-TC-046912.step1.auth-only.json, TD-TC-046912.step2.completion.json, TD-TC-046912.step3.timeout-reversal.json<br>TC-046913 → TD-TC-046913.step1.auth-only.json, TD-TC-046913.step2.completion.json<br>TC-046914 → TD-TC-046914.step1.auth-only.json, TD-TC-046914.step2.completion.json<br>TC-046915 → TD-TC-046915.step1.auth-only.json, TD-TC-046915.step2.completion.json, TD-TC-046915.step3.totals.json<br>TC-046916 → TD-TC-046916.step1.auth-only.json, TD-TC-046916.step2.totals.json<br>TC-046920 → TD-TC-046920.json<br>TC-046921 → TD-TC-046921.step1.return.json, TD-TC-046921.step2.totals.json<br>TC-046924 → TD-TC-046924.json<br>TC-046925 → TD-TC-046925.step1.return.json, TD-TC-046925.step2.totals.json<br>TC-046928 → TD-TC-046928.json<br>TC-046929 → TD-TC-046929.step1.return.json, TD-TC-046929.step2.totals.json<br>TC-046932 → TD-TC-046932.json<br>TC-046933 → TD-TC-046933.step1.return.json, TD-TC-046933.step2.totals.json<br>TC-046936 → TD-TC-046936.json<br>TC-046937 → TD-TC-046937.step1.return.json, TD-TC-046937.step2.totals.json<br>TC-046939 → TD-TC-046939.json<br>TC-046940 → TD-TC-046940.step1.return.json, TD-TC-046940.step2.totals.json<br>TC-046943 → TD-TC-046943.json<br>TC-046944 → TD-TC-046944.json<br>TC-046945 → TD-TC-046945.json<br>TC-046946 → TD-TC-046946.json<br>TC-046947 → TD-TC-046947.json<br>TC-046948 → TD-TC-046948.json<br>TC-046953 → TD-TC-046953.json<br>TC-046957 → TD-TC-046957.json<br>TC-046961 → TD-TC-046961.json<br>TC-046965 → TD-TC-046965.json<br>TC-046969 → TD-TC-046969.json<br>TC-046970 → TD-TC-046970.json<br>TC-046972 → TD-TC-046972.json<br>TC-046973 → TD-TC-046973.json<br>TC-046975 → TD-TC-046975.json<br>TC-046976 → TD-TC-046976.json<br>TC-046978 → TD-TC-046978.json<br>TC-046979 → TD-TC-046979.json<br>TC-046981 → TD-TC-046981.json<br>TC-046982 → TD-TC-046982.json<br>TC-046984 → TD-TC-046984.json<br>TC-046985 → TD-TC-046985.json<br>TC-046986 → TD-TC-046986.json<br>TC-046987 → TD-TC-046987.json<br>TC-046988 → TD-TC-046988.json<br>TC-047008 → TD-TC-047008.json<br>TC-047009 → TD-TC-047009.json<br>TC-047010 → TD-TC-047010.json<br>TC-047011 → TD-TC-047011.json<br>TC-047012 → TD-TC-047012.json<br>TC-047013 → TD-TC-047013.json<br>TC-047014 → TD-TC-047014.json<br>TC-047015 → TD-TC-047015.json<br>TC-047016 → TD-TC-047016.json<br>TC-047017 → TD-TC-047017.json<br>TC-047018 → TD-TC-047018.json<br>TC-047019 → TD-TC-047019.json<br>TC-047020 → TD-TC-047020.json<br>TC-047021 → TD-TC-047021.json<br>TC-047022 → TD-TC-047022.json<br>TC-047023 → TD-TC-047023.json<br>TC-047024 → TD-TC-047024.json<br>TC-047025 → TD-TC-047025.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-046636.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046637** (BR85_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046637.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5564499538436602`**<br>• **Card Discretionary Block Data** = **`28031017315461607612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466371`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-046637.json line 10](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046637.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-046776 → TD-TC-046776.json<br>TC-046777 → TD-TC-046777.json<br>TC-046778 → TD-TC-046778.json<br>TC-046779 → TD-TC-046779.json<br>TC-046780 → TD-TC-046780.json<br>TC-046781 → TD-TC-046781.json<br>TC-046783 → TD-TC-046783.json<br>TC-046784 → TD-TC-046784.json<br>TC-046785 → TD-TC-046785.json<br>TC-046786 → TD-TC-046786.json<br>TC-046792 → TD-TC-046792.json<br>TC-046793 → TD-TC-046793.json<br>TC-046794 → TD-TC-046794.json<br>TC-046795 → TD-TC-046795.step1.purchase.json, TD-TC-046795.step2.reversal.json<br>TC-046796 → TD-TC-046796.step1.purchase.json, TD-TC-046796.step2.timeout-reversal.json<br>TC-046799 → TD-TC-046799.step1.purchase.json, TD-TC-046799.step2.timeout-reversal.json<br>TC-046800 → TD-TC-046800.step1.purchase.json, TD-TC-046800.step2.timeout-reversal.json<br>TC-046801 → TD-TC-046801.step1.purchase.json, TD-TC-046801.step2.timeout-reversal.json, TD-TC-046801.step3.timeout-reversal.json, TD-TC-046801.step4.timeout-reversal.json<br>TC-046802 → TD-TC-046802.step1.purchase.json, TD-TC-046802.step2.reversal.json, TD-TC-046802.step3.totals.json<br>TC-046803 → TD-TC-046803.step1.purchase.json, TD-TC-046803.step2.totals.json<br>TC-046804 → TD-TC-046804.json<br>TC-046805 → TD-TC-046805.json<br>TC-046808 → TD-TC-046808.json<br>TC-046895 → TD-TC-046895.json<br>TC-046898 → TD-TC-046898.step1.auth-only.json, TD-TC-046898.step2.completion.json<br>TC-046899 → TD-TC-046899.step1.auth-only.json, TD-TC-046899.step2.completion.json, TD-TC-046899.step3.reversal.json<br>TC-046900 → TD-TC-046900.step1.auth-only.json, TD-TC-046900.step2.completion.json, TD-TC-046900.step3.timeout-reversal.json<br>TC-046901 → TD-TC-046901.step1.auth-only.json, TD-TC-046901.step2.completion.json<br>TC-046902 → TD-TC-046902.step1.auth-only.json, TD-TC-046902.step2.completion.json<br>TC-046903 → TD-TC-046903.step1.auth-only.json, TD-TC-046903.step2.completion.json, TD-TC-046903.step3.totals.json<br>TC-046904 → TD-TC-046904.step1.auth-only.json, TD-TC-046904.step2.totals.json<br>TC-046936 → TD-TC-046936.json<br>TC-046937 → TD-TC-046937.step1.return.json, TD-TC-046937.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046776** (BR85_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046776.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5563066655761459`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`467761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-046776.json line 58](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046776.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-046666 → TD-TC-046666.step1.purchase.json, TD-TC-046666.step2.totals.json<br>TC-046706 → TD-TC-046706.step1.purchase.json, TD-TC-046706.step2.totals.json<br>TC-046739 → TD-TC-046739.step1.purchase.json, TD-TC-046739.step2.totals.json<br>TC-046772 → TD-TC-046772.step1.purchase.json, TD-TC-046772.step2.totals.json<br>TC-046803 → TD-TC-046803.step1.purchase.json, TD-TC-046803.step2.totals.json<br>TC-046838 → TD-TC-046838.step1.purchase.json, TD-TC-046838.step2.totals.json<br>TC-046851 → TD-TC-046851.step1.auth-only.json, TD-TC-046851.step2.completion.json, TD-TC-046851.step3.totals.json<br>TC-046852 → TD-TC-046852.step1.auth-only.json, TD-TC-046852.step2.totals.json<br>TC-046864 → TD-TC-046864.step1.auth-only.json, TD-TC-046864.step2.completion.json, TD-TC-046864.step3.totals.json<br>TC-046865 → TD-TC-046865.step1.auth-only.json, TD-TC-046865.step2.totals.json<br>TC-046877 → TD-TC-046877.step1.auth-only.json, TD-TC-046877.step2.completion.json, TD-TC-046877.step3.totals.json<br>TC-046878 → TD-TC-046878.step1.auth-only.json, TD-TC-046878.step2.totals.json<br>TC-046890 → TD-TC-046890.step1.auth-only.json, TD-TC-046890.step2.completion.json, TD-TC-046890.step3.totals.json<br>TC-046891 → TD-TC-046891.step1.auth-only.json, TD-TC-046891.step2.totals.json<br>TC-046903 → TD-TC-046903.step1.auth-only.json, TD-TC-046903.step2.completion.json, TD-TC-046903.step3.totals.json<br>TC-046904 → TD-TC-046904.step1.auth-only.json, TD-TC-046904.step2.totals.json<br>TC-046915 → TD-TC-046915.step1.auth-only.json, TD-TC-046915.step2.completion.json, TD-TC-046915.step3.totals.json<br>TC-046916 → TD-TC-046916.step1.auth-only.json, TD-TC-046916.step2.totals.json<br>TC-046921 → TD-TC-046921.step1.return.json, TD-TC-046921.step2.totals.json<br>TC-046925 → TD-TC-046925.step1.return.json, TD-TC-046925.step2.totals.json<br>TC-046929 → TD-TC-046929.step1.return.json, TD-TC-046929.step2.totals.json<br>TC-046933 → TD-TC-046933.step1.return.json, TD-TC-046933.step2.totals.json<br>TC-046937 → TD-TC-046937.step1.return.json, TD-TC-046937.step2.totals.json<br>TC-046940 → TD-TC-046940.step1.return.json, TD-TC-046940.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046666** (BR85_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-046666.step1.purchase.json`, `TD-TC-046666.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046666.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5563834350233896`**<br>• **Card Discretionary Block Data** = **`30091010604911778512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466661`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-046666.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`8FTJE5AR`**<br>• **Software Version** = **`0S81CJTC`**<br>• **Firmware Version** = **`X600C96A`**<br>• **Sequence Number** = **`466662`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-046666.step2.totals.json line 20](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046666.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-046674 → TD-TC-046674.json<br>TC-047011 → TD-TC-047011.json<br>TC-047020 → TD-TC-047020.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046674** (BR85_TS1_TC36)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-046674.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5568196244427000`**<br>• **Card Discretionary Block Data** = **`3002`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466741`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-046674.json line 23](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_data/TD-TC-046674.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-046990 → TD-TC-046990.json<br>TC-047002 → TD-TC-047002.json<br>TC-047007 → TD-TC-047007.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-046673.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046990** (BR85_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-046990.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569672345015141`**<br>• **Card Discretionary Block Data** = **`30051016440976410412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`469901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 314](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_cases/test_cases.jsonl#L314>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**82 TCs** (Main)<br>TC-046658 → TD-TC-046658.step1.purchase.json, TD-TC-046658.step2.reversal.json<br>TC-046659 → TD-TC-046659.step1.purchase.json, TD-TC-046659.step2.timeout-reversal.json<br>TC-046660 → TD-TC-046660.step1.purchase.json, TD-TC-046660.step2.timeout-reversal.json, TD-TC-046660.step3.timeout-reversal.json<br>TC-046662 → TD-TC-046662.step1.purchase.json, TD-TC-046662.step2.timeout-reversal.json<br>TC-046663 → TD-TC-046663.step1.purchase.json, TD-TC-046663.step2.timeout-reversal.json<br>TC-046664 → TD-TC-046664.step1.purchase.json, TD-TC-046664.step2.timeout-reversal.json, TD-TC-046664.step3.timeout-reversal.json, TD-TC-046664.step4.timeout-reversal.json<br>TC-046665 → TD-TC-046665.step1.purchase.json, TD-TC-046665.step2.reversal.json, TD-TC-046665.step3.totals.json<br>TC-046674 → TD-TC-046674.json<br>TC-046676 → TD-TC-046676.json<br>TC-046698 → TD-TC-046698.step1.purchase.json, TD-TC-046698.step2.reversal.json<br>TC-046699 → TD-TC-046699.step1.purchase.json, TD-TC-046699.step2.timeout-reversal.json<br>TC-046700 → TD-TC-046700.step1.purchase.json, TD-TC-046700.step2.timeout-reversal.json, TD-TC-046700.step3.timeout-reversal.json<br>TC-046702 → TD-TC-046702.step1.purchase.json, TD-TC-046702.step2.timeout-reversal.json<br>TC-046703 → TD-TC-046703.step1.purchase.json, TD-TC-046703.step2.timeout-reversal.json<br>TC-046704 → TD-TC-046704.step1.purchase.json, TD-TC-046704.step2.timeout-reversal.json, TD-TC-046704.step3.timeout-reversal.json, TD-TC-046704.step4.timeout-reversal.json<br>TC-046705 → TD-TC-046705.step1.purchase.json, TD-TC-046705.step2.reversal.json, TD-TC-046705.step3.totals.json<br>TC-046731 → TD-TC-046731.step1.purchase.json, TD-TC-046731.step2.reversal.json<br>TC-046732 → TD-TC-046732.step1.purchase.json, TD-TC-046732.step2.timeout-reversal.json<br>TC-046733 → TD-TC-046733.step1.purchase.json, TD-TC-046733.step2.timeout-reversal.json, TD-TC-046733.step3.timeout-reversal.json<br>TC-046735 → TD-TC-046735.step1.purchase.json, TD-TC-046735.step2.timeout-reversal.json<br>TC-046736 → TD-TC-046736.step1.purchase.json, TD-TC-046736.step2.timeout-reversal.json<br>TC-046737 → TD-TC-046737.step1.purchase.json, TD-TC-046737.step2.timeout-reversal.json, TD-TC-046737.step3.timeout-reversal.json, TD-TC-046737.step4.timeout-reversal.json<br>TC-046738 → TD-TC-046738.step1.purchase.json, TD-TC-046738.step2.reversal.json, TD-TC-046738.step3.totals.json<br>TC-046764 → TD-TC-046764.step1.purchase.json, TD-TC-046764.step2.reversal.json<br>TC-046765 → TD-TC-046765.step1.purchase.json, TD-TC-046765.step2.timeout-reversal.json<br>TC-046766 → TD-TC-046766.step1.purchase.json, TD-TC-046766.step2.timeout-reversal.json, TD-TC-046766.step3.timeout-reversal.json<br>TC-046768 → TD-TC-046768.step1.purchase.json, TD-TC-046768.step2.timeout-reversal.json<br>TC-046769 → TD-TC-046769.step1.purchase.json, TD-TC-046769.step2.timeout-reversal.json<br>TC-046770 → TD-TC-046770.step1.purchase.json, TD-TC-046770.step2.timeout-reversal.json, TD-TC-046770.step3.timeout-reversal.json, TD-TC-046770.step4.timeout-reversal.json<br>TC-046771 → TD-TC-046771.step1.purchase.json, TD-TC-046771.step2.reversal.json, TD-TC-046771.step3.totals.json<br>TC-046795 → TD-TC-046795.step1.purchase.json, TD-TC-046795.step2.reversal.json<br>TC-046796 → TD-TC-046796.step1.purchase.json, TD-TC-046796.step2.timeout-reversal.json<br>TC-046797 → TD-TC-046797.step1.purchase.json, TD-TC-046797.step2.timeout-reversal.json, TD-TC-046797.step3.timeout-reversal.json<br>TC-046799 → TD-TC-046799.step1.purchase.json, TD-TC-046799.step2.timeout-reversal.json<br>TC-046800 → TD-TC-046800.step1.purchase.json, TD-TC-046800.step2.timeout-reversal.json<br>TC-046801 → TD-TC-046801.step1.purchase.json, TD-TC-046801.step2.timeout-reversal.json, TD-TC-046801.step3.timeout-reversal.json, TD-TC-046801.step4.timeout-reversal.json<br>TC-046802 → TD-TC-046802.step1.purchase.json, TD-TC-046802.step2.reversal.json, TD-TC-046802.step3.totals.json<br>TC-046830 → TD-TC-046830.step1.purchase.json, TD-TC-046830.step2.reversal.json<br>TC-046831 → TD-TC-046831.step1.purchase.json, TD-TC-046831.step2.timeout-reversal.json<br>TC-046832 → TD-TC-046832.step1.purchase.json, TD-TC-046832.step2.timeout-reversal.json, TD-TC-046832.step3.timeout-reversal.json<br>TC-046834 → TD-TC-046834.step1.purchase.json, TD-TC-046834.step2.timeout-reversal.json<br>TC-046835 → TD-TC-046835.step1.purchase.json, TD-TC-046835.step2.timeout-reversal.json<br>TC-046836 → TD-TC-046836.step1.purchase.json, TD-TC-046836.step2.timeout-reversal.json, TD-TC-046836.step3.timeout-reversal.json, TD-TC-046836.step4.timeout-reversal.json<br>TC-046837 → TD-TC-046837.step1.purchase.json, TD-TC-046837.step2.reversal.json, TD-TC-046837.step3.totals.json<br>TC-046847 → TD-TC-046847.step1.auth-only.json, TD-TC-046847.step2.completion.json, TD-TC-046847.step3.reversal.json<br>TC-046848 → TD-TC-046848.step1.auth-only.json, TD-TC-046848.step2.completion.json, TD-TC-046848.step3.timeout-reversal.json<br>TC-046860 → TD-TC-046860.step1.auth-only.json, TD-TC-046860.step2.completion.json, TD-TC-046860.step3.reversal.json<br>TC-046861 → TD-TC-046861.step1.auth-only.json, TD-TC-046861.step2.completion.json, TD-TC-046861.step3.timeout-reversal.json<br>TC-046873 → TD-TC-046873.step1.auth-only.json, TD-TC-046873.step2.completion.json, TD-TC-046873.step3.reversal.json<br>TC-046874 → TD-TC-046874.step1.auth-only.json, TD-TC-046874.step2.completion.json, TD-TC-046874.step3.timeout-reversal.json<br>TC-046886 → TD-TC-046886.step1.auth-only.json, TD-TC-046886.step2.completion.json, TD-TC-046886.step3.reversal.json<br>TC-046887 → TD-TC-046887.step1.auth-only.json, TD-TC-046887.step2.completion.json, TD-TC-046887.step3.timeout-reversal.json<br>TC-046899 → TD-TC-046899.step1.auth-only.json, TD-TC-046899.step2.completion.json, TD-TC-046899.step3.reversal.json<br>TC-046900 → TD-TC-046900.step1.auth-only.json, TD-TC-046900.step2.completion.json, TD-TC-046900.step3.timeout-reversal.json<br>TC-046911 → TD-TC-046911.step1.auth-only.json, TD-TC-046911.step2.completion.json, TD-TC-046911.step3.reversal.json<br>TC-046912 → TD-TC-046912.step1.auth-only.json, TD-TC-046912.step2.completion.json, TD-TC-046912.step3.timeout-reversal.json<br>TC-046920 → TD-TC-046920.json<br>TC-046921 → TD-TC-046921.step1.return.json, TD-TC-046921.step2.totals.json<br>TC-046924 → TD-TC-046924.json<br>TC-046925 → TD-TC-046925.step1.return.json, TD-TC-046925.step2.totals.json<br>TC-046928 → TD-TC-046928.json<br>TC-046929 → TD-TC-046929.step1.return.json, TD-TC-046929.step2.totals.json<br>TC-046932 → TD-TC-046932.json<br>TC-046933 → TD-TC-046933.step1.return.json, TD-TC-046933.step2.totals.json<br>TC-046936 → TD-TC-046936.json<br>TC-046937 → TD-TC-046937.step1.return.json, TD-TC-046937.step2.totals.json<br>TC-046939 → TD-TC-046939.json<br>TC-046940 → TD-TC-046940.step1.return.json, TD-TC-046940.step2.totals.json<br>TC-046951 → TD-TC-046951.step1.purchase.json, TD-TC-046951.step2.reversal.json, TD-TC-046951.step3.reversal.json<br>TC-046955 → TD-TC-046955.step1.purchase.json, TD-TC-046955.step2.reversal.json, TD-TC-046955.step3.reversal.json<br>TC-046959 → TD-TC-046959.step1.purchase.json, TD-TC-046959.step2.reversal.json, TD-TC-046959.step3.reversal.json<br>TC-046963 → TD-TC-046963.step1.purchase.json, TD-TC-046963.step2.reversal.json, TD-TC-046963.step3.reversal.json<br>TC-046967 → TD-TC-046967.step1.purchase.json, TD-TC-046967.step2.reversal.json, TD-TC-046967.step3.reversal.json<br>TC-046984 → TD-TC-046984.json<br>TC-046985 → TD-TC-046985.json<br>TC-046986 → TD-TC-046986.json<br>TC-046987 → TD-TC-046987.json<br>TC-046988 → TD-TC-046988.json<br>TC-047011 → TD-TC-047011.json<br>TC-047012 → TD-TC-047012.json<br>TC-047020 → TD-TC-047020.json<br>TC-047021 → TD-TC-047021.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-046636.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046658** (BR85_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-046658.step1.purchase.json`, `TD-TC-046658.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-046658.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561581626021983`**<br>• **Card Discretionary Block Data** = **`29071013134211363012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466581`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-046658.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5561581626021983`**<br>• **Card Discretionary Block Data** = **`2907`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466581`**<br>• **Approval Number** = **`P5LYWU`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-046637 → TD-TC-046637.json<br>TC-046644 → TD-TC-046644.json<br>TC-046653 → TD-TC-046653.json<br>TC-046677 → TD-TC-046677.json<br>TC-046684 → TD-TC-046684.json<br>TC-046693 → TD-TC-046693.json<br>TC-046710 → TD-TC-046710.json<br>TC-046717 → TD-TC-046717.json<br>TC-046726 → TD-TC-046726.json<br>TC-046743 → TD-TC-046743.json<br>TC-046750 → TD-TC-046750.json<br>TC-046759 → TD-TC-046759.json<br>TC-046776 → TD-TC-046776.json<br>TC-046783 → TD-TC-046783.json<br>TC-046792 → TD-TC-046792.json<br>TC-046809 → TD-TC-046809.json<br>TC-046816 → TD-TC-046816.json<br>TC-046825 → TD-TC-046825.json<br>TC-046990 → TD-TC-046990.json<br>TC-046991 → TD-TC-046991.json<br>TC-046992 → TD-TC-046992.json<br>TC-046993 → TD-TC-046993.json<br>TC-046994 → TD-TC-046994.json<br>TC-046995 → TD-TC-046995.json<br>TC-046996 → TD-TC-046996.json<br>TC-046997 → TD-TC-046997.json<br>TC-046998 → TD-TC-046998.json<br>TC-046999 → TD-TC-046999.json<br>TC-047000 → TD-TC-047000.json<br>TC-047001 → TD-TC-047001.json<br>TC-047003 → TD-TC-047003.json<br>TC-047004 → TD-TC-047004.json<br>TC-047005 → TD-TC-047005.json<br>TC-047006 → TD-TC-047006.json<br>TC-047007 → TD-TC-047007.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046637** (BR85_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046637.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564499538436602`**<br>• **Card Discretionary Block Data** = **`28031017315461607612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`466371`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/wex_otr_fleet_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-046776`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A4 (30-11): ran 'rule ADDINFO-RULE-058' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `25a34819`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046776** (BR85_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046776.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): ran 'rule ADDINFO-RULE-058' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-046776`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A5 (30-11): ran 'rule ADDINFO-RULE-061' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `3972bc5e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046776** (BR85_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046776.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): ran 'rule ADDINFO-RULE-061' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 001 (BUYPASS fleet); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-046649`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-046649 step1/step2 and ran 'code E-2b 001' / page 274 - the validator expects 020 Credit, which does not fit a WEX OTR fleet card, but whether 001 BUYPASS fleet or 059 Wright Express is the right Appendix E code is not decided by the files.<br><br>**Action:** Transaction Type 0 + the card type BUYPASS assigns this program (001 BUYPASS fleet or 059 Wright Express)<br><br>**Recorded review:** `f67629fe`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046649** (BR85_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-046649.step1.purchase.json`, `TD-TC-046649.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-046649 step1 purchase → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-046649 step1/step2 and ran 'code E-2b 001' / page 274 - the validator expects 020 Credit, which does not fit a WEX OTR fleet card, but whether 001 BUYPASS fleet or 059 Wright Express is the right Appendix E code is not decided by the files. ⚠️<br><br>**Step 4: Action.** Transaction Type 0 + the card type BUYPASS assigns this program (001 BUYPASS fleet or 059 Wright Express)

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-046673`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-046673 and its TD and ran spec-find - I found no ATL105 list of supported transactions for this fleet program that excludes Mail/Phone Reversal (only EBT 10.5.3 has one), so whether the decline premise holds needs BUYPASS.<br><br>**Action:** premise stated in ATL105<br><br>**Recorded review:** `eefc04ca`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046673** (BR85_TS1_TC35)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 WEX OTR Fleet Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-046673.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C001) on the fleet card → declined (to confirm)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-046673 and its TD and ran spec-find - I found no ATL105 list of supported transactions for this fleet program that excludes Mail/Phone Reversal (only EBT 10.5.3 has one), so whether the decline premise holds needs BUYPASS. ⚠️<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-046636`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-046636 TD and checked Appendix E (001 BUYPASS fleet, 059 Wright Express) - the expected 020 Credit is not supported, but which fleet card type applies is a BUYPASS/client setup question.<br><br>**Action:** valid Appendix E card type for this program<br><br>**Recorded review:** `9a812bf8`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046636** (BR85_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-046636.step1.purchase.json`, `TD-TC-046636.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-046636 → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-046636 TD and checked Appendix E (001 BUYPASS fleet, 059 Wright Express) - the expected 020 Credit is not supported, but which fleet card type applies is a BUYPASS/client setup question. ⚠️<br><br>**Step 4: Action.** valid Appendix E card type for this program

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-046636`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-046636 (Purchase/Capture then Purchase Reversal with UUID) - several approval codes are accepted with no stated host setup (precedent C-04).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `bc17d620`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046636** (BR85_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-046636.step1.purchase.json`, `TD-TC-046636.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-046636 (Purchase/Capture then Purchase Reversal with UUID) - several approval codes are accepted with no stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-046776`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-046776 TD (T005 101, T032 08001C) - no rule opened states the expiry format for entry mode 10; to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `b7c2aa60`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046776** (BR85_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-046776.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0231` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-046776 TD (T005 101, T032 08001C) - no rule opened states the expiry format for entry mode 10; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-046851`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened the auth-only, completion and totals TD of TC-046851 - whether an AO bucket remains after the authorization is completed is not decided by a rule I opened; to confirm with BUYPASS.<br><br>**Action:** AO bucket after completion?<br><br>**Recorded review:** `6466bb9b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046851** (BR85_TS7_TC11)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-046851.step1.auth-only.json`, `TD-TC-046851.step2.completion.json`, `TD-TC-046851.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-046851 step3 totals → Segment 105`<br><br>**Step 2: What the test data sends / setup.** `only FL bucket after Authorization Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened the auth-only, completion and totals TD of TC-046851 - whether an AO bucket remains after the authorization is completed is not decided by a rule I opened; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** AO bucket after completion?

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-046921`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): opened the return and totals TD of TC-046921 and the sidecar - ATL105 defines no sign for a negative bucket amount; to confirm with BUYPASS.<br><br>**Action:** sign of a negative net totals amount<br><br>**Recorded review:** `fab95417`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046921** (BR85_TS13_TC2)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-046921.step1.return.json`, `TD-TC-046921.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-046921 step2 totals → Segment 105 → FL bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened the return and totals TD of TC-046921 and the sidecar - ATL105 defines no sign for a negative bucket amount; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** sign of a negative net totals amount

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**19 TCs** (Main)<br>TC-046652 → TD-TC-046652.step1.purchase.json, TD-TC-046652.step2.timeout-reversal.json<br>TC-046690 → TD-TC-046690.step1.purchase.json, TD-TC-046690.step2.reversal.json<br>TC-046692 → TD-TC-046692.step1.purchase.json, TD-TC-046692.step2.timeout-reversal.json<br>TC-046723 → TD-TC-046723.step1.purchase.json, TD-TC-046723.step2.reversal.json<br>TC-046725 → TD-TC-046725.step1.purchase.json, TD-TC-046725.step2.timeout-reversal.json<br>TC-046756 → TD-TC-046756.step1.purchase.json, TD-TC-046756.step2.reversal.json<br>TC-046758 → TD-TC-046758.step1.purchase.json, TD-TC-046758.step2.timeout-reversal.json<br>TC-046789 → TD-TC-046789.step1.purchase.json, TD-TC-046789.step2.reversal.json<br>TC-046791 → TD-TC-046791.step1.purchase.json, TD-TC-046791.step2.timeout-reversal.json<br>TC-046822 → TD-TC-046822.step1.purchase.json, TD-TC-046822.step2.reversal.json<br>TC-046824 → TD-TC-046824.step1.purchase.json, TD-TC-046824.step2.timeout-reversal.json<br>TC-046845 → TD-TC-046845.step1.auth-only.json, TD-TC-046845.step2.completion.json<br>TC-046858 → TD-TC-046858.step1.auth-only.json, TD-TC-046858.step2.completion.json<br>TC-046871 → TD-TC-046871.step1.auth-only.json, TD-TC-046871.step2.completion.json<br>TC-046884 → TD-TC-046884.step1.auth-only.json, TD-TC-046884.step2.completion.json<br>TC-046897 → TD-TC-046897.step1.auth-only.json, TD-TC-046897.step2.completion.json<br>TC-046909 → TD-TC-046909.step1.auth-only.json, TD-TC-046909.step2.completion.json<br>TC-047000 → TD-TC-047000.json<br>TC-047001 → TD-TC-047001.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046652** (BR85_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-046652.step1.purchase.json`, `TD-TC-046652.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-046652.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-046650`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both steps of TC-046650 - step 2 deliberately uses a different Terminal Identifier (the single broken rule); per the recorded BA/dev decision (part D, C-07) the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** second terminal assigned by BUYPASS at execution<br><br>**Recorded review:** `7d4ddebf`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wex_otr_fleet_fleet/WEX_OTR_Fleet_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-046650** (BR85_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 WEX OTR Fleet Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-046650.step1.purchase.json`, `TD-TC-046650.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TC-046650 step2 reversal → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps of TC-046650 - step 2 deliberately uses a different Terminal Identifier (the single broken rule); per the recorded BA/dev decision (part D, C-07) the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second terminal assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
