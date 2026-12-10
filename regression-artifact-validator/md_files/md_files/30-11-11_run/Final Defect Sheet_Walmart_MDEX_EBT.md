# Run Set 30-11-2026: Defect Sheet (Walmart MDEX EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-2d8263e1d1`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `walmart_mdex_ebt:main:20261201-160516-86d481` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 1 · FAIL 363 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Walmart_MDEX_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md>) · easy-read: [Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md>)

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

1-8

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

9-12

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

13-23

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

24-27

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (10 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-23

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (4 results)

</td>
<td align="left" valign="top">

24-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `walmart_mdex_ebt@20261201-160516-86d481`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-034903 → TD-TC-034903.step1.purchase.json, TD-TC-034903.step2.reversal.json<br>TC-034904 → TD-TC-034904.step1.purchase.json, TD-TC-034904.step2.reversal.json<br>TC-034905 → TD-TC-034905.step1.purchase.json, TD-TC-034905.step2.timeout-reversal.json<br>TC-034906 → TD-TC-034906.step1.purchase.json, TD-TC-034906.step2.timeout-reversal.json<br>TC-034911 → TD-TC-034911.step1.purchase.json, TD-TC-034911.step2.reversal.json<br>TC-034912 → TD-TC-034912.step1.purchase.json, TD-TC-034912.step2.timeout-reversal.json<br>TC-034913 → TD-TC-034913.step1.purchase.json, TD-TC-034913.step2.timeout-reversal.json, TD-TC-034913.step3.timeout-reversal.json<br>TC-034914 → TD-TC-034914.step1.purchase.json, TD-TC-034914.step2.timeout-reversal.json<br>TC-034915 → TD-TC-034915.step1.purchase.json, TD-TC-034915.step2.timeout-reversal.json<br>TC-034916 → TD-TC-034916.step1.purchase.json, TD-TC-034916.step2.timeout-reversal.json<br>TC-034917 → TD-TC-034917.step1.purchase.json, TD-TC-034917.step2.timeout-reversal.json, TD-TC-034917.step3.timeout-reversal.json, TD-TC-034917.step4.timeout-reversal.json<br>TC-034918 → TD-TC-034918.step1.purchase.json, TD-TC-034918.step2.reversal.json, TD-TC-034918.step3.totals.json<br>TC-034936 → TD-TC-034936.step1.purchase.json, TD-TC-034936.step2.reversal.json<br>TC-034937 → TD-TC-034937.step1.purchase.json, TD-TC-034937.step2.reversal.json<br>TC-034938 → TD-TC-034938.step1.purchase.json, TD-TC-034938.step2.timeout-reversal.json<br>TC-034939 → TD-TC-034939.step1.purchase.json, TD-TC-034939.step2.timeout-reversal.json<br>TC-034944 → TD-TC-034944.step1.purchase.json, TD-TC-034944.step2.reversal.json<br>TC-034945 → TD-TC-034945.step1.purchase.json, TD-TC-034945.step2.timeout-reversal.json<br>TC-034946 → TD-TC-034946.step1.purchase.json, TD-TC-034946.step2.timeout-reversal.json, TD-TC-034946.step3.timeout-reversal.json<br>TC-034947 → TD-TC-034947.step1.purchase.json, TD-TC-034947.step2.timeout-reversal.json<br>TC-034948 → TD-TC-034948.step1.purchase.json, TD-TC-034948.step2.timeout-reversal.json<br>TC-034949 → TD-TC-034949.step1.purchase.json, TD-TC-034949.step2.timeout-reversal.json<br>TC-034950 → TD-TC-034950.step1.purchase.json, TD-TC-034950.step2.timeout-reversal.json, TD-TC-034950.step3.timeout-reversal.json, TD-TC-034950.step4.timeout-reversal.json<br>TC-034951 → TD-TC-034951.step1.purchase.json, TD-TC-034951.step2.reversal.json, TD-TC-034951.step3.totals.json<br>TC-034969 → TD-TC-034969.step1.purchase.json, TD-TC-034969.step2.reversal.json<br>TC-034970 → TD-TC-034970.step1.purchase.json, TD-TC-034970.step2.reversal.json<br>TC-034971 → TD-TC-034971.step1.purchase.json, TD-TC-034971.step2.timeout-reversal.json<br>TC-034972 → TD-TC-034972.step1.purchase.json, TD-TC-034972.step2.timeout-reversal.json<br>TC-034976 → TD-TC-034976.step1.purchase.json, TD-TC-034976.step2.reversal.json<br>TC-034977 → TD-TC-034977.step1.purchase.json, TD-TC-034977.step2.timeout-reversal.json<br>TC-034978 → TD-TC-034978.step1.purchase.json, TD-TC-034978.step2.timeout-reversal.json, TD-TC-034978.step3.timeout-reversal.json<br>TC-034979 → TD-TC-034979.step1.purchase.json, TD-TC-034979.step2.timeout-reversal.json<br>TC-034980 → TD-TC-034980.step1.purchase.json, TD-TC-034980.step2.timeout-reversal.json<br>TC-034981 → TD-TC-034981.step1.purchase.json, TD-TC-034981.step2.timeout-reversal.json<br>TC-034982 → TD-TC-034982.step1.purchase.json, TD-TC-034982.step2.timeout-reversal.json, TD-TC-034982.step3.timeout-reversal.json, TD-TC-034982.step4.timeout-reversal.json<br>TC-034983 → TD-TC-034983.step1.purchase.json, TD-TC-034983.step2.reversal.json, TD-TC-034983.step3.totals.json<br>TC-035060 → TD-TC-035060.step1.return.json, TD-TC-035060.step2.void-return.json<br>TC-035061 → TD-TC-035061.step1.return.json, TD-TC-035061.step2.void-return.json<br>TC-035062 → TD-TC-035062.step1.return.json, TD-TC-035062.step2.void-return.json<br>TC-035063 → TD-TC-035063.step1.return.json, TD-TC-035063.step2.void-return.json, TD-TC-035063.step3.void-return.json<br>TC-035064 → TD-TC-035064.step1.return.json, TD-TC-035064.step2.void-return.json, TD-TC-035064.step3.totals.json<br>TC-035068 → TD-TC-035068.step1.return.json, TD-TC-035068.step2.void-return.json<br>TC-035069 → TD-TC-035069.step1.return.json, TD-TC-035069.step2.void-return.json<br>TC-035070 → TD-TC-035070.step1.return.json, TD-TC-035070.step2.void-return.json<br>TC-035071 → TD-TC-035071.step1.return.json, TD-TC-035071.step2.void-return.json, TD-TC-035071.step3.void-return.json<br>TC-035072 → TD-TC-035072.step1.return.json, TD-TC-035072.step2.void-return.json, TD-TC-035072.step3.totals.json<br>TC-035076 → TD-TC-035076.step1.return.json, TD-TC-035076.step2.void-return.json<br>TC-035077 → TD-TC-035077.step1.return.json, TD-TC-035077.step2.void-return.json<br>TC-035078 → TD-TC-035078.step1.return.json, TD-TC-035078.step2.void-return.json<br>TC-035079 → TD-TC-035079.step1.return.json, TD-TC-035079.step2.void-return.json, TD-TC-035079.step3.void-return.json<br>TC-035080 → TD-TC-035080.step1.return.json, TD-TC-035080.step2.void-return.json, TD-TC-035080.step3.totals.json<br>TC-035135 → TD-TC-035135.step1.purchase.json, TD-TC-035135.step2.reversal.json, TD-TC-035135.step3.reversal.json<br>TC-035137 → TD-TC-035137.step1.purchase.json, TD-TC-035137.step2.reversal.json, TD-TC-035137.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-034903.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0132' (January 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3201'; the file repeats '0132', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** YYMM 3201<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034903** (BR57_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-034903.step1.purchase.json`, `TD-TC-034903.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034903.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560894163170977`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Encrypted PIN Block Data** = **`EEDBD5EA0982B9D829D43945698DBB9E1B07`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`349031`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-034903.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560894163170977`**<br>• **Card Discretionary Block Data** = **`0132`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`U25MDJ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-034903.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0132' (January 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3201'; the file repeats '0132', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0132` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3201` - the expiry as YYMM (the original's MMYY `0132` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** YYMM 3201<br><br>**Check by hand:** step 2, [TD-TC-034903.step2.reversal.json line 15](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data/TD-TC-034903.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-035029 → TD-TC-035029.step1.return.json, TD-TC-035029.step2.void-return.json, TD-TC-035029.step3.totals.json<br>TC-035038 → TD-TC-035038.step1.return.json, TD-TC-035038.step2.void-return.json, TD-TC-035038.step3.totals.json<br>TC-035048 → TD-TC-035048.step1.return.json, TD-TC-035048.step2.void-return.json, TD-TC-035048.step3.totals.json<br>TC-035056 → TD-TC-035056.step1.return.json, TD-TC-035056.step2.void-return.json, TD-TC-035056.step3.totals.json<br>TC-035064 → TD-TC-035064.step1.return.json, TD-TC-035064.step2.void-return.json, TD-TC-035064.step3.totals.json<br>TC-035072 → TD-TC-035072.step1.return.json, TD-TC-035072.step2.void-return.json, TD-TC-035072.step3.totals.json<br>TC-035080 → TD-TC-035080.step1.return.json, TD-TC-035080.step2.void-return.json, TD-TC-035080.step3.totals.json<br>TC-035088 → TD-TC-035088.step1.return.json, TD-TC-035088.step2.void-return.json, TD-TC-035088.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** no EF bucket (return voided) or a non-zero return amount<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Merchandise Return +count/−amount" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035029** (BR57_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-035029.step1.return.json`, `TD-TC-035029.step2.void-return.json`, `TD-TC-035029.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035029.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5560995847582345`**<br>• **Card Discretionary Block Data** = **`31062013053716502010`**<br>• **Encrypted PIN Block Data** = **`DEFAD8B52CCD64B96E2F0096794A40880D6F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`350291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035029.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5560995847582345`**<br>• **Card Discretionary Block Data** = **`3106`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`350291`**<br>• **Approval Number** = **`GTHH1G`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-035029.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`MB8ZPRF3`**<br>• **Software Version** = **`1LY6M9R9`**<br>• **Firmware Version** = **`5HQ72WYL`**<br>• **Sequence Number** = **`350292`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** no EF bucket (return voided) or a non-zero return amount<br><br>**Check by hand:** step 3, [TD-TC-035029.step3.totals.json line 5](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data/TD-TC-035029.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-034759 → TD-TC-034759.step1.purchase.json, TD-TC-034759.step2.reversal.json<br>TC-034760 → TD-TC-034760.step1.purchase.json, TD-TC-034760.step2.timeout-reversal.json<br>TC-034761 → TD-TC-034761.step1.purchase.json, TD-TC-034761.step2.timeout-reversal.json<br>TC-034768 → TD-TC-034768.step1.purchase.json, TD-TC-034768.step2.timeout-reversal.json, TD-TC-034768.step3.timeout-reversal.json<br>TC-034769 → TD-TC-034769.step1.purchase.json, TD-TC-034769.step2.timeout-reversal.json<br>TC-034795 → TD-TC-034795.step1.purchase.json, TD-TC-034795.step2.reversal.json<br>TC-034796 → TD-TC-034796.step1.purchase.json, TD-TC-034796.step2.reversal.json<br>TC-034797 → TD-TC-034797.step1.purchase.json, TD-TC-034797.step2.timeout-reversal.json<br>TC-034798 → TD-TC-034798.step1.purchase.json, TD-TC-034798.step2.timeout-reversal.json<br>TC-034806 → TD-TC-034806.step1.purchase.json, TD-TC-034806.step2.timeout-reversal.json, TD-TC-034806.step3.timeout-reversal.json<br>TC-034807 → TD-TC-034807.step1.purchase.json, TD-TC-034807.step2.timeout-reversal.json<br>TC-034831 → TD-TC-034831.step1.purchase.json, TD-TC-034831.step2.reversal.json<br>TC-034832 → TD-TC-034832.step1.purchase.json, TD-TC-034832.step2.reversal.json<br>TC-034833 → TD-TC-034833.step1.purchase.json, TD-TC-034833.step2.timeout-reversal.json<br>TC-034834 → TD-TC-034834.step1.purchase.json, TD-TC-034834.step2.timeout-reversal.json<br>TC-034841 → TD-TC-034841.step1.purchase.json, TD-TC-034841.step2.timeout-reversal.json, TD-TC-034841.step3.timeout-reversal.json<br>TC-034842 → TD-TC-034842.step1.purchase.json, TD-TC-034842.step2.timeout-reversal.json<br>TC-034856 → TD-TC-034856.json<br>TC-034870 → TD-TC-034870.step1.purchase.json, TD-TC-034870.step2.reversal.json<br>TC-034871 → TD-TC-034871.step1.purchase.json, TD-TC-034871.step2.reversal.json<br>TC-034872 → TD-TC-034872.step1.purchase.json, TD-TC-034872.step2.timeout-reversal.json<br>TC-034873 → TD-TC-034873.step1.purchase.json, TD-TC-034873.step2.timeout-reversal.json<br>TC-034880 → TD-TC-034880.step1.purchase.json, TD-TC-034880.step2.timeout-reversal.json, TD-TC-034880.step3.timeout-reversal.json<br>TC-034881 → TD-TC-034881.step1.purchase.json, TD-TC-034881.step2.timeout-reversal.json<br>TC-034903 → TD-TC-034903.step1.purchase.json, TD-TC-034903.step2.reversal.json<br>TC-034904 → TD-TC-034904.step1.purchase.json, TD-TC-034904.step2.reversal.json<br>TC-034905 → TD-TC-034905.step1.purchase.json, TD-TC-034905.step2.timeout-reversal.json<br>TC-034906 → TD-TC-034906.step1.purchase.json, TD-TC-034906.step2.timeout-reversal.json<br>TC-034913 → TD-TC-034913.step1.purchase.json, TD-TC-034913.step2.timeout-reversal.json, TD-TC-034913.step3.timeout-reversal.json<br>TC-034914 → TD-TC-034914.step1.purchase.json, TD-TC-034914.step2.timeout-reversal.json<br>TC-034936 → TD-TC-034936.step1.purchase.json, TD-TC-034936.step2.reversal.json<br>TC-034937 → TD-TC-034937.step1.purchase.json, TD-TC-034937.step2.reversal.json<br>TC-034938 → TD-TC-034938.step1.purchase.json, TD-TC-034938.step2.timeout-reversal.json<br>TC-034939 → TD-TC-034939.step1.purchase.json, TD-TC-034939.step2.timeout-reversal.json<br>TC-034946 → TD-TC-034946.step1.purchase.json, TD-TC-034946.step2.timeout-reversal.json, TD-TC-034946.step3.timeout-reversal.json<br>TC-034947 → TD-TC-034947.step1.purchase.json, TD-TC-034947.step2.timeout-reversal.json<br>TC-034969 → TD-TC-034969.step1.purchase.json, TD-TC-034969.step2.reversal.json<br>TC-034970 → TD-TC-034970.step1.purchase.json, TD-TC-034970.step2.reversal.json<br>TC-034971 → TD-TC-034971.step1.purchase.json, TD-TC-034971.step2.timeout-reversal.json<br>TC-034972 → TD-TC-034972.step1.purchase.json, TD-TC-034972.step2.timeout-reversal.json<br>TC-034978 → TD-TC-034978.step1.purchase.json, TD-TC-034978.step2.timeout-reversal.json, TD-TC-034978.step3.timeout-reversal.json<br>TC-034979 → TD-TC-034979.step1.purchase.json, TD-TC-034979.step2.timeout-reversal.json<br>TC-035002 → TD-TC-035002.step1.purchase.json, TD-TC-035002.step2.reversal.json<br>TC-035003 → TD-TC-035003.step1.purchase.json, TD-TC-035003.step2.reversal.json<br>TC-035004 → TD-TC-035004.step1.purchase.json, TD-TC-035004.step2.timeout-reversal.json<br>TC-035005 → TD-TC-035005.step1.purchase.json, TD-TC-035005.step2.timeout-reversal.json<br>TC-035012 → TD-TC-035012.step1.purchase.json, TD-TC-035012.step2.timeout-reversal.json, TD-TC-035012.step3.timeout-reversal.json<br>TC-035013 → TD-TC-035013.step1.purchase.json, TD-TC-035013.step2.timeout-reversal.json<br>TC-035025 → TD-TC-035025.step1.return.json, TD-TC-035025.step2.void-return.json<br>TC-035026 → TD-TC-035026.step1.return.json, TD-TC-035026.step2.void-return.json<br>TC-035028 → TD-TC-035028.step1.return.json, TD-TC-035028.step2.void-return.json, TD-TC-035028.step3.void-return.json<br>TC-035034 → TD-TC-035034.step1.return.json, TD-TC-035034.step2.void-return.json<br>TC-035035 → TD-TC-035035.step1.return.json, TD-TC-035035.step2.void-return.json<br>TC-035037 → TD-TC-035037.step1.return.json, TD-TC-035037.step2.void-return.json, TD-TC-035037.step3.void-return.json<br>TC-035044 → TD-TC-035044.step1.return.json, TD-TC-035044.step2.void-return.json<br>TC-035045 → TD-TC-035045.step1.return.json, TD-TC-035045.step2.void-return.json<br>TC-035047 → TD-TC-035047.step1.return.json, TD-TC-035047.step2.void-return.json, TD-TC-035047.step3.void-return.json<br>TC-035052 → TD-TC-035052.step1.return.json, TD-TC-035052.step2.void-return.json<br>TC-035053 → TD-TC-035053.step1.return.json, TD-TC-035053.step2.void-return.json<br>TC-035055 → TD-TC-035055.step1.return.json, TD-TC-035055.step2.void-return.json, TD-TC-035055.step3.void-return.json<br>TC-035060 → TD-TC-035060.step1.return.json, TD-TC-035060.step2.void-return.json<br>TC-035061 → TD-TC-035061.step1.return.json, TD-TC-035061.step2.void-return.json<br>TC-035063 → TD-TC-035063.step1.return.json, TD-TC-035063.step2.void-return.json, TD-TC-035063.step3.void-return.json<br>TC-035068 → TD-TC-035068.step1.return.json, TD-TC-035068.step2.void-return.json<br>TC-035069 → TD-TC-035069.step1.return.json, TD-TC-035069.step2.void-return.json<br>TC-035071 → TD-TC-035071.step1.return.json, TD-TC-035071.step2.void-return.json, TD-TC-035071.step3.void-return.json<br>TC-035076 → TD-TC-035076.step1.return.json, TD-TC-035076.step2.void-return.json<br>TC-035077 → TD-TC-035077.step1.return.json, TD-TC-035077.step2.void-return.json<br>TC-035079 → TD-TC-035079.step1.return.json, TD-TC-035079.step2.void-return.json, TD-TC-035079.step3.void-return.json<br>TC-035084 → TD-TC-035084.step1.return.json, TD-TC-035084.step2.void-return.json<br>TC-035085 → TD-TC-035085.step1.return.json, TD-TC-035085.step2.void-return.json<br>TC-035087 → TD-TC-035087.step1.return.json, TD-TC-035087.step2.void-return.json, TD-TC-035087.step3.void-return.json<br>TC-035125 → TD-TC-035125.step1.purchase.json, TD-TC-035125.step2.reversal.json, TD-TC-035125.step3.reversal.json<br>TC-035128 → TD-TC-035128.step1.purchase.json, TD-TC-035128.step2.reversal.json, TD-TC-035128.step3.reversal.json<br>TC-035131 → TD-TC-035131.step1.purchase.json, TD-TC-035131.step2.reversal.json, TD-TC-035131.step3.reversal.json<br>TC-035133 → TD-TC-035133.step1.purchase.json, TD-TC-035133.step2.reversal.json, TD-TC-035133.step3.reversal.json<br>TC-035135 → TD-TC-035135.step1.purchase.json, TD-TC-035135.step2.reversal.json, TD-TC-035135.step3.reversal.json<br>TC-035137 → TD-TC-035137.step1.purchase.json, TD-TC-035137.step2.reversal.json, TD-TC-035137.step3.reversal.json<br>TC-035139 → TD-TC-035139.step1.purchase.json, TD-TC-035139.step2.reversal.json, TD-TC-035139.step3.reversal.json<br>TC-035154 → TD-TC-035154.json<br>TC-035155 → TD-TC-035155.json<br>TC-035156 → TD-TC-035156.json<br>TC-035157 → TD-TC-035157.json<br>TC-035158 → TD-TC-035158.json<br>TC-035159 → TD-TC-035159.json<br>TC-035160 → TD-TC-035160.json<br>TC-035165 → TD-TC-035165.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-034758.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034759** (BR57_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-034759.step1.purchase.json`, `TD-TC-034759.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034759.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5569916128199923`**<br>• **Card Discretionary Block Data** = **`31032013195854184410`**<br>• **Encrypted PIN Block Data** = **`2F4F60F114EF904CA6EB3932D59E423A1844`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347591`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-034759.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5569916128199923`**<br>• **Card Discretionary Block Data** = **`3103`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347591`**<br>• **Approval Number** = **`P12XKA`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-034759.step1.purchase.json line 10](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data/TD-TC-034759.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-034969 → TD-TC-034969.step1.purchase.json, TD-TC-034969.step2.reversal.json<br>TC-034970 → TD-TC-034970.step1.purchase.json, TD-TC-034970.step2.reversal.json<br>TC-034971 → TD-TC-034971.step1.purchase.json, TD-TC-034971.step2.timeout-reversal.json<br>TC-034972 → TD-TC-034972.step1.purchase.json, TD-TC-034972.step2.timeout-reversal.json<br>TC-034978 → TD-TC-034978.step1.purchase.json, TD-TC-034978.step2.timeout-reversal.json, TD-TC-034978.step3.timeout-reversal.json<br>TC-034979 → TD-TC-034979.step1.purchase.json, TD-TC-034979.step2.timeout-reversal.json<br>TC-035076 → TD-TC-035076.step1.return.json, TD-TC-035076.step2.void-return.json<br>TC-035077 → TD-TC-035077.step1.return.json, TD-TC-035077.step2.void-return.json<br>TC-035079 → TD-TC-035079.step1.return.json, TD-TC-035079.step2.void-return.json, TD-TC-035079.step3.void-return.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034969** (BR57_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-034969.step1.purchase.json`, `TD-TC-034969.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034969.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5565112308292902`**<br>• **Card Discretionary Block Data** = **`0532`**<br>• **Encrypted PIN Block Data** = **`ABF84D31E0DE064005D7B707EC39299DB46F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`349691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-034969.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5565112308292902`**<br>• **Card Discretionary Block Data** = **`0532`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`E3SQNN`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-034969.step1.purchase.json line 27](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data/TD-TC-034969.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-034747 → TD-TC-034747.json<br>TC-034748 → TD-TC-034748.json<br>TC-034749 → TD-TC-034749.json<br>TC-034750 → TD-TC-034750.json<br>TC-034751 → TD-TC-034751.json<br>TC-034752 → TD-TC-034752.json<br>TC-034753 → TD-TC-034753.json<br>TC-034754 → TD-TC-034754.json<br>TC-034755 → TD-TC-034755.json<br>TC-034756 → TD-TC-034756.json<br>TC-034757 → TD-TC-034757.json<br>TC-034762 → TD-TC-034762.json<br>TC-034763 → TD-TC-034763.json<br>TC-034764 → TD-TC-034764.json<br>TC-034765 → TD-TC-034765.json<br>TC-034766 → TD-TC-034766.step1.purchase.json, TD-TC-034766.step2.reversal.json<br>TC-034767 → TD-TC-034767.step1.purchase.json, TD-TC-034767.step2.timeout-reversal.json<br>TC-034770 → TD-TC-034770.step1.purchase.json, TD-TC-034770.step2.timeout-reversal.json<br>TC-034771 → TD-TC-034771.step1.purchase.json, TD-TC-034771.step2.timeout-reversal.json<br>TC-034772 → TD-TC-034772.step1.purchase.json, TD-TC-034772.step2.timeout-reversal.json, TD-TC-034772.step3.timeout-reversal.json, TD-TC-034772.step4.timeout-reversal.json<br>TC-034773 → TD-TC-034773.step1.purchase.json, TD-TC-034773.step2.reversal.json, TD-TC-034773.step3.totals.json<br>TC-034774 → TD-TC-034774.step1.purchase.json, TD-TC-034774.step2.totals.json<br>TC-034775 → TD-TC-034775.json<br>TC-034776 → TD-TC-034776.json<br>TC-034777 → TD-TC-034777.json<br>TC-034778 → TD-TC-034778.json<br>TC-034779 → TD-TC-034779.json<br>TC-034780 → TD-TC-034780.json<br>TC-034782 → TD-TC-034782.json<br>TC-034783 → TD-TC-034783.json<br>TC-034784 → TD-TC-034784.json<br>TC-034785 → TD-TC-034785.json<br>TC-034786 → TD-TC-034786.json<br>TC-034787 → TD-TC-034787.json<br>TC-034788 → TD-TC-034788.json<br>TC-034789 → TD-TC-034789.json<br>TC-034790 → TD-TC-034790.json<br>TC-034791 → TD-TC-034791.json<br>TC-034792 → TD-TC-034792.json<br>TC-034793 → TD-TC-034793.json<br>TC-034794 → TD-TC-034794.json<br>TC-034799 → TD-TC-034799.json<br>TC-034800 → TD-TC-034800.json<br>TC-034801 → TD-TC-034801.json<br>TC-034802 → TD-TC-034802.json<br>TC-034803 → TD-TC-034803.json<br>TC-034804 → TD-TC-034804.step1.purchase.json, TD-TC-034804.step2.reversal.json<br>TC-034805 → TD-TC-034805.step1.purchase.json, TD-TC-034805.step2.timeout-reversal.json<br>TC-034808 → TD-TC-034808.step1.purchase.json, TD-TC-034808.step2.timeout-reversal.json<br>TC-034809 → TD-TC-034809.step1.purchase.json, TD-TC-034809.step2.timeout-reversal.json<br>TC-034810 → TD-TC-034810.step1.purchase.json, TD-TC-034810.step2.timeout-reversal.json, TD-TC-034810.step3.timeout-reversal.json, TD-TC-034810.step4.timeout-reversal.json<br>TC-034811 → TD-TC-034811.step1.purchase.json, TD-TC-034811.step2.reversal.json, TD-TC-034811.step3.totals.json<br>TC-034812 → TD-TC-034812.step1.purchase.json, TD-TC-034812.step2.totals.json<br>TC-034813 → TD-TC-034813.json<br>TC-034814 → TD-TC-034814.json<br>TC-034815 → TD-TC-034815.json<br>TC-034816 → TD-TC-034816.json<br>TC-034818 → TD-TC-034818.json<br>TC-034819 → TD-TC-034819.step1.purchase.json, TD-TC-034819.step2.reversal.json<br>TC-034820 → TD-TC-034820.json<br>TC-034822 → TD-TC-034822.json<br>TC-034823 → TD-TC-034823.json<br>TC-034824 → TD-TC-034824.json<br>TC-034825 → TD-TC-034825.json<br>TC-034827 → TD-TC-034827.json<br>TC-034828 → TD-TC-034828.json<br>TC-034829 → TD-TC-034829.json<br>TC-034830 → TD-TC-034830.json<br>TC-034835 → TD-TC-034835.json<br>TC-034837 → TD-TC-034837.json<br>TC-034838 → TD-TC-034838.json<br>TC-034839 → TD-TC-034839.step1.purchase.json, TD-TC-034839.step2.reversal.json<br>TC-034840 → TD-TC-034840.step1.purchase.json, TD-TC-034840.step2.timeout-reversal.json<br>TC-034843 → TD-TC-034843.step1.purchase.json, TD-TC-034843.step2.timeout-reversal.json<br>TC-034844 → TD-TC-034844.step1.purchase.json, TD-TC-034844.step2.timeout-reversal.json<br>TC-034845 → TD-TC-034845.step1.purchase.json, TD-TC-034845.step2.timeout-reversal.json, TD-TC-034845.step3.timeout-reversal.json, TD-TC-034845.step4.timeout-reversal.json<br>TC-034846 → TD-TC-034846.step1.purchase.json, TD-TC-034846.step2.reversal.json, TD-TC-034846.step3.totals.json<br>TC-034847 → TD-TC-034847.step1.purchase.json, TD-TC-034847.step2.totals.json<br>TC-034849 → TD-TC-034849.json<br>TC-034850 → TD-TC-034850.json<br>TC-034853 → TD-TC-034853.json<br>TC-034854 → TD-TC-034854.json<br>TC-034855 → TD-TC-034855.json<br>TC-034857 → TD-TC-034857.json<br>TC-034858 → TD-TC-034858.json<br>TC-034859 → TD-TC-034859.json<br>TC-034861 → TD-TC-034861.json<br>TC-034862 → TD-TC-034862.json<br>TC-034863 → TD-TC-034863.json<br>TC-034864 → TD-TC-034864.json<br>TC-034866 → TD-TC-034866.json<br>TC-034867 → TD-TC-034867.json<br>TC-034868 → TD-TC-034868.json<br>TC-034869 → TD-TC-034869.json<br>TC-034874 → TD-TC-034874.json<br>TC-034876 → TD-TC-034876.json<br>TC-034877 → TD-TC-034877.json<br>TC-034878 → TD-TC-034878.step1.purchase.json, TD-TC-034878.step2.reversal.json<br>TC-034879 → TD-TC-034879.step1.purchase.json, TD-TC-034879.step2.timeout-reversal.json<br>TC-034882 → TD-TC-034882.step1.purchase.json, TD-TC-034882.step2.timeout-reversal.json<br>TC-034883 → TD-TC-034883.step1.purchase.json, TD-TC-034883.step2.timeout-reversal.json<br>TC-034884 → TD-TC-034884.step1.purchase.json, TD-TC-034884.step2.timeout-reversal.json, TD-TC-034884.step3.timeout-reversal.json, TD-TC-034884.step4.timeout-reversal.json<br>TC-034885 → TD-TC-034885.step1.purchase.json, TD-TC-034885.step2.reversal.json, TD-TC-034885.step3.totals.json<br>TC-034886 → TD-TC-034886.step1.purchase.json, TD-TC-034886.step2.totals.json<br>TC-034888 → TD-TC-034888.json<br>TC-034889 → TD-TC-034889.json<br>TC-034892 → TD-TC-034892.json<br>TC-034894 → TD-TC-034894.json<br>TC-034895 → TD-TC-034895.json<br>TC-034896 → TD-TC-034896.json<br>TC-034897 → TD-TC-034897.json<br>TC-034899 → TD-TC-034899.json<br>TC-034900 → TD-TC-034900.json<br>TC-034901 → TD-TC-034901.json<br>TC-034902 → TD-TC-034902.json<br>TC-034907 → TD-TC-034907.json<br>TC-034909 → TD-TC-034909.json<br>TC-034910 → TD-TC-034910.json<br>TC-034911 → TD-TC-034911.step1.purchase.json, TD-TC-034911.step2.reversal.json<br>TC-034912 → TD-TC-034912.step1.purchase.json, TD-TC-034912.step2.timeout-reversal.json<br>TC-034915 → TD-TC-034915.step1.purchase.json, TD-TC-034915.step2.timeout-reversal.json<br>TC-034916 → TD-TC-034916.step1.purchase.json, TD-TC-034916.step2.timeout-reversal.json<br>TC-034917 → TD-TC-034917.step1.purchase.json, TD-TC-034917.step2.timeout-reversal.json, TD-TC-034917.step3.timeout-reversal.json, TD-TC-034917.step4.timeout-reversal.json<br>TC-034918 → TD-TC-034918.step1.purchase.json, TD-TC-034918.step2.reversal.json, TD-TC-034918.step3.totals.json<br>TC-034919 → TD-TC-034919.step1.purchase.json, TD-TC-034919.step2.totals.json<br>TC-034921 → TD-TC-034921.json<br>TC-034922 → TD-TC-034922.json<br>TC-034925 → TD-TC-034925.json<br>TC-034927 → TD-TC-034927.json<br>TC-034928 → TD-TC-034928.json<br>TC-034929 → TD-TC-034929.json<br>TC-034930 → TD-TC-034930.json<br>TC-034932 → TD-TC-034932.json<br>TC-034933 → TD-TC-034933.json<br>TC-034934 → TD-TC-034934.json<br>TC-034935 → TD-TC-034935.json<br>TC-034940 → TD-TC-034940.json<br>TC-034942 → TD-TC-034942.json<br>TC-034943 → TD-TC-034943.json<br>TC-034944 → TD-TC-034944.step1.purchase.json, TD-TC-034944.step2.reversal.json<br>TC-034945 → TD-TC-034945.step1.purchase.json, TD-TC-034945.step2.timeout-reversal.json<br>TC-034948 → TD-TC-034948.step1.purchase.json, TD-TC-034948.step2.timeout-reversal.json<br>TC-034949 → TD-TC-034949.step1.purchase.json, TD-TC-034949.step2.timeout-reversal.json<br>TC-034950 → TD-TC-034950.step1.purchase.json, TD-TC-034950.step2.timeout-reversal.json, TD-TC-034950.step3.timeout-reversal.json, TD-TC-034950.step4.timeout-reversal.json<br>TC-034951 → TD-TC-034951.step1.purchase.json, TD-TC-034951.step2.reversal.json, TD-TC-034951.step3.totals.json<br>TC-034952 → TD-TC-034952.step1.purchase.json, TD-TC-034952.step2.totals.json<br>TC-034954 → TD-TC-034954.json<br>TC-034955 → TD-TC-034955.json<br>TC-034958 → TD-TC-034958.json<br>TC-034960 → TD-TC-034960.json<br>TC-034961 → TD-TC-034961.json<br>TC-034962 → TD-TC-034962.json<br>TC-034963 → TD-TC-034963.json<br>TC-034965 → TD-TC-034965.json<br>TC-034966 → TD-TC-034966.json<br>TC-034967 → TD-TC-034967.json<br>TC-034968 → TD-TC-034968.json<br>TC-034973 → TD-TC-034973.json<br>TC-034974 → TD-TC-034974.json<br>TC-034975 → TD-TC-034975.json<br>TC-034976 → TD-TC-034976.step1.purchase.json, TD-TC-034976.step2.reversal.json<br>TC-034977 → TD-TC-034977.step1.purchase.json, TD-TC-034977.step2.timeout-reversal.json<br>TC-034980 → TD-TC-034980.step1.purchase.json, TD-TC-034980.step2.timeout-reversal.json<br>TC-034981 → TD-TC-034981.step1.purchase.json, TD-TC-034981.step2.timeout-reversal.json<br>TC-034982 → TD-TC-034982.step1.purchase.json, TD-TC-034982.step2.timeout-reversal.json, TD-TC-034982.step3.timeout-reversal.json, TD-TC-034982.step4.timeout-reversal.json<br>TC-034983 → TD-TC-034983.step1.purchase.json, TD-TC-034983.step2.reversal.json, TD-TC-034983.step3.totals.json<br>TC-034984 → TD-TC-034984.step1.purchase.json, TD-TC-034984.step2.totals.json<br>TC-034985 → TD-TC-034985.json<br>TC-034986 → TD-TC-034986.json<br>TC-034990 → TD-TC-034990.json<br>TC-034991 → TD-TC-034991.json<br>TC-034993 → TD-TC-034993.json<br>TC-034994 → TD-TC-034994.json<br>TC-034995 → TD-TC-034995.json<br>TC-034996 → TD-TC-034996.json<br>TC-034998 → TD-TC-034998.json<br>TC-034999 → TD-TC-034999.json<br>TC-035000 → TD-TC-035000.json<br>TC-035001 → TD-TC-035001.json<br>TC-035006 → TD-TC-035006.json<br>TC-035008 → TD-TC-035008.json<br>TC-035009 → TD-TC-035009.json<br>TC-035010 → TD-TC-035010.step1.purchase.json, TD-TC-035010.step2.reversal.json<br>TC-035011 → TD-TC-035011.step1.purchase.json, TD-TC-035011.step2.timeout-reversal.json<br>TC-035014 → TD-TC-035014.step1.purchase.json, TD-TC-035014.step2.timeout-reversal.json<br>TC-035015 → TD-TC-035015.step1.purchase.json, TD-TC-035015.step2.timeout-reversal.json<br>TC-035016 → TD-TC-035016.step1.purchase.json, TD-TC-035016.step2.timeout-reversal.json, TD-TC-035016.step3.timeout-reversal.json, TD-TC-035016.step4.timeout-reversal.json<br>TC-035017 → TD-TC-035017.step1.purchase.json, TD-TC-035017.step2.reversal.json, TD-TC-035017.step3.totals.json<br>TC-035018 → TD-TC-035018.step1.purchase.json, TD-TC-035018.step2.totals.json<br>TC-035020 → TD-TC-035020.json<br>TC-035021 → TD-TC-035021.json<br>TC-035024 → TD-TC-035024.json<br>TC-035027 → TD-TC-035027.step1.return.json, TD-TC-035027.step2.void-return.json<br>TC-035029 → TD-TC-035029.step1.return.json, TD-TC-035029.step2.void-return.json, TD-TC-035029.step3.totals.json<br>TC-035030 → TD-TC-035030.step1.return.json, TD-TC-035030.step2.totals.json<br>TC-035031 → TD-TC-035031.json<br>TC-035033 → TD-TC-035033.json<br>TC-035036 → TD-TC-035036.step1.return.json, TD-TC-035036.step2.void-return.json<br>TC-035038 → TD-TC-035038.step1.return.json, TD-TC-035038.step2.void-return.json, TD-TC-035038.step3.totals.json<br>TC-035039 → TD-TC-035039.step1.return.json, TD-TC-035039.step2.totals.json<br>TC-035040 → TD-TC-035040.json<br>TC-035042 → TD-TC-035042.step1.return.json, TD-TC-035042.step2.void-return.json<br>TC-035043 → TD-TC-035043.json<br>TC-035046 → TD-TC-035046.step1.return.json, TD-TC-035046.step2.void-return.json<br>TC-035048 → TD-TC-035048.step1.return.json, TD-TC-035048.step2.void-return.json, TD-TC-035048.step3.totals.json<br>TC-035049 → TD-TC-035049.step1.return.json, TD-TC-035049.step2.totals.json<br>TC-035051 → TD-TC-035051.json<br>TC-035054 → TD-TC-035054.step1.return.json, TD-TC-035054.step2.void-return.json<br>TC-035056 → TD-TC-035056.step1.return.json, TD-TC-035056.step2.void-return.json, TD-TC-035056.step3.totals.json<br>TC-035057 → TD-TC-035057.step1.return.json, TD-TC-035057.step2.totals.json<br>TC-035059 → TD-TC-035059.json<br>TC-035062 → TD-TC-035062.step1.return.json, TD-TC-035062.step2.void-return.json<br>TC-035064 → TD-TC-035064.step1.return.json, TD-TC-035064.step2.void-return.json, TD-TC-035064.step3.totals.json<br>TC-035065 → TD-TC-035065.step1.return.json, TD-TC-035065.step2.totals.json<br>TC-035067 → TD-TC-035067.json<br>TC-035070 → TD-TC-035070.step1.return.json, TD-TC-035070.step2.void-return.json<br>TC-035072 → TD-TC-035072.step1.return.json, TD-TC-035072.step2.void-return.json, TD-TC-035072.step3.totals.json<br>TC-035073 → TD-TC-035073.step1.return.json, TD-TC-035073.step2.totals.json<br>TC-035075 → TD-TC-035075.json<br>TC-035078 → TD-TC-035078.step1.return.json, TD-TC-035078.step2.void-return.json<br>TC-035080 → TD-TC-035080.step1.return.json, TD-TC-035080.step2.void-return.json, TD-TC-035080.step3.totals.json<br>TC-035081 → TD-TC-035081.step1.return.json, TD-TC-035081.step2.totals.json<br>TC-035083 → TD-TC-035083.json<br>TC-035086 → TD-TC-035086.step1.return.json, TD-TC-035086.step2.void-return.json<br>TC-035088 → TD-TC-035088.step1.return.json, TD-TC-035088.step2.void-return.json, TD-TC-035088.step3.totals.json<br>TC-035089 → TD-TC-035089.step1.return.json, TD-TC-035089.step2.totals.json<br>TC-035091 → TD-TC-035091.json<br>TC-035092 → TD-TC-035092.step1.balance-inquiry.json, TD-TC-035092.step2.totals.json<br>TC-035093 → TD-TC-035093.json<br>TC-035095 → TD-TC-035095.json<br>TC-035096 → TD-TC-035096.step1.balance-inquiry.json, TD-TC-035096.step2.totals.json<br>TC-035097 → TD-TC-035097.json<br>TC-035099 → TD-TC-035099.json<br>TC-035100 → TD-TC-035100.step1.balance-inquiry.json, TD-TC-035100.step2.totals.json<br>TC-035102 → TD-TC-035102.json<br>TC-035103 → TD-TC-035103.step1.balance-inquiry.json, TD-TC-035103.step2.totals.json<br>TC-035105 → TD-TC-035105.json<br>TC-035106 → TD-TC-035106.step1.balance-inquiry.json, TD-TC-035106.step2.totals.json<br>TC-035108 → TD-TC-035108.json<br>TC-035109 → TD-TC-035109.step1.balance-inquiry.json, TD-TC-035109.step2.totals.json<br>TC-035111 → TD-TC-035111.json<br>TC-035112 → TD-TC-035112.step1.balance-inquiry.json, TD-TC-035112.step2.totals.json<br>TC-035114 → TD-TC-035114.json<br>TC-035115 → TD-TC-035115.step1.balance-inquiry.json, TD-TC-035115.step2.totals.json<br>TC-035117 → TD-TC-035117.json<br>TC-035118 → TD-TC-035118.json<br>TC-035119 → TD-TC-035119.json<br>TC-035120 → TD-TC-035120.json<br>TC-035121 → TD-TC-035121.json<br>TC-035122 → TD-TC-035122.json<br>TC-035123 → TD-TC-035123.json<br>TC-035124 → TD-TC-035124.json<br>TC-035126 → TD-TC-035126.json<br>TC-035127 → TD-TC-035127.json<br>TC-035129 → TD-TC-035129.json<br>TC-035130 → TD-TC-035130.json<br>TC-035132 → TD-TC-035132.json<br>TC-035134 → TD-TC-035134.json<br>TC-035136 → TD-TC-035136.json<br>TC-035138 → TD-TC-035138.json<br>TC-035140 → TD-TC-035140.json<br>TC-035141 → TD-TC-035141.json<br>TC-035142 → TD-TC-035142.json<br>TC-035143 → TD-TC-035143.json<br>TC-035144 → TD-TC-035144.json<br>TC-035145 → TD-TC-035145.json<br>TC-035146 → TD-TC-035146.json<br>TC-035147 → TD-TC-035147.json<br>TC-035148 → TD-TC-035148.json<br>TC-035149 → TD-TC-035149.json<br>TC-035150 → TD-TC-035150.json<br>TC-035151 → TD-TC-035151.json<br>TC-035152 → TD-TC-035152.json<br>TC-035153 → TD-TC-035153.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-034746.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034747** (BR57_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-034747.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5560851509802820`**<br>• **Card Discretionary Block Data** = **`32052015195894249610`**<br>• **Encrypted PIN Block Data** = **`C43529A9F70F3F2488C2F33776C5457A9C2D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-034747.json line 10](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data/TD-TC-034747.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-034774 → TD-TC-034774.step1.purchase.json, TD-TC-034774.step2.totals.json<br>TC-034812 → TD-TC-034812.step1.purchase.json, TD-TC-034812.step2.totals.json<br>TC-034847 → TD-TC-034847.step1.purchase.json, TD-TC-034847.step2.totals.json<br>TC-034886 → TD-TC-034886.step1.purchase.json, TD-TC-034886.step2.totals.json<br>TC-034919 → TD-TC-034919.step1.purchase.json, TD-TC-034919.step2.totals.json<br>TC-034952 → TD-TC-034952.step1.purchase.json, TD-TC-034952.step2.totals.json<br>TC-034984 → TD-TC-034984.step1.purchase.json, TD-TC-034984.step2.totals.json<br>TC-035018 → TD-TC-035018.step1.purchase.json, TD-TC-035018.step2.totals.json<br>TC-035029 → TD-TC-035029.step1.return.json, TD-TC-035029.step2.void-return.json, TD-TC-035029.step3.totals.json<br>TC-035030 → TD-TC-035030.step1.return.json, TD-TC-035030.step2.totals.json<br>TC-035038 → TD-TC-035038.step1.return.json, TD-TC-035038.step2.void-return.json, TD-TC-035038.step3.totals.json<br>TC-035039 → TD-TC-035039.step1.return.json, TD-TC-035039.step2.totals.json<br>TC-035048 → TD-TC-035048.step1.return.json, TD-TC-035048.step2.void-return.json, TD-TC-035048.step3.totals.json<br>TC-035049 → TD-TC-035049.step1.return.json, TD-TC-035049.step2.totals.json<br>TC-035056 → TD-TC-035056.step1.return.json, TD-TC-035056.step2.void-return.json, TD-TC-035056.step3.totals.json<br>TC-035057 → TD-TC-035057.step1.return.json, TD-TC-035057.step2.totals.json<br>TC-035064 → TD-TC-035064.step1.return.json, TD-TC-035064.step2.void-return.json, TD-TC-035064.step3.totals.json<br>TC-035065 → TD-TC-035065.step1.return.json, TD-TC-035065.step2.totals.json<br>TC-035072 → TD-TC-035072.step1.return.json, TD-TC-035072.step2.void-return.json, TD-TC-035072.step3.totals.json<br>TC-035073 → TD-TC-035073.step1.return.json, TD-TC-035073.step2.totals.json<br>TC-035080 → TD-TC-035080.step1.return.json, TD-TC-035080.step2.void-return.json, TD-TC-035080.step3.totals.json<br>TC-035081 → TD-TC-035081.step1.return.json, TD-TC-035081.step2.totals.json<br>TC-035088 → TD-TC-035088.step1.return.json, TD-TC-035088.step2.void-return.json, TD-TC-035088.step3.totals.json<br>TC-035089 → TD-TC-035089.step1.return.json, TD-TC-035089.step2.totals.json<br>TC-035092 → TD-TC-035092.step1.balance-inquiry.json, TD-TC-035092.step2.totals.json<br>TC-035096 → TD-TC-035096.step1.balance-inquiry.json, TD-TC-035096.step2.totals.json<br>TC-035100 → TD-TC-035100.step1.balance-inquiry.json, TD-TC-035100.step2.totals.json<br>TC-035103 → TD-TC-035103.step1.balance-inquiry.json, TD-TC-035103.step2.totals.json<br>TC-035106 → TD-TC-035106.step1.balance-inquiry.json, TD-TC-035106.step2.totals.json<br>TC-035109 → TD-TC-035109.step1.balance-inquiry.json, TD-TC-035109.step2.totals.json<br>TC-035112 → TD-TC-035112.step1.balance-inquiry.json, TD-TC-035112.step2.totals.json<br>TC-035115 → TD-TC-035115.step1.balance-inquiry.json, TD-TC-035115.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'EF  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034774** (BR57_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-034774.step1.purchase.json`, `TD-TC-034774.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034774.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5561839092958496`**<br>• **Card Discretionary Block Data** = **`28082012852190531410`**<br>• **Encrypted PIN Block Data** = **`0EC2DE4751CAE48E53169F304CDABC82AE5B`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-034774.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`RZW3RVPG`**<br>• **Software Version** = **`XCCDKAZD`**<br>• **Firmware Version** = **`QD00PN6O`**<br>• **Sequence Number** = **`347742`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-034774.step2.totals.json line 20](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data/TD-TC-034774.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-034958 → TD-TC-034958.json<br>TC-034960 → TD-TC-034960.json<br>TC-034961 → TD-TC-034961.json<br>TC-034962 → TD-TC-034962.json<br>TC-034963 → TD-TC-034963.json<br>TC-034965 → TD-TC-034965.json<br>TC-034966 → TD-TC-034966.json<br>TC-034967 → TD-TC-034967.json<br>TC-034968 → TD-TC-034968.json<br>TC-034973 → TD-TC-034973.json<br>TC-034974 → TD-TC-034974.json<br>TC-034975 → TD-TC-034975.json<br>TC-034976 → TD-TC-034976.step1.purchase.json, TD-TC-034976.step2.reversal.json<br>TC-034977 → TD-TC-034977.step1.purchase.json, TD-TC-034977.step2.timeout-reversal.json<br>TC-034980 → TD-TC-034980.step1.purchase.json, TD-TC-034980.step2.timeout-reversal.json<br>TC-034981 → TD-TC-034981.step1.purchase.json, TD-TC-034981.step2.timeout-reversal.json<br>TC-034982 → TD-TC-034982.step1.purchase.json, TD-TC-034982.step2.timeout-reversal.json, TD-TC-034982.step3.timeout-reversal.json, TD-TC-034982.step4.timeout-reversal.json<br>TC-034983 → TD-TC-034983.step1.purchase.json, TD-TC-034983.step2.reversal.json, TD-TC-034983.step3.totals.json<br>TC-034984 → TD-TC-034984.step1.purchase.json, TD-TC-034984.step2.totals.json<br>TC-034985 → TD-TC-034985.json<br>TC-034986 → TD-TC-034986.json<br>TC-034990 → TD-TC-034990.json<br>TC-035075 → TD-TC-035075.json<br>TC-035078 → TD-TC-035078.step1.return.json, TD-TC-035078.step2.void-return.json<br>TC-035080 → TD-TC-035080.step1.return.json, TD-TC-035080.step2.void-return.json, TD-TC-035080.step3.totals.json<br>TC-035081 → TD-TC-035081.step1.return.json, TD-TC-035081.step2.totals.json<br>TC-035111 → TD-TC-035111.json<br>TC-035112 → TD-TC-035112.step1.balance-inquiry.json, TD-TC-035112.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034958** (BR57_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034958.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5563112203407375`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Encrypted PIN Block Data** = **`A3763142948E730DCD7DF8ED656F05F202C1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`349581`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-034958.json line 27](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data/TD-TC-034958.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-034857 → TD-TC-034857.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034857** (BR57_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-034857.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5532497986268542`**<br>• **Card Discretionary Block Data** = **`3003`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`348571`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-034857.json line 23](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_data/TD-TC-034857.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-035155 → TD-TC-035155.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-034856.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035155** (BR57_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-035155.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560967790153937`**<br>• **Card Discretionary Block Data** = **`29102011571905749010`**<br>• **Encrypted PIN Block Data** = **`9FC02F6BC94ECDE9031742FFB90AC30182AE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351551`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-034766 → TD-TC-034766.step1.purchase.json, TD-TC-034766.step2.reversal.json<br>TC-034767 → TD-TC-034767.step1.purchase.json, TD-TC-034767.step2.timeout-reversal.json<br>TC-034768 → TD-TC-034768.step1.purchase.json, TD-TC-034768.step2.timeout-reversal.json, TD-TC-034768.step3.timeout-reversal.json<br>TC-034770 → TD-TC-034770.step1.purchase.json, TD-TC-034770.step2.timeout-reversal.json<br>TC-034771 → TD-TC-034771.step1.purchase.json, TD-TC-034771.step2.timeout-reversal.json<br>TC-034772 → TD-TC-034772.step1.purchase.json, TD-TC-034772.step2.timeout-reversal.json, TD-TC-034772.step3.timeout-reversal.json, TD-TC-034772.step4.timeout-reversal.json<br>TC-034773 → TD-TC-034773.step1.purchase.json, TD-TC-034773.step2.reversal.json, TD-TC-034773.step3.totals.json<br>TC-034804 → TD-TC-034804.step1.purchase.json, TD-TC-034804.step2.reversal.json<br>TC-034805 → TD-TC-034805.step1.purchase.json, TD-TC-034805.step2.timeout-reversal.json<br>TC-034806 → TD-TC-034806.step1.purchase.json, TD-TC-034806.step2.timeout-reversal.json, TD-TC-034806.step3.timeout-reversal.json<br>TC-034808 → TD-TC-034808.step1.purchase.json, TD-TC-034808.step2.timeout-reversal.json<br>TC-034809 → TD-TC-034809.step1.purchase.json, TD-TC-034809.step2.timeout-reversal.json<br>TC-034810 → TD-TC-034810.step1.purchase.json, TD-TC-034810.step2.timeout-reversal.json, TD-TC-034810.step3.timeout-reversal.json, TD-TC-034810.step4.timeout-reversal.json<br>TC-034811 → TD-TC-034811.step1.purchase.json, TD-TC-034811.step2.reversal.json, TD-TC-034811.step3.totals.json<br>TC-034819 → TD-TC-034819.step1.purchase.json, TD-TC-034819.step2.reversal.json<br>TC-034839 → TD-TC-034839.step1.purchase.json, TD-TC-034839.step2.reversal.json<br>TC-034840 → TD-TC-034840.step1.purchase.json, TD-TC-034840.step2.timeout-reversal.json<br>TC-034841 → TD-TC-034841.step1.purchase.json, TD-TC-034841.step2.timeout-reversal.json, TD-TC-034841.step3.timeout-reversal.json<br>TC-034843 → TD-TC-034843.step1.purchase.json, TD-TC-034843.step2.timeout-reversal.json<br>TC-034844 → TD-TC-034844.step1.purchase.json, TD-TC-034844.step2.timeout-reversal.json<br>TC-034845 → TD-TC-034845.step1.purchase.json, TD-TC-034845.step2.timeout-reversal.json, TD-TC-034845.step3.timeout-reversal.json, TD-TC-034845.step4.timeout-reversal.json<br>TC-034846 → TD-TC-034846.step1.purchase.json, TD-TC-034846.step2.reversal.json, TD-TC-034846.step3.totals.json<br>TC-034858 → TD-TC-034858.json<br>TC-034878 → TD-TC-034878.step1.purchase.json, TD-TC-034878.step2.reversal.json<br>TC-034879 → TD-TC-034879.step1.purchase.json, TD-TC-034879.step2.timeout-reversal.json<br>TC-034880 → TD-TC-034880.step1.purchase.json, TD-TC-034880.step2.timeout-reversal.json, TD-TC-034880.step3.timeout-reversal.json<br>TC-034882 → TD-TC-034882.step1.purchase.json, TD-TC-034882.step2.timeout-reversal.json<br>TC-034883 → TD-TC-034883.step1.purchase.json, TD-TC-034883.step2.timeout-reversal.json<br>TC-034884 → TD-TC-034884.step1.purchase.json, TD-TC-034884.step2.timeout-reversal.json, TD-TC-034884.step3.timeout-reversal.json, TD-TC-034884.step4.timeout-reversal.json<br>TC-034885 → TD-TC-034885.step1.purchase.json, TD-TC-034885.step2.reversal.json, TD-TC-034885.step3.totals.json<br>TC-034911 → TD-TC-034911.step1.purchase.json, TD-TC-034911.step2.reversal.json<br>TC-034912 → TD-TC-034912.step1.purchase.json, TD-TC-034912.step2.timeout-reversal.json<br>TC-034913 → TD-TC-034913.step1.purchase.json, TD-TC-034913.step2.timeout-reversal.json, TD-TC-034913.step3.timeout-reversal.json<br>TC-034915 → TD-TC-034915.step1.purchase.json, TD-TC-034915.step2.timeout-reversal.json<br>TC-034916 → TD-TC-034916.step1.purchase.json, TD-TC-034916.step2.timeout-reversal.json<br>TC-034917 → TD-TC-034917.step1.purchase.json, TD-TC-034917.step2.timeout-reversal.json, TD-TC-034917.step3.timeout-reversal.json, TD-TC-034917.step4.timeout-reversal.json<br>TC-034918 → TD-TC-034918.step1.purchase.json, TD-TC-034918.step2.reversal.json, TD-TC-034918.step3.totals.json<br>TC-034944 → TD-TC-034944.step1.purchase.json, TD-TC-034944.step2.reversal.json<br>TC-034945 → TD-TC-034945.step1.purchase.json, TD-TC-034945.step2.timeout-reversal.json<br>TC-034946 → TD-TC-034946.step1.purchase.json, TD-TC-034946.step2.timeout-reversal.json, TD-TC-034946.step3.timeout-reversal.json<br>TC-034948 → TD-TC-034948.step1.purchase.json, TD-TC-034948.step2.timeout-reversal.json<br>TC-034949 → TD-TC-034949.step1.purchase.json, TD-TC-034949.step2.timeout-reversal.json<br>TC-034950 → TD-TC-034950.step1.purchase.json, TD-TC-034950.step2.timeout-reversal.json, TD-TC-034950.step3.timeout-reversal.json, TD-TC-034950.step4.timeout-reversal.json<br>TC-034951 → TD-TC-034951.step1.purchase.json, TD-TC-034951.step2.reversal.json, TD-TC-034951.step3.totals.json<br>TC-034976 → TD-TC-034976.step1.purchase.json, TD-TC-034976.step2.reversal.json<br>TC-034977 → TD-TC-034977.step1.purchase.json, TD-TC-034977.step2.timeout-reversal.json<br>TC-034978 → TD-TC-034978.step1.purchase.json, TD-TC-034978.step2.timeout-reversal.json, TD-TC-034978.step3.timeout-reversal.json<br>TC-034980 → TD-TC-034980.step1.purchase.json, TD-TC-034980.step2.timeout-reversal.json<br>TC-034981 → TD-TC-034981.step1.purchase.json, TD-TC-034981.step2.timeout-reversal.json<br>TC-034982 → TD-TC-034982.step1.purchase.json, TD-TC-034982.step2.timeout-reversal.json, TD-TC-034982.step3.timeout-reversal.json, TD-TC-034982.step4.timeout-reversal.json<br>TC-034983 → TD-TC-034983.step1.purchase.json, TD-TC-034983.step2.reversal.json, TD-TC-034983.step3.totals.json<br>TC-035010 → TD-TC-035010.step1.purchase.json, TD-TC-035010.step2.reversal.json<br>TC-035011 → TD-TC-035011.step1.purchase.json, TD-TC-035011.step2.timeout-reversal.json<br>TC-035012 → TD-TC-035012.step1.purchase.json, TD-TC-035012.step2.timeout-reversal.json, TD-TC-035012.step3.timeout-reversal.json<br>TC-035014 → TD-TC-035014.step1.purchase.json, TD-TC-035014.step2.timeout-reversal.json<br>TC-035015 → TD-TC-035015.step1.purchase.json, TD-TC-035015.step2.timeout-reversal.json<br>TC-035016 → TD-TC-035016.step1.purchase.json, TD-TC-035016.step2.timeout-reversal.json, TD-TC-035016.step3.timeout-reversal.json, TD-TC-035016.step4.timeout-reversal.json<br>TC-035017 → TD-TC-035017.step1.purchase.json, TD-TC-035017.step2.reversal.json, TD-TC-035017.step3.totals.json<br>TC-035024 → TD-TC-035024.json<br>TC-035025 → TD-TC-035025.step1.return.json, TD-TC-035025.step2.void-return.json<br>TC-035026 → TD-TC-035026.step1.return.json, TD-TC-035026.step2.void-return.json<br>TC-035027 → TD-TC-035027.step1.return.json, TD-TC-035027.step2.void-return.json<br>TC-035028 → TD-TC-035028.step1.return.json, TD-TC-035028.step2.void-return.json, TD-TC-035028.step3.void-return.json<br>TC-035029 → TD-TC-035029.step1.return.json, TD-TC-035029.step2.void-return.json, TD-TC-035029.step3.totals.json<br>TC-035030 → TD-TC-035030.step1.return.json, TD-TC-035030.step2.totals.json<br>TC-035031 → TD-TC-035031.json<br>TC-035033 → TD-TC-035033.json<br>TC-035034 → TD-TC-035034.step1.return.json, TD-TC-035034.step2.void-return.json<br>TC-035035 → TD-TC-035035.step1.return.json, TD-TC-035035.step2.void-return.json<br>TC-035036 → TD-TC-035036.step1.return.json, TD-TC-035036.step2.void-return.json<br>TC-035037 → TD-TC-035037.step1.return.json, TD-TC-035037.step2.void-return.json, TD-TC-035037.step3.void-return.json<br>TC-035038 → TD-TC-035038.step1.return.json, TD-TC-035038.step2.void-return.json, TD-TC-035038.step3.totals.json<br>TC-035039 → TD-TC-035039.step1.return.json, TD-TC-035039.step2.totals.json<br>TC-035040 → TD-TC-035040.json<br>TC-035042 → TD-TC-035042.step1.return.json, TD-TC-035042.step2.void-return.json<br>TC-035043 → TD-TC-035043.json<br>TC-035044 → TD-TC-035044.step1.return.json, TD-TC-035044.step2.void-return.json<br>TC-035045 → TD-TC-035045.step1.return.json, TD-TC-035045.step2.void-return.json<br>TC-035046 → TD-TC-035046.step1.return.json, TD-TC-035046.step2.void-return.json<br>TC-035047 → TD-TC-035047.step1.return.json, TD-TC-035047.step2.void-return.json, TD-TC-035047.step3.void-return.json<br>TC-035048 → TD-TC-035048.step1.return.json, TD-TC-035048.step2.void-return.json, TD-TC-035048.step3.totals.json<br>TC-035049 → TD-TC-035049.step1.return.json, TD-TC-035049.step2.totals.json<br>TC-035051 → TD-TC-035051.json<br>TC-035052 → TD-TC-035052.step1.return.json, TD-TC-035052.step2.void-return.json<br>TC-035053 → TD-TC-035053.step1.return.json, TD-TC-035053.step2.void-return.json<br>TC-035054 → TD-TC-035054.step1.return.json, TD-TC-035054.step2.void-return.json<br>TC-035055 → TD-TC-035055.step1.return.json, TD-TC-035055.step2.void-return.json, TD-TC-035055.step3.void-return.json<br>TC-035056 → TD-TC-035056.step1.return.json, TD-TC-035056.step2.void-return.json, TD-TC-035056.step3.totals.json<br>TC-035057 → TD-TC-035057.step1.return.json, TD-TC-035057.step2.totals.json<br>TC-035059 → TD-TC-035059.json<br>TC-035060 → TD-TC-035060.step1.return.json, TD-TC-035060.step2.void-return.json<br>TC-035061 → TD-TC-035061.step1.return.json, TD-TC-035061.step2.void-return.json<br>TC-035062 → TD-TC-035062.step1.return.json, TD-TC-035062.step2.void-return.json<br>TC-035063 → TD-TC-035063.step1.return.json, TD-TC-035063.step2.void-return.json, TD-TC-035063.step3.void-return.json<br>TC-035064 → TD-TC-035064.step1.return.json, TD-TC-035064.step2.void-return.json, TD-TC-035064.step3.totals.json<br>TC-035065 → TD-TC-035065.step1.return.json, TD-TC-035065.step2.totals.json<br>TC-035067 → TD-TC-035067.json<br>TC-035068 → TD-TC-035068.step1.return.json, TD-TC-035068.step2.void-return.json<br>TC-035069 → TD-TC-035069.step1.return.json, TD-TC-035069.step2.void-return.json<br>TC-035070 → TD-TC-035070.step1.return.json, TD-TC-035070.step2.void-return.json<br>TC-035071 → TD-TC-035071.step1.return.json, TD-TC-035071.step2.void-return.json, TD-TC-035071.step3.void-return.json<br>TC-035072 → TD-TC-035072.step1.return.json, TD-TC-035072.step2.void-return.json, TD-TC-035072.step3.totals.json<br>TC-035073 → TD-TC-035073.step1.return.json, TD-TC-035073.step2.totals.json<br>TC-035075 → TD-TC-035075.json<br>TC-035076 → TD-TC-035076.step1.return.json, TD-TC-035076.step2.void-return.json<br>TC-035077 → TD-TC-035077.step1.return.json, TD-TC-035077.step2.void-return.json<br>TC-035078 → TD-TC-035078.step1.return.json, TD-TC-035078.step2.void-return.json<br>TC-035079 → TD-TC-035079.step1.return.json, TD-TC-035079.step2.void-return.json, TD-TC-035079.step3.void-return.json<br>TC-035080 → TD-TC-035080.step1.return.json, TD-TC-035080.step2.void-return.json, TD-TC-035080.step3.totals.json<br>TC-035081 → TD-TC-035081.step1.return.json, TD-TC-035081.step2.totals.json<br>TC-035083 → TD-TC-035083.json<br>TC-035084 → TD-TC-035084.step1.return.json, TD-TC-035084.step2.void-return.json<br>TC-035085 → TD-TC-035085.step1.return.json, TD-TC-035085.step2.void-return.json<br>TC-035086 → TD-TC-035086.step1.return.json, TD-TC-035086.step2.void-return.json<br>TC-035087 → TD-TC-035087.step1.return.json, TD-TC-035087.step2.void-return.json, TD-TC-035087.step3.void-return.json<br>TC-035088 → TD-TC-035088.step1.return.json, TD-TC-035088.step2.void-return.json, TD-TC-035088.step3.totals.json<br>TC-035089 → TD-TC-035089.step1.return.json, TD-TC-035089.step2.totals.json<br>TC-035091 → TD-TC-035091.json<br>TC-035092 → TD-TC-035092.step1.balance-inquiry.json, TD-TC-035092.step2.totals.json<br>TC-035093 → TD-TC-035093.json<br>TC-035095 → TD-TC-035095.json<br>TC-035096 → TD-TC-035096.step1.balance-inquiry.json, TD-TC-035096.step2.totals.json<br>TC-035097 → TD-TC-035097.json<br>TC-035099 → TD-TC-035099.json<br>TC-035100 → TD-TC-035100.step1.balance-inquiry.json, TD-TC-035100.step2.totals.json<br>TC-035102 → TD-TC-035102.json<br>TC-035103 → TD-TC-035103.step1.balance-inquiry.json, TD-TC-035103.step2.totals.json<br>TC-035105 → TD-TC-035105.json<br>TC-035106 → TD-TC-035106.step1.balance-inquiry.json, TD-TC-035106.step2.totals.json<br>TC-035108 → TD-TC-035108.json<br>TC-035109 → TD-TC-035109.step1.balance-inquiry.json, TD-TC-035109.step2.totals.json<br>TC-035111 → TD-TC-035111.json<br>TC-035112 → TD-TC-035112.step1.balance-inquiry.json, TD-TC-035112.step2.totals.json<br>TC-035114 → TD-TC-035114.json<br>TC-035115 → TD-TC-035115.step1.balance-inquiry.json, TD-TC-035115.step2.totals.json<br>TC-035125 → TD-TC-035125.step1.purchase.json, TD-TC-035125.step2.reversal.json, TD-TC-035125.step3.reversal.json<br>TC-035128 → TD-TC-035128.step1.purchase.json, TD-TC-035128.step2.reversal.json, TD-TC-035128.step3.reversal.json<br>TC-035131 → TD-TC-035131.step1.purchase.json, TD-TC-035131.step2.reversal.json, TD-TC-035131.step3.reversal.json<br>TC-035133 → TD-TC-035133.step1.purchase.json, TD-TC-035133.step2.reversal.json, TD-TC-035133.step3.reversal.json<br>TC-035135 → TD-TC-035135.step1.purchase.json, TD-TC-035135.step2.reversal.json, TD-TC-035135.step3.reversal.json<br>TC-035137 → TD-TC-035137.step1.purchase.json, TD-TC-035137.step2.reversal.json, TD-TC-035137.step3.reversal.json<br>TC-035139 → TD-TC-035139.step1.purchase.json, TD-TC-035139.step2.reversal.json, TD-TC-035139.step3.reversal.json<br>TC-035140 → TD-TC-035140.json<br>TC-035141 → TD-TC-035141.json<br>TC-035142 → TD-TC-035142.json<br>TC-035143 → TD-TC-035143.json<br>TC-035144 → TD-TC-035144.json<br>TC-035145 → TD-TC-035145.json<br>TC-035146 → TD-TC-035146.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-034857.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034766** (BR57_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-034766.step1.purchase.json`, `TD-TC-034766.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-034766.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5565674547948974`**<br>• **Card Discretionary Block Data** = **`32052015691471531810`**<br>• **Encrypted PIN Block Data** = **`3CBA9A682764FA44206ED8D7E71CA3AE3075`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347661`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-034766.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5565674547948974`**<br>• **Card Discretionary Block Data** = **`3205`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347661`**<br>• **Approval Number** = **`O8L2S5`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-034747 → TD-TC-034747.json<br>TC-034753 → TD-TC-034753.json<br>TC-034754 → TD-TC-034754.json<br>TC-034762 → TD-TC-034762.json<br>TC-034784 → TD-TC-034784.json<br>TC-034790 → TD-TC-034790.json<br>TC-034791 → TD-TC-034791.json<br>TC-034799 → TD-TC-034799.json<br>TC-034820 → TD-TC-034820.json<br>TC-034827 → TD-TC-034827.json<br>TC-034835 → TD-TC-034835.json<br>TC-034859 → TD-TC-034859.json<br>TC-034866 → TD-TC-034866.json<br>TC-034874 → TD-TC-034874.json<br>TC-034892 → TD-TC-034892.json<br>TC-034899 → TD-TC-034899.json<br>TC-034907 → TD-TC-034907.json<br>TC-034925 → TD-TC-034925.json<br>TC-034932 → TD-TC-034932.json<br>TC-034940 → TD-TC-034940.json<br>TC-034958 → TD-TC-034958.json<br>TC-034965 → TD-TC-034965.json<br>TC-034973 → TD-TC-034973.json<br>TC-034991 → TD-TC-034991.json<br>TC-034998 → TD-TC-034998.json<br>TC-035006 → TD-TC-035006.json<br>TC-035154 → TD-TC-035154.json<br>TC-035156 → TD-TC-035156.json<br>TC-035157 → TD-TC-035157.json<br>TC-035158 → TD-TC-035158.json<br>TC-035159 → TD-TC-035159.json<br>TC-035160 → TD-TC-035160.json<br>TC-035163 → TD-TC-035163.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034747** (BR57_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-034747.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560851509802820`**<br>• **Card Discretionary Block Data** = **`32052015195894249610`**<br>• **Encrypted PIN Block Data** = **`C43529A9F70F3F2488C2F33776C5457A9C2D`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`347471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-035165 → TD-TC-035165.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035165** (BR57_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-035165.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560867602512264`**<br>• **Card Discretionary Block Data** = **`28102012912031938010`**<br>• **Encrypted PIN Block Data** = **`CAB0F11986B628E0B7B50E2D18C3EF8B2096`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`351651`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/walmart_mdex_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `dbd8c2a7`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `a3b21788`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`(run level)`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `0041e65a`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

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

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `813fd15b`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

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

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `b58cb55c`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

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

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `863c43f0`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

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

**Rule check of Response → Additional Information table (Appendix K).**<br><br>Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)).<br><br>**Action:** response content per rule<br><br>**Recorded review:** `3ae2443f`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response → Additional Information table (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `request: I-049 = 021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-034958/60/61: the rule is about data RETURNED in the response, which cannot be certified from the request (I-049 = 021C (sub-table 02 only)). ⚠️<br><br>**Step 4: Action.** response content per rule

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-034857`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-034857 record (Cancellation, support to confirm): response_code INFER, value null, acceptable_values 0/2 and an open SME question on EBT support - several codes without a stated host setup (precedent C-04).<br><br>**Action:** one Response Code<br><br>**Recorded review:** `ee717073`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034857** (BR57_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-034857.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `INFER, value null, acceptable 0/2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-034857 record (Cancellation, support to confirm): response_code INFER, value null, acceptable_values 0/2 and an open SME question on EBT support - several codes without a stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-034958`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-034958.json: COF purchase (Table 005 = 101, Table 032 08001C) sends expiry 1129; ATL105 does not state the expiry format for stored credentials (precedent S-xx).<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `c4c2892a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034958** (BR57_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034958.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1129` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-034958.json: COF purchase (Table 005 = 101, Table 032 08001C) sends expiry 1129; ATL105 does not state the expiry format for stored credentials (precedent S-xx). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-035030`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-035030 steps 1-2: EMV Merchandise Return then totals; CODE-RULE-052 gives a return -amount so the net is negative, but ATL105 defines no sign for totals amounts (precedent S-xx).<br><br>**Action:** sign of negative net totals<br><br>**Recorded review:** `b404a5b8`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035030** (BR57_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-035030.step1.return.json`, `TD-TC-035030.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `EF count 00001, amount 00000000 after Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-035030 steps 1-2: EMV Merchandise Return then totals; CODE-RULE-052 gives a return -amount so the net is negative, but ATL105 defines no sign for totals amounts (precedent S-xx). ⚠️<br><br>**Step 4: Action.** sign of negative net totals

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-034761 → TD-TC-034761.step1.purchase.json, TD-TC-034761.step2.timeout-reversal.json<br>TC-034796 → TD-TC-034796.step1.purchase.json, TD-TC-034796.step2.reversal.json<br>TC-034798 → TD-TC-034798.step1.purchase.json, TD-TC-034798.step2.timeout-reversal.json<br>TC-034832 → TD-TC-034832.step1.purchase.json, TD-TC-034832.step2.reversal.json<br>TC-034834 → TD-TC-034834.step1.purchase.json, TD-TC-034834.step2.timeout-reversal.json<br>TC-034871 → TD-TC-034871.step1.purchase.json, TD-TC-034871.step2.reversal.json<br>TC-034873 → TD-TC-034873.step1.purchase.json, TD-TC-034873.step2.timeout-reversal.json<br>TC-034904 → TD-TC-034904.step1.purchase.json, TD-TC-034904.step2.reversal.json<br>TC-034906 → TD-TC-034906.step1.purchase.json, TD-TC-034906.step2.timeout-reversal.json<br>TC-034937 → TD-TC-034937.step1.purchase.json, TD-TC-034937.step2.reversal.json<br>TC-034939 → TD-TC-034939.step1.purchase.json, TD-TC-034939.step2.timeout-reversal.json<br>TC-034970 → TD-TC-034970.step1.purchase.json, TD-TC-034970.step2.reversal.json<br>TC-034972 → TD-TC-034972.step1.purchase.json, TD-TC-034972.step2.timeout-reversal.json<br>TC-035003 → TD-TC-035003.step1.purchase.json, TD-TC-035003.step2.reversal.json<br>TC-035005 → TD-TC-035005.step1.purchase.json, TD-TC-035005.step2.timeout-reversal.json<br>TC-035026 → TD-TC-035026.step1.return.json, TD-TC-035026.step2.void-return.json<br>TC-035035 → TD-TC-035035.step1.return.json, TD-TC-035035.step2.void-return.json<br>TC-035045 → TD-TC-035045.step1.return.json, TD-TC-035045.step2.void-return.json<br>TC-035053 → TD-TC-035053.step1.return.json, TD-TC-035053.step2.void-return.json<br>TC-035061 → TD-TC-035061.step1.return.json, TD-TC-035061.step2.void-return.json<br>TC-035069 → TD-TC-035069.step1.return.json, TD-TC-035069.step2.void-return.json<br>TC-035077 → TD-TC-035077.step1.return.json, TD-TC-035077.step2.void-return.json<br>TC-035085 → TD-TC-035085.step1.return.json, TD-TC-035085.step2.void-return.json<br>TC-035157 → TD-TC-035157.json<br>TC-035164 → TD-TC-035164.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034761** (BR57_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-034761.step1.purchase.json`, `TD-TC-034761.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-034761.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-034758`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-034758 steps 1-2: Prompt Codes 0073/8073 use card type 073 'EBT food stamps EBT' from Appendix E-2b (compendium p.274); the validator expects 020 Credit, which does not apply to an EBT card.<br><br>**Conclusion:** valid: Txn Type 0/8 + card type 073<br><br>**Recorded review:** `76a2028f`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034758** (BR57_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-034758.step1.purchase.json`, `TD-TC-034758.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0073 / 8073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-034758 steps 1-2: Prompt Codes 0073/8073 use card type 073 'EBT food stamps EBT' from Appendix E-2b (compendium p.274); the validator expects 020 Credit, which does not apply to an EBT card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** valid: Txn Type 0/8 + card type 073

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-034856`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-034856 (Txn Type C, card 073). The validator cites the credit list (10.1.2); ATL105 2026-3 PDF p.112 EBT supported list (Food Stamp/Cash Benefit purchase, reversal (void), return, balance inquiry, voucher ...) has no Mail/Phone Reversal, so the premise is grounded in ATL105.<br><br>**Conclusion:** premise supported by the EBT list<br><br>**Recorded review:** `101b34d4`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034856** (BR57_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Walmart MDEX EBT card (transaction not supported) → declined<br>**File:** `TD-TC-034856.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective / Prompt Code C073`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal on EBT 'not supported'` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-034856 (Txn Type C, card 073). The validator cites the credit list (10.1.2); ATL105 2026-3 PDF p.112 EBT supported list (Food Stamp/Cash Benefit purchase, reversal (void), return, balance inquiry, voucher ...) has no Mail/Phone Reversal, so the premise is grounded in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise supported by the EBT list

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-034746`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-034746.json: Prompt Code 0073 combines Transaction Type 0 with card type 073 'EBT food stamps EBT' from Appendix E-2b (compendium p.274); the 'not 020 Credit' reason does not apply to this card.<br><br>**Conclusion:** valid: Txn Type 0 + card type 073<br><br>**Recorded review:** `dd74ae5f`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034746** (BR57_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-034746.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-034746.json: Prompt Code 0073 combines Transaction Type 0 with card type 073 'EBT food stamps EBT' from Appendix E-2b (compendium p.274); the 'not 020 Credit' reason does not apply to this card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** valid: Txn Type 0 + card type 073

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-034759`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-034759 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br><br>**Conclusion:** second terminal of the merchant<br><br>**Recorded review:** `89f70e6d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/walmart_mdex_ebt/Walmart_MDEX_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-034759** (BR57_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-034759.step1.purchase.json`, `TD-TC-034759.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-034759 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second terminal of the merchant

</td>
</tr>
</tbody>
</table>
