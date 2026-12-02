# Run Set 30-11-2026: Defect Sheet (Fleet One Fleet, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/fleet_one_fleet/test_cases/test_cases.jsonl>) (329 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/fleet_one_fleet/test_data>) (521 files)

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

**Main:** `atl105-full-generated-5ad0f14a68`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `fleet_one_fleet:main:20261130-222303-4fa553` (status `finalized`)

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

**Main:** [Fleet_One_Fleet_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md>) · easy-read: [Fleet_One_Fleet_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md>)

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

14-28

</td>
<td align="left" valign="top">

**Open items**: cannot be decided from the available evidence, or waiting for BUYPASS / SME

</td>
<td align="left" valign="top">

SME / client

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (15 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (0 results)

</td>
<td align="left" valign="top">

-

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

Generated from the finalized batch(es) `fleet_one_fleet@20261130-222303-4fa553`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**44 TCs** (Main)<br>TC-051110 → TD-TC-051110.step1.purchase.json, TD-TC-051110.step2.reversal.json<br>TC-051111 → TD-TC-051111.step1.purchase.json, TD-TC-051111.step2.reversal.json<br>TC-051112 → TD-TC-051112.step1.purchase.json, TD-TC-051112.step2.timeout-reversal.json<br>TC-051113 → TD-TC-051113.step1.purchase.json, TD-TC-051113.step2.timeout-reversal.json<br>TC-051119 → TD-TC-051119.step1.purchase.json, TD-TC-051119.step2.reversal.json<br>TC-051120 → TD-TC-051120.step1.purchase.json, TD-TC-051120.step2.timeout-reversal.json<br>TC-051121 → TD-TC-051121.step1.purchase.json, TD-TC-051121.step2.timeout-reversal.json, TD-TC-051121.step3.timeout-reversal.json<br>TC-051122 → TD-TC-051122.step1.purchase.json, TD-TC-051122.step2.timeout-reversal.json<br>TC-051123 → TD-TC-051123.step1.purchase.json, TD-TC-051123.step2.timeout-reversal.json<br>TC-051124 → TD-TC-051124.step1.purchase.json, TD-TC-051124.step2.timeout-reversal.json<br>TC-051125 → TD-TC-051125.step1.purchase.json, TD-TC-051125.step2.timeout-reversal.json, TD-TC-051125.step3.timeout-reversal.json, TD-TC-051125.step4.timeout-reversal.json<br>TC-051126 → TD-TC-051126.step1.purchase.json, TD-TC-051126.step2.reversal.json, TD-TC-051126.step3.totals.json<br>TC-051143 → TD-TC-051143.step1.purchase.json, TD-TC-051143.step2.reversal.json<br>TC-051144 → TD-TC-051144.step1.purchase.json, TD-TC-051144.step2.reversal.json<br>TC-051145 → TD-TC-051145.step1.purchase.json, TD-TC-051145.step2.timeout-reversal.json<br>TC-051146 → TD-TC-051146.step1.purchase.json, TD-TC-051146.step2.timeout-reversal.json<br>TC-051152 → TD-TC-051152.step1.purchase.json, TD-TC-051152.step2.reversal.json<br>TC-051153 → TD-TC-051153.step1.purchase.json, TD-TC-051153.step2.timeout-reversal.json<br>TC-051154 → TD-TC-051154.step1.purchase.json, TD-TC-051154.step2.timeout-reversal.json, TD-TC-051154.step3.timeout-reversal.json<br>TC-051155 → TD-TC-051155.step1.purchase.json, TD-TC-051155.step2.timeout-reversal.json<br>TC-051156 → TD-TC-051156.step1.purchase.json, TD-TC-051156.step2.timeout-reversal.json<br>TC-051157 → TD-TC-051157.step1.purchase.json, TD-TC-051157.step2.timeout-reversal.json<br>TC-051158 → TD-TC-051158.step1.purchase.json, TD-TC-051158.step2.timeout-reversal.json, TD-TC-051158.step3.timeout-reversal.json, TD-TC-051158.step4.timeout-reversal.json<br>TC-051159 → TD-TC-051159.step1.purchase.json, TD-TC-051159.step2.reversal.json, TD-TC-051159.step3.totals.json<br>TC-051176 → TD-TC-051176.step1.purchase.json, TD-TC-051176.step2.reversal.json<br>TC-051177 → TD-TC-051177.step1.purchase.json, TD-TC-051177.step2.reversal.json<br>TC-051178 → TD-TC-051178.step1.purchase.json, TD-TC-051178.step2.timeout-reversal.json<br>TC-051179 → TD-TC-051179.step1.purchase.json, TD-TC-051179.step2.timeout-reversal.json<br>TC-051183 → TD-TC-051183.step1.purchase.json, TD-TC-051183.step2.reversal.json<br>TC-051184 → TD-TC-051184.step1.purchase.json, TD-TC-051184.step2.timeout-reversal.json<br>TC-051185 → TD-TC-051185.step1.purchase.json, TD-TC-051185.step2.timeout-reversal.json, TD-TC-051185.step3.timeout-reversal.json<br>TC-051186 → TD-TC-051186.step1.purchase.json, TD-TC-051186.step2.timeout-reversal.json<br>TC-051187 → TD-TC-051187.step1.purchase.json, TD-TC-051187.step2.timeout-reversal.json<br>TC-051188 → TD-TC-051188.step1.purchase.json, TD-TC-051188.step2.timeout-reversal.json<br>TC-051189 → TD-TC-051189.step1.purchase.json, TD-TC-051189.step2.timeout-reversal.json, TD-TC-051189.step3.timeout-reversal.json, TD-TC-051189.step4.timeout-reversal.json<br>TC-051190 → TD-TC-051190.step1.purchase.json, TD-TC-051190.step2.reversal.json, TD-TC-051190.step3.totals.json<br>TC-051261 → TD-TC-051261.step1.auth-only.json, TD-TC-051261.step2.completion.json, TD-TC-051261.step3.reversal.json<br>TC-051262 → TD-TC-051262.step1.auth-only.json, TD-TC-051262.step2.completion.json, TD-TC-051262.step3.timeout-reversal.json<br>TC-051274 → TD-TC-051274.step1.auth-only.json, TD-TC-051274.step2.completion.json, TD-TC-051274.step3.reversal.json<br>TC-051275 → TD-TC-051275.step1.auth-only.json, TD-TC-051275.step2.completion.json, TD-TC-051275.step3.timeout-reversal.json<br>TC-051287 → TD-TC-051287.step1.auth-only.json, TD-TC-051287.step2.completion.json, TD-TC-051287.step3.reversal.json<br>TC-051288 → TD-TC-051288.step1.auth-only.json, TD-TC-051288.step2.completion.json, TD-TC-051288.step3.timeout-reversal.json<br>TC-051321 → TD-TC-051321.step1.purchase.json, TD-TC-051321.step2.reversal.json, TD-TC-051321.step3.reversal.json<br>TC-051324 → TD-TC-051324.step1.purchase.json, TD-TC-051324.step2.reversal.json, TD-TC-051324.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0129' (January 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2901'; the file repeats '0129', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2901 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051110** (BR96_TS3_TC13)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-051110.step1.purchase.json`, `TD-TC-051110.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051110.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561957278214862`**<br>• **Card Discretionary Block Data** = **`0129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`511101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051110.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5561957278214862`**<br>• **Card Discretionary Block Data** = **`0129`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`JBPIMZ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0129' (January 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2901'; the file repeats '0129', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0129` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2901` - the expiry as YYMM (the original's MMYY `0129` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2901 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-051110.step2.reversal.json line 15](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051110.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-051239 → TD-TC-051239.step1.auth-only.json, TD-TC-051239.step2.completion.json, TD-TC-051239.step3.totals.json<br>TC-051240 → TD-TC-051240.step1.auth-only.json, TD-TC-051240.step2.totals.json<br>TC-051252 → TD-TC-051252.step1.auth-only.json, TD-TC-051252.step2.completion.json, TD-TC-051252.step3.totals.json<br>TC-051253 → TD-TC-051253.step1.auth-only.json, TD-TC-051253.step2.totals.json<br>TC-051265 → TD-TC-051265.step1.auth-only.json, TD-TC-051265.step2.completion.json, TD-TC-051265.step3.totals.json<br>TC-051266 → TD-TC-051266.step1.auth-only.json, TD-TC-051266.step2.totals.json<br>TC-051278 → TD-TC-051278.step1.auth-only.json, TD-TC-051278.step2.completion.json, TD-TC-051278.step3.totals.json<br>TC-051279 → TD-TC-051279.step1.auth-only.json, TD-TC-051279.step2.totals.json<br>TC-051291 → TD-TC-051291.step1.auth-only.json, TD-TC-051291.step2.completion.json, TD-TC-051291.step3.totals.json<br>TC-051292 → TD-TC-051292.step1.auth-only.json, TD-TC-051292.step2.totals.json<br>TC-051303 → TD-TC-051303.step1.auth-only.json, TD-TC-051303.step2.completion.json, TD-TC-051303.step3.totals.json<br>TC-051304 → TD-TC-051304.step1.auth-only.json, TD-TC-051304.step2.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051239** (BR96_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-051239.step1.auth-only.json`, `TD-TC-051239.step2.completion.json`, `TD-TC-051239.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051239.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5560846155784231`**<br>• **Card Discretionary Block Data** = **`28121017564047597912`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`512391`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051239.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560846155784231`**<br>• **Card Discretionary Block Data** = **`2812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`512391`**<br>• **Approval Number** = **`VEXMWI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-051239.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`B5OEG1HH`**<br>• **Software Version** = **`GUJRUZC6`**<br>• **Firmware Version** = **`PCAQ9TJE`**<br>• **Sequence Number** = **`512392`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`FL  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** AO step excluded; completion purchase +1/+1500: count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-051239.step3.totals.json line 5](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051239.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**93 TCs** (Main)<br>TC-051037 → TD-TC-051037.step1.purchase.json, TD-TC-051037.step2.reversal.json<br>TC-051038 → TD-TC-051038.step1.purchase.json, TD-TC-051038.step2.timeout-reversal.json<br>TC-051039 → TD-TC-051039.step1.purchase.json, TD-TC-051039.step2.timeout-reversal.json<br>TC-051047 → TD-TC-051047.step1.purchase.json, TD-TC-051047.step2.timeout-reversal.json, TD-TC-051047.step3.timeout-reversal.json<br>TC-051048 → TD-TC-051048.step1.purchase.json, TD-TC-051048.step2.timeout-reversal.json<br>TC-051060 → TD-TC-051060.json<br>TC-051061 → TD-TC-051061.json<br>TC-051063 → TD-TC-051063.json<br>TC-051077 → TD-TC-051077.step1.purchase.json, TD-TC-051077.step2.reversal.json<br>TC-051078 → TD-TC-051078.step1.purchase.json, TD-TC-051078.step2.reversal.json<br>TC-051079 → TD-TC-051079.step1.purchase.json, TD-TC-051079.step2.timeout-reversal.json<br>TC-051080 → TD-TC-051080.step1.purchase.json, TD-TC-051080.step2.timeout-reversal.json<br>TC-051088 → TD-TC-051088.step1.purchase.json, TD-TC-051088.step2.timeout-reversal.json, TD-TC-051088.step3.timeout-reversal.json<br>TC-051089 → TD-TC-051089.step1.purchase.json, TD-TC-051089.step2.timeout-reversal.json<br>TC-051110 → TD-TC-051110.step1.purchase.json, TD-TC-051110.step2.reversal.json<br>TC-051111 → TD-TC-051111.step1.purchase.json, TD-TC-051111.step2.reversal.json<br>TC-051112 → TD-TC-051112.step1.purchase.json, TD-TC-051112.step2.timeout-reversal.json<br>TC-051113 → TD-TC-051113.step1.purchase.json, TD-TC-051113.step2.timeout-reversal.json<br>TC-051121 → TD-TC-051121.step1.purchase.json, TD-TC-051121.step2.timeout-reversal.json, TD-TC-051121.step3.timeout-reversal.json<br>TC-051122 → TD-TC-051122.step1.purchase.json, TD-TC-051122.step2.timeout-reversal.json<br>TC-051143 → TD-TC-051143.step1.purchase.json, TD-TC-051143.step2.reversal.json<br>TC-051144 → TD-TC-051144.step1.purchase.json, TD-TC-051144.step2.reversal.json<br>TC-051145 → TD-TC-051145.step1.purchase.json, TD-TC-051145.step2.timeout-reversal.json<br>TC-051146 → TD-TC-051146.step1.purchase.json, TD-TC-051146.step2.timeout-reversal.json<br>TC-051154 → TD-TC-051154.step1.purchase.json, TD-TC-051154.step2.timeout-reversal.json, TD-TC-051154.step3.timeout-reversal.json<br>TC-051155 → TD-TC-051155.step1.purchase.json, TD-TC-051155.step2.timeout-reversal.json<br>TC-051176 → TD-TC-051176.step1.purchase.json, TD-TC-051176.step2.reversal.json<br>TC-051177 → TD-TC-051177.step1.purchase.json, TD-TC-051177.step2.reversal.json<br>TC-051178 → TD-TC-051178.step1.purchase.json, TD-TC-051178.step2.timeout-reversal.json<br>TC-051179 → TD-TC-051179.step1.purchase.json, TD-TC-051179.step2.timeout-reversal.json<br>TC-051185 → TD-TC-051185.step1.purchase.json, TD-TC-051185.step2.timeout-reversal.json, TD-TC-051185.step3.timeout-reversal.json<br>TC-051186 → TD-TC-051186.step1.purchase.json, TD-TC-051186.step2.timeout-reversal.json<br>TC-051209 → TD-TC-051209.step1.purchase.json, TD-TC-051209.step2.reversal.json<br>TC-051210 → TD-TC-051210.step1.purchase.json, TD-TC-051210.step2.reversal.json<br>TC-051211 → TD-TC-051211.step1.purchase.json, TD-TC-051211.step2.timeout-reversal.json<br>TC-051212 → TD-TC-051212.step1.purchase.json, TD-TC-051212.step2.timeout-reversal.json<br>TC-051220 → TD-TC-051220.step1.purchase.json, TD-TC-051220.step2.timeout-reversal.json, TD-TC-051220.step3.timeout-reversal.json<br>TC-051221 → TD-TC-051221.step1.purchase.json, TD-TC-051221.step2.timeout-reversal.json<br>TC-051232 → TD-TC-051232.step1.auth-only.json, TD-TC-051232.step2.completion.json<br>TC-051233 → TD-TC-051233.step1.auth-only.json, TD-TC-051233.step2.completion.json<br>TC-051242 → TD-TC-051242.step1.auth-only.json, TD-TC-051242.step2.completion.json<br>TC-051243 → TD-TC-051243.json<br>TC-051245 → TD-TC-051245.step1.auth-only.json, TD-TC-051245.step2.completion.json<br>TC-051246 → TD-TC-051246.step1.auth-only.json, TD-TC-051246.step2.completion.json<br>TC-051255 → TD-TC-051255.step1.auth-only.json, TD-TC-051255.step2.completion.json<br>TC-051256 → TD-TC-051256.json<br>TC-051258 → TD-TC-051258.step1.auth-only.json, TD-TC-051258.step2.completion.json<br>TC-051259 → TD-TC-051259.step1.auth-only.json, TD-TC-051259.step2.completion.json<br>TC-051268 → TD-TC-051268.step1.auth-only.json, TD-TC-051268.step2.completion.json<br>TC-051269 → TD-TC-051269.json<br>TC-051271 → TD-TC-051271.step1.auth-only.json, TD-TC-051271.step2.completion.json<br>TC-051272 → TD-TC-051272.step1.auth-only.json, TD-TC-051272.step2.completion.json<br>TC-051281 → TD-TC-051281.step1.auth-only.json, TD-TC-051281.step2.completion.json<br>TC-051282 → TD-TC-051282.json<br>TC-051284 → TD-TC-051284.step1.auth-only.json, TD-TC-051284.step2.completion.json<br>TC-051285 → TD-TC-051285.step1.auth-only.json, TD-TC-051285.step2.completion.json<br>TC-051293 → TD-TC-051293.step1.auth-only.json, TD-TC-051293.step2.completion.json<br>TC-051294 → TD-TC-051294.json<br>TC-051296 → TD-TC-051296.step1.auth-only.json, TD-TC-051296.step2.completion.json<br>TC-051297 → TD-TC-051297.step1.auth-only.json, TD-TC-051297.step2.completion.json<br>TC-051306 → TD-TC-051306.step1.auth-only.json, TD-TC-051306.step2.completion.json<br>TC-051307 → TD-TC-051307.json<br>TC-051315 → TD-TC-051315.step1.purchase.json, TD-TC-051315.step2.reversal.json, TD-TC-051315.step3.reversal.json<br>TC-051316 → TD-TC-051316.json<br>TC-051318 → TD-TC-051318.step1.purchase.json, TD-TC-051318.step2.reversal.json, TD-TC-051318.step3.reversal.json<br>TC-051319 → TD-TC-051319.json<br>TC-051321 → TD-TC-051321.step1.purchase.json, TD-TC-051321.step2.reversal.json, TD-TC-051321.step3.reversal.json<br>TC-051322 → TD-TC-051322.json<br>TC-051324 → TD-TC-051324.step1.purchase.json, TD-TC-051324.step2.reversal.json, TD-TC-051324.step3.reversal.json<br>TC-051325 → TD-TC-051325.json<br>TC-051327 → TD-TC-051327.step1.purchase.json, TD-TC-051327.step2.reversal.json, TD-TC-051327.step3.reversal.json<br>TC-051328 → TD-TC-051328.json<br>TC-051331 → TD-TC-051331.json<br>TC-051334 → TD-TC-051334.json<br>TC-051337 → TD-TC-051337.json<br>TC-051340 → TD-TC-051340.json<br>TC-051343 → TD-TC-051343.json<br>TC-051345 → TD-TC-051345.json<br>TC-051346 → TD-TC-051346.json<br>TC-051347 → TD-TC-051347.json<br>TC-051348 → TD-TC-051348.json<br>TC-051349 → TD-TC-051349.json<br>TC-051350 → TD-TC-051350.json<br>TC-051351 → TD-TC-051351.json<br>TC-051352 → TD-TC-051352.json<br>TC-051353 → TD-TC-051353.json<br>TC-051354 → TD-TC-051354.json<br>TC-051355 → TD-TC-051355.json<br>TC-051356 → TD-TC-051356.json<br>TC-051357 → TD-TC-051357.json<br>TC-051361 → TD-TC-051361.json<br>TC-051362 → TD-TC-051362.json<br>TC-051363 → TD-TC-051363.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051036.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051037** (BR96_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-051037.step1.purchase.json`, `TD-TC-051037.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051037.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5567414452708164`**<br>• **Card Discretionary Block Data** = **`29021011411796825112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510371`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051037.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5567414452708164`**<br>• **Card Discretionary Block Data** = **`2902`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510371`**<br>• **Approval Number** = **`QK34IM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-051037.step1.purchase.json line 10](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051037.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-051176 → TD-TC-051176.step1.purchase.json, TD-TC-051176.step2.reversal.json<br>TC-051177 → TD-TC-051177.step1.purchase.json, TD-TC-051177.step2.reversal.json<br>TC-051178 → TD-TC-051178.step1.purchase.json, TD-TC-051178.step2.timeout-reversal.json<br>TC-051179 → TD-TC-051179.step1.purchase.json, TD-TC-051179.step2.timeout-reversal.json<br>TC-051185 → TD-TC-051185.step1.purchase.json, TD-TC-051185.step2.timeout-reversal.json, TD-TC-051185.step3.timeout-reversal.json<br>TC-051186 → TD-TC-051186.step1.purchase.json, TD-TC-051186.step2.timeout-reversal.json<br>TC-051284 → TD-TC-051284.step1.auth-only.json, TD-TC-051284.step2.completion.json<br>TC-051285 → TD-TC-051285.step1.auth-only.json, TD-TC-051285.step2.completion.json<br>TC-051293 → TD-TC-051293.step1.auth-only.json, TD-TC-051293.step2.completion.json<br>TC-051294 → TD-TC-051294.json<br>TC-051351 → TD-TC-051351.json<br>TC-051362 → TD-TC-051362.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051176** (BR96_TS5_TC13)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-051176.step1.purchase.json`, `TD-TC-051176.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051176.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5569589962300970`**<br>• **Card Discretionary Block Data** = **`0828`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`511761`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-051176.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5569589962300970`**<br>• **Card Discretionary Block Data** = **`0828`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`9NSQM1`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-051176.step1.purchase.json line 58](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051176.step1.purchase.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-051351 → TD-TC-051351.json<br>TC-051362 → TD-TC-051362.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051351** (BR96_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture Partial Approval Indicator one byte over its documented maximum length (1) → declined"*<br>**Goal:** Partial Approval Indicator one byte over its documented maximum length (1)<br>**File:** `TD-TC-051351.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561265357757318`**<br>• **Card Discretionary Block Data** = **`0432`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`513511`**<br>• **Partial Approval Indicator** = **`00`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-051351.json line 58](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051351.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-051363 → TD-TC-051363.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051363** (BR96_TS58_TC1)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Service Level one byte over its documented maximum length (1) → declined"*<br>**Goal:** Service Level one byte over its documented maximum length (1)<br>**File:** `TD-TC-051363.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Prompt Code** = `3` + `001`<br>• **Account Number** = **`5569042471424634`**<br>• **Card Discretionary Block Data** = **`31011016812230692812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`513631`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `030`.**<br>• **Service Level** = **`AA`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-051363.json line 58](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051363.json#L58>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**232 TCs** (Main)<br>TC-051024 → TD-TC-051024.json<br>TC-051025 → TD-TC-051025.json<br>TC-051026 → TD-TC-051026.json<br>TC-051027 → TD-TC-051027.json<br>TC-051028 → TD-TC-051028.json<br>TC-051029 → TD-TC-051029.json<br>TC-051031 → TD-TC-051031.json<br>TC-051032 → TD-TC-051032.json<br>TC-051033 → TD-TC-051033.json<br>TC-051034 → TD-TC-051034.json<br>TC-051040 → TD-TC-051040.json<br>TC-051042 → TD-TC-051042.json<br>TC-051043 → TD-TC-051043.json<br>TC-051044 → TD-TC-051044.json<br>TC-051045 → TD-TC-051045.step1.purchase.json, TD-TC-051045.step2.reversal.json<br>TC-051046 → TD-TC-051046.step1.purchase.json, TD-TC-051046.step2.timeout-reversal.json<br>TC-051049 → TD-TC-051049.step1.purchase.json, TD-TC-051049.step2.timeout-reversal.json<br>TC-051050 → TD-TC-051050.step1.purchase.json, TD-TC-051050.step2.timeout-reversal.json<br>TC-051051 → TD-TC-051051.step1.purchase.json, TD-TC-051051.step2.timeout-reversal.json, TD-TC-051051.step3.timeout-reversal.json, TD-TC-051051.step4.timeout-reversal.json<br>TC-051052 → TD-TC-051052.step1.purchase.json, TD-TC-051052.step2.reversal.json, TD-TC-051052.step3.totals.json<br>TC-051053 → TD-TC-051053.step1.purchase.json, TD-TC-051053.step2.totals.json<br>TC-051054 → TD-TC-051054.json<br>TC-051055 → TD-TC-051055.json<br>TC-051057 → TD-TC-051057.json<br>TC-051058 → TD-TC-051058.json<br>TC-051059 → TD-TC-051059.json<br>TC-051062 → TD-TC-051062.json<br>TC-051064 → TD-TC-051064.json<br>TC-051065 → TD-TC-051065.json<br>TC-051066 → TD-TC-051066.json<br>TC-051067 → TD-TC-051067.json<br>TC-051068 → TD-TC-051068.json<br>TC-051069 → TD-TC-051069.json<br>TC-051070 → TD-TC-051070.json<br>TC-051072 → TD-TC-051072.json<br>TC-051073 → TD-TC-051073.json<br>TC-051074 → TD-TC-051074.json<br>TC-051075 → TD-TC-051075.json<br>TC-051081 → TD-TC-051081.json<br>TC-051083 → TD-TC-051083.json<br>TC-051084 → TD-TC-051084.json<br>TC-051085 → TD-TC-051085.json<br>TC-051086 → TD-TC-051086.step1.purchase.json, TD-TC-051086.step2.reversal.json<br>TC-051087 → TD-TC-051087.step1.purchase.json, TD-TC-051087.step2.timeout-reversal.json<br>TC-051090 → TD-TC-051090.step1.purchase.json, TD-TC-051090.step2.timeout-reversal.json<br>TC-051091 → TD-TC-051091.step1.purchase.json, TD-TC-051091.step2.timeout-reversal.json<br>TC-051092 → TD-TC-051092.step1.purchase.json, TD-TC-051092.step2.timeout-reversal.json, TD-TC-051092.step3.timeout-reversal.json, TD-TC-051092.step4.timeout-reversal.json<br>TC-051093 → TD-TC-051093.step1.purchase.json, TD-TC-051093.step2.reversal.json, TD-TC-051093.step3.totals.json<br>TC-051094 → TD-TC-051094.step1.purchase.json, TD-TC-051094.step2.totals.json<br>TC-051095 → TD-TC-051095.json<br>TC-051096 → TD-TC-051096.json<br>TC-051098 → TD-TC-051098.json<br>TC-051099 → TD-TC-051099.json<br>TC-051100 → TD-TC-051100.json<br>TC-051101 → TD-TC-051101.json<br>TC-051102 → TD-TC-051102.json<br>TC-051103 → TD-TC-051103.json<br>TC-051105 → TD-TC-051105.json<br>TC-051106 → TD-TC-051106.json<br>TC-051107 → TD-TC-051107.json<br>TC-051108 → TD-TC-051108.json<br>TC-051114 → TD-TC-051114.json<br>TC-051116 → TD-TC-051116.json<br>TC-051117 → TD-TC-051117.json<br>TC-051118 → TD-TC-051118.json<br>TC-051119 → TD-TC-051119.step1.purchase.json, TD-TC-051119.step2.reversal.json<br>TC-051120 → TD-TC-051120.step1.purchase.json, TD-TC-051120.step2.timeout-reversal.json<br>TC-051123 → TD-TC-051123.step1.purchase.json, TD-TC-051123.step2.timeout-reversal.json<br>TC-051124 → TD-TC-051124.step1.purchase.json, TD-TC-051124.step2.timeout-reversal.json<br>TC-051125 → TD-TC-051125.step1.purchase.json, TD-TC-051125.step2.timeout-reversal.json, TD-TC-051125.step3.timeout-reversal.json, TD-TC-051125.step4.timeout-reversal.json<br>TC-051126 → TD-TC-051126.step1.purchase.json, TD-TC-051126.step2.reversal.json, TD-TC-051126.step3.totals.json<br>TC-051127 → TD-TC-051127.step1.purchase.json, TD-TC-051127.step2.totals.json<br>TC-051128 → TD-TC-051128.json<br>TC-051129 → TD-TC-051129.json<br>TC-051131 → TD-TC-051131.json<br>TC-051132 → TD-TC-051132.json<br>TC-051133 → TD-TC-051133.json<br>TC-051134 → TD-TC-051134.json<br>TC-051135 → TD-TC-051135.json<br>TC-051136 → TD-TC-051136.json<br>TC-051138 → TD-TC-051138.json<br>TC-051139 → TD-TC-051139.json<br>TC-051140 → TD-TC-051140.json<br>TC-051141 → TD-TC-051141.json<br>TC-051147 → TD-TC-051147.json<br>TC-051149 → TD-TC-051149.json<br>TC-051150 → TD-TC-051150.json<br>TC-051151 → TD-TC-051151.json<br>TC-051152 → TD-TC-051152.step1.purchase.json, TD-TC-051152.step2.reversal.json<br>TC-051153 → TD-TC-051153.step1.purchase.json, TD-TC-051153.step2.timeout-reversal.json<br>TC-051156 → TD-TC-051156.step1.purchase.json, TD-TC-051156.step2.timeout-reversal.json<br>TC-051157 → TD-TC-051157.step1.purchase.json, TD-TC-051157.step2.timeout-reversal.json<br>TC-051158 → TD-TC-051158.step1.purchase.json, TD-TC-051158.step2.timeout-reversal.json, TD-TC-051158.step3.timeout-reversal.json, TD-TC-051158.step4.timeout-reversal.json<br>TC-051159 → TD-TC-051159.step1.purchase.json, TD-TC-051159.step2.reversal.json, TD-TC-051159.step3.totals.json<br>TC-051160 → TD-TC-051160.step1.purchase.json, TD-TC-051160.step2.totals.json<br>TC-051161 → TD-TC-051161.json<br>TC-051162 → TD-TC-051162.json<br>TC-051164 → TD-TC-051164.json<br>TC-051165 → TD-TC-051165.json<br>TC-051166 → TD-TC-051166.json<br>TC-051167 → TD-TC-051167.json<br>TC-051168 → TD-TC-051168.json<br>TC-051169 → TD-TC-051169.json<br>TC-051171 → TD-TC-051171.json<br>TC-051172 → TD-TC-051172.json<br>TC-051173 → TD-TC-051173.json<br>TC-051174 → TD-TC-051174.json<br>TC-051180 → TD-TC-051180.json<br>TC-051181 → TD-TC-051181.json<br>TC-051182 → TD-TC-051182.json<br>TC-051183 → TD-TC-051183.step1.purchase.json, TD-TC-051183.step2.reversal.json<br>TC-051184 → TD-TC-051184.step1.purchase.json, TD-TC-051184.step2.timeout-reversal.json<br>TC-051187 → TD-TC-051187.step1.purchase.json, TD-TC-051187.step2.timeout-reversal.json<br>TC-051188 → TD-TC-051188.step1.purchase.json, TD-TC-051188.step2.timeout-reversal.json<br>TC-051189 → TD-TC-051189.step1.purchase.json, TD-TC-051189.step2.timeout-reversal.json, TD-TC-051189.step3.timeout-reversal.json, TD-TC-051189.step4.timeout-reversal.json<br>TC-051190 → TD-TC-051190.step1.purchase.json, TD-TC-051190.step2.reversal.json, TD-TC-051190.step3.totals.json<br>TC-051191 → TD-TC-051191.step1.purchase.json, TD-TC-051191.step2.totals.json<br>TC-051192 → TD-TC-051192.json<br>TC-051193 → TD-TC-051193.json<br>TC-051196 → TD-TC-051196.json<br>TC-051197 → TD-TC-051197.json<br>TC-051198 → TD-TC-051198.json<br>TC-051199 → TD-TC-051199.json<br>TC-051200 → TD-TC-051200.json<br>TC-051201 → TD-TC-051201.json<br>TC-051202 → TD-TC-051202.json<br>TC-051204 → TD-TC-051204.json<br>TC-051205 → TD-TC-051205.json<br>TC-051206 → TD-TC-051206.json<br>TC-051207 → TD-TC-051207.json<br>TC-051213 → TD-TC-051213.json<br>TC-051215 → TD-TC-051215.json<br>TC-051216 → TD-TC-051216.json<br>TC-051217 → TD-TC-051217.json<br>TC-051218 → TD-TC-051218.step1.purchase.json, TD-TC-051218.step2.reversal.json<br>TC-051219 → TD-TC-051219.step1.purchase.json, TD-TC-051219.step2.timeout-reversal.json<br>TC-051222 → TD-TC-051222.step1.purchase.json, TD-TC-051222.step2.timeout-reversal.json<br>TC-051223 → TD-TC-051223.step1.purchase.json, TD-TC-051223.step2.timeout-reversal.json<br>TC-051224 → TD-TC-051224.step1.purchase.json, TD-TC-051224.step2.timeout-reversal.json, TD-TC-051224.step3.timeout-reversal.json, TD-TC-051224.step4.timeout-reversal.json<br>TC-051225 → TD-TC-051225.step1.purchase.json, TD-TC-051225.step2.reversal.json, TD-TC-051225.step3.totals.json<br>TC-051226 → TD-TC-051226.step1.purchase.json, TD-TC-051226.step2.totals.json<br>TC-051227 → TD-TC-051227.json<br>TC-051228 → TD-TC-051228.json<br>TC-051230 → TD-TC-051230.step1.auth-only.json, TD-TC-051230.step2.completion.json<br>TC-051231 → TD-TC-051231.json<br>TC-051234 → TD-TC-051234.step1.auth-only.json, TD-TC-051234.step2.completion.json<br>TC-051235 → TD-TC-051235.step1.auth-only.json, TD-TC-051235.step2.completion.json, TD-TC-051235.step3.reversal.json<br>TC-051236 → TD-TC-051236.step1.auth-only.json, TD-TC-051236.step2.completion.json, TD-TC-051236.step3.timeout-reversal.json<br>TC-051237 → TD-TC-051237.step1.auth-only.json, TD-TC-051237.step2.completion.json<br>TC-051238 → TD-TC-051238.step1.auth-only.json, TD-TC-051238.step2.completion.json<br>TC-051239 → TD-TC-051239.step1.auth-only.json, TD-TC-051239.step2.completion.json, TD-TC-051239.step3.totals.json<br>TC-051240 → TD-TC-051240.step1.auth-only.json, TD-TC-051240.step2.totals.json<br>TC-051244 → TD-TC-051244.json<br>TC-051247 → TD-TC-051247.step1.auth-only.json, TD-TC-051247.step2.completion.json<br>TC-051248 → TD-TC-051248.step1.auth-only.json, TD-TC-051248.step2.completion.json, TD-TC-051248.step3.reversal.json<br>TC-051249 → TD-TC-051249.step1.auth-only.json, TD-TC-051249.step2.completion.json, TD-TC-051249.step3.timeout-reversal.json<br>TC-051250 → TD-TC-051250.step1.auth-only.json, TD-TC-051250.step2.completion.json<br>TC-051251 → TD-TC-051251.step1.auth-only.json, TD-TC-051251.step2.completion.json<br>TC-051252 → TD-TC-051252.step1.auth-only.json, TD-TC-051252.step2.completion.json, TD-TC-051252.step3.totals.json<br>TC-051253 → TD-TC-051253.step1.auth-only.json, TD-TC-051253.step2.totals.json<br>TC-051257 → TD-TC-051257.json<br>TC-051260 → TD-TC-051260.step1.auth-only.json, TD-TC-051260.step2.completion.json<br>TC-051261 → TD-TC-051261.step1.auth-only.json, TD-TC-051261.step2.completion.json, TD-TC-051261.step3.reversal.json<br>TC-051262 → TD-TC-051262.step1.auth-only.json, TD-TC-051262.step2.completion.json, TD-TC-051262.step3.timeout-reversal.json<br>TC-051263 → TD-TC-051263.step1.auth-only.json, TD-TC-051263.step2.completion.json<br>TC-051264 → TD-TC-051264.step1.auth-only.json, TD-TC-051264.step2.completion.json<br>TC-051265 → TD-TC-051265.step1.auth-only.json, TD-TC-051265.step2.completion.json, TD-TC-051265.step3.totals.json<br>TC-051266 → TD-TC-051266.step1.auth-only.json, TD-TC-051266.step2.totals.json<br>TC-051270 → TD-TC-051270.json<br>TC-051273 → TD-TC-051273.step1.auth-only.json, TD-TC-051273.step2.completion.json<br>TC-051274 → TD-TC-051274.step1.auth-only.json, TD-TC-051274.step2.completion.json, TD-TC-051274.step3.reversal.json<br>TC-051275 → TD-TC-051275.step1.auth-only.json, TD-TC-051275.step2.completion.json, TD-TC-051275.step3.timeout-reversal.json<br>TC-051276 → TD-TC-051276.step1.auth-only.json, TD-TC-051276.step2.completion.json<br>TC-051277 → TD-TC-051277.step1.auth-only.json, TD-TC-051277.step2.completion.json<br>TC-051278 → TD-TC-051278.step1.auth-only.json, TD-TC-051278.step2.completion.json, TD-TC-051278.step3.totals.json<br>TC-051279 → TD-TC-051279.step1.auth-only.json, TD-TC-051279.step2.totals.json<br>TC-051283 → TD-TC-051283.json<br>TC-051286 → TD-TC-051286.step1.auth-only.json, TD-TC-051286.step2.completion.json<br>TC-051287 → TD-TC-051287.step1.auth-only.json, TD-TC-051287.step2.completion.json, TD-TC-051287.step3.reversal.json<br>TC-051288 → TD-TC-051288.step1.auth-only.json, TD-TC-051288.step2.completion.json, TD-TC-051288.step3.timeout-reversal.json<br>TC-051289 → TD-TC-051289.step1.auth-only.json, TD-TC-051289.step2.completion.json<br>TC-051290 → TD-TC-051290.step1.auth-only.json, TD-TC-051290.step2.completion.json<br>TC-051291 → TD-TC-051291.step1.auth-only.json, TD-TC-051291.step2.completion.json, TD-TC-051291.step3.totals.json<br>TC-051292 → TD-TC-051292.step1.auth-only.json, TD-TC-051292.step2.totals.json<br>TC-051295 → TD-TC-051295.json<br>TC-051298 → TD-TC-051298.step1.auth-only.json, TD-TC-051298.step2.completion.json<br>TC-051299 → TD-TC-051299.step1.auth-only.json, TD-TC-051299.step2.completion.json, TD-TC-051299.step3.reversal.json<br>TC-051300 → TD-TC-051300.step1.auth-only.json, TD-TC-051300.step2.completion.json, TD-TC-051300.step3.timeout-reversal.json<br>TC-051301 → TD-TC-051301.step1.auth-only.json, TD-TC-051301.step2.completion.json<br>TC-051302 → TD-TC-051302.step1.auth-only.json, TD-TC-051302.step2.completion.json<br>TC-051303 → TD-TC-051303.step1.auth-only.json, TD-TC-051303.step2.completion.json, TD-TC-051303.step3.totals.json<br>TC-051304 → TD-TC-051304.step1.auth-only.json, TD-TC-051304.step2.totals.json<br>TC-051308 → TD-TC-051308.json<br>TC-051309 → TD-TC-051309.json<br>TC-051310 → TD-TC-051310.json<br>TC-051311 → TD-TC-051311.json<br>TC-051312 → TD-TC-051312.json<br>TC-051313 → TD-TC-051313.json<br>TC-051317 → TD-TC-051317.json<br>TC-051320 → TD-TC-051320.json<br>TC-051323 → TD-TC-051323.json<br>TC-051326 → TD-TC-051326.json<br>TC-051329 → TD-TC-051329.json<br>TC-051330 → TD-TC-051330.json<br>TC-051332 → TD-TC-051332.json<br>TC-051333 → TD-TC-051333.json<br>TC-051335 → TD-TC-051335.json<br>TC-051336 → TD-TC-051336.json<br>TC-051338 → TD-TC-051338.json<br>TC-051339 → TD-TC-051339.json<br>TC-051341 → TD-TC-051341.json<br>TC-051342 → TD-TC-051342.json<br>TC-051364 → TD-TC-051364.json<br>TC-051365 → TD-TC-051365.json<br>TC-051366 → TD-TC-051366.json<br>TC-051367 → TD-TC-051367.json<br>TC-051368 → TD-TC-051368.json<br>TC-051369 → TD-TC-051369.json<br>TC-051370 → TD-TC-051370.json<br>TC-051371 → TD-TC-051371.json<br>TC-051372 → TD-TC-051372.json<br>TC-051373 → TD-TC-051373.json<br>TC-051374 → TD-TC-051374.json<br>TC-051375 → TD-TC-051375.json<br>TC-051376 → TD-TC-051376.json<br>TC-051377 → TD-TC-051377.json<br>TC-051378 → TD-TC-051378.json<br>TC-051379 → TD-TC-051379.json<br>TC-051380 → TD-TC-051380.json<br>TC-051381 → TD-TC-051381.json<br>TC-051382 → TD-TC-051382.json<br>TC-051383 → TD-TC-051383.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051023.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051024** (BR96_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051024.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5561491056250351`**<br>• **Card Discretionary Block Data** = **`30111014236810276812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510241`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-051024.json line 10](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051024.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-051164 → TD-TC-051164.json<br>TC-051165 → TD-TC-051165.json<br>TC-051166 → TD-TC-051166.json<br>TC-051167 → TD-TC-051167.json<br>TC-051168 → TD-TC-051168.json<br>TC-051169 → TD-TC-051169.json<br>TC-051171 → TD-TC-051171.json<br>TC-051172 → TD-TC-051172.json<br>TC-051173 → TD-TC-051173.json<br>TC-051174 → TD-TC-051174.json<br>TC-051180 → TD-TC-051180.json<br>TC-051181 → TD-TC-051181.json<br>TC-051182 → TD-TC-051182.json<br>TC-051183 → TD-TC-051183.step1.purchase.json, TD-TC-051183.step2.reversal.json<br>TC-051184 → TD-TC-051184.step1.purchase.json, TD-TC-051184.step2.timeout-reversal.json<br>TC-051187 → TD-TC-051187.step1.purchase.json, TD-TC-051187.step2.timeout-reversal.json<br>TC-051188 → TD-TC-051188.step1.purchase.json, TD-TC-051188.step2.timeout-reversal.json<br>TC-051189 → TD-TC-051189.step1.purchase.json, TD-TC-051189.step2.timeout-reversal.json, TD-TC-051189.step3.timeout-reversal.json, TD-TC-051189.step4.timeout-reversal.json<br>TC-051190 → TD-TC-051190.step1.purchase.json, TD-TC-051190.step2.reversal.json, TD-TC-051190.step3.totals.json<br>TC-051191 → TD-TC-051191.step1.purchase.json, TD-TC-051191.step2.totals.json<br>TC-051192 → TD-TC-051192.json<br>TC-051193 → TD-TC-051193.json<br>TC-051196 → TD-TC-051196.json<br>TC-051283 → TD-TC-051283.json<br>TC-051286 → TD-TC-051286.step1.auth-only.json, TD-TC-051286.step2.completion.json<br>TC-051287 → TD-TC-051287.step1.auth-only.json, TD-TC-051287.step2.completion.json, TD-TC-051287.step3.reversal.json<br>TC-051288 → TD-TC-051288.step1.auth-only.json, TD-TC-051288.step2.completion.json, TD-TC-051288.step3.timeout-reversal.json<br>TC-051289 → TD-TC-051289.step1.auth-only.json, TD-TC-051289.step2.completion.json<br>TC-051290 → TD-TC-051290.step1.auth-only.json, TD-TC-051290.step2.completion.json<br>TC-051291 → TD-TC-051291.step1.auth-only.json, TD-TC-051291.step2.completion.json, TD-TC-051291.step3.totals.json<br>TC-051292 → TD-TC-051292.step1.auth-only.json, TD-TC-051292.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564363869143510`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`511641`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-051164.json line 58](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051164.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**18 TCs** (Main)<br>TC-051053 → TD-TC-051053.step1.purchase.json, TD-TC-051053.step2.totals.json<br>TC-051094 → TD-TC-051094.step1.purchase.json, TD-TC-051094.step2.totals.json<br>TC-051127 → TD-TC-051127.step1.purchase.json, TD-TC-051127.step2.totals.json<br>TC-051160 → TD-TC-051160.step1.purchase.json, TD-TC-051160.step2.totals.json<br>TC-051191 → TD-TC-051191.step1.purchase.json, TD-TC-051191.step2.totals.json<br>TC-051226 → TD-TC-051226.step1.purchase.json, TD-TC-051226.step2.totals.json<br>TC-051239 → TD-TC-051239.step1.auth-only.json, TD-TC-051239.step2.completion.json, TD-TC-051239.step3.totals.json<br>TC-051240 → TD-TC-051240.step1.auth-only.json, TD-TC-051240.step2.totals.json<br>TC-051252 → TD-TC-051252.step1.auth-only.json, TD-TC-051252.step2.completion.json, TD-TC-051252.step3.totals.json<br>TC-051253 → TD-TC-051253.step1.auth-only.json, TD-TC-051253.step2.totals.json<br>TC-051265 → TD-TC-051265.step1.auth-only.json, TD-TC-051265.step2.completion.json, TD-TC-051265.step3.totals.json<br>TC-051266 → TD-TC-051266.step1.auth-only.json, TD-TC-051266.step2.totals.json<br>TC-051278 → TD-TC-051278.step1.auth-only.json, TD-TC-051278.step2.completion.json, TD-TC-051278.step3.totals.json<br>TC-051279 → TD-TC-051279.step1.auth-only.json, TD-TC-051279.step2.totals.json<br>TC-051291 → TD-TC-051291.step1.auth-only.json, TD-TC-051291.step2.completion.json, TD-TC-051291.step3.totals.json<br>TC-051292 → TD-TC-051292.step1.auth-only.json, TD-TC-051292.step2.totals.json<br>TC-051303 → TD-TC-051303.step1.auth-only.json, TD-TC-051303.step2.completion.json, TD-TC-051303.step3.totals.json<br>TC-051304 → TD-TC-051304.step1.auth-only.json, TD-TC-051304.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051053** (BR96_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-051053.step1.purchase.json`, `TD-TC-051053.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051053.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560983612677243`**<br>• **Card Discretionary Block Data** = **`32011012256620574012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051053.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`Y54HK8TA`**<br>• **Software Version** = **`BLPAROOK`**<br>• **Firmware Version** = **`32K6CCRT`**<br>• **Sequence Number** = **`510532`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`FL  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'FL  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `FL  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-051053.step2.totals.json line 20](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051053.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-051062 → TD-TC-051062.json<br>TC-051368 → TD-TC-051368.json<br>TC-051378 → TD-TC-051378.json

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
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051062** (BR96_TS1_TC37)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-051062.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `001`<br>• **Account Number** = **`5567521516194866`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510621`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-051062.json line 23](<../../../../30_11_11_full_run/fleet_one_fleet/test_data/TD-TC-051062.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-051345 → TD-TC-051345.json<br>TC-051362 → TD-TC-051362.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051061.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "145 Enhanced Fleet Request Segment 999 C Contains data that applies to enhanced fleet offerings." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051345** (BR96_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture Enhanced Fleet Request omitted where requires it → declined"*<br>**Goal:** Enhanced Fleet Request (segment 145) omitted where p.290 requires it<br>**File:** `TD-TC-051345.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5564953545564889`**<br>• **Card Discretionary Block Data** = **`27101014771168059612`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`513451`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.290 (printed 12-73) does not mention Enhanced Fleet Request at all. The test case's own citation for p.290 (spec_basis, ATL105) reads "If no flags are present, this field should not be included." - it says nothing about Enhanced Fleet Request. Section 11.1 lists Segment 145 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Enhanced Fleet Request (segment 145) omitted where p.290 requires it`; expected Response Code `1`; `spec_basis[0]` = p.290: "If no flags are present, this field should not be included." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 292](<../../../../30_11_11_full_run/fleet_one_fleet/test_cases/test_cases.jsonl#L292>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**68 TCs** (Main)<br>TC-051045 → TD-TC-051045.step1.purchase.json, TD-TC-051045.step2.reversal.json<br>TC-051046 → TD-TC-051046.step1.purchase.json, TD-TC-051046.step2.timeout-reversal.json<br>TC-051047 → TD-TC-051047.step1.purchase.json, TD-TC-051047.step2.timeout-reversal.json, TD-TC-051047.step3.timeout-reversal.json<br>TC-051049 → TD-TC-051049.step1.purchase.json, TD-TC-051049.step2.timeout-reversal.json<br>TC-051050 → TD-TC-051050.step1.purchase.json, TD-TC-051050.step2.timeout-reversal.json<br>TC-051051 → TD-TC-051051.step1.purchase.json, TD-TC-051051.step2.timeout-reversal.json, TD-TC-051051.step3.timeout-reversal.json, TD-TC-051051.step4.timeout-reversal.json<br>TC-051052 → TD-TC-051052.step1.purchase.json, TD-TC-051052.step2.reversal.json, TD-TC-051052.step3.totals.json<br>TC-051059 → TD-TC-051059.json<br>TC-051062 → TD-TC-051062.json<br>TC-051064 → TD-TC-051064.json<br>TC-051086 → TD-TC-051086.step1.purchase.json, TD-TC-051086.step2.reversal.json<br>TC-051087 → TD-TC-051087.step1.purchase.json, TD-TC-051087.step2.timeout-reversal.json<br>TC-051088 → TD-TC-051088.step1.purchase.json, TD-TC-051088.step2.timeout-reversal.json, TD-TC-051088.step3.timeout-reversal.json<br>TC-051090 → TD-TC-051090.step1.purchase.json, TD-TC-051090.step2.timeout-reversal.json<br>TC-051091 → TD-TC-051091.step1.purchase.json, TD-TC-051091.step2.timeout-reversal.json<br>TC-051092 → TD-TC-051092.step1.purchase.json, TD-TC-051092.step2.timeout-reversal.json, TD-TC-051092.step3.timeout-reversal.json, TD-TC-051092.step4.timeout-reversal.json<br>TC-051093 → TD-TC-051093.step1.purchase.json, TD-TC-051093.step2.reversal.json, TD-TC-051093.step3.totals.json<br>TC-051119 → TD-TC-051119.step1.purchase.json, TD-TC-051119.step2.reversal.json<br>TC-051120 → TD-TC-051120.step1.purchase.json, TD-TC-051120.step2.timeout-reversal.json<br>TC-051121 → TD-TC-051121.step1.purchase.json, TD-TC-051121.step2.timeout-reversal.json, TD-TC-051121.step3.timeout-reversal.json<br>TC-051123 → TD-TC-051123.step1.purchase.json, TD-TC-051123.step2.timeout-reversal.json<br>TC-051124 → TD-TC-051124.step1.purchase.json, TD-TC-051124.step2.timeout-reversal.json<br>TC-051125 → TD-TC-051125.step1.purchase.json, TD-TC-051125.step2.timeout-reversal.json, TD-TC-051125.step3.timeout-reversal.json, TD-TC-051125.step4.timeout-reversal.json<br>TC-051126 → TD-TC-051126.step1.purchase.json, TD-TC-051126.step2.reversal.json, TD-TC-051126.step3.totals.json<br>TC-051152 → TD-TC-051152.step1.purchase.json, TD-TC-051152.step2.reversal.json<br>TC-051153 → TD-TC-051153.step1.purchase.json, TD-TC-051153.step2.timeout-reversal.json<br>TC-051154 → TD-TC-051154.step1.purchase.json, TD-TC-051154.step2.timeout-reversal.json, TD-TC-051154.step3.timeout-reversal.json<br>TC-051156 → TD-TC-051156.step1.purchase.json, TD-TC-051156.step2.timeout-reversal.json<br>TC-051157 → TD-TC-051157.step1.purchase.json, TD-TC-051157.step2.timeout-reversal.json<br>TC-051158 → TD-TC-051158.step1.purchase.json, TD-TC-051158.step2.timeout-reversal.json, TD-TC-051158.step3.timeout-reversal.json, TD-TC-051158.step4.timeout-reversal.json<br>TC-051159 → TD-TC-051159.step1.purchase.json, TD-TC-051159.step2.reversal.json, TD-TC-051159.step3.totals.json<br>TC-051183 → TD-TC-051183.step1.purchase.json, TD-TC-051183.step2.reversal.json<br>TC-051184 → TD-TC-051184.step1.purchase.json, TD-TC-051184.step2.timeout-reversal.json<br>TC-051185 → TD-TC-051185.step1.purchase.json, TD-TC-051185.step2.timeout-reversal.json, TD-TC-051185.step3.timeout-reversal.json<br>TC-051187 → TD-TC-051187.step1.purchase.json, TD-TC-051187.step2.timeout-reversal.json<br>TC-051188 → TD-TC-051188.step1.purchase.json, TD-TC-051188.step2.timeout-reversal.json<br>TC-051189 → TD-TC-051189.step1.purchase.json, TD-TC-051189.step2.timeout-reversal.json, TD-TC-051189.step3.timeout-reversal.json, TD-TC-051189.step4.timeout-reversal.json<br>TC-051190 → TD-TC-051190.step1.purchase.json, TD-TC-051190.step2.reversal.json, TD-TC-051190.step3.totals.json<br>TC-051218 → TD-TC-051218.step1.purchase.json, TD-TC-051218.step2.reversal.json<br>TC-051219 → TD-TC-051219.step1.purchase.json, TD-TC-051219.step2.timeout-reversal.json<br>TC-051220 → TD-TC-051220.step1.purchase.json, TD-TC-051220.step2.timeout-reversal.json, TD-TC-051220.step3.timeout-reversal.json<br>TC-051222 → TD-TC-051222.step1.purchase.json, TD-TC-051222.step2.timeout-reversal.json<br>TC-051223 → TD-TC-051223.step1.purchase.json, TD-TC-051223.step2.timeout-reversal.json<br>TC-051224 → TD-TC-051224.step1.purchase.json, TD-TC-051224.step2.timeout-reversal.json, TD-TC-051224.step3.timeout-reversal.json, TD-TC-051224.step4.timeout-reversal.json<br>TC-051225 → TD-TC-051225.step1.purchase.json, TD-TC-051225.step2.reversal.json, TD-TC-051225.step3.totals.json<br>TC-051235 → TD-TC-051235.step1.auth-only.json, TD-TC-051235.step2.completion.json, TD-TC-051235.step3.reversal.json<br>TC-051236 → TD-TC-051236.step1.auth-only.json, TD-TC-051236.step2.completion.json, TD-TC-051236.step3.timeout-reversal.json<br>TC-051248 → TD-TC-051248.step1.auth-only.json, TD-TC-051248.step2.completion.json, TD-TC-051248.step3.reversal.json<br>TC-051249 → TD-TC-051249.step1.auth-only.json, TD-TC-051249.step2.completion.json, TD-TC-051249.step3.timeout-reversal.json<br>TC-051261 → TD-TC-051261.step1.auth-only.json, TD-TC-051261.step2.completion.json, TD-TC-051261.step3.reversal.json<br>TC-051262 → TD-TC-051262.step1.auth-only.json, TD-TC-051262.step2.completion.json, TD-TC-051262.step3.timeout-reversal.json<br>TC-051274 → TD-TC-051274.step1.auth-only.json, TD-TC-051274.step2.completion.json, TD-TC-051274.step3.reversal.json<br>TC-051275 → TD-TC-051275.step1.auth-only.json, TD-TC-051275.step2.completion.json, TD-TC-051275.step3.timeout-reversal.json<br>TC-051287 → TD-TC-051287.step1.auth-only.json, TD-TC-051287.step2.completion.json, TD-TC-051287.step3.reversal.json<br>TC-051288 → TD-TC-051288.step1.auth-only.json, TD-TC-051288.step2.completion.json, TD-TC-051288.step3.timeout-reversal.json<br>TC-051299 → TD-TC-051299.step1.auth-only.json, TD-TC-051299.step2.completion.json, TD-TC-051299.step3.reversal.json<br>TC-051300 → TD-TC-051300.step1.auth-only.json, TD-TC-051300.step2.completion.json, TD-TC-051300.step3.timeout-reversal.json<br>TC-051315 → TD-TC-051315.step1.purchase.json, TD-TC-051315.step2.reversal.json, TD-TC-051315.step3.reversal.json<br>TC-051318 → TD-TC-051318.step1.purchase.json, TD-TC-051318.step2.reversal.json, TD-TC-051318.step3.reversal.json<br>TC-051321 → TD-TC-051321.step1.purchase.json, TD-TC-051321.step2.reversal.json, TD-TC-051321.step3.reversal.json<br>TC-051324 → TD-TC-051324.step1.purchase.json, TD-TC-051324.step2.reversal.json, TD-TC-051324.step3.reversal.json<br>TC-051327 → TD-TC-051327.step1.purchase.json, TD-TC-051327.step2.reversal.json, TD-TC-051327.step3.reversal.json<br>TC-051367 → TD-TC-051367.json<br>TC-051368 → TD-TC-051368.json<br>TC-051369 → TD-TC-051369.json<br>TC-051377 → TD-TC-051377.json<br>TC-051378 → TD-TC-051378.json<br>TC-051379 → TD-TC-051379.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-051023.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051045** (BR96_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-051045.step1.purchase.json`, `TD-TC-051045.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-051045.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560882265387888`**<br>• **Card Discretionary Block Data** = **`31111013971364531412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510451`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-051045.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5560882265387888`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510451`**<br>• **Approval Number** = **`CD4NQW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Fleet Data Segment (Segment 101)**, Length **`035`**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br>• **Product Code Data Segment (Segment 102)**, Length **`029`**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 20](<../../../../30_11_11_full_run/fleet_one_fleet/test_cases/test_cases.jsonl#L20>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-051024 → TD-TC-051024.json<br>TC-051031 → TD-TC-051031.json<br>TC-051040 → TD-TC-051040.json<br>TC-051065 → TD-TC-051065.json<br>TC-051072 → TD-TC-051072.json<br>TC-051081 → TD-TC-051081.json<br>TC-051098 → TD-TC-051098.json<br>TC-051105 → TD-TC-051105.json<br>TC-051114 → TD-TC-051114.json<br>TC-051131 → TD-TC-051131.json<br>TC-051138 → TD-TC-051138.json<br>TC-051147 → TD-TC-051147.json<br>TC-051164 → TD-TC-051164.json<br>TC-051171 → TD-TC-051171.json<br>TC-051180 → TD-TC-051180.json<br>TC-051197 → TD-TC-051197.json<br>TC-051204 → TD-TC-051204.json<br>TC-051213 → TD-TC-051213.json<br>TC-051345 → TD-TC-051345.json<br>TC-051346 → TD-TC-051346.json<br>TC-051347 → TD-TC-051347.json<br>TC-051348 → TD-TC-051348.json<br>TC-051349 → TD-TC-051349.json<br>TC-051350 → TD-TC-051350.json<br>TC-051351 → TD-TC-051351.json<br>TC-051352 → TD-TC-051352.json<br>TC-051353 → TD-TC-051353.json<br>TC-051354 → TD-TC-051354.json<br>TC-051355 → TD-TC-051355.json<br>TC-051356 → TD-TC-051356.json<br>TC-051357 → TD-TC-051357.json<br>TC-051359 → TD-TC-051359.json<br>TC-051360 → TD-TC-051360.json<br>TC-051361 → TD-TC-051361.json<br>TC-051362 → TD-TC-051362.json<br>TC-051363 → TD-TC-051363.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051024** (BR96_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051024.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561491056250351`**<br>• **Card Discretionary Block Data** = **`30111014236810276812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`510241`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/fleet_one_fleet/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-051023`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 → Product Code / Segment 111 Table 078.**<br><br>Worklist main A1 (30-11): opened TC-051023, TC-051024, TC-051025; a Non-Fuel product is sent in DS 102 without Table 078, but the rule stresses MasterCard Enhanced Fleet EMV and these are magstripe fleet cards (type 001) - whether Table 078 is required here needs SME.<br><br>**Action:** Table 078 sub-table 14 for Non-Fuel products (scope per brand unclear)<br><br>**Recorded review:** `84b178e4`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051023** (BR96_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-051023.step1.purchase.json`, `TD-TC-051023.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 → Product Code / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `Seg 102 Product Code 400 (Appendix F: General merchandise); no Table 078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TC-051023, TC-051024, TC-051025; a Non-Fuel product is sent in DS 102 without Table 078, but the rule stresses MasterCard Enhanced Fleet EMV and these are magstripe fleet cards (type 001) - whether Table 078 is required here needs SME. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 for Non-Fuel products (scope per brand unclear)

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-051164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 034 (response); request Segment 111 Table 049.**<br><br>Worklist main A8 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-046 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 034 returned by the host only under the rule's condition<br><br>**Recorded review:** `64818bb9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 034 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-046 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 034 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-051164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 038 (response); request Segment 111 Table 049.**<br><br>Worklist main A9 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-051 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 038 returned by the host only under the rule's condition<br><br>**Recorded review:** `0b11ade0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 038 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-051 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 038 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-051164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 039 (response); request Segment 111 Table 049.**<br><br>Worklist main A10 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 039 returned by the host only under the rule's condition<br><br>**Recorded review:** `90635ac0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 039 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 039 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-051164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 044 (response); request Segment 111 Table 049.**<br><br>Worklist main A11 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-060 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 044 returned by the host only under the rule's condition<br><br>**Recorded review:** `9dffda5d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 044 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-060 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 044 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-051164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 045 (response); request Segment 111 Table 049.**<br><br>Worklist main A12 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 045 returned by the host only under the rule's condition<br><br>**Recorded review:** `e8acb9a7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 045 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 045 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-051164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 046 (response); request Segment 111 Table 049.**<br><br>Worklist main A13 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-062 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 046 returned by the host only under the rule's condition<br><br>**Recorded review:** `9bbeccd9`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 046 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-062 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 046 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-051164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 047 (response); request Segment 111 Table 049.**<br><br>Worklist main A14 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-063 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 047 returned by the host only under the rule's condition<br><br>**Recorded review:** `f9710f84`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 047 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TC-051164, TC-051165, TC-051166; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-063 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 047 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-051036`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-051036; the validator's expectation of 020 Credit does not fit a fleet card, but Appendix E 2b (compendium p.274) has 071 'Fleet One' besides 001 'BUYPASS fleet' - which card type this program must send needs SME.<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `1be8bb06`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051036** (BR96_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-051036.step1.purchase.json`, `TD-TC-051036.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001 BUYPASS fleet)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-051036; the validator's expectation of 020 Credit does not fit a fleet card, but Appendix E 2b (compendium p.274) has 071 'Fleet One' besides 001 'BUYPASS fleet' - which card type this program must send needs SME. ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-051023`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-051023; the validator's expectation of 020 Credit does not fit a fleet card, but Appendix E 2b (compendium p.274) has 071 'Fleet One' besides 001 'BUYPASS fleet' - which card type this program must send needs SME.<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `5fa965b2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051023** (BR96_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-051023.step1.purchase.json`, `TD-TC-051023.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001 (card type 001 BUYPASS fleet)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-051023; the validator's expectation of 020 Credit does not fit a fleet card, but Appendix E 2b (compendium p.274) has 071 'Fleet One' besides 001 'BUYPASS fleet' - which card type this program must send needs SME. ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-051061`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-051061 (Transaction Type C, card type 001). The validator cites the credit-card list (Section 10.1.2), which does not cover fleet; ATL105 Section 10.6 (PDF p.121) refers fleet processing to separate BUYPASS fleet documents, so ATL105 decides neither way.<br><br>**Action:** an ATL105 rule for fleet supported transactions<br><br>**Recorded review:** `267ceedf`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051061** (BR96_TS1_TC36)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Fleet One Fleet card (transaction not supported) → declined<br>**File:** `TD-TC-051061.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported on a fleet card` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-051061 (Transaction Type C, card type 001). The validator cites the credit-card list (Section 10.1.2), which does not cover fleet; ATL105 Section 10.6 (PDF p.121) refers fleet processing to separate BUYPASS fleet documents, so ATL105 decides neither way. ⚠️<br><br>**Step 4: Action.** an ATL105 rule for fleet supported transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-051037`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both steps of TC-051037; a genuine 'different terminal' reversal using a generated identifier - an environment value BUYPASS must set up (BA/dev filter), not decidable from the files.<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `2a21bc00`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051037** (BR96_TS1_TC14)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-051037.step1.purchase.json`, `TD-TC-051037.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1: JX41894821001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps of TC-051037; a genuine 'different terminal' reversal using a generated identifier - an environment value BUYPASS must set up (BA/dev filter), not decidable from the files. ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-051023`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-051023 (purchase then reversal); several acceptable codes without a stated host setup - precedent NEEDS_SME.<br><br>**Action:** one stated Response Code per step<br><br>**Recorded review:** `f76b8f32`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051023** (BR96_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-051023.step1.purchase.json`, `TD-TC-051023.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `tier INFER, value null (any of 0, 2)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-051023 (purchase then reversal); several acceptable codes without a stated host setup - precedent NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-051164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-051164 (Table 005 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `ef6740bc`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051164** (BR96_TS5_TC3)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-051164.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0528` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-051164 (Table 005 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-051239`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): opened all steps of TC-051239; CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion.<br><br>**Action:** BUYPASS to state whether the AO bucket is sent after completion<br><br>**Recorded review:** `f78410a8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/fleet_one_fleet/Fleet_One_Fleet_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-051239** (BR96_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Fleet One Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-051239.step1.auth-only.json`, `TD-TC-051239.step2.completion.json`, `TD-TC-051239.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → Card Label`<br><br>**Step 2: What the test data sends / setup.** `FL  count 00001 amount 00000000 (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened all steps of TC-051239; CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion. ⚠️<br><br>**Step 4: Action.** BUYPASS to state whether the AO bucket is sent after completion

</td>
</tr>
</tbody>
</table>
