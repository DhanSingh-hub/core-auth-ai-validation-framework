# Run Set 30-11-2026: Defect Sheet (FleetCor Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/fleetcor_fleet/test_cases/test_cases.jsonl>) (329 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/fleetcor_fleet/test_data>) (521 files)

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

**Main:** `atl105-full-generated-d3ff026b5f`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `fleetcor_fleet:main:20261130-222313-d8697b` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 327

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [FleetCor_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md>) · easy-read: [FleetCor_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md>)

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

21-22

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (7 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-20

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

21-22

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

Generated from the finalized batch(es) `fleetcor_fleet@20261130-222313-d8697b`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**44 TCs** (Main)<br>TC-020810 → TD-TC-020810.step1.purchase.json, TD-TC-020810.step2.reversal.json<br>TC-020811 → TD-TC-020811.step1.purchase.json, TD-TC-020811.step2.reversal.json<br>TC-020812 → TD-TC-020812.step1.purchase.json, TD-TC-020812.step2.timeout-reversal.json<br>TC-020813 → TD-TC-020813.step1.purchase.json, TD-TC-020813.step2.timeout-reversal.json<br>TC-020819 → TD-TC-020819.step1.purchase.json, TD-TC-020819.step2.reversal.json<br>TC-020820 → TD-TC-020820.step1.purchase.json, TD-TC-020820.step2.timeout-reversal.json<br>TC-020821 → TD-TC-020821.step1.purchase.json, TD-TC-020821.step2.timeout-reversal.json, TD-TC-020821.step3.timeout-reversal.json<br>TC-020822 → TD-TC-020822.step1.purchase.json, TD-TC-020822.step2.timeout-reversal.json<br>TC-020823 → TD-TC-020823.step1.purchase.json, TD-TC-020823.step2.timeout-reversal.json<br>TC-020824 → TD-TC-020824.step1.purchase.json, TD-TC-020824.step2.timeout-reversal.json<br>TC-020825 → TD-TC-020825.step1.purchase.json, TD-TC-020825.step2.timeout-reversal.json, TD-TC-020825.step3.timeout-reversal.json, TD-TC-020825.step4.timeout-reversal.json<br>TC-020826 → TD-TC-020826.step1.purchase.json, TD-TC-020826.step2.reversal.json, TD-TC-020826.step3.totals.json<br>TC-020843 → TD-TC-020843.step1.purchase.json, TD-TC-020843.step2.reversal.json<br>TC-020844 → TD-TC-020844.step1.purchase.json, TD-TC-020844.step2.reversal.json<br>TC-020845 → TD-TC-020845.step1.purchase.json, TD-TC-020845.step2.timeout-reversal.json<br>TC-020846 → TD-TC-020846.step1.purchase.json, TD-TC-020846.step2.timeout-reversal.json<br>TC-020852 → TD-TC-020852.step1.purchase.json, TD-TC-020852.step2.reversal.json<br>TC-020853 → TD-TC-020853.step1.purchase.json, TD-TC-020853.step2.timeout-reversal.json<br>TC-020854 → TD-TC-020854.step1.purchase.json, TD-TC-020854.step2.timeout-reversal.json, TD-TC-020854.step3.timeout-reversal.json<br>TC-020855 → TD-TC-020855.step1.purchase.json, TD-TC-020855.step2.timeout-reversal.json<br>TC-020856 → TD-TC-020856.step1.purchase.json, TD-TC-020856.step2.timeout-reversal.json<br>TC-020857 → TD-TC-020857.step1.purchase.json, TD-TC-020857.step2.timeout-reversal.json<br>TC-020858 → TD-TC-020858.step1.purchase.json, TD-TC-020858.step2.timeout-reversal.json, TD-TC-020858.step3.timeout-reversal.json, TD-TC-020858.step4.timeout-reversal.json<br>TC-020859 → TD-TC-020859.step1.purchase.json, TD-TC-020859.step2.reversal.json, TD-TC-020859.step3.totals.json<br>TC-020876 → TD-TC-020876.step1.purchase.json, TD-TC-020876.step2.reversal.json<br>TC-020877 → TD-TC-020877.step1.purchase.json, TD-TC-020877.step2.reversal.json<br>TC-020878 → TD-TC-020878.step1.purchase.json, TD-TC-020878.step2.timeout-reversal.json<br>TC-020879 → TD-TC-020879.step1.purchase.json, TD-TC-020879.step2.timeout-reversal.json<br>TC-020883 → TD-TC-020883.step1.purchase.json, TD-TC-020883.step2.reversal.json<br>TC-020884 → TD-TC-020884.step1.purchase.json, TD-TC-020884.step2.timeout-reversal.json<br>TC-020885 → TD-TC-020885.step1.purchase.json, TD-TC-020885.step2.timeout-reversal.json, TD-TC-020885.step3.timeout-reversal.json<br>TC-020886 → TD-TC-020886.step1.purchase.json, TD-TC-020886.step2.timeout-reversal.json<br>TC-020887 → TD-TC-020887.step1.purchase.json, TD-TC-020887.step2.timeout-reversal.json<br>TC-020888 → TD-TC-020888.step1.purchase.json, TD-TC-020888.step2.timeout-reversal.json<br>TC-020889 → TD-TC-020889.step1.purchase.json, TD-TC-020889.step2.timeout-reversal.json, TD-TC-020889.step3.timeout-reversal.json, TD-TC-020889.step4.timeout-reversal.json<br>TC-020890 → TD-TC-020890.step1.purchase.json, TD-TC-020890.step2.reversal.json, TD-TC-020890.step3.totals.json<br>TC-020961 → TD-TC-020961.step1.auth-only.json, TD-TC-020961.step2.completion.json, TD-TC-020961.step3.reversal.json<br>TC-020962 → TD-TC-020962.step1.auth-only.json, TD-TC-020962.step2.completion.json, TD-TC-020962.step3.timeout-reversal.json<br>TC-020974 → TD-TC-020974.step1.auth-only.json, TD-TC-020974.step2.completion.json, TD-TC-020974.step3.reversal.json<br>TC-020975 → TD-TC-020975.step1.auth-only.json, TD-TC-020975.step2.completion.json, TD-TC-020975.step3.timeout-reversal.json<br>TC-020987 → TD-TC-020987.step1.auth-only.json, TD-TC-020987.step2.completion.json, TD-TC-020987.step3.reversal.json<br>TC-020988 → TD-TC-020988.step1.auth-only.json, TD-TC-020988.step2.completion.json, TD-TC-020988.step3.timeout-reversal.json<br>TC-021021 → TD-TC-021021.step1.purchase.json, TD-TC-021021.step2.reversal.json, TD-TC-021021.step3.reversal.json<br>TC-021024 → TD-TC-021024.step1.purchase.json, TD-TC-021024.step2.reversal.json, TD-TC-021024.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1128' (November 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2811'; the file repeats '1128', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2811 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020810** (BR22_TS3_TC13)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020810.step1.purchase.json`, `TD-TC-020810.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020810.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567570772078925`**<br>• **Card Discretionary Block Data** = **`1128`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`208101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020810.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5567570772078925`**<br>• **Card Discretionary Block Data** = **`1128`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`UCSERO`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1128' (November 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2811'; the file repeats '1128', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `1128` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2811` - the expiry as YYMM (the original's MMYY `1128` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2811 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-020810.step2.reversal.json line 15](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-020810.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-020939 → TD-TC-020939.step1.auth-only.json, TD-TC-020939.step2.completion.json, TD-TC-020939.step3.totals.json<br>TC-020940 → TD-TC-020940.step1.auth-only.json, TD-TC-020940.step2.totals.json<br>TC-020952 → TD-TC-020952.step1.auth-only.json, TD-TC-020952.step2.completion.json, TD-TC-020952.step3.totals.json<br>TC-020953 → TD-TC-020953.step1.auth-only.json, TD-TC-020953.step2.totals.json<br>TC-020965 → TD-TC-020965.step1.auth-only.json, TD-TC-020965.step2.completion.json, TD-TC-020965.step3.totals.json<br>TC-020966 → TD-TC-020966.step1.auth-only.json, TD-TC-020966.step2.totals.json<br>TC-020978 → TD-TC-020978.step1.auth-only.json, TD-TC-020978.step2.completion.json, TD-TC-020978.step3.totals.json<br>TC-020979 → TD-TC-020979.step1.auth-only.json, TD-TC-020979.step2.totals.json<br>TC-020991 → TD-TC-020991.step1.auth-only.json, TD-TC-020991.step2.completion.json, TD-TC-020991.step3.totals.json<br>TC-020992 → TD-TC-020992.step1.auth-only.json, TD-TC-020992.step2.totals.json<br>TC-021003 → TD-TC-021003.step1.auth-only.json, TD-TC-021003.step2.completion.json, TD-TC-021003.step3.totals.json<br>TC-021004 → TD-TC-021004.step1.auth-only.json, TD-TC-021004.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** AO step excluded; completion purchase +1/+1500: count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020939** (BR22_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-020939.step1.auth-only.json`, `TD-TC-020939.step2.completion.json`, `TD-TC-020939.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020939.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5569003256689619`**<br>• **Card Discretionary Block Data** = **`28031015505103144012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`209391`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020939.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569003256689619`**<br>• **Card Discretionary Block Data** = **`2803`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`209391`**<br>• **Approval Number** = **`WSBL2D`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-020939.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`JVZ06E7V`**<br>• **Software Version** = **`UNO8IISR`**<br>• **Firmware Version** = **`ESS6J7PL`**<br>• **Sequence Number** = **`209392`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** AO step excluded; completion purchase +1/+1500: count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-020939.step3.totals.json line 5](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-020939.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**93 TCs** (Main)<br>TC-020737 → TD-TC-020737.step1.purchase.json, TD-TC-020737.step2.reversal.json<br>TC-020738 → TD-TC-020738.step1.purchase.json, TD-TC-020738.step2.timeout-reversal.json<br>TC-020739 → TD-TC-020739.step1.purchase.json, TD-TC-020739.step2.timeout-reversal.json<br>TC-020747 → TD-TC-020747.step1.purchase.json, TD-TC-020747.step2.timeout-reversal.json, TD-TC-020747.step3.timeout-reversal.json<br>TC-020748 → TD-TC-020748.step1.purchase.json, TD-TC-020748.step2.timeout-reversal.json<br>TC-020760 → TD-TC-020760.json<br>TC-020761 → TD-TC-020761.json<br>TC-020763 → TD-TC-020763.json<br>TC-020777 → TD-TC-020777.step1.purchase.json, TD-TC-020777.step2.reversal.json<br>TC-020778 → TD-TC-020778.step1.purchase.json, TD-TC-020778.step2.reversal.json<br>TC-020779 → TD-TC-020779.step1.purchase.json, TD-TC-020779.step2.timeout-reversal.json<br>TC-020780 → TD-TC-020780.step1.purchase.json, TD-TC-020780.step2.timeout-reversal.json<br>TC-020788 → TD-TC-020788.step1.purchase.json, TD-TC-020788.step2.timeout-reversal.json, TD-TC-020788.step3.timeout-reversal.json<br>TC-020789 → TD-TC-020789.step1.purchase.json, TD-TC-020789.step2.timeout-reversal.json<br>TC-020810 → TD-TC-020810.step1.purchase.json, TD-TC-020810.step2.reversal.json<br>TC-020811 → TD-TC-020811.step1.purchase.json, TD-TC-020811.step2.reversal.json<br>TC-020812 → TD-TC-020812.step1.purchase.json, TD-TC-020812.step2.timeout-reversal.json<br>TC-020813 → TD-TC-020813.step1.purchase.json, TD-TC-020813.step2.timeout-reversal.json<br>TC-020821 → TD-TC-020821.step1.purchase.json, TD-TC-020821.step2.timeout-reversal.json, TD-TC-020821.step3.timeout-reversal.json<br>TC-020822 → TD-TC-020822.step1.purchase.json, TD-TC-020822.step2.timeout-reversal.json<br>TC-020843 → TD-TC-020843.step1.purchase.json, TD-TC-020843.step2.reversal.json<br>TC-020844 → TD-TC-020844.step1.purchase.json, TD-TC-020844.step2.reversal.json<br>TC-020845 → TD-TC-020845.step1.purchase.json, TD-TC-020845.step2.timeout-reversal.json<br>TC-020846 → TD-TC-020846.step1.purchase.json, TD-TC-020846.step2.timeout-reversal.json<br>TC-020854 → TD-TC-020854.step1.purchase.json, TD-TC-020854.step2.timeout-reversal.json, TD-TC-020854.step3.timeout-reversal.json<br>TC-020855 → TD-TC-020855.step1.purchase.json, TD-TC-020855.step2.timeout-reversal.json<br>TC-020876 → TD-TC-020876.step1.purchase.json, TD-TC-020876.step2.reversal.json<br>TC-020877 → TD-TC-020877.step1.purchase.json, TD-TC-020877.step2.reversal.json<br>TC-020878 → TD-TC-020878.step1.purchase.json, TD-TC-020878.step2.timeout-reversal.json<br>TC-020879 → TD-TC-020879.step1.purchase.json, TD-TC-020879.step2.timeout-reversal.json<br>TC-020885 → TD-TC-020885.step1.purchase.json, TD-TC-020885.step2.timeout-reversal.json, TD-TC-020885.step3.timeout-reversal.json<br>TC-020886 → TD-TC-020886.step1.purchase.json, TD-TC-020886.step2.timeout-reversal.json<br>TC-020909 → TD-TC-020909.step1.purchase.json, TD-TC-020909.step2.reversal.json<br>TC-020910 → TD-TC-020910.step1.purchase.json, TD-TC-020910.step2.reversal.json<br>TC-020911 → TD-TC-020911.step1.purchase.json, TD-TC-020911.step2.timeout-reversal.json<br>TC-020912 → TD-TC-020912.step1.purchase.json, TD-TC-020912.step2.timeout-reversal.json<br>TC-020920 → TD-TC-020920.step1.purchase.json, TD-TC-020920.step2.timeout-reversal.json, TD-TC-020920.step3.timeout-reversal.json<br>TC-020921 → TD-TC-020921.step1.purchase.json, TD-TC-020921.step2.timeout-reversal.json<br>TC-020932 → TD-TC-020932.step1.auth-only.json, TD-TC-020932.step2.completion.json<br>TC-020933 → TD-TC-020933.step1.auth-only.json, TD-TC-020933.step2.completion.json<br>TC-020942 → TD-TC-020942.step1.auth-only.json, TD-TC-020942.step2.completion.json<br>TC-020943 → TD-TC-020943.json<br>TC-020945 → TD-TC-020945.step1.auth-only.json, TD-TC-020945.step2.completion.json<br>TC-020946 → TD-TC-020946.step1.auth-only.json, TD-TC-020946.step2.completion.json<br>TC-020955 → TD-TC-020955.step1.auth-only.json, TD-TC-020955.step2.completion.json<br>TC-020956 → TD-TC-020956.json<br>TC-020958 → TD-TC-020958.step1.auth-only.json, TD-TC-020958.step2.completion.json<br>TC-020959 → TD-TC-020959.step1.auth-only.json, TD-TC-020959.step2.completion.json<br>TC-020968 → TD-TC-020968.step1.auth-only.json, TD-TC-020968.step2.completion.json<br>TC-020969 → TD-TC-020969.json<br>TC-020971 → TD-TC-020971.step1.auth-only.json, TD-TC-020971.step2.completion.json<br>TC-020972 → TD-TC-020972.step1.auth-only.json, TD-TC-020972.step2.completion.json<br>TC-020981 → TD-TC-020981.step1.auth-only.json, TD-TC-020981.step2.completion.json<br>TC-020982 → TD-TC-020982.json<br>TC-020984 → TD-TC-020984.step1.auth-only.json, TD-TC-020984.step2.completion.json<br>TC-020985 → TD-TC-020985.step1.auth-only.json, TD-TC-020985.step2.completion.json<br>TC-020993 → TD-TC-020993.step1.auth-only.json, TD-TC-020993.step2.completion.json<br>TC-020994 → TD-TC-020994.json<br>TC-020996 → TD-TC-020996.step1.auth-only.json, TD-TC-020996.step2.completion.json<br>TC-020997 → TD-TC-020997.step1.auth-only.json, TD-TC-020997.step2.completion.json<br>TC-021006 → TD-TC-021006.step1.auth-only.json, TD-TC-021006.step2.completion.json<br>TC-021007 → TD-TC-021007.json<br>TC-021015 → TD-TC-021015.step1.purchase.json, TD-TC-021015.step2.reversal.json, TD-TC-021015.step3.reversal.json<br>TC-021016 → TD-TC-021016.json<br>TC-021018 → TD-TC-021018.step1.purchase.json, TD-TC-021018.step2.reversal.json, TD-TC-021018.step3.reversal.json<br>TC-021019 → TD-TC-021019.json<br>TC-021021 → TD-TC-021021.step1.purchase.json, TD-TC-021021.step2.reversal.json, TD-TC-021021.step3.reversal.json<br>TC-021022 → TD-TC-021022.json<br>TC-021024 → TD-TC-021024.step1.purchase.json, TD-TC-021024.step2.reversal.json, TD-TC-021024.step3.reversal.json<br>TC-021025 → TD-TC-021025.json<br>TC-021027 → TD-TC-021027.step1.purchase.json, TD-TC-021027.step2.reversal.json, TD-TC-021027.step3.reversal.json<br>TC-021028 → TD-TC-021028.json<br>TC-021031 → TD-TC-021031.json<br>TC-021034 → TD-TC-021034.json<br>TC-021037 → TD-TC-021037.json<br>TC-021040 → TD-TC-021040.json<br>TC-021043 → TD-TC-021043.json<br>TC-021045 → TD-TC-021045.json<br>TC-021046 → TD-TC-021046.json<br>TC-021047 → TD-TC-021047.json<br>TC-021048 → TD-TC-021048.json<br>TC-021049 → TD-TC-021049.json<br>TC-021050 → TD-TC-021050.json<br>TC-021051 → TD-TC-021051.json<br>TC-021052 → TD-TC-021052.json<br>TC-021053 → TD-TC-021053.json<br>TC-021054 → TD-TC-021054.json<br>TC-021055 → TD-TC-021055.json<br>TC-021056 → TD-TC-021056.json<br>TC-021057 → TD-TC-021057.json<br>TC-021061 → TD-TC-021061.json<br>TC-021062 → TD-TC-021062.json<br>TC-021063 → TD-TC-021063.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-020736.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020737** (BR22_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-020737.step1.purchase.json`, `TD-TC-020737.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020737.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5533744076601887`**<br>• **Card Discretionary Block Data** = **`29031019183595434512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207371`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020737.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5533744076601887`**<br>• **Card Discretionary Block Data** = **`2903`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207371`**<br>• **Approval Number** = **`GB3P5Z`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-020737.step1.purchase.json line 10](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-020737.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-020876 → TD-TC-020876.step1.purchase.json, TD-TC-020876.step2.reversal.json<br>TC-020877 → TD-TC-020877.step1.purchase.json, TD-TC-020877.step2.reversal.json<br>TC-020878 → TD-TC-020878.step1.purchase.json, TD-TC-020878.step2.timeout-reversal.json<br>TC-020879 → TD-TC-020879.step1.purchase.json, TD-TC-020879.step2.timeout-reversal.json<br>TC-020885 → TD-TC-020885.step1.purchase.json, TD-TC-020885.step2.timeout-reversal.json, TD-TC-020885.step3.timeout-reversal.json<br>TC-020886 → TD-TC-020886.step1.purchase.json, TD-TC-020886.step2.timeout-reversal.json<br>TC-020984 → TD-TC-020984.step1.auth-only.json, TD-TC-020984.step2.completion.json<br>TC-020985 → TD-TC-020985.step1.auth-only.json, TD-TC-020985.step2.completion.json<br>TC-020993 → TD-TC-020993.step1.auth-only.json, TD-TC-020993.step2.completion.json<br>TC-020994 → TD-TC-020994.json<br>TC-021051 → TD-TC-021051.json<br>TC-021062 → TD-TC-021062.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020876** (BR22_TS5_TC13)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020876.step1.purchase.json`, `TD-TC-020876.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020876.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568457267970833`**<br>• **Card Discretionary Block Data** = **`1027`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`208761`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-020876.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5568457267970833`**<br>• **Card Discretionary Block Data** = **`1027`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`D1VKW8`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-020876.step1.purchase.json line 58](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-020876.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-021051 → TD-TC-021051.json<br>TC-021062 → TD-TC-021062.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021051** (BR22_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-021051.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560882447408024`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210511`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-021051.json line 58](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-021051.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-021063 → TD-TC-021063.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021063** (BR22_TS58_TC1)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Service Level one byte over its documented maximum length (1) → declined"*<br>**Goal:** Service Level one byte over its documented maximum length (1)<br>**File:** `TD-TC-021063.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5567775598965680`**<br>• **Card Discretionary Block Data** = **`27061015254748369012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210631`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `030`.**<br>• **Service Level** = **`AA`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-021063.json line 58](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-021063.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**232 TCs** (Main)<br>TC-020724 → TD-TC-020724.json<br>TC-020725 → TD-TC-020725.json<br>TC-020726 → TD-TC-020726.json<br>TC-020727 → TD-TC-020727.json<br>TC-020728 → TD-TC-020728.json<br>TC-020729 → TD-TC-020729.json<br>TC-020731 → TD-TC-020731.json<br>TC-020732 → TD-TC-020732.json<br>TC-020733 → TD-TC-020733.json<br>TC-020734 → TD-TC-020734.json<br>TC-020740 → TD-TC-020740.json<br>TC-020742 → TD-TC-020742.json<br>TC-020743 → TD-TC-020743.json<br>TC-020744 → TD-TC-020744.json<br>TC-020745 → TD-TC-020745.step1.purchase.json, TD-TC-020745.step2.reversal.json<br>TC-020746 → TD-TC-020746.step1.purchase.json, TD-TC-020746.step2.timeout-reversal.json<br>TC-020749 → TD-TC-020749.step1.purchase.json, TD-TC-020749.step2.timeout-reversal.json<br>TC-020750 → TD-TC-020750.step1.purchase.json, TD-TC-020750.step2.timeout-reversal.json<br>TC-020751 → TD-TC-020751.step1.purchase.json, TD-TC-020751.step2.timeout-reversal.json, TD-TC-020751.step3.timeout-reversal.json, TD-TC-020751.step4.timeout-reversal.json<br>TC-020752 → TD-TC-020752.step1.purchase.json, TD-TC-020752.step2.reversal.json, TD-TC-020752.step3.totals.json<br>TC-020753 → TD-TC-020753.step1.purchase.json, TD-TC-020753.step2.totals.json<br>TC-020754 → TD-TC-020754.json<br>TC-020755 → TD-TC-020755.json<br>TC-020757 → TD-TC-020757.json<br>TC-020758 → TD-TC-020758.json<br>TC-020759 → TD-TC-020759.json<br>TC-020762 → TD-TC-020762.json<br>TC-020764 → TD-TC-020764.json<br>TC-020765 → TD-TC-020765.json<br>TC-020766 → TD-TC-020766.json<br>TC-020767 → TD-TC-020767.json<br>TC-020768 → TD-TC-020768.json<br>TC-020769 → TD-TC-020769.json<br>TC-020770 → TD-TC-020770.json<br>TC-020772 → TD-TC-020772.json<br>TC-020773 → TD-TC-020773.json<br>TC-020774 → TD-TC-020774.json<br>TC-020775 → TD-TC-020775.json<br>TC-020781 → TD-TC-020781.json<br>TC-020783 → TD-TC-020783.json<br>TC-020784 → TD-TC-020784.json<br>TC-020785 → TD-TC-020785.json<br>TC-020786 → TD-TC-020786.step1.purchase.json, TD-TC-020786.step2.reversal.json<br>TC-020787 → TD-TC-020787.step1.purchase.json, TD-TC-020787.step2.timeout-reversal.json<br>TC-020790 → TD-TC-020790.step1.purchase.json, TD-TC-020790.step2.timeout-reversal.json<br>TC-020791 → TD-TC-020791.step1.purchase.json, TD-TC-020791.step2.timeout-reversal.json<br>TC-020792 → TD-TC-020792.step1.purchase.json, TD-TC-020792.step2.timeout-reversal.json, TD-TC-020792.step3.timeout-reversal.json, TD-TC-020792.step4.timeout-reversal.json<br>TC-020793 → TD-TC-020793.step1.purchase.json, TD-TC-020793.step2.reversal.json, TD-TC-020793.step3.totals.json<br>TC-020794 → TD-TC-020794.step1.purchase.json, TD-TC-020794.step2.totals.json<br>TC-020795 → TD-TC-020795.json<br>TC-020796 → TD-TC-020796.json<br>TC-020798 → TD-TC-020798.json<br>TC-020799 → TD-TC-020799.json<br>TC-020800 → TD-TC-020800.json<br>TC-020801 → TD-TC-020801.json<br>TC-020802 → TD-TC-020802.json<br>TC-020803 → TD-TC-020803.json<br>TC-020805 → TD-TC-020805.json<br>TC-020806 → TD-TC-020806.json<br>TC-020807 → TD-TC-020807.json<br>TC-020808 → TD-TC-020808.json<br>TC-020814 → TD-TC-020814.json<br>TC-020816 → TD-TC-020816.json<br>TC-020817 → TD-TC-020817.json<br>TC-020818 → TD-TC-020818.json<br>TC-020819 → TD-TC-020819.step1.purchase.json, TD-TC-020819.step2.reversal.json<br>TC-020820 → TD-TC-020820.step1.purchase.json, TD-TC-020820.step2.timeout-reversal.json<br>TC-020823 → TD-TC-020823.step1.purchase.json, TD-TC-020823.step2.timeout-reversal.json<br>TC-020824 → TD-TC-020824.step1.purchase.json, TD-TC-020824.step2.timeout-reversal.json<br>TC-020825 → TD-TC-020825.step1.purchase.json, TD-TC-020825.step2.timeout-reversal.json, TD-TC-020825.step3.timeout-reversal.json, TD-TC-020825.step4.timeout-reversal.json<br>TC-020826 → TD-TC-020826.step1.purchase.json, TD-TC-020826.step2.reversal.json, TD-TC-020826.step3.totals.json<br>TC-020827 → TD-TC-020827.step1.purchase.json, TD-TC-020827.step2.totals.json<br>TC-020828 → TD-TC-020828.json<br>TC-020829 → TD-TC-020829.json<br>TC-020831 → TD-TC-020831.json<br>TC-020832 → TD-TC-020832.json<br>TC-020833 → TD-TC-020833.json<br>TC-020834 → TD-TC-020834.json<br>TC-020835 → TD-TC-020835.json<br>TC-020836 → TD-TC-020836.json<br>TC-020838 → TD-TC-020838.json<br>TC-020839 → TD-TC-020839.json<br>TC-020840 → TD-TC-020840.json<br>TC-020841 → TD-TC-020841.json<br>TC-020847 → TD-TC-020847.json<br>TC-020849 → TD-TC-020849.json<br>TC-020850 → TD-TC-020850.json<br>TC-020851 → TD-TC-020851.json<br>TC-020852 → TD-TC-020852.step1.purchase.json, TD-TC-020852.step2.reversal.json<br>TC-020853 → TD-TC-020853.step1.purchase.json, TD-TC-020853.step2.timeout-reversal.json<br>TC-020856 → TD-TC-020856.step1.purchase.json, TD-TC-020856.step2.timeout-reversal.json<br>TC-020857 → TD-TC-020857.step1.purchase.json, TD-TC-020857.step2.timeout-reversal.json<br>TC-020858 → TD-TC-020858.step1.purchase.json, TD-TC-020858.step2.timeout-reversal.json, TD-TC-020858.step3.timeout-reversal.json, TD-TC-020858.step4.timeout-reversal.json<br>TC-020859 → TD-TC-020859.step1.purchase.json, TD-TC-020859.step2.reversal.json, TD-TC-020859.step3.totals.json<br>TC-020860 → TD-TC-020860.step1.purchase.json, TD-TC-020860.step2.totals.json<br>TC-020861 → TD-TC-020861.json<br>TC-020862 → TD-TC-020862.json<br>TC-020864 → TD-TC-020864.json<br>TC-020865 → TD-TC-020865.json<br>TC-020866 → TD-TC-020866.json<br>TC-020867 → TD-TC-020867.json<br>TC-020868 → TD-TC-020868.json<br>TC-020869 → TD-TC-020869.json<br>TC-020871 → TD-TC-020871.json<br>TC-020872 → TD-TC-020872.json<br>TC-020873 → TD-TC-020873.json<br>TC-020874 → TD-TC-020874.json<br>TC-020880 → TD-TC-020880.json<br>TC-020881 → TD-TC-020881.json<br>TC-020882 → TD-TC-020882.json<br>TC-020883 → TD-TC-020883.step1.purchase.json, TD-TC-020883.step2.reversal.json<br>TC-020884 → TD-TC-020884.step1.purchase.json, TD-TC-020884.step2.timeout-reversal.json<br>TC-020887 → TD-TC-020887.step1.purchase.json, TD-TC-020887.step2.timeout-reversal.json<br>TC-020888 → TD-TC-020888.step1.purchase.json, TD-TC-020888.step2.timeout-reversal.json<br>TC-020889 → TD-TC-020889.step1.purchase.json, TD-TC-020889.step2.timeout-reversal.json, TD-TC-020889.step3.timeout-reversal.json, TD-TC-020889.step4.timeout-reversal.json<br>TC-020890 → TD-TC-020890.step1.purchase.json, TD-TC-020890.step2.reversal.json, TD-TC-020890.step3.totals.json<br>TC-020891 → TD-TC-020891.step1.purchase.json, TD-TC-020891.step2.totals.json<br>TC-020892 → TD-TC-020892.json<br>TC-020893 → TD-TC-020893.json<br>TC-020896 → TD-TC-020896.json<br>TC-020897 → TD-TC-020897.json<br>TC-020898 → TD-TC-020898.json<br>TC-020899 → TD-TC-020899.json<br>TC-020900 → TD-TC-020900.json<br>TC-020901 → TD-TC-020901.json<br>TC-020902 → TD-TC-020902.json<br>TC-020904 → TD-TC-020904.json<br>TC-020905 → TD-TC-020905.json<br>TC-020906 → TD-TC-020906.json<br>TC-020907 → TD-TC-020907.json<br>TC-020913 → TD-TC-020913.json<br>TC-020915 → TD-TC-020915.json<br>TC-020916 → TD-TC-020916.json<br>TC-020917 → TD-TC-020917.json<br>TC-020918 → TD-TC-020918.step1.purchase.json, TD-TC-020918.step2.reversal.json<br>TC-020919 → TD-TC-020919.step1.purchase.json, TD-TC-020919.step2.timeout-reversal.json<br>TC-020922 → TD-TC-020922.step1.purchase.json, TD-TC-020922.step2.timeout-reversal.json<br>TC-020923 → TD-TC-020923.step1.purchase.json, TD-TC-020923.step2.timeout-reversal.json<br>TC-020924 → TD-TC-020924.step1.purchase.json, TD-TC-020924.step2.timeout-reversal.json, TD-TC-020924.step3.timeout-reversal.json, TD-TC-020924.step4.timeout-reversal.json<br>TC-020925 → TD-TC-020925.step1.purchase.json, TD-TC-020925.step2.reversal.json, TD-TC-020925.step3.totals.json<br>TC-020926 → TD-TC-020926.step1.purchase.json, TD-TC-020926.step2.totals.json<br>TC-020927 → TD-TC-020927.json<br>TC-020928 → TD-TC-020928.json<br>TC-020930 → TD-TC-020930.step1.auth-only.json, TD-TC-020930.step2.completion.json<br>TC-020931 → TD-TC-020931.json<br>TC-020934 → TD-TC-020934.step1.auth-only.json, TD-TC-020934.step2.completion.json<br>TC-020935 → TD-TC-020935.step1.auth-only.json, TD-TC-020935.step2.completion.json, TD-TC-020935.step3.reversal.json<br>TC-020936 → TD-TC-020936.step1.auth-only.json, TD-TC-020936.step2.completion.json, TD-TC-020936.step3.timeout-reversal.json<br>TC-020937 → TD-TC-020937.step1.auth-only.json, TD-TC-020937.step2.completion.json<br>TC-020938 → TD-TC-020938.step1.auth-only.json, TD-TC-020938.step2.completion.json<br>TC-020939 → TD-TC-020939.step1.auth-only.json, TD-TC-020939.step2.completion.json, TD-TC-020939.step3.totals.json<br>TC-020940 → TD-TC-020940.step1.auth-only.json, TD-TC-020940.step2.totals.json<br>TC-020944 → TD-TC-020944.json<br>TC-020947 → TD-TC-020947.step1.auth-only.json, TD-TC-020947.step2.completion.json<br>TC-020948 → TD-TC-020948.step1.auth-only.json, TD-TC-020948.step2.completion.json, TD-TC-020948.step3.reversal.json<br>TC-020949 → TD-TC-020949.step1.auth-only.json, TD-TC-020949.step2.completion.json, TD-TC-020949.step3.timeout-reversal.json<br>TC-020950 → TD-TC-020950.step1.auth-only.json, TD-TC-020950.step2.completion.json<br>TC-020951 → TD-TC-020951.step1.auth-only.json, TD-TC-020951.step2.completion.json<br>TC-020952 → TD-TC-020952.step1.auth-only.json, TD-TC-020952.step2.completion.json, TD-TC-020952.step3.totals.json<br>TC-020953 → TD-TC-020953.step1.auth-only.json, TD-TC-020953.step2.totals.json<br>TC-020957 → TD-TC-020957.json<br>TC-020960 → TD-TC-020960.step1.auth-only.json, TD-TC-020960.step2.completion.json<br>TC-020961 → TD-TC-020961.step1.auth-only.json, TD-TC-020961.step2.completion.json, TD-TC-020961.step3.reversal.json<br>TC-020962 → TD-TC-020962.step1.auth-only.json, TD-TC-020962.step2.completion.json, TD-TC-020962.step3.timeout-reversal.json<br>TC-020963 → TD-TC-020963.step1.auth-only.json, TD-TC-020963.step2.completion.json<br>TC-020964 → TD-TC-020964.step1.auth-only.json, TD-TC-020964.step2.completion.json<br>TC-020965 → TD-TC-020965.step1.auth-only.json, TD-TC-020965.step2.completion.json, TD-TC-020965.step3.totals.json<br>TC-020966 → TD-TC-020966.step1.auth-only.json, TD-TC-020966.step2.totals.json<br>TC-020970 → TD-TC-020970.json<br>TC-020973 → TD-TC-020973.step1.auth-only.json, TD-TC-020973.step2.completion.json<br>TC-020974 → TD-TC-020974.step1.auth-only.json, TD-TC-020974.step2.completion.json, TD-TC-020974.step3.reversal.json<br>TC-020975 → TD-TC-020975.step1.auth-only.json, TD-TC-020975.step2.completion.json, TD-TC-020975.step3.timeout-reversal.json<br>TC-020976 → TD-TC-020976.step1.auth-only.json, TD-TC-020976.step2.completion.json<br>TC-020977 → TD-TC-020977.step1.auth-only.json, TD-TC-020977.step2.completion.json<br>TC-020978 → TD-TC-020978.step1.auth-only.json, TD-TC-020978.step2.completion.json, TD-TC-020978.step3.totals.json<br>TC-020979 → TD-TC-020979.step1.auth-only.json, TD-TC-020979.step2.totals.json<br>TC-020983 → TD-TC-020983.json<br>TC-020986 → TD-TC-020986.step1.auth-only.json, TD-TC-020986.step2.completion.json<br>TC-020987 → TD-TC-020987.step1.auth-only.json, TD-TC-020987.step2.completion.json, TD-TC-020987.step3.reversal.json<br>TC-020988 → TD-TC-020988.step1.auth-only.json, TD-TC-020988.step2.completion.json, TD-TC-020988.step3.timeout-reversal.json<br>TC-020989 → TD-TC-020989.step1.auth-only.json, TD-TC-020989.step2.completion.json<br>TC-020990 → TD-TC-020990.step1.auth-only.json, TD-TC-020990.step2.completion.json<br>TC-020991 → TD-TC-020991.step1.auth-only.json, TD-TC-020991.step2.completion.json, TD-TC-020991.step3.totals.json<br>TC-020992 → TD-TC-020992.step1.auth-only.json, TD-TC-020992.step2.totals.json<br>TC-020995 → TD-TC-020995.json<br>TC-020998 → TD-TC-020998.step1.auth-only.json, TD-TC-020998.step2.completion.json<br>TC-020999 → TD-TC-020999.step1.auth-only.json, TD-TC-020999.step2.completion.json, TD-TC-020999.step3.reversal.json<br>TC-021000 → TD-TC-021000.step1.auth-only.json, TD-TC-021000.step2.completion.json, TD-TC-021000.step3.timeout-reversal.json<br>TC-021001 → TD-TC-021001.step1.auth-only.json, TD-TC-021001.step2.completion.json<br>TC-021002 → TD-TC-021002.step1.auth-only.json, TD-TC-021002.step2.completion.json<br>TC-021003 → TD-TC-021003.step1.auth-only.json, TD-TC-021003.step2.completion.json, TD-TC-021003.step3.totals.json<br>TC-021004 → TD-TC-021004.step1.auth-only.json, TD-TC-021004.step2.totals.json<br>TC-021008 → TD-TC-021008.json<br>TC-021009 → TD-TC-021009.json<br>TC-021010 → TD-TC-021010.json<br>TC-021011 → TD-TC-021011.json<br>TC-021012 → TD-TC-021012.json<br>TC-021013 → TD-TC-021013.json<br>TC-021017 → TD-TC-021017.json<br>TC-021020 → TD-TC-021020.json<br>TC-021023 → TD-TC-021023.json<br>TC-021026 → TD-TC-021026.json<br>TC-021029 → TD-TC-021029.json<br>TC-021030 → TD-TC-021030.json<br>TC-021032 → TD-TC-021032.json<br>TC-021033 → TD-TC-021033.json<br>TC-021035 → TD-TC-021035.json<br>TC-021036 → TD-TC-021036.json<br>TC-021038 → TD-TC-021038.json<br>TC-021039 → TD-TC-021039.json<br>TC-021041 → TD-TC-021041.json<br>TC-021042 → TD-TC-021042.json<br>TC-021064 → TD-TC-021064.json<br>TC-021065 → TD-TC-021065.json<br>TC-021066 → TD-TC-021066.json<br>TC-021067 → TD-TC-021067.json<br>TC-021068 → TD-TC-021068.json<br>TC-021069 → TD-TC-021069.json<br>TC-021070 → TD-TC-021070.json<br>TC-021071 → TD-TC-021071.json<br>TC-021072 → TD-TC-021072.json<br>TC-021073 → TD-TC-021073.json<br>TC-021074 → TD-TC-021074.json<br>TC-021075 → TD-TC-021075.json<br>TC-021076 → TD-TC-021076.json<br>TC-021077 → TD-TC-021077.json<br>TC-021078 → TD-TC-021078.json<br>TC-021079 → TD-TC-021079.json<br>TC-021080 → TD-TC-021080.json<br>TC-021081 → TD-TC-021081.json<br>TC-021082 → TD-TC-021082.json<br>TC-021083 → TD-TC-021083.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-020723.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020724** (BR22_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020724.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5532582993359895`**<br>• **Card Discretionary Block Data** = **`32091014894045713512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207241`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-020724.json line 10](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-020724.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-020864 → TD-TC-020864.json<br>TC-020865 → TD-TC-020865.json<br>TC-020866 → TD-TC-020866.json<br>TC-020867 → TD-TC-020867.json<br>TC-020868 → TD-TC-020868.json<br>TC-020869 → TD-TC-020869.json<br>TC-020871 → TD-TC-020871.json<br>TC-020872 → TD-TC-020872.json<br>TC-020873 → TD-TC-020873.json<br>TC-020874 → TD-TC-020874.json<br>TC-020880 → TD-TC-020880.json<br>TC-020881 → TD-TC-020881.json<br>TC-020882 → TD-TC-020882.json<br>TC-020883 → TD-TC-020883.step1.purchase.json, TD-TC-020883.step2.reversal.json<br>TC-020884 → TD-TC-020884.step1.purchase.json, TD-TC-020884.step2.timeout-reversal.json<br>TC-020887 → TD-TC-020887.step1.purchase.json, TD-TC-020887.step2.timeout-reversal.json<br>TC-020888 → TD-TC-020888.step1.purchase.json, TD-TC-020888.step2.timeout-reversal.json<br>TC-020889 → TD-TC-020889.step1.purchase.json, TD-TC-020889.step2.timeout-reversal.json, TD-TC-020889.step3.timeout-reversal.json, TD-TC-020889.step4.timeout-reversal.json<br>TC-020890 → TD-TC-020890.step1.purchase.json, TD-TC-020890.step2.reversal.json, TD-TC-020890.step3.totals.json<br>TC-020891 → TD-TC-020891.step1.purchase.json, TD-TC-020891.step2.totals.json<br>TC-020892 → TD-TC-020892.json<br>TC-020893 → TD-TC-020893.json<br>TC-020896 → TD-TC-020896.json<br>TC-020983 → TD-TC-020983.json<br>TC-020986 → TD-TC-020986.step1.auth-only.json, TD-TC-020986.step2.completion.json<br>TC-020987 → TD-TC-020987.step1.auth-only.json, TD-TC-020987.step2.completion.json, TD-TC-020987.step3.reversal.json<br>TC-020988 → TD-TC-020988.step1.auth-only.json, TD-TC-020988.step2.completion.json, TD-TC-020988.step3.timeout-reversal.json<br>TC-020989 → TD-TC-020989.step1.auth-only.json, TD-TC-020989.step2.completion.json<br>TC-020990 → TD-TC-020990.step1.auth-only.json, TD-TC-020990.step2.completion.json<br>TC-020991 → TD-TC-020991.step1.auth-only.json, TD-TC-020991.step2.completion.json, TD-TC-020991.step3.totals.json<br>TC-020992 → TD-TC-020992.step1.auth-only.json, TD-TC-020992.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020864** (BR22_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020864.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5565350827207056`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`208641`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-020864.json line 58](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-020864.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-020753 → TD-TC-020753.step1.purchase.json, TD-TC-020753.step2.totals.json<br>TC-020794 → TD-TC-020794.step1.purchase.json, TD-TC-020794.step2.totals.json<br>TC-020827 → TD-TC-020827.step1.purchase.json, TD-TC-020827.step2.totals.json<br>TC-020860 → TD-TC-020860.step1.purchase.json, TD-TC-020860.step2.totals.json<br>TC-020891 → TD-TC-020891.step1.purchase.json, TD-TC-020891.step2.totals.json<br>TC-020926 → TD-TC-020926.step1.purchase.json, TD-TC-020926.step2.totals.json<br>TC-020939 → TD-TC-020939.step1.auth-only.json, TD-TC-020939.step2.completion.json, TD-TC-020939.step3.totals.json<br>TC-020940 → TD-TC-020940.step1.auth-only.json, TD-TC-020940.step2.totals.json<br>TC-020952 → TD-TC-020952.step1.auth-only.json, TD-TC-020952.step2.completion.json, TD-TC-020952.step3.totals.json<br>TC-020953 → TD-TC-020953.step1.auth-only.json, TD-TC-020953.step2.totals.json<br>TC-020965 → TD-TC-020965.step1.auth-only.json, TD-TC-020965.step2.completion.json, TD-TC-020965.step3.totals.json<br>TC-020966 → TD-TC-020966.step1.auth-only.json, TD-TC-020966.step2.totals.json<br>TC-020978 → TD-TC-020978.step1.auth-only.json, TD-TC-020978.step2.completion.json, TD-TC-020978.step3.totals.json<br>TC-020979 → TD-TC-020979.step1.auth-only.json, TD-TC-020979.step2.totals.json<br>TC-020991 → TD-TC-020991.step1.auth-only.json, TD-TC-020991.step2.completion.json, TD-TC-020991.step3.totals.json<br>TC-020992 → TD-TC-020992.step1.auth-only.json, TD-TC-020992.step2.totals.json<br>TC-021003 → TD-TC-021003.step1.auth-only.json, TD-TC-021003.step2.completion.json, TD-TC-021003.step3.totals.json<br>TC-021004 → TD-TC-021004.step1.auth-only.json, TD-TC-021004.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020753** (BR22_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-020753.step1.purchase.json`, `TD-TC-020753.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020753.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533304299280561`**<br>• **Card Discretionary Block Data** = **`27061014871754162212`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020753.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`TEG8KBJJ`**<br>• **Software Version** = **`U2QYL365`**<br>• **Firmware Version** = **`6P8FVMZI`**<br>• **Sequence Number** = **`207532`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-020753.step2.totals.json line 20](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-020753.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-020762 → TD-TC-020762.json<br>TC-021068 → TD-TC-021068.json<br>TC-021078 → TD-TC-021078.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020762** (BR22_TS1_TC37)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-020762.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5533550712904498`**<br>• **Card Discretionary Block Data** = **`2902`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207621`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-020762.json line 23](<../../../../30_11_11_full_run/fleetcor_fleet/test_data/TD-TC-020762.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-021045 → TD-TC-021045.json<br>TC-021062 → TD-TC-021062.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-020761.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-021045** (BR22_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-021045.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5533500338326220`**<br>• **Card Discretionary Block Data** = **`31051015047147886512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`210451`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 292](<../../../../30_11_11_full_run/fleetcor_fleet/test_cases/test_cases.jsonl#L292>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**68 TCs** (Main)<br>TC-020745 → TD-TC-020745.step1.purchase.json, TD-TC-020745.step2.reversal.json<br>TC-020746 → TD-TC-020746.step1.purchase.json, TD-TC-020746.step2.timeout-reversal.json<br>TC-020747 → TD-TC-020747.step1.purchase.json, TD-TC-020747.step2.timeout-reversal.json, TD-TC-020747.step3.timeout-reversal.json<br>TC-020749 → TD-TC-020749.step1.purchase.json, TD-TC-020749.step2.timeout-reversal.json<br>TC-020750 → TD-TC-020750.step1.purchase.json, TD-TC-020750.step2.timeout-reversal.json<br>TC-020751 → TD-TC-020751.step1.purchase.json, TD-TC-020751.step2.timeout-reversal.json, TD-TC-020751.step3.timeout-reversal.json, TD-TC-020751.step4.timeout-reversal.json<br>TC-020752 → TD-TC-020752.step1.purchase.json, TD-TC-020752.step2.reversal.json, TD-TC-020752.step3.totals.json<br>TC-020759 → TD-TC-020759.json<br>TC-020762 → TD-TC-020762.json<br>TC-020764 → TD-TC-020764.json<br>TC-020786 → TD-TC-020786.step1.purchase.json, TD-TC-020786.step2.reversal.json<br>TC-020787 → TD-TC-020787.step1.purchase.json, TD-TC-020787.step2.timeout-reversal.json<br>TC-020788 → TD-TC-020788.step1.purchase.json, TD-TC-020788.step2.timeout-reversal.json, TD-TC-020788.step3.timeout-reversal.json<br>TC-020790 → TD-TC-020790.step1.purchase.json, TD-TC-020790.step2.timeout-reversal.json<br>TC-020791 → TD-TC-020791.step1.purchase.json, TD-TC-020791.step2.timeout-reversal.json<br>TC-020792 → TD-TC-020792.step1.purchase.json, TD-TC-020792.step2.timeout-reversal.json, TD-TC-020792.step3.timeout-reversal.json, TD-TC-020792.step4.timeout-reversal.json<br>TC-020793 → TD-TC-020793.step1.purchase.json, TD-TC-020793.step2.reversal.json, TD-TC-020793.step3.totals.json<br>TC-020819 → TD-TC-020819.step1.purchase.json, TD-TC-020819.step2.reversal.json<br>TC-020820 → TD-TC-020820.step1.purchase.json, TD-TC-020820.step2.timeout-reversal.json<br>TC-020821 → TD-TC-020821.step1.purchase.json, TD-TC-020821.step2.timeout-reversal.json, TD-TC-020821.step3.timeout-reversal.json<br>TC-020823 → TD-TC-020823.step1.purchase.json, TD-TC-020823.step2.timeout-reversal.json<br>TC-020824 → TD-TC-020824.step1.purchase.json, TD-TC-020824.step2.timeout-reversal.json<br>TC-020825 → TD-TC-020825.step1.purchase.json, TD-TC-020825.step2.timeout-reversal.json, TD-TC-020825.step3.timeout-reversal.json, TD-TC-020825.step4.timeout-reversal.json<br>TC-020826 → TD-TC-020826.step1.purchase.json, TD-TC-020826.step2.reversal.json, TD-TC-020826.step3.totals.json<br>TC-020852 → TD-TC-020852.step1.purchase.json, TD-TC-020852.step2.reversal.json<br>TC-020853 → TD-TC-020853.step1.purchase.json, TD-TC-020853.step2.timeout-reversal.json<br>TC-020854 → TD-TC-020854.step1.purchase.json, TD-TC-020854.step2.timeout-reversal.json, TD-TC-020854.step3.timeout-reversal.json<br>TC-020856 → TD-TC-020856.step1.purchase.json, TD-TC-020856.step2.timeout-reversal.json<br>TC-020857 → TD-TC-020857.step1.purchase.json, TD-TC-020857.step2.timeout-reversal.json<br>TC-020858 → TD-TC-020858.step1.purchase.json, TD-TC-020858.step2.timeout-reversal.json, TD-TC-020858.step3.timeout-reversal.json, TD-TC-020858.step4.timeout-reversal.json<br>TC-020859 → TD-TC-020859.step1.purchase.json, TD-TC-020859.step2.reversal.json, TD-TC-020859.step3.totals.json<br>TC-020883 → TD-TC-020883.step1.purchase.json, TD-TC-020883.step2.reversal.json<br>TC-020884 → TD-TC-020884.step1.purchase.json, TD-TC-020884.step2.timeout-reversal.json<br>TC-020885 → TD-TC-020885.step1.purchase.json, TD-TC-020885.step2.timeout-reversal.json, TD-TC-020885.step3.timeout-reversal.json<br>TC-020887 → TD-TC-020887.step1.purchase.json, TD-TC-020887.step2.timeout-reversal.json<br>TC-020888 → TD-TC-020888.step1.purchase.json, TD-TC-020888.step2.timeout-reversal.json<br>TC-020889 → TD-TC-020889.step1.purchase.json, TD-TC-020889.step2.timeout-reversal.json, TD-TC-020889.step3.timeout-reversal.json, TD-TC-020889.step4.timeout-reversal.json<br>TC-020890 → TD-TC-020890.step1.purchase.json, TD-TC-020890.step2.reversal.json, TD-TC-020890.step3.totals.json<br>TC-020918 → TD-TC-020918.step1.purchase.json, TD-TC-020918.step2.reversal.json<br>TC-020919 → TD-TC-020919.step1.purchase.json, TD-TC-020919.step2.timeout-reversal.json<br>TC-020920 → TD-TC-020920.step1.purchase.json, TD-TC-020920.step2.timeout-reversal.json, TD-TC-020920.step3.timeout-reversal.json<br>TC-020922 → TD-TC-020922.step1.purchase.json, TD-TC-020922.step2.timeout-reversal.json<br>TC-020923 → TD-TC-020923.step1.purchase.json, TD-TC-020923.step2.timeout-reversal.json<br>TC-020924 → TD-TC-020924.step1.purchase.json, TD-TC-020924.step2.timeout-reversal.json, TD-TC-020924.step3.timeout-reversal.json, TD-TC-020924.step4.timeout-reversal.json<br>TC-020925 → TD-TC-020925.step1.purchase.json, TD-TC-020925.step2.reversal.json, TD-TC-020925.step3.totals.json<br>TC-020935 → TD-TC-020935.step1.auth-only.json, TD-TC-020935.step2.completion.json, TD-TC-020935.step3.reversal.json<br>TC-020936 → TD-TC-020936.step1.auth-only.json, TD-TC-020936.step2.completion.json, TD-TC-020936.step3.timeout-reversal.json<br>TC-020948 → TD-TC-020948.step1.auth-only.json, TD-TC-020948.step2.completion.json, TD-TC-020948.step3.reversal.json<br>TC-020949 → TD-TC-020949.step1.auth-only.json, TD-TC-020949.step2.completion.json, TD-TC-020949.step3.timeout-reversal.json<br>TC-020961 → TD-TC-020961.step1.auth-only.json, TD-TC-020961.step2.completion.json, TD-TC-020961.step3.reversal.json<br>TC-020962 → TD-TC-020962.step1.auth-only.json, TD-TC-020962.step2.completion.json, TD-TC-020962.step3.timeout-reversal.json<br>TC-020974 → TD-TC-020974.step1.auth-only.json, TD-TC-020974.step2.completion.json, TD-TC-020974.step3.reversal.json<br>TC-020975 → TD-TC-020975.step1.auth-only.json, TD-TC-020975.step2.completion.json, TD-TC-020975.step3.timeout-reversal.json<br>TC-020987 → TD-TC-020987.step1.auth-only.json, TD-TC-020987.step2.completion.json, TD-TC-020987.step3.reversal.json<br>TC-020988 → TD-TC-020988.step1.auth-only.json, TD-TC-020988.step2.completion.json, TD-TC-020988.step3.timeout-reversal.json<br>TC-020999 → TD-TC-020999.step1.auth-only.json, TD-TC-020999.step2.completion.json, TD-TC-020999.step3.reversal.json<br>TC-021000 → TD-TC-021000.step1.auth-only.json, TD-TC-021000.step2.completion.json, TD-TC-021000.step3.timeout-reversal.json<br>TC-021015 → TD-TC-021015.step1.purchase.json, TD-TC-021015.step2.reversal.json, TD-TC-021015.step3.reversal.json<br>TC-021018 → TD-TC-021018.step1.purchase.json, TD-TC-021018.step2.reversal.json, TD-TC-021018.step3.reversal.json<br>TC-021021 → TD-TC-021021.step1.purchase.json, TD-TC-021021.step2.reversal.json, TD-TC-021021.step3.reversal.json<br>TC-021024 → TD-TC-021024.step1.purchase.json, TD-TC-021024.step2.reversal.json, TD-TC-021024.step3.reversal.json<br>TC-021027 → TD-TC-021027.step1.purchase.json, TD-TC-021027.step2.reversal.json, TD-TC-021027.step3.reversal.json<br>TC-021067 → TD-TC-021067.json<br>TC-021068 → TD-TC-021068.json<br>TC-021069 → TD-TC-021069.json<br>TC-021077 → TD-TC-021077.json<br>TC-021078 → TD-TC-021078.json<br>TC-021079 → TD-TC-021079.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-020723.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020745** (BR22_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-020745.step1.purchase.json`, `TD-TC-020745.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-020745.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560900966705362`**<br>• **Card Discretionary Block Data** = **`29021015829225041712`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207451`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-020745.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560900966705362`**<br>• **Card Discretionary Block Data** = **`2902`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207451`**<br>• **Approval Number** = **`LC9REP`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/fleetcor_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-020724 → TD-TC-020724.json<br>TC-020731 → TD-TC-020731.json<br>TC-020740 → TD-TC-020740.json<br>TC-020765 → TD-TC-020765.json<br>TC-020772 → TD-TC-020772.json<br>TC-020781 → TD-TC-020781.json<br>TC-020798 → TD-TC-020798.json<br>TC-020805 → TD-TC-020805.json<br>TC-020814 → TD-TC-020814.json<br>TC-020831 → TD-TC-020831.json<br>TC-020838 → TD-TC-020838.json<br>TC-020847 → TD-TC-020847.json<br>TC-020864 → TD-TC-020864.json<br>TC-020871 → TD-TC-020871.json<br>TC-020880 → TD-TC-020880.json<br>TC-020897 → TD-TC-020897.json<br>TC-020904 → TD-TC-020904.json<br>TC-020913 → TD-TC-020913.json<br>TC-021045 → TD-TC-021045.json<br>TC-021046 → TD-TC-021046.json<br>TC-021047 → TD-TC-021047.json<br>TC-021048 → TD-TC-021048.json<br>TC-021049 → TD-TC-021049.json<br>TC-021050 → TD-TC-021050.json<br>TC-021051 → TD-TC-021051.json<br>TC-021052 → TD-TC-021052.json<br>TC-021053 → TD-TC-021053.json<br>TC-021054 → TD-TC-021054.json<br>TC-021055 → TD-TC-021055.json<br>TC-021056 → TD-TC-021056.json<br>TC-021057 → TD-TC-021057.json<br>TC-021059 → TD-TC-021059.json<br>TC-021060 → TD-TC-021060.json<br>TC-021061 → TD-TC-021061.json<br>TC-021062 → TD-TC-021062.json<br>TC-021063 → TD-TC-021063.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020724** (BR22_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020724.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5532582993359895`**<br>• **Card Discretionary Block Data** = **`32091014894045713512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`207241`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/fleetcor_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-020864`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 039 (response); request Segment 111 Table 049.**<br><br>Worklist main A4 (30-11): opened TC-020864, TC-020865, TC-020866; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 039 returned by the host only under the rule's condition<br><br>**Recorded review:** `f355c72a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020864** (BR22_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020864.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 039 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TC-020864, TC-020865, TC-020866; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 039 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-020864`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 045 (response); request Segment 111 Table 049.**<br><br>Worklist main A5 (30-11): opened TC-020864, TC-020865, TC-020866; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 045 returned by the host only under the rule's condition<br><br>**Recorded review:** `301d1e79`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020864** (BR22_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020864.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 045 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): opened TC-020864, TC-020865, TC-020866; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 045 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-020761`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-020761 (Transaction Type C, card type 001). The validator cites the credit-card list (Section 10.1.2), which does not cover fleet; ATL105 Section 10.6 (PDF p.121) refers fleet processing to separate BUYPASS fleet documents, so ATL105 decides neither way.<br><br>**Action:** an ATL105 rule for fleet supported transactions<br><br>**Recorded review:** `35165a85`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020761** (BR22_TS1_TC36)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 FleetCor Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-020761.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported on a fleet card` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-020761 (Transaction Type C, card type 001). The validator cites the credit-card list (Section 10.1.2), which does not cover fleet; ATL105 Section 10.6 (PDF p.121) refers fleet processing to separate BUYPASS fleet documents, so ATL105 decides neither way. ⚠️<br><br>**Step 4: Action.** an ATL105 rule for fleet supported transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-020737`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both steps of TC-020737; a genuine 'different terminal' reversal using a generated identifier - an environment value BUYPASS must set up (BA/dev filter), not decidable from the files.<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `f1ca4c9c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020737** (BR22_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-020737.step1.purchase.json`, `TD-TC-020737.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1: JX41894821001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps of TC-020737; a genuine 'different terminal' reversal using a generated identifier - an environment value BUYPASS must set up (BA/dev filter), not decidable from the files. ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-020723`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-020723 (purchase then reversal); several acceptable codes without a stated host setup - precedent NEEDS_SME.<br><br>**Action:** one stated Response Code per step<br><br>**Recorded review:** `39747a45`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020723** (BR22_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-020723.step1.purchase.json`, `TD-TC-020723.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `tier INFER, value null (any of 0, 2)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-020723 (purchase then reversal); several acceptable codes without a stated host setup - precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-020864`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-020864 (Table 005 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `79fc1a3a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020864** (BR22_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-020864.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0528` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-020864 (Table 005 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-020939`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened all steps of TC-020939; CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion.<br><br>**Action:** BUYPASS to state whether the AO bucket is sent after completion<br><br>**Recorded review:** `bbe64042`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020939** (BR22_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-020939.step1.auth-only.json`, `TD-TC-020939.step2.completion.json`, `TD-TC-020939.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → Card Label`<br><br>**Step 2: What the test data sends / setup.** `FL  count 00001 amount 00000000 (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened all steps of TC-020939; CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion. ⚠️<br><br>**Step 4: Action.** BUYPASS to state whether the AO bucket is sent after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-020736`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-020736; 001 'BUYPASS fleet' is a valid Appendix E 2b fleet card type (compendium p.274) and the table has no FleetCor-specific code; the validator's expectation of 020 Credit does not apply to a fleet card.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `a83cad77`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020736** (BR22_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-020736.step1.purchase.json`, `TD-TC-020736.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001 BUYPASS fleet)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-020736; 001 'BUYPASS fleet' is a valid Appendix E 2b fleet card type (compendium p.274) and the table has no FleetCor-specific code; the validator's expectation of 020 Credit does not apply to a fleet card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-020723`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-020723; 001 'BUYPASS fleet' is a valid Appendix E 2b fleet card type (compendium p.274) and the table has no FleetCor-specific code; the validator's expectation of 020 Credit does not apply to a fleet card.<br><br>**Conclusion:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `31a018ba`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleetcor_fleet/FleetCor_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-020723** (BR22_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 FleetCor Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-020723.step1.purchase.json`, `TD-TC-020723.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001 BUYPASS fleet)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-020723; 001 'BUYPASS fleet' is a valid Appendix E 2b fleet card type (compendium p.274) and the table has no FleetCor-specific code; the validator's expectation of 020 Credit does not apply to a fleet card.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
</tbody>
</table>
