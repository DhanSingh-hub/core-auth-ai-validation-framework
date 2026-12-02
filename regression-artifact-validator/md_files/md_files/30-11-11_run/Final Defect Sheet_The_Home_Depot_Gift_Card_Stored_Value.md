# Run Set 30-11-2026: Defect Sheet (The Home Depot Gift Card Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-587408a3ed`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `the_home_depot_gift_card_stored_value:main:20261201-155741-b34607` (status `finalized`)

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

**Main:** [The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md>)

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
<tr>
<td align="left" valign="top">

29-30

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (14 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-28

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

29-30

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

Generated from the finalized batch(es) `the_home_depot_gift_card_stored_value@20261201-155741-b34607`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-036074 → TD-TC-036074.step1.purchase.json, TD-TC-036074.step2.reversal.json<br>TC-036075 → TD-TC-036075.step1.purchase.json, TD-TC-036075.step2.reversal.json<br>TC-036076 → TD-TC-036076.step1.purchase.json, TD-TC-036076.step2.timeout-reversal.json<br>TC-036077 → TD-TC-036077.step1.purchase.json, TD-TC-036077.step2.timeout-reversal.json<br>TC-036079 → TD-TC-036079.step1.purchase.json, TD-TC-036079.step2.reversal.json<br>TC-036080 → TD-TC-036080.step1.purchase.json, TD-TC-036080.step2.timeout-reversal.json<br>TC-036081 → TD-TC-036081.step1.purchase.json, TD-TC-036081.step2.timeout-reversal.json, TD-TC-036081.step3.timeout-reversal.json<br>TC-036082 → TD-TC-036082.step1.purchase.json, TD-TC-036082.step2.timeout-reversal.json<br>TC-036083 → TD-TC-036083.step1.purchase.json, TD-TC-036083.step2.timeout-reversal.json<br>TC-036084 → TD-TC-036084.step1.purchase.json, TD-TC-036084.step2.timeout-reversal.json<br>TC-036085 → TD-TC-036085.step1.purchase.json, TD-TC-036085.step2.timeout-reversal.json, TD-TC-036085.step3.timeout-reversal.json, TD-TC-036085.step4.timeout-reversal.json<br>TC-036086 → TD-TC-036086.step1.purchase.json, TD-TC-036086.step2.reversal.json, TD-TC-036086.step3.totals.json<br>TC-036090 → TD-TC-036090.step1.purchase.json, TD-TC-036090.step2.reversal.json<br>TC-036091 → TD-TC-036091.step1.purchase.json, TD-TC-036091.step2.reversal.json<br>TC-036092 → TD-TC-036092.step1.purchase.json, TD-TC-036092.step2.timeout-reversal.json<br>TC-036093 → TD-TC-036093.step1.purchase.json, TD-TC-036093.step2.timeout-reversal.json<br>TC-036095 → TD-TC-036095.step1.purchase.json, TD-TC-036095.step2.reversal.json<br>TC-036096 → TD-TC-036096.step1.purchase.json, TD-TC-036096.step2.timeout-reversal.json<br>TC-036097 → TD-TC-036097.step1.purchase.json, TD-TC-036097.step2.timeout-reversal.json, TD-TC-036097.step3.timeout-reversal.json<br>TC-036098 → TD-TC-036098.step1.purchase.json, TD-TC-036098.step2.timeout-reversal.json<br>TC-036099 → TD-TC-036099.step1.purchase.json, TD-TC-036099.step2.timeout-reversal.json<br>TC-036100 → TD-TC-036100.step1.purchase.json, TD-TC-036100.step2.timeout-reversal.json<br>TC-036101 → TD-TC-036101.step1.purchase.json, TD-TC-036101.step2.timeout-reversal.json, TD-TC-036101.step3.timeout-reversal.json, TD-TC-036101.step4.timeout-reversal.json<br>TC-036102 → TD-TC-036102.step1.purchase.json, TD-TC-036102.step2.reversal.json, TD-TC-036102.step3.totals.json<br>TC-036106 → TD-TC-036106.step1.purchase.json, TD-TC-036106.step2.reversal.json<br>TC-036107 → TD-TC-036107.step1.purchase.json, TD-TC-036107.step2.reversal.json<br>TC-036108 → TD-TC-036108.step1.purchase.json, TD-TC-036108.step2.timeout-reversal.json<br>TC-036109 → TD-TC-036109.step1.purchase.json, TD-TC-036109.step2.timeout-reversal.json<br>TC-036111 → TD-TC-036111.step1.purchase.json, TD-TC-036111.step2.reversal.json<br>TC-036112 → TD-TC-036112.step1.purchase.json, TD-TC-036112.step2.timeout-reversal.json<br>TC-036113 → TD-TC-036113.step1.purchase.json, TD-TC-036113.step2.timeout-reversal.json, TD-TC-036113.step3.timeout-reversal.json<br>TC-036114 → TD-TC-036114.step1.purchase.json, TD-TC-036114.step2.timeout-reversal.json<br>TC-036115 → TD-TC-036115.step1.purchase.json, TD-TC-036115.step2.timeout-reversal.json<br>TC-036116 → TD-TC-036116.step1.purchase.json, TD-TC-036116.step2.timeout-reversal.json<br>TC-036117 → TD-TC-036117.step1.purchase.json, TD-TC-036117.step2.timeout-reversal.json, TD-TC-036117.step3.timeout-reversal.json, TD-TC-036117.step4.timeout-reversal.json<br>TC-036118 → TD-TC-036118.step1.purchase.json, TD-TC-036118.step2.reversal.json, TD-TC-036118.step3.totals.json<br>TC-036298 → TD-TC-036298.step1.auth-only.json, TD-TC-036298.step2.cancellation.json<br>TC-036299 → TD-TC-036299.step1.auth-only.json, TD-TC-036299.step2.cancellation.json<br>TC-036304 → TD-TC-036304.step1.auth-only.json, TD-TC-036304.step2.cancellation.json<br>TC-036306 → TD-TC-036306.step1.auth-only.json, TD-TC-036306.step2.completion.json, TD-TC-036306.step3.reversal.json<br>TC-036307 → TD-TC-036307.step1.auth-only.json, TD-TC-036307.step2.completion.json, TD-TC-036307.step3.timeout-reversal.json<br>TC-036310 → TD-TC-036310.step1.auth-only.json, TD-TC-036310.step2.cancellation.json, TD-TC-036310.step3.cancellation.json<br>TC-036311 → TD-TC-036311.step1.auth-only.json, TD-TC-036311.step2.cancellation.json, TD-TC-036311.step3.totals.json<br>TC-036331 → TD-TC-036331.step1.auth-only.json, TD-TC-036331.step2.cancellation.json<br>TC-036332 → TD-TC-036332.step1.auth-only.json, TD-TC-036332.step2.cancellation.json<br>TC-036337 → TD-TC-036337.step1.auth-only.json, TD-TC-036337.step2.cancellation.json<br>TC-036339 → TD-TC-036339.step1.auth-only.json, TD-TC-036339.step2.completion.json, TD-TC-036339.step3.reversal.json<br>TC-036340 → TD-TC-036340.step1.auth-only.json, TD-TC-036340.step2.completion.json, TD-TC-036340.step3.timeout-reversal.json<br>TC-036343 → TD-TC-036343.step1.auth-only.json, TD-TC-036343.step2.cancellation.json, TD-TC-036343.step3.cancellation.json<br>TC-036344 → TD-TC-036344.step1.auth-only.json, TD-TC-036344.step2.cancellation.json, TD-TC-036344.step3.totals.json<br>TC-036364 → TD-TC-036364.step1.auth-only.json, TD-TC-036364.step2.cancellation.json<br>TC-036365 → TD-TC-036365.step1.auth-only.json, TD-TC-036365.step2.cancellation.json<br>TC-036369 → TD-TC-036369.step1.auth-only.json, TD-TC-036369.step2.cancellation.json<br>TC-036371 → TD-TC-036371.step1.auth-only.json, TD-TC-036371.step2.completion.json, TD-TC-036371.step3.reversal.json<br>TC-036372 → TD-TC-036372.step1.auth-only.json, TD-TC-036372.step2.completion.json, TD-TC-036372.step3.timeout-reversal.json<br>TC-036375 → TD-TC-036375.step1.auth-only.json, TD-TC-036375.step2.cancellation.json, TD-TC-036375.step3.cancellation.json<br>TC-036376 → TD-TC-036376.step1.auth-only.json, TD-TC-036376.step2.cancellation.json, TD-TC-036376.step3.totals.json<br>TC-036594 → TD-TC-036594.step1.purchase.json, TD-TC-036594.step2.reversal.json, TD-TC-036594.step3.reversal.json<br>TC-036596 → TD-TC-036596.step1.purchase.json, TD-TC-036596.step2.reversal.json, TD-TC-036596.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-036074.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1132' (November 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3211'; the file repeats '1132', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3211 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036074** (BR60_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036074.step1.purchase.json`, `TD-TC-036074.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036074.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5567296537476119`**<br>• **Card Discretionary Block Data** = **`1132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-036074.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5567296537476119`**<br>• **Card Discretionary Block Data** = **`1132`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`E3FST9`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-036074.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1132' (November 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3211'; the file repeats '1132', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `1132` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3211` - the expiry as YYMM (the original's MMYY `1132` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3211 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-036074.step2.reversal.json line 15](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036074.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-036019 → TD-TC-036019.step1.purchase.json, TD-TC-036019.step2.reversal.json, TD-TC-036019.step3.totals.json<br>TC-036020 → TD-TC-036020.step1.purchase.json, TD-TC-036020.step2.totals.json<br>TC-036036 → TD-TC-036036.step1.purchase.json, TD-TC-036036.step2.reversal.json, TD-TC-036036.step3.totals.json<br>TC-036037 → TD-TC-036037.step1.purchase.json, TD-TC-036037.step2.totals.json<br>TC-036054 → TD-TC-036054.step1.purchase.json, TD-TC-036054.step2.reversal.json, TD-TC-036054.step3.totals.json<br>TC-036055 → TD-TC-036055.step1.purchase.json, TD-TC-036055.step2.totals.json<br>TC-036070 → TD-TC-036070.step1.purchase.json, TD-TC-036070.step2.reversal.json, TD-TC-036070.step3.totals.json<br>TC-036071 → TD-TC-036071.step1.purchase.json, TD-TC-036071.step2.totals.json<br>TC-036086 → TD-TC-036086.step1.purchase.json, TD-TC-036086.step2.reversal.json, TD-TC-036086.step3.totals.json<br>TC-036087 → TD-TC-036087.step1.purchase.json, TD-TC-036087.step2.totals.json<br>TC-036102 → TD-TC-036102.step1.purchase.json, TD-TC-036102.step2.reversal.json, TD-TC-036102.step3.totals.json<br>TC-036103 → TD-TC-036103.step1.purchase.json, TD-TC-036103.step2.totals.json<br>TC-036118 → TD-TC-036118.step1.purchase.json, TD-TC-036118.step2.reversal.json, TD-TC-036118.step3.totals.json<br>TC-036119 → TD-TC-036119.step1.purchase.json, TD-TC-036119.step2.totals.json<br>TC-036134 → TD-TC-036134.step1.purchase.json, TD-TC-036134.step2.reversal.json, TD-TC-036134.step3.totals.json<br>TC-036135 → TD-TC-036135.step1.purchase.json, TD-TC-036135.step2.totals.json<br>TC-036165 → TD-TC-036165.step1.auth-only.json, TD-TC-036165.step2.completion.json, TD-TC-036165.step3.totals.json<br>TC-036166 → TD-TC-036166.step1.auth-only.json, TD-TC-036166.step2.totals.json<br>TC-036205 → TD-TC-036205.step1.auth-only.json, TD-TC-036205.step2.completion.json, TD-TC-036205.step3.totals.json<br>TC-036206 → TD-TC-036206.step1.auth-only.json, TD-TC-036206.step2.totals.json<br>TC-036241 → TD-TC-036241.step1.auth-only.json, TD-TC-036241.step2.completion.json, TD-TC-036241.step3.totals.json<br>TC-036242 → TD-TC-036242.step1.auth-only.json, TD-TC-036242.step2.totals.json<br>TC-036279 → TD-TC-036279.step1.auth-only.json, TD-TC-036279.step2.completion.json, TD-TC-036279.step3.totals.json<br>TC-036280 → TD-TC-036280.step1.auth-only.json, TD-TC-036280.step2.totals.json<br>TC-036312 → TD-TC-036312.step1.auth-only.json, TD-TC-036312.step2.completion.json, TD-TC-036312.step3.totals.json<br>TC-036313 → TD-TC-036313.step1.auth-only.json, TD-TC-036313.step2.totals.json<br>TC-036345 → TD-TC-036345.step1.auth-only.json, TD-TC-036345.step2.completion.json, TD-TC-036345.step3.totals.json<br>TC-036346 → TD-TC-036346.step1.auth-only.json, TD-TC-036346.step2.totals.json<br>TC-036377 → TD-TC-036377.step1.auth-only.json, TD-TC-036377.step2.completion.json, TD-TC-036377.step3.totals.json<br>TC-036378 → TD-TC-036378.step1.auth-only.json, TD-TC-036378.step2.totals.json<br>TC-036411 → TD-TC-036411.step1.auth-only.json, TD-TC-036411.step2.completion.json, TD-TC-036411.step3.totals.json<br>TC-036412 → TD-TC-036412.step1.auth-only.json, TD-TC-036412.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** CC bucket left out (count 0), grand total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036019** (BR60_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-036019.step1.purchase.json`, `TD-TC-036019.step2.reversal.json`, `TD-TC-036019.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036019.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560907595045789`**<br>• **Card Discretionary Block Data** = **`28112019729422245610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360191`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036019.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560907595045789`**<br>• **Card Discretionary Block Data** = **`2811`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360191`**<br>• **Approval Number** = **`B6QOXA`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-036019.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`DMZ7J7Z1`**<br>• **Software Version** = **`LJVQXQM6`**<br>• **Firmware Version** = **`D2B0WN9C`**<br>• **Sequence Number** = **`360192`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** CC bucket left out (count 0), grand total 00000000<br><br>**Check by hand:** step 3, [TD-TC-036019.step3.totals.json line 5](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036019.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-036641 → TD-TC-036641.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-036641.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533733344274106' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** 24-character Account Number<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036641** (BR60_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-036641.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533733344274106`** ❌<br>• **Card Discretionary Block Data** = **`31022013240361878510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366411`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-036641.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533733344274106' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5533733344274106` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** 24-character Account Number<br><br>**Check by hand:** step 1, [TD-TC-036641.json line 14](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036641.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-036008 → TD-TC-036008.step1.purchase.json, TD-TC-036008.step2.reversal.json<br>TC-036009 → TD-TC-036009.step1.purchase.json, TD-TC-036009.step2.timeout-reversal.json<br>TC-036010 → TD-TC-036010.step1.purchase.json, TD-TC-036010.step2.timeout-reversal.json<br>TC-036014 → TD-TC-036014.step1.purchase.json, TD-TC-036014.step2.timeout-reversal.json, TD-TC-036014.step3.timeout-reversal.json<br>TC-036015 → TD-TC-036015.step1.purchase.json, TD-TC-036015.step2.timeout-reversal.json<br>TC-036024 → TD-TC-036024.step1.purchase.json, TD-TC-036024.step2.reversal.json<br>TC-036025 → TD-TC-036025.step1.purchase.json, TD-TC-036025.step2.reversal.json<br>TC-036026 → TD-TC-036026.step1.purchase.json, TD-TC-036026.step2.timeout-reversal.json<br>TC-036027 → TD-TC-036027.step1.purchase.json, TD-TC-036027.step2.timeout-reversal.json<br>TC-036031 → TD-TC-036031.step1.purchase.json, TD-TC-036031.step2.timeout-reversal.json, TD-TC-036031.step3.timeout-reversal.json<br>TC-036032 → TD-TC-036032.step1.purchase.json, TD-TC-036032.step2.timeout-reversal.json<br>TC-036042 → TD-TC-036042.step1.purchase.json, TD-TC-036042.step2.reversal.json<br>TC-036043 → TD-TC-036043.step1.purchase.json, TD-TC-036043.step2.reversal.json<br>TC-036044 → TD-TC-036044.step1.purchase.json, TD-TC-036044.step2.timeout-reversal.json<br>TC-036045 → TD-TC-036045.step1.purchase.json, TD-TC-036045.step2.timeout-reversal.json<br>TC-036049 → TD-TC-036049.step1.purchase.json, TD-TC-036049.step2.timeout-reversal.json, TD-TC-036049.step3.timeout-reversal.json<br>TC-036050 → TD-TC-036050.step1.purchase.json, TD-TC-036050.step2.timeout-reversal.json<br>TC-036058 → TD-TC-036058.step1.purchase.json, TD-TC-036058.step2.reversal.json<br>TC-036059 → TD-TC-036059.step1.purchase.json, TD-TC-036059.step2.reversal.json<br>TC-036060 → TD-TC-036060.step1.purchase.json, TD-TC-036060.step2.timeout-reversal.json<br>TC-036061 → TD-TC-036061.step1.purchase.json, TD-TC-036061.step2.timeout-reversal.json<br>TC-036065 → TD-TC-036065.step1.purchase.json, TD-TC-036065.step2.timeout-reversal.json, TD-TC-036065.step3.timeout-reversal.json<br>TC-036066 → TD-TC-036066.step1.purchase.json, TD-TC-036066.step2.timeout-reversal.json<br>TC-036074 → TD-TC-036074.step1.purchase.json, TD-TC-036074.step2.reversal.json<br>TC-036075 → TD-TC-036075.step1.purchase.json, TD-TC-036075.step2.reversal.json<br>TC-036076 → TD-TC-036076.step1.purchase.json, TD-TC-036076.step2.timeout-reversal.json<br>TC-036077 → TD-TC-036077.step1.purchase.json, TD-TC-036077.step2.timeout-reversal.json<br>TC-036081 → TD-TC-036081.step1.purchase.json, TD-TC-036081.step2.timeout-reversal.json, TD-TC-036081.step3.timeout-reversal.json<br>TC-036082 → TD-TC-036082.step1.purchase.json, TD-TC-036082.step2.timeout-reversal.json<br>TC-036090 → TD-TC-036090.step1.purchase.json, TD-TC-036090.step2.reversal.json<br>TC-036091 → TD-TC-036091.step1.purchase.json, TD-TC-036091.step2.reversal.json<br>TC-036092 → TD-TC-036092.step1.purchase.json, TD-TC-036092.step2.timeout-reversal.json<br>TC-036093 → TD-TC-036093.step1.purchase.json, TD-TC-036093.step2.timeout-reversal.json<br>TC-036097 → TD-TC-036097.step1.purchase.json, TD-TC-036097.step2.timeout-reversal.json, TD-TC-036097.step3.timeout-reversal.json<br>TC-036098 → TD-TC-036098.step1.purchase.json, TD-TC-036098.step2.timeout-reversal.json<br>TC-036106 → TD-TC-036106.step1.purchase.json, TD-TC-036106.step2.reversal.json<br>TC-036107 → TD-TC-036107.step1.purchase.json, TD-TC-036107.step2.reversal.json<br>TC-036108 → TD-TC-036108.step1.purchase.json, TD-TC-036108.step2.timeout-reversal.json<br>TC-036109 → TD-TC-036109.step1.purchase.json, TD-TC-036109.step2.timeout-reversal.json<br>TC-036113 → TD-TC-036113.step1.purchase.json, TD-TC-036113.step2.timeout-reversal.json, TD-TC-036113.step3.timeout-reversal.json<br>TC-036114 → TD-TC-036114.step1.purchase.json, TD-TC-036114.step2.timeout-reversal.json<br>TC-036122 → TD-TC-036122.step1.purchase.json, TD-TC-036122.step2.reversal.json<br>TC-036123 → TD-TC-036123.step1.purchase.json, TD-TC-036123.step2.reversal.json<br>TC-036124 → TD-TC-036124.step1.purchase.json, TD-TC-036124.step2.timeout-reversal.json<br>TC-036125 → TD-TC-036125.step1.purchase.json, TD-TC-036125.step2.timeout-reversal.json<br>TC-036129 → TD-TC-036129.step1.purchase.json, TD-TC-036129.step2.timeout-reversal.json, TD-TC-036129.step3.timeout-reversal.json<br>TC-036130 → TD-TC-036130.step1.purchase.json, TD-TC-036130.step2.timeout-reversal.json<br>TC-036149 → TD-TC-036149.step1.auth-only.json, TD-TC-036149.step2.cancellation.json<br>TC-036150 → TD-TC-036150.step1.auth-only.json, TD-TC-036150.step2.cancellation.json<br>TC-036151 → TD-TC-036151.step1.auth-only.json, TD-TC-036151.step2.completion.json<br>TC-036152 → TD-TC-036152.step1.auth-only.json, TD-TC-036152.step2.completion.json<br>TC-036163 → TD-TC-036163.step1.auth-only.json, TD-TC-036163.step2.cancellation.json, TD-TC-036163.step3.cancellation.json<br>TC-036171 → TD-TC-036171.step1.auth-only.json, TD-TC-036171.step2.completion.json<br>TC-036188 → TD-TC-036188.step1.auth-only.json, TD-TC-036188.step2.cancellation.json<br>TC-036189 → TD-TC-036189.step1.auth-only.json, TD-TC-036189.step2.cancellation.json<br>TC-036190 → TD-TC-036190.step1.auth-only.json, TD-TC-036190.step2.completion.json<br>TC-036191 → TD-TC-036191.step1.auth-only.json, TD-TC-036191.step2.completion.json<br>TC-036203 → TD-TC-036203.step1.auth-only.json, TD-TC-036203.step2.cancellation.json, TD-TC-036203.step3.cancellation.json<br>TC-036209 → TD-TC-036209.step1.auth-only.json, TD-TC-036209.step2.completion.json<br>TC-036227 → TD-TC-036227.step1.auth-only.json, TD-TC-036227.step2.cancellation.json<br>TC-036228 → TD-TC-036228.step1.auth-only.json, TD-TC-036228.step2.cancellation.json<br>TC-036229 → TD-TC-036229.step1.auth-only.json, TD-TC-036229.step2.completion.json<br>TC-036230 → TD-TC-036230.step1.auth-only.json, TD-TC-036230.step2.completion.json<br>TC-036239 → TD-TC-036239.step1.auth-only.json, TD-TC-036239.step2.cancellation.json, TD-TC-036239.step3.cancellation.json<br>TC-036244 → TD-TC-036244.step1.auth-only.json, TD-TC-036244.step2.completion.json<br>TC-036251 → TD-TC-036251.json<br>TC-036252 → TD-TC-036252.json<br>TC-036265 → TD-TC-036265.step1.auth-only.json, TD-TC-036265.step2.cancellation.json<br>TC-036266 → TD-TC-036266.step1.auth-only.json, TD-TC-036266.step2.cancellation.json<br>TC-036267 → TD-TC-036267.step1.auth-only.json, TD-TC-036267.step2.completion.json<br>TC-036268 → TD-TC-036268.step1.auth-only.json, TD-TC-036268.step2.completion.json<br>TC-036277 → TD-TC-036277.step1.auth-only.json, TD-TC-036277.step2.cancellation.json, TD-TC-036277.step3.cancellation.json<br>TC-036282 → TD-TC-036282.step1.auth-only.json, TD-TC-036282.step2.completion.json<br>TC-036298 → TD-TC-036298.step1.auth-only.json, TD-TC-036298.step2.cancellation.json<br>TC-036299 → TD-TC-036299.step1.auth-only.json, TD-TC-036299.step2.cancellation.json<br>TC-036300 → TD-TC-036300.step1.auth-only.json, TD-TC-036300.step2.completion.json<br>TC-036301 → TD-TC-036301.step1.auth-only.json, TD-TC-036301.step2.completion.json<br>TC-036310 → TD-TC-036310.step1.auth-only.json, TD-TC-036310.step2.cancellation.json, TD-TC-036310.step3.cancellation.json<br>TC-036315 → TD-TC-036315.step1.auth-only.json, TD-TC-036315.step2.completion.json<br>TC-036331 → TD-TC-036331.step1.auth-only.json, TD-TC-036331.step2.cancellation.json<br>TC-036332 → TD-TC-036332.step1.auth-only.json, TD-TC-036332.step2.cancellation.json<br>TC-036333 → TD-TC-036333.step1.auth-only.json, TD-TC-036333.step2.completion.json<br>TC-036334 → TD-TC-036334.step1.auth-only.json, TD-TC-036334.step2.completion.json<br>TC-036343 → TD-TC-036343.step1.auth-only.json, TD-TC-036343.step2.cancellation.json, TD-TC-036343.step3.cancellation.json<br>TC-036348 → TD-TC-036348.step1.auth-only.json, TD-TC-036348.step2.completion.json<br>TC-036364 → TD-TC-036364.step1.auth-only.json, TD-TC-036364.step2.cancellation.json<br>TC-036365 → TD-TC-036365.step1.auth-only.json, TD-TC-036365.step2.cancellation.json<br>TC-036366 → TD-TC-036366.step1.auth-only.json, TD-TC-036366.step2.completion.json<br>TC-036367 → TD-TC-036367.step1.auth-only.json, TD-TC-036367.step2.completion.json<br>TC-036375 → TD-TC-036375.step1.auth-only.json, TD-TC-036375.step2.cancellation.json, TD-TC-036375.step3.cancellation.json<br>TC-036379 → TD-TC-036379.step1.auth-only.json, TD-TC-036379.step2.completion.json<br>TC-036397 → TD-TC-036397.step1.auth-only.json, TD-TC-036397.step2.cancellation.json<br>TC-036398 → TD-TC-036398.step1.auth-only.json, TD-TC-036398.step2.cancellation.json<br>TC-036399 → TD-TC-036399.step1.auth-only.json, TD-TC-036399.step2.completion.json<br>TC-036400 → TD-TC-036400.step1.auth-only.json, TD-TC-036400.step2.completion.json<br>TC-036409 → TD-TC-036409.step1.auth-only.json, TD-TC-036409.step2.cancellation.json, TD-TC-036409.step3.cancellation.json<br>TC-036414 → TD-TC-036414.step1.auth-only.json, TD-TC-036414.step2.completion.json<br>TC-036474 → TD-TC-036474.json<br>TC-036475 → TD-TC-036475.json<br>TC-036494 → TD-TC-036494.json<br>TC-036495 → TD-TC-036495.json<br>TC-036514 → TD-TC-036514.json<br>TC-036515 → TD-TC-036515.json<br>TC-036534 → TD-TC-036534.json<br>TC-036535 → TD-TC-036535.json<br>TC-036554 → TD-TC-036554.json<br>TC-036555 → TD-TC-036555.json<br>TC-036586 → TD-TC-036586.step1.purchase.json, TD-TC-036586.step2.reversal.json, TD-TC-036586.step3.reversal.json<br>TC-036588 → TD-TC-036588.step1.purchase.json, TD-TC-036588.step2.reversal.json, TD-TC-036588.step3.reversal.json<br>TC-036590 → TD-TC-036590.step1.purchase.json, TD-TC-036590.step2.reversal.json, TD-TC-036590.step3.reversal.json<br>TC-036592 → TD-TC-036592.step1.purchase.json, TD-TC-036592.step2.reversal.json, TD-TC-036592.step3.reversal.json<br>TC-036594 → TD-TC-036594.step1.purchase.json, TD-TC-036594.step2.reversal.json, TD-TC-036594.step3.reversal.json<br>TC-036596 → TD-TC-036596.step1.purchase.json, TD-TC-036596.step2.reversal.json, TD-TC-036596.step3.reversal.json<br>TC-036598 → TD-TC-036598.step1.purchase.json, TD-TC-036598.step2.reversal.json, TD-TC-036598.step3.reversal.json<br>TC-036629 → TD-TC-036629.json<br>TC-036630 → TD-TC-036630.json<br>TC-036631 → TD-TC-036631.json<br>TC-036632 → TD-TC-036632.json<br>TC-036633 → TD-TC-036633.json<br>TC-036634 → TD-TC-036634.json<br>TC-036636 → TD-TC-036636.json<br>TC-036637 → TD-TC-036637.json<br>TC-036639 → TD-TC-036639.json<br>TC-036640 → TD-TC-036640.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-036007.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036008** (BR60_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-036008.step1.purchase.json`, `TD-TC-036008.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036008.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5569299339988164`**<br>• **Card Discretionary Block Data** = **`30112019990383495810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360081`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036008.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5569299339988164`**<br>• **Card Discretionary Block Data** = **`3011`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360081`**<br>• **Approval Number** = **`GII1I3`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-036008.step1.purchase.json line 10](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036008.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-036106 → TD-TC-036106.step1.purchase.json, TD-TC-036106.step2.reversal.json<br>TC-036107 → TD-TC-036107.step1.purchase.json, TD-TC-036107.step2.reversal.json<br>TC-036108 → TD-TC-036108.step1.purchase.json, TD-TC-036108.step2.timeout-reversal.json<br>TC-036109 → TD-TC-036109.step1.purchase.json, TD-TC-036109.step2.timeout-reversal.json<br>TC-036113 → TD-TC-036113.step1.purchase.json, TD-TC-036113.step2.timeout-reversal.json, TD-TC-036113.step3.timeout-reversal.json<br>TC-036114 → TD-TC-036114.step1.purchase.json, TD-TC-036114.step2.timeout-reversal.json<br>TC-036364 → TD-TC-036364.step1.auth-only.json, TD-TC-036364.step2.cancellation.json<br>TC-036365 → TD-TC-036365.step1.auth-only.json, TD-TC-036365.step2.cancellation.json<br>TC-036366 → TD-TC-036366.step1.auth-only.json, TD-TC-036366.step2.completion.json<br>TC-036367 → TD-TC-036367.step1.auth-only.json, TD-TC-036367.step2.completion.json<br>TC-036375 → TD-TC-036375.step1.auth-only.json, TD-TC-036375.step2.cancellation.json, TD-TC-036375.step3.cancellation.json<br>TC-036379 → TD-TC-036379.step1.auth-only.json, TD-TC-036379.step2.completion.json<br>TC-036631 → TD-TC-036631.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036106** (BR60_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036106.step1.purchase.json`, `TD-TC-036106.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036106.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560953226854348`**<br>• **Card Discretionary Block Data** = **`0229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`361061`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-036106.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560953226854348`**<br>• **Card Discretionary Block Data** = **`0229`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`006MVY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-036106.step1.purchase.json line 27](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036106.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-036631 → TD-TC-036631.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036631** (BR60_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-036631.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5569486735154208`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Sequence Number** = **`366311`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-036631.json line 27](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036631.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-036640 → TD-TC-036640.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036640** (BR60_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-036640.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`366401`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-036640.json line 15](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036640.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-036011 → TD-TC-036011.json<br>TC-036012 → TD-TC-036012.step1.purchase.json, TD-TC-036012.step2.reversal.json<br>TC-036013 → TD-TC-036013.step1.purchase.json, TD-TC-036013.step2.timeout-reversal.json<br>TC-036016 → TD-TC-036016.step1.purchase.json, TD-TC-036016.step2.timeout-reversal.json<br>TC-036017 → TD-TC-036017.step1.purchase.json, TD-TC-036017.step2.timeout-reversal.json<br>TC-036018 → TD-TC-036018.step1.purchase.json, TD-TC-036018.step2.timeout-reversal.json, TD-TC-036018.step3.timeout-reversal.json, TD-TC-036018.step4.timeout-reversal.json<br>TC-036019 → TD-TC-036019.step1.purchase.json, TD-TC-036019.step2.reversal.json, TD-TC-036019.step3.totals.json<br>TC-036020 → TD-TC-036020.step1.purchase.json, TD-TC-036020.step2.totals.json<br>TC-036021 → TD-TC-036021.json<br>TC-036023 → TD-TC-036023.json<br>TC-036028 → TD-TC-036028.json<br>TC-036029 → TD-TC-036029.step1.purchase.json, TD-TC-036029.step2.reversal.json<br>TC-036030 → TD-TC-036030.step1.purchase.json, TD-TC-036030.step2.timeout-reversal.json<br>TC-036033 → TD-TC-036033.step1.purchase.json, TD-TC-036033.step2.timeout-reversal.json<br>TC-036034 → TD-TC-036034.step1.purchase.json, TD-TC-036034.step2.timeout-reversal.json<br>TC-036035 → TD-TC-036035.step1.purchase.json, TD-TC-036035.step2.timeout-reversal.json, TD-TC-036035.step3.timeout-reversal.json, TD-TC-036035.step4.timeout-reversal.json<br>TC-036036 → TD-TC-036036.step1.purchase.json, TD-TC-036036.step2.reversal.json, TD-TC-036036.step3.totals.json<br>TC-036037 → TD-TC-036037.step1.purchase.json, TD-TC-036037.step2.totals.json<br>TC-036038 → TD-TC-036038.json<br>TC-036040 → TD-TC-036040.step1.purchase.json, TD-TC-036040.step2.reversal.json<br>TC-036041 → TD-TC-036041.json<br>TC-036046 → TD-TC-036046.json<br>TC-036047 → TD-TC-036047.step1.purchase.json, TD-TC-036047.step2.reversal.json<br>TC-036048 → TD-TC-036048.step1.purchase.json, TD-TC-036048.step2.timeout-reversal.json<br>TC-036051 → TD-TC-036051.step1.purchase.json, TD-TC-036051.step2.timeout-reversal.json<br>TC-036052 → TD-TC-036052.step1.purchase.json, TD-TC-036052.step2.timeout-reversal.json<br>TC-036053 → TD-TC-036053.step1.purchase.json, TD-TC-036053.step2.timeout-reversal.json, TD-TC-036053.step3.timeout-reversal.json, TD-TC-036053.step4.timeout-reversal.json<br>TC-036054 → TD-TC-036054.step1.purchase.json, TD-TC-036054.step2.reversal.json, TD-TC-036054.step3.totals.json<br>TC-036055 → TD-TC-036055.step1.purchase.json, TD-TC-036055.step2.totals.json<br>TC-036057 → TD-TC-036057.json<br>TC-036062 → TD-TC-036062.json<br>TC-036063 → TD-TC-036063.step1.purchase.json, TD-TC-036063.step2.reversal.json<br>TC-036064 → TD-TC-036064.step1.purchase.json, TD-TC-036064.step2.timeout-reversal.json<br>TC-036067 → TD-TC-036067.step1.purchase.json, TD-TC-036067.step2.timeout-reversal.json<br>TC-036068 → TD-TC-036068.step1.purchase.json, TD-TC-036068.step2.timeout-reversal.json<br>TC-036069 → TD-TC-036069.step1.purchase.json, TD-TC-036069.step2.timeout-reversal.json, TD-TC-036069.step3.timeout-reversal.json, TD-TC-036069.step4.timeout-reversal.json<br>TC-036070 → TD-TC-036070.step1.purchase.json, TD-TC-036070.step2.reversal.json, TD-TC-036070.step3.totals.json<br>TC-036071 → TD-TC-036071.step1.purchase.json, TD-TC-036071.step2.totals.json<br>TC-036073 → TD-TC-036073.json<br>TC-036078 → TD-TC-036078.json<br>TC-036079 → TD-TC-036079.step1.purchase.json, TD-TC-036079.step2.reversal.json<br>TC-036080 → TD-TC-036080.step1.purchase.json, TD-TC-036080.step2.timeout-reversal.json<br>TC-036083 → TD-TC-036083.step1.purchase.json, TD-TC-036083.step2.timeout-reversal.json<br>TC-036084 → TD-TC-036084.step1.purchase.json, TD-TC-036084.step2.timeout-reversal.json<br>TC-036085 → TD-TC-036085.step1.purchase.json, TD-TC-036085.step2.timeout-reversal.json, TD-TC-036085.step3.timeout-reversal.json, TD-TC-036085.step4.timeout-reversal.json<br>TC-036086 → TD-TC-036086.step1.purchase.json, TD-TC-036086.step2.reversal.json, TD-TC-036086.step3.totals.json<br>TC-036087 → TD-TC-036087.step1.purchase.json, TD-TC-036087.step2.totals.json<br>TC-036089 → TD-TC-036089.json<br>TC-036094 → TD-TC-036094.json<br>TC-036095 → TD-TC-036095.step1.purchase.json, TD-TC-036095.step2.reversal.json<br>TC-036096 → TD-TC-036096.step1.purchase.json, TD-TC-036096.step2.timeout-reversal.json<br>TC-036099 → TD-TC-036099.step1.purchase.json, TD-TC-036099.step2.timeout-reversal.json<br>TC-036100 → TD-TC-036100.step1.purchase.json, TD-TC-036100.step2.timeout-reversal.json<br>TC-036101 → TD-TC-036101.step1.purchase.json, TD-TC-036101.step2.timeout-reversal.json, TD-TC-036101.step3.timeout-reversal.json, TD-TC-036101.step4.timeout-reversal.json<br>TC-036102 → TD-TC-036102.step1.purchase.json, TD-TC-036102.step2.reversal.json, TD-TC-036102.step3.totals.json<br>TC-036103 → TD-TC-036103.step1.purchase.json, TD-TC-036103.step2.totals.json<br>TC-036105 → TD-TC-036105.json<br>TC-036110 → TD-TC-036110.json<br>TC-036111 → TD-TC-036111.step1.purchase.json, TD-TC-036111.step2.reversal.json<br>TC-036112 → TD-TC-036112.step1.purchase.json, TD-TC-036112.step2.timeout-reversal.json<br>TC-036115 → TD-TC-036115.step1.purchase.json, TD-TC-036115.step2.timeout-reversal.json<br>TC-036116 → TD-TC-036116.step1.purchase.json, TD-TC-036116.step2.timeout-reversal.json<br>TC-036117 → TD-TC-036117.step1.purchase.json, TD-TC-036117.step2.timeout-reversal.json, TD-TC-036117.step3.timeout-reversal.json, TD-TC-036117.step4.timeout-reversal.json<br>TC-036118 → TD-TC-036118.step1.purchase.json, TD-TC-036118.step2.reversal.json, TD-TC-036118.step3.totals.json<br>TC-036119 → TD-TC-036119.step1.purchase.json, TD-TC-036119.step2.totals.json<br>TC-036121 → TD-TC-036121.json<br>TC-036126 → TD-TC-036126.json<br>TC-036127 → TD-TC-036127.step1.purchase.json, TD-TC-036127.step2.reversal.json<br>TC-036128 → TD-TC-036128.step1.purchase.json, TD-TC-036128.step2.timeout-reversal.json<br>TC-036131 → TD-TC-036131.step1.purchase.json, TD-TC-036131.step2.timeout-reversal.json<br>TC-036132 → TD-TC-036132.step1.purchase.json, TD-TC-036132.step2.timeout-reversal.json<br>TC-036133 → TD-TC-036133.step1.purchase.json, TD-TC-036133.step2.timeout-reversal.json, TD-TC-036133.step3.timeout-reversal.json, TD-TC-036133.step4.timeout-reversal.json<br>TC-036134 → TD-TC-036134.step1.purchase.json, TD-TC-036134.step2.reversal.json, TD-TC-036134.step3.totals.json<br>TC-036135 → TD-TC-036135.step1.purchase.json, TD-TC-036135.step2.totals.json<br>TC-036137 → TD-TC-036137.json<br>TC-036138 → TD-TC-036138.json<br>TC-036139 → TD-TC-036139.json<br>TC-036140 → TD-TC-036140.json<br>TC-036141 → TD-TC-036141.json<br>TC-036142 → TD-TC-036142.json<br>TC-036143 → TD-TC-036143.json<br>TC-036144 → TD-TC-036144.json<br>TC-036145 → TD-TC-036145.json<br>TC-036146 → TD-TC-036146.json<br>TC-036147 → TD-TC-036147.json<br>TC-036148 → TD-TC-036148.json<br>TC-036153 → TD-TC-036153.json<br>TC-036154 → TD-TC-036154.json<br>TC-036155 → TD-TC-036155.step1.auth-only.json, TD-TC-036155.step2.cancellation.json<br>TC-036156 → TD-TC-036156.step1.auth-only.json, TD-TC-036156.step2.completion.json<br>TC-036157 → TD-TC-036157.step1.auth-only.json, TD-TC-036157.step2.completion.json, TD-TC-036157.step3.reversal.json<br>TC-036158 → TD-TC-036158.step1.auth-only.json, TD-TC-036158.step2.completion.json, TD-TC-036158.step3.timeout-reversal.json<br>TC-036159 → TD-TC-036159.step1.auth-only.json, TD-TC-036159.step2.completion.json<br>TC-036160 → TD-TC-036160.step1.auth-only.json, TD-TC-036160.step2.completion.json<br>TC-036161 → TD-TC-036161.step1.auth-only.json, TD-TC-036161.step2.completion.json<br>TC-036162 → TD-TC-036162.step1.auth-only.json, TD-TC-036162.step2.completion.json<br>TC-036164 → TD-TC-036164.step1.auth-only.json, TD-TC-036164.step2.cancellation.json, TD-TC-036164.step3.totals.json<br>TC-036165 → TD-TC-036165.step1.auth-only.json, TD-TC-036165.step2.completion.json, TD-TC-036165.step3.totals.json<br>TC-036166 → TD-TC-036166.step1.auth-only.json, TD-TC-036166.step2.totals.json<br>TC-036167 → TD-TC-036167.json<br>TC-036168 → TD-TC-036168.json<br>TC-036169 → TD-TC-036169.json<br>TC-036170 → TD-TC-036170.json<br>TC-036172 → TD-TC-036172.json<br>TC-036173 → TD-TC-036173.json<br>TC-036175 → TD-TC-036175.json<br>TC-036176 → TD-TC-036176.json<br>TC-036177 → TD-TC-036177.json<br>TC-036178 → TD-TC-036178.json<br>TC-036179 → TD-TC-036179.json<br>TC-036180 → TD-TC-036180.json<br>TC-036181 → TD-TC-036181.json<br>TC-036182 → TD-TC-036182.json<br>TC-036183 → TD-TC-036183.json<br>TC-036184 → TD-TC-036184.json<br>TC-036185 → TD-TC-036185.json<br>TC-036186 → TD-TC-036186.json<br>TC-036187 → TD-TC-036187.json<br>TC-036192 → TD-TC-036192.json<br>TC-036193 → TD-TC-036193.json<br>TC-036194 → TD-TC-036194.json<br>TC-036195 → TD-TC-036195.step1.auth-only.json, TD-TC-036195.step2.cancellation.json<br>TC-036196 → TD-TC-036196.step1.auth-only.json, TD-TC-036196.step2.completion.json<br>TC-036197 → TD-TC-036197.step1.auth-only.json, TD-TC-036197.step2.completion.json, TD-TC-036197.step3.reversal.json<br>TC-036198 → TD-TC-036198.step1.auth-only.json, TD-TC-036198.step2.completion.json, TD-TC-036198.step3.timeout-reversal.json<br>TC-036199 → TD-TC-036199.step1.auth-only.json, TD-TC-036199.step2.completion.json<br>TC-036200 → TD-TC-036200.step1.auth-only.json, TD-TC-036200.step2.completion.json<br>TC-036201 → TD-TC-036201.step1.auth-only.json, TD-TC-036201.step2.completion.json<br>TC-036202 → TD-TC-036202.step1.auth-only.json, TD-TC-036202.step2.completion.json<br>TC-036204 → TD-TC-036204.step1.auth-only.json, TD-TC-036204.step2.cancellation.json, TD-TC-036204.step3.totals.json<br>TC-036205 → TD-TC-036205.step1.auth-only.json, TD-TC-036205.step2.completion.json, TD-TC-036205.step3.totals.json<br>TC-036206 → TD-TC-036206.step1.auth-only.json, TD-TC-036206.step2.totals.json<br>TC-036207 → TD-TC-036207.json<br>TC-036208 → TD-TC-036208.json<br>TC-036210 → TD-TC-036210.json<br>TC-036211 → TD-TC-036211.json<br>TC-036213 → TD-TC-036213.json<br>TC-036214 → TD-TC-036214.step1.auth-only.json, TD-TC-036214.step2.cancellation.json<br>TC-036215 → TD-TC-036215.step1.auth-only.json, TD-TC-036215.step2.completion.json<br>TC-036216 → TD-TC-036216.json<br>TC-036218 → TD-TC-036218.json<br>TC-036219 → TD-TC-036219.json<br>TC-036220 → TD-TC-036220.json<br>TC-036221 → TD-TC-036221.json<br>TC-036223 → TD-TC-036223.json<br>TC-036224 → TD-TC-036224.json<br>TC-036225 → TD-TC-036225.json<br>TC-036226 → TD-TC-036226.json<br>TC-036231 → TD-TC-036231.json<br>TC-036233 → TD-TC-036233.step1.auth-only.json, TD-TC-036233.step2.cancellation.json<br>TC-036234 → TD-TC-036234.step1.auth-only.json, TD-TC-036234.step2.completion.json<br>TC-036235 → TD-TC-036235.step1.auth-only.json, TD-TC-036235.step2.completion.json, TD-TC-036235.step3.reversal.json<br>TC-036236 → TD-TC-036236.step1.auth-only.json, TD-TC-036236.step2.completion.json, TD-TC-036236.step3.timeout-reversal.json<br>TC-036237 → TD-TC-036237.step1.auth-only.json, TD-TC-036237.step2.completion.json<br>TC-036238 → TD-TC-036238.step1.auth-only.json, TD-TC-036238.step2.completion.json<br>TC-036240 → TD-TC-036240.step1.auth-only.json, TD-TC-036240.step2.cancellation.json, TD-TC-036240.step3.totals.json<br>TC-036241 → TD-TC-036241.step1.auth-only.json, TD-TC-036241.step2.completion.json, TD-TC-036241.step3.totals.json<br>TC-036242 → TD-TC-036242.step1.auth-only.json, TD-TC-036242.step2.totals.json<br>TC-036243 → TD-TC-036243.json<br>TC-036245 → TD-TC-036245.json<br>TC-036246 → TD-TC-036246.json<br>TC-036249 → TD-TC-036249.json<br>TC-036250 → TD-TC-036250.json<br>TC-036253 → TD-TC-036253.json<br>TC-036254 → TD-TC-036254.json<br>TC-036256 → TD-TC-036256.json<br>TC-036257 → TD-TC-036257.json<br>TC-036258 → TD-TC-036258.json<br>TC-036259 → TD-TC-036259.json<br>TC-036261 → TD-TC-036261.json<br>TC-036262 → TD-TC-036262.json<br>TC-036263 → TD-TC-036263.json<br>TC-036264 → TD-TC-036264.json<br>TC-036269 → TD-TC-036269.json<br>TC-036271 → TD-TC-036271.step1.auth-only.json, TD-TC-036271.step2.cancellation.json<br>TC-036272 → TD-TC-036272.step1.auth-only.json, TD-TC-036272.step2.completion.json<br>TC-036273 → TD-TC-036273.step1.auth-only.json, TD-TC-036273.step2.completion.json, TD-TC-036273.step3.reversal.json<br>TC-036274 → TD-TC-036274.step1.auth-only.json, TD-TC-036274.step2.completion.json, TD-TC-036274.step3.timeout-reversal.json<br>TC-036275 → TD-TC-036275.step1.auth-only.json, TD-TC-036275.step2.completion.json<br>TC-036276 → TD-TC-036276.step1.auth-only.json, TD-TC-036276.step2.completion.json<br>TC-036278 → TD-TC-036278.step1.auth-only.json, TD-TC-036278.step2.cancellation.json, TD-TC-036278.step3.totals.json<br>TC-036279 → TD-TC-036279.step1.auth-only.json, TD-TC-036279.step2.completion.json, TD-TC-036279.step3.totals.json<br>TC-036280 → TD-TC-036280.step1.auth-only.json, TD-TC-036280.step2.totals.json<br>TC-036281 → TD-TC-036281.json<br>TC-036283 → TD-TC-036283.json<br>TC-036284 → TD-TC-036284.json<br>TC-036287 → TD-TC-036287.json<br>TC-036289 → TD-TC-036289.json<br>TC-036290 → TD-TC-036290.json<br>TC-036291 → TD-TC-036291.json<br>TC-036292 → TD-TC-036292.json<br>TC-036294 → TD-TC-036294.json<br>TC-036295 → TD-TC-036295.json<br>TC-036296 → TD-TC-036296.json<br>TC-036297 → TD-TC-036297.json<br>TC-036302 → TD-TC-036302.json<br>TC-036304 → TD-TC-036304.step1.auth-only.json, TD-TC-036304.step2.cancellation.json<br>TC-036305 → TD-TC-036305.step1.auth-only.json, TD-TC-036305.step2.completion.json<br>TC-036306 → TD-TC-036306.step1.auth-only.json, TD-TC-036306.step2.completion.json, TD-TC-036306.step3.reversal.json<br>TC-036307 → TD-TC-036307.step1.auth-only.json, TD-TC-036307.step2.completion.json, TD-TC-036307.step3.timeout-reversal.json<br>TC-036308 → TD-TC-036308.step1.auth-only.json, TD-TC-036308.step2.completion.json<br>TC-036309 → TD-TC-036309.step1.auth-only.json, TD-TC-036309.step2.completion.json<br>TC-036311 → TD-TC-036311.step1.auth-only.json, TD-TC-036311.step2.cancellation.json, TD-TC-036311.step3.totals.json<br>TC-036312 → TD-TC-036312.step1.auth-only.json, TD-TC-036312.step2.completion.json, TD-TC-036312.step3.totals.json<br>TC-036313 → TD-TC-036313.step1.auth-only.json, TD-TC-036313.step2.totals.json<br>TC-036314 → TD-TC-036314.json<br>TC-036316 → TD-TC-036316.json<br>TC-036317 → TD-TC-036317.json<br>TC-036320 → TD-TC-036320.json<br>TC-036322 → TD-TC-036322.json<br>TC-036323 → TD-TC-036323.json<br>TC-036324 → TD-TC-036324.json<br>TC-036325 → TD-TC-036325.json<br>TC-036327 → TD-TC-036327.json<br>TC-036328 → TD-TC-036328.json<br>TC-036329 → TD-TC-036329.json<br>TC-036330 → TD-TC-036330.json<br>TC-036335 → TD-TC-036335.json<br>TC-036337 → TD-TC-036337.step1.auth-only.json, TD-TC-036337.step2.cancellation.json<br>TC-036338 → TD-TC-036338.step1.auth-only.json, TD-TC-036338.step2.completion.json<br>TC-036339 → TD-TC-036339.step1.auth-only.json, TD-TC-036339.step2.completion.json, TD-TC-036339.step3.reversal.json<br>TC-036340 → TD-TC-036340.step1.auth-only.json, TD-TC-036340.step2.completion.json, TD-TC-036340.step3.timeout-reversal.json<br>TC-036341 → TD-TC-036341.step1.auth-only.json, TD-TC-036341.step2.completion.json<br>TC-036342 → TD-TC-036342.step1.auth-only.json, TD-TC-036342.step2.completion.json<br>TC-036344 → TD-TC-036344.step1.auth-only.json, TD-TC-036344.step2.cancellation.json, TD-TC-036344.step3.totals.json<br>TC-036345 → TD-TC-036345.step1.auth-only.json, TD-TC-036345.step2.completion.json, TD-TC-036345.step3.totals.json<br>TC-036346 → TD-TC-036346.step1.auth-only.json, TD-TC-036346.step2.totals.json<br>TC-036347 → TD-TC-036347.json<br>TC-036349 → TD-TC-036349.json<br>TC-036350 → TD-TC-036350.json<br>TC-036353 → TD-TC-036353.json<br>TC-036355 → TD-TC-036355.json<br>TC-036356 → TD-TC-036356.json<br>TC-036357 → TD-TC-036357.json<br>TC-036358 → TD-TC-036358.json<br>TC-036360 → TD-TC-036360.json<br>TC-036361 → TD-TC-036361.json<br>TC-036362 → TD-TC-036362.json<br>TC-036363 → TD-TC-036363.json<br>TC-036368 → TD-TC-036368.json<br>TC-036369 → TD-TC-036369.step1.auth-only.json, TD-TC-036369.step2.cancellation.json<br>TC-036370 → TD-TC-036370.step1.auth-only.json, TD-TC-036370.step2.completion.json<br>TC-036371 → TD-TC-036371.step1.auth-only.json, TD-TC-036371.step2.completion.json, TD-TC-036371.step3.reversal.json<br>TC-036372 → TD-TC-036372.step1.auth-only.json, TD-TC-036372.step2.completion.json, TD-TC-036372.step3.timeout-reversal.json<br>TC-036373 → TD-TC-036373.step1.auth-only.json, TD-TC-036373.step2.completion.json<br>TC-036374 → TD-TC-036374.step1.auth-only.json, TD-TC-036374.step2.completion.json<br>TC-036376 → TD-TC-036376.step1.auth-only.json, TD-TC-036376.step2.cancellation.json, TD-TC-036376.step3.totals.json<br>TC-036377 → TD-TC-036377.step1.auth-only.json, TD-TC-036377.step2.completion.json, TD-TC-036377.step3.totals.json<br>TC-036378 → TD-TC-036378.step1.auth-only.json, TD-TC-036378.step2.totals.json<br>TC-036380 → TD-TC-036380.json<br>TC-036381 → TD-TC-036381.json<br>TC-036385 → TD-TC-036385.json<br>TC-036386 → TD-TC-036386.json<br>TC-036388 → TD-TC-036388.json<br>TC-036389 → TD-TC-036389.json<br>TC-036390 → TD-TC-036390.json<br>TC-036391 → TD-TC-036391.json<br>TC-036393 → TD-TC-036393.json<br>TC-036394 → TD-TC-036394.json<br>TC-036395 → TD-TC-036395.json<br>TC-036396 → TD-TC-036396.json<br>TC-036401 → TD-TC-036401.json<br>TC-036403 → TD-TC-036403.step1.auth-only.json, TD-TC-036403.step2.cancellation.json<br>TC-036404 → TD-TC-036404.step1.auth-only.json, TD-TC-036404.step2.completion.json<br>TC-036405 → TD-TC-036405.step1.auth-only.json, TD-TC-036405.step2.completion.json, TD-TC-036405.step3.reversal.json<br>TC-036406 → TD-TC-036406.step1.auth-only.json, TD-TC-036406.step2.completion.json, TD-TC-036406.step3.timeout-reversal.json<br>TC-036407 → TD-TC-036407.step1.auth-only.json, TD-TC-036407.step2.completion.json<br>TC-036408 → TD-TC-036408.step1.auth-only.json, TD-TC-036408.step2.completion.json<br>TC-036410 → TD-TC-036410.step1.auth-only.json, TD-TC-036410.step2.cancellation.json, TD-TC-036410.step3.totals.json<br>TC-036411 → TD-TC-036411.step1.auth-only.json, TD-TC-036411.step2.completion.json, TD-TC-036411.step3.totals.json<br>TC-036412 → TD-TC-036412.step1.auth-only.json, TD-TC-036412.step2.totals.json<br>TC-036413 → TD-TC-036413.json<br>TC-036415 → TD-TC-036415.json<br>TC-036416 → TD-TC-036416.json<br>TC-036419 → TD-TC-036419.json<br>TC-036420 → TD-TC-036420.step1.return.json, TD-TC-036420.step2.totals.json<br>TC-036421 → TD-TC-036421.json<br>TC-036423 → TD-TC-036423.json<br>TC-036424 → TD-TC-036424.step1.return.json, TD-TC-036424.step2.totals.json<br>TC-036425 → TD-TC-036425.json<br>TC-036427 → TD-TC-036427.json<br>TC-036428 → TD-TC-036428.step1.return.json, TD-TC-036428.step2.totals.json<br>TC-036430 → TD-TC-036430.json<br>TC-036431 → TD-TC-036431.step1.return.json, TD-TC-036431.step2.totals.json<br>TC-036433 → TD-TC-036433.json<br>TC-036434 → TD-TC-036434.step1.return.json, TD-TC-036434.step2.totals.json<br>TC-036436 → TD-TC-036436.json<br>TC-036437 → TD-TC-036437.step1.return.json, TD-TC-036437.step2.totals.json<br>TC-036439 → TD-TC-036439.json<br>TC-036440 → TD-TC-036440.step1.return.json, TD-TC-036440.step2.totals.json<br>TC-036442 → TD-TC-036442.json<br>TC-036443 → TD-TC-036443.step1.return.json, TD-TC-036443.step2.totals.json<br>TC-036445 → TD-TC-036445.json<br>TC-036446 → TD-TC-036446.step1.balance-inquiry.json, TD-TC-036446.step2.totals.json<br>TC-036447 → TD-TC-036447.json<br>TC-036449 → TD-TC-036449.json<br>TC-036450 → TD-TC-036450.step1.balance-inquiry.json, TD-TC-036450.step2.totals.json<br>TC-036451 → TD-TC-036451.json<br>TC-036453 → TD-TC-036453.json<br>TC-036454 → TD-TC-036454.step1.balance-inquiry.json, TD-TC-036454.step2.totals.json<br>TC-036456 → TD-TC-036456.json<br>TC-036457 → TD-TC-036457.step1.balance-inquiry.json, TD-TC-036457.step2.totals.json<br>TC-036459 → TD-TC-036459.json<br>TC-036460 → TD-TC-036460.step1.balance-inquiry.json, TD-TC-036460.step2.totals.json<br>TC-036462 → TD-TC-036462.json<br>TC-036463 → TD-TC-036463.step1.balance-inquiry.json, TD-TC-036463.step2.totals.json<br>TC-036465 → TD-TC-036465.json<br>TC-036466 → TD-TC-036466.step1.balance-inquiry.json, TD-TC-036466.step2.totals.json<br>TC-036468 → TD-TC-036468.json<br>TC-036469 → TD-TC-036469.step1.balance-inquiry.json, TD-TC-036469.step2.totals.json<br>TC-036471 → TD-TC-036471.json<br>TC-036472 → TD-TC-036472.step1.sv-activation.json, TD-TC-036472.step2.totals.json<br>TC-036476 → TD-TC-036476.json<br>TC-036477 → TD-TC-036477.step1.sv-activation.json, TD-TC-036477.step2.totals.json<br>TC-036479 → TD-TC-036479.json<br>TC-036480 → TD-TC-036480.step1.sv-activation.json, TD-TC-036480.step2.totals.json<br>TC-036482 → TD-TC-036482.json<br>TC-036483 → TD-TC-036483.step1.sv-activation.json, TD-TC-036483.step2.totals.json<br>TC-036485 → TD-TC-036485.json<br>TC-036486 → TD-TC-036486.step1.sv-activation.json, TD-TC-036486.step2.totals.json<br>TC-036488 → TD-TC-036488.json<br>TC-036489 → TD-TC-036489.step1.sv-activation.json, TD-TC-036489.step2.totals.json<br>TC-036491 → TD-TC-036491.json<br>TC-036492 → TD-TC-036492.step1.sv-deactivation.json, TD-TC-036492.step2.totals.json<br>TC-036496 → TD-TC-036496.json<br>TC-036497 → TD-TC-036497.step1.sv-deactivation.json, TD-TC-036497.step2.totals.json<br>TC-036499 → TD-TC-036499.json<br>TC-036500 → TD-TC-036500.step1.sv-deactivation.json, TD-TC-036500.step2.totals.json<br>TC-036502 → TD-TC-036502.json<br>TC-036503 → TD-TC-036503.step1.sv-deactivation.json, TD-TC-036503.step2.totals.json<br>TC-036505 → TD-TC-036505.json<br>TC-036506 → TD-TC-036506.step1.sv-deactivation.json, TD-TC-036506.step2.totals.json<br>TC-036508 → TD-TC-036508.json<br>TC-036509 → TD-TC-036509.step1.sv-deactivation.json, TD-TC-036509.step2.totals.json<br>TC-036511 → TD-TC-036511.json<br>TC-036512 → TD-TC-036512.step1.sv-balance-merge.json, TD-TC-036512.step2.totals.json<br>TC-036516 → TD-TC-036516.json<br>TC-036517 → TD-TC-036517.step1.sv-balance-merge.json, TD-TC-036517.step2.totals.json<br>TC-036519 → TD-TC-036519.json<br>TC-036520 → TD-TC-036520.step1.sv-balance-merge.json, TD-TC-036520.step2.totals.json<br>TC-036522 → TD-TC-036522.json<br>TC-036523 → TD-TC-036523.step1.sv-balance-merge.json, TD-TC-036523.step2.totals.json<br>TC-036525 → TD-TC-036525.json<br>TC-036526 → TD-TC-036526.step1.sv-balance-merge.json, TD-TC-036526.step2.totals.json<br>TC-036528 → TD-TC-036528.json<br>TC-036529 → TD-TC-036529.step1.sv-balance-merge.json, TD-TC-036529.step2.totals.json<br>TC-036531 → TD-TC-036531.json<br>TC-036532 → TD-TC-036532.step1.sv-replace-card.json, TD-TC-036532.step2.totals.json<br>TC-036536 → TD-TC-036536.json<br>TC-036537 → TD-TC-036537.step1.sv-replace-card.json, TD-TC-036537.step2.totals.json<br>TC-036539 → TD-TC-036539.json<br>TC-036540 → TD-TC-036540.step1.sv-replace-card.json, TD-TC-036540.step2.totals.json<br>TC-036542 → TD-TC-036542.json<br>TC-036543 → TD-TC-036543.step1.sv-replace-card.json, TD-TC-036543.step2.totals.json<br>TC-036545 → TD-TC-036545.json<br>TC-036546 → TD-TC-036546.step1.sv-replace-card.json, TD-TC-036546.step2.totals.json<br>TC-036548 → TD-TC-036548.json<br>TC-036549 → TD-TC-036549.step1.sv-replace-card.json, TD-TC-036549.step2.totals.json<br>TC-036551 → TD-TC-036551.json<br>TC-036552 → TD-TC-036552.step1.sv-recharge.json, TD-TC-036552.step2.totals.json<br>TC-036556 → TD-TC-036556.json<br>TC-036557 → TD-TC-036557.step1.sv-recharge.json, TD-TC-036557.step2.totals.json<br>TC-036559 → TD-TC-036559.json<br>TC-036560 → TD-TC-036560.step1.sv-recharge.json, TD-TC-036560.step2.totals.json<br>TC-036562 → TD-TC-036562.json<br>TC-036563 → TD-TC-036563.step1.sv-recharge.json, TD-TC-036563.step2.totals.json<br>TC-036565 → TD-TC-036565.json<br>TC-036566 → TD-TC-036566.step1.sv-recharge.json, TD-TC-036566.step2.totals.json<br>TC-036568 → TD-TC-036568.json<br>TC-036569 → TD-TC-036569.step1.sv-recharge.json, TD-TC-036569.step2.totals.json<br>TC-036571 → TD-TC-036571.json<br>TC-036572 → TD-TC-036572.json<br>TC-036573 → TD-TC-036573.json<br>TC-036574 → TD-TC-036574.json<br>TC-036575 → TD-TC-036575.json<br>TC-036576 → TD-TC-036576.json<br>TC-036577 → TD-TC-036577.json<br>TC-036578 → TD-TC-036578.json<br>TC-036579 → TD-TC-036579.json<br>TC-036580 → TD-TC-036580.json<br>TC-036581 → TD-TC-036581.json<br>TC-036582 → TD-TC-036582.json<br>TC-036583 → TD-TC-036583.json<br>TC-036584 → TD-TC-036584.json<br>TC-036585 → TD-TC-036585.json<br>TC-036587 → TD-TC-036587.json<br>TC-036589 → TD-TC-036589.json<br>TC-036591 → TD-TC-036591.json<br>TC-036593 → TD-TC-036593.json<br>TC-036595 → TD-TC-036595.json<br>TC-036597 → TD-TC-036597.json<br>TC-036599 → TD-TC-036599.json<br>TC-036600 → TD-TC-036600.json<br>TC-036602 → TD-TC-036602.json<br>TC-036603 → TD-TC-036603.json<br>TC-036605 → TD-TC-036605.json<br>TC-036607 → TD-TC-036607.json<br>TC-036609 → TD-TC-036609.json<br>TC-036611 → TD-TC-036611.json<br>TC-036613 → TD-TC-036613.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-036006.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036011** (BR60_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-036011.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5560981367328814`**<br>• **Card Discretionary Block Data** = **`27122014256289121410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360111`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`3582`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-036011.json line 10](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036011.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-036105 → TD-TC-036105.json<br>TC-036110 → TD-TC-036110.json<br>TC-036111 → TD-TC-036111.step1.purchase.json, TD-TC-036111.step2.reversal.json<br>TC-036112 → TD-TC-036112.step1.purchase.json, TD-TC-036112.step2.timeout-reversal.json<br>TC-036115 → TD-TC-036115.step1.purchase.json, TD-TC-036115.step2.timeout-reversal.json<br>TC-036116 → TD-TC-036116.step1.purchase.json, TD-TC-036116.step2.timeout-reversal.json<br>TC-036117 → TD-TC-036117.step1.purchase.json, TD-TC-036117.step2.timeout-reversal.json, TD-TC-036117.step3.timeout-reversal.json, TD-TC-036117.step4.timeout-reversal.json<br>TC-036118 → TD-TC-036118.step1.purchase.json, TD-TC-036118.step2.reversal.json, TD-TC-036118.step3.totals.json<br>TC-036119 → TD-TC-036119.step1.purchase.json, TD-TC-036119.step2.totals.json<br>TC-036353 → TD-TC-036353.json<br>TC-036355 → TD-TC-036355.json<br>TC-036356 → TD-TC-036356.json<br>TC-036357 → TD-TC-036357.json<br>TC-036358 → TD-TC-036358.json<br>TC-036360 → TD-TC-036360.json<br>TC-036361 → TD-TC-036361.json<br>TC-036362 → TD-TC-036362.json<br>TC-036363 → TD-TC-036363.json<br>TC-036368 → TD-TC-036368.json<br>TC-036369 → TD-TC-036369.step1.auth-only.json, TD-TC-036369.step2.cancellation.json<br>TC-036370 → TD-TC-036370.step1.auth-only.json, TD-TC-036370.step2.completion.json<br>TC-036371 → TD-TC-036371.step1.auth-only.json, TD-TC-036371.step2.completion.json, TD-TC-036371.step3.reversal.json<br>TC-036372 → TD-TC-036372.step1.auth-only.json, TD-TC-036372.step2.completion.json, TD-TC-036372.step3.timeout-reversal.json<br>TC-036373 → TD-TC-036373.step1.auth-only.json, TD-TC-036373.step2.completion.json<br>TC-036374 → TD-TC-036374.step1.auth-only.json, TD-TC-036374.step2.completion.json<br>TC-036376 → TD-TC-036376.step1.auth-only.json, TD-TC-036376.step2.cancellation.json, TD-TC-036376.step3.totals.json<br>TC-036377 → TD-TC-036377.step1.auth-only.json, TD-TC-036377.step2.completion.json, TD-TC-036377.step3.totals.json<br>TC-036378 → TD-TC-036378.step1.auth-only.json, TD-TC-036378.step2.totals.json<br>TC-036380 → TD-TC-036380.json<br>TC-036381 → TD-TC-036381.json<br>TC-036385 → TD-TC-036385.json<br>TC-036439 → TD-TC-036439.json<br>TC-036440 → TD-TC-036440.step1.return.json, TD-TC-036440.step2.totals.json<br>TC-036465 → TD-TC-036465.json<br>TC-036466 → TD-TC-036466.step1.balance-inquiry.json, TD-TC-036466.step2.totals.json<br>TC-036485 → TD-TC-036485.json<br>TC-036486 → TD-TC-036486.step1.sv-activation.json, TD-TC-036486.step2.totals.json<br>TC-036505 → TD-TC-036505.json<br>TC-036506 → TD-TC-036506.step1.sv-deactivation.json, TD-TC-036506.step2.totals.json<br>TC-036525 → TD-TC-036525.json<br>TC-036526 → TD-TC-036526.step1.sv-balance-merge.json, TD-TC-036526.step2.totals.json<br>TC-036545 → TD-TC-036545.json<br>TC-036546 → TD-TC-036546.step1.sv-replace-card.json, TD-TC-036546.step2.totals.json<br>TC-036565 → TD-TC-036565.json<br>TC-036566 → TD-TC-036566.step1.sv-recharge.json, TD-TC-036566.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036105** (BR60_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036105.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5567908405379346`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`361051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-036105.json line 27](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036105.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-036166 → TD-TC-036166.step1.auth-only.json, TD-TC-036166.step2.totals.json<br>TC-036206 → TD-TC-036206.step1.auth-only.json, TD-TC-036206.step2.totals.json<br>TC-036242 → TD-TC-036242.step1.auth-only.json, TD-TC-036242.step2.totals.json<br>TC-036280 → TD-TC-036280.step1.auth-only.json, TD-TC-036280.step2.totals.json<br>TC-036313 → TD-TC-036313.step1.auth-only.json, TD-TC-036313.step2.totals.json<br>TC-036346 → TD-TC-036346.step1.auth-only.json, TD-TC-036346.step2.totals.json<br>TC-036378 → TD-TC-036378.step1.auth-only.json, TD-TC-036378.step2.totals.json<br>TC-036412 → TD-TC-036412.step1.auth-only.json, TD-TC-036412.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036166** (BR60_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-036166.step1.auth-only.json`, `TD-TC-036166.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036166.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5561655505845470`**<br>• **Card Discretionary Block Data** = **`28062015802806548610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`361661`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036166.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`IVVZ21OW`**<br>• **Software Version** = **`4ZRODAQJ`**<br>• **Firmware Version** = **`Y1CP6O9M`**<br>• **Sequence Number** = **`361662`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-036166.step2.totals.json line 20](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_data/TD-TC-036166.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**208 TCs** (Main)<br>TC-036012 → TD-TC-036012.step1.purchase.json, TD-TC-036012.step2.reversal.json<br>TC-036013 → TD-TC-036013.step1.purchase.json, TD-TC-036013.step2.timeout-reversal.json<br>TC-036014 → TD-TC-036014.step1.purchase.json, TD-TC-036014.step2.timeout-reversal.json, TD-TC-036014.step3.timeout-reversal.json<br>TC-036016 → TD-TC-036016.step1.purchase.json, TD-TC-036016.step2.timeout-reversal.json<br>TC-036017 → TD-TC-036017.step1.purchase.json, TD-TC-036017.step2.timeout-reversal.json<br>TC-036018 → TD-TC-036018.step1.purchase.json, TD-TC-036018.step2.timeout-reversal.json, TD-TC-036018.step3.timeout-reversal.json, TD-TC-036018.step4.timeout-reversal.json<br>TC-036029 → TD-TC-036029.step1.purchase.json, TD-TC-036029.step2.reversal.json<br>TC-036030 → TD-TC-036030.step1.purchase.json, TD-TC-036030.step2.timeout-reversal.json<br>TC-036031 → TD-TC-036031.step1.purchase.json, TD-TC-036031.step2.timeout-reversal.json, TD-TC-036031.step3.timeout-reversal.json<br>TC-036033 → TD-TC-036033.step1.purchase.json, TD-TC-036033.step2.timeout-reversal.json<br>TC-036034 → TD-TC-036034.step1.purchase.json, TD-TC-036034.step2.timeout-reversal.json<br>TC-036035 → TD-TC-036035.step1.purchase.json, TD-TC-036035.step2.timeout-reversal.json, TD-TC-036035.step3.timeout-reversal.json, TD-TC-036035.step4.timeout-reversal.json<br>TC-036036 → TD-TC-036036.step1.purchase.json, TD-TC-036036.step2.reversal.json, TD-TC-036036.step3.totals.json<br>TC-036040 → TD-TC-036040.step1.purchase.json, TD-TC-036040.step2.reversal.json<br>TC-036047 → TD-TC-036047.step1.purchase.json, TD-TC-036047.step2.reversal.json<br>TC-036048 → TD-TC-036048.step1.purchase.json, TD-TC-036048.step2.timeout-reversal.json<br>TC-036049 → TD-TC-036049.step1.purchase.json, TD-TC-036049.step2.timeout-reversal.json, TD-TC-036049.step3.timeout-reversal.json<br>TC-036051 → TD-TC-036051.step1.purchase.json, TD-TC-036051.step2.timeout-reversal.json<br>TC-036052 → TD-TC-036052.step1.purchase.json, TD-TC-036052.step2.timeout-reversal.json<br>TC-036053 → TD-TC-036053.step1.purchase.json, TD-TC-036053.step2.timeout-reversal.json, TD-TC-036053.step3.timeout-reversal.json, TD-TC-036053.step4.timeout-reversal.json<br>TC-036054 → TD-TC-036054.step1.purchase.json, TD-TC-036054.step2.reversal.json, TD-TC-036054.step3.totals.json<br>TC-036063 → TD-TC-036063.step1.purchase.json, TD-TC-036063.step2.reversal.json<br>TC-036064 → TD-TC-036064.step1.purchase.json, TD-TC-036064.step2.timeout-reversal.json<br>TC-036065 → TD-TC-036065.step1.purchase.json, TD-TC-036065.step2.timeout-reversal.json, TD-TC-036065.step3.timeout-reversal.json<br>TC-036067 → TD-TC-036067.step1.purchase.json, TD-TC-036067.step2.timeout-reversal.json<br>TC-036068 → TD-TC-036068.step1.purchase.json, TD-TC-036068.step2.timeout-reversal.json<br>TC-036069 → TD-TC-036069.step1.purchase.json, TD-TC-036069.step2.timeout-reversal.json, TD-TC-036069.step3.timeout-reversal.json, TD-TC-036069.step4.timeout-reversal.json<br>TC-036070 → TD-TC-036070.step1.purchase.json, TD-TC-036070.step2.reversal.json, TD-TC-036070.step3.totals.json<br>TC-036079 → TD-TC-036079.step1.purchase.json, TD-TC-036079.step2.reversal.json<br>TC-036080 → TD-TC-036080.step1.purchase.json, TD-TC-036080.step2.timeout-reversal.json<br>TC-036081 → TD-TC-036081.step1.purchase.json, TD-TC-036081.step2.timeout-reversal.json, TD-TC-036081.step3.timeout-reversal.json<br>TC-036083 → TD-TC-036083.step1.purchase.json, TD-TC-036083.step2.timeout-reversal.json<br>TC-036084 → TD-TC-036084.step1.purchase.json, TD-TC-036084.step2.timeout-reversal.json<br>TC-036085 → TD-TC-036085.step1.purchase.json, TD-TC-036085.step2.timeout-reversal.json, TD-TC-036085.step3.timeout-reversal.json, TD-TC-036085.step4.timeout-reversal.json<br>TC-036086 → TD-TC-036086.step1.purchase.json, TD-TC-036086.step2.reversal.json, TD-TC-036086.step3.totals.json<br>TC-036095 → TD-TC-036095.step1.purchase.json, TD-TC-036095.step2.reversal.json<br>TC-036096 → TD-TC-036096.step1.purchase.json, TD-TC-036096.step2.timeout-reversal.json<br>TC-036097 → TD-TC-036097.step1.purchase.json, TD-TC-036097.step2.timeout-reversal.json, TD-TC-036097.step3.timeout-reversal.json<br>TC-036099 → TD-TC-036099.step1.purchase.json, TD-TC-036099.step2.timeout-reversal.json<br>TC-036100 → TD-TC-036100.step1.purchase.json, TD-TC-036100.step2.timeout-reversal.json<br>TC-036101 → TD-TC-036101.step1.purchase.json, TD-TC-036101.step2.timeout-reversal.json, TD-TC-036101.step3.timeout-reversal.json, TD-TC-036101.step4.timeout-reversal.json<br>TC-036102 → TD-TC-036102.step1.purchase.json, TD-TC-036102.step2.reversal.json, TD-TC-036102.step3.totals.json<br>TC-036111 → TD-TC-036111.step1.purchase.json, TD-TC-036111.step2.reversal.json<br>TC-036112 → TD-TC-036112.step1.purchase.json, TD-TC-036112.step2.timeout-reversal.json<br>TC-036113 → TD-TC-036113.step1.purchase.json, TD-TC-036113.step2.timeout-reversal.json, TD-TC-036113.step3.timeout-reversal.json<br>TC-036115 → TD-TC-036115.step1.purchase.json, TD-TC-036115.step2.timeout-reversal.json<br>TC-036116 → TD-TC-036116.step1.purchase.json, TD-TC-036116.step2.timeout-reversal.json<br>TC-036117 → TD-TC-036117.step1.purchase.json, TD-TC-036117.step2.timeout-reversal.json, TD-TC-036117.step3.timeout-reversal.json, TD-TC-036117.step4.timeout-reversal.json<br>TC-036118 → TD-TC-036118.step1.purchase.json, TD-TC-036118.step2.reversal.json, TD-TC-036118.step3.totals.json<br>TC-036127 → TD-TC-036127.step1.purchase.json, TD-TC-036127.step2.reversal.json<br>TC-036128 → TD-TC-036128.step1.purchase.json, TD-TC-036128.step2.timeout-reversal.json<br>TC-036129 → TD-TC-036129.step1.purchase.json, TD-TC-036129.step2.timeout-reversal.json, TD-TC-036129.step3.timeout-reversal.json<br>TC-036131 → TD-TC-036131.step1.purchase.json, TD-TC-036131.step2.timeout-reversal.json<br>TC-036132 → TD-TC-036132.step1.purchase.json, TD-TC-036132.step2.timeout-reversal.json<br>TC-036133 → TD-TC-036133.step1.purchase.json, TD-TC-036133.step2.timeout-reversal.json, TD-TC-036133.step3.timeout-reversal.json, TD-TC-036133.step4.timeout-reversal.json<br>TC-036134 → TD-TC-036134.step1.purchase.json, TD-TC-036134.step2.reversal.json, TD-TC-036134.step3.totals.json<br>TC-036155 → TD-TC-036155.step1.auth-only.json, TD-TC-036155.step2.cancellation.json<br>TC-036157 → TD-TC-036157.step1.auth-only.json, TD-TC-036157.step2.completion.json, TD-TC-036157.step3.reversal.json<br>TC-036158 → TD-TC-036158.step1.auth-only.json, TD-TC-036158.step2.completion.json, TD-TC-036158.step3.timeout-reversal.json<br>TC-036163 → TD-TC-036163.step1.auth-only.json, TD-TC-036163.step2.cancellation.json, TD-TC-036163.step3.cancellation.json<br>TC-036164 → TD-TC-036164.step1.auth-only.json, TD-TC-036164.step2.cancellation.json, TD-TC-036164.step3.totals.json<br>TC-036195 → TD-TC-036195.step1.auth-only.json, TD-TC-036195.step2.cancellation.json<br>TC-036197 → TD-TC-036197.step1.auth-only.json, TD-TC-036197.step2.completion.json, TD-TC-036197.step3.reversal.json<br>TC-036198 → TD-TC-036198.step1.auth-only.json, TD-TC-036198.step2.completion.json, TD-TC-036198.step3.timeout-reversal.json<br>TC-036203 → TD-TC-036203.step1.auth-only.json, TD-TC-036203.step2.cancellation.json, TD-TC-036203.step3.cancellation.json<br>TC-036204 → TD-TC-036204.step1.auth-only.json, TD-TC-036204.step2.cancellation.json, TD-TC-036204.step3.totals.json<br>TC-036214 → TD-TC-036214.step1.auth-only.json, TD-TC-036214.step2.cancellation.json<br>TC-036233 → TD-TC-036233.step1.auth-only.json, TD-TC-036233.step2.cancellation.json<br>TC-036235 → TD-TC-036235.step1.auth-only.json, TD-TC-036235.step2.completion.json, TD-TC-036235.step3.reversal.json<br>TC-036236 → TD-TC-036236.step1.auth-only.json, TD-TC-036236.step2.completion.json, TD-TC-036236.step3.timeout-reversal.json<br>TC-036239 → TD-TC-036239.step1.auth-only.json, TD-TC-036239.step2.cancellation.json, TD-TC-036239.step3.cancellation.json<br>TC-036240 → TD-TC-036240.step1.auth-only.json, TD-TC-036240.step2.cancellation.json, TD-TC-036240.step3.totals.json<br>TC-036253 → TD-TC-036253.json<br>TC-036271 → TD-TC-036271.step1.auth-only.json, TD-TC-036271.step2.cancellation.json<br>TC-036273 → TD-TC-036273.step1.auth-only.json, TD-TC-036273.step2.completion.json, TD-TC-036273.step3.reversal.json<br>TC-036274 → TD-TC-036274.step1.auth-only.json, TD-TC-036274.step2.completion.json, TD-TC-036274.step3.timeout-reversal.json<br>TC-036277 → TD-TC-036277.step1.auth-only.json, TD-TC-036277.step2.cancellation.json, TD-TC-036277.step3.cancellation.json<br>TC-036278 → TD-TC-036278.step1.auth-only.json, TD-TC-036278.step2.cancellation.json, TD-TC-036278.step3.totals.json<br>TC-036304 → TD-TC-036304.step1.auth-only.json, TD-TC-036304.step2.cancellation.json<br>TC-036306 → TD-TC-036306.step1.auth-only.json, TD-TC-036306.step2.completion.json, TD-TC-036306.step3.reversal.json<br>TC-036307 → TD-TC-036307.step1.auth-only.json, TD-TC-036307.step2.completion.json, TD-TC-036307.step3.timeout-reversal.json<br>TC-036310 → TD-TC-036310.step1.auth-only.json, TD-TC-036310.step2.cancellation.json, TD-TC-036310.step3.cancellation.json<br>TC-036311 → TD-TC-036311.step1.auth-only.json, TD-TC-036311.step2.cancellation.json, TD-TC-036311.step3.totals.json<br>TC-036337 → TD-TC-036337.step1.auth-only.json, TD-TC-036337.step2.cancellation.json<br>TC-036339 → TD-TC-036339.step1.auth-only.json, TD-TC-036339.step2.completion.json, TD-TC-036339.step3.reversal.json<br>TC-036340 → TD-TC-036340.step1.auth-only.json, TD-TC-036340.step2.completion.json, TD-TC-036340.step3.timeout-reversal.json<br>TC-036343 → TD-TC-036343.step1.auth-only.json, TD-TC-036343.step2.cancellation.json, TD-TC-036343.step3.cancellation.json<br>TC-036344 → TD-TC-036344.step1.auth-only.json, TD-TC-036344.step2.cancellation.json, TD-TC-036344.step3.totals.json<br>TC-036369 → TD-TC-036369.step1.auth-only.json, TD-TC-036369.step2.cancellation.json<br>TC-036371 → TD-TC-036371.step1.auth-only.json, TD-TC-036371.step2.completion.json, TD-TC-036371.step3.reversal.json<br>TC-036372 → TD-TC-036372.step1.auth-only.json, TD-TC-036372.step2.completion.json, TD-TC-036372.step3.timeout-reversal.json<br>TC-036375 → TD-TC-036375.step1.auth-only.json, TD-TC-036375.step2.cancellation.json, TD-TC-036375.step3.cancellation.json<br>TC-036376 → TD-TC-036376.step1.auth-only.json, TD-TC-036376.step2.cancellation.json, TD-TC-036376.step3.totals.json<br>TC-036403 → TD-TC-036403.step1.auth-only.json, TD-TC-036403.step2.cancellation.json<br>TC-036405 → TD-TC-036405.step1.auth-only.json, TD-TC-036405.step2.completion.json, TD-TC-036405.step3.reversal.json<br>TC-036406 → TD-TC-036406.step1.auth-only.json, TD-TC-036406.step2.completion.json, TD-TC-036406.step3.timeout-reversal.json<br>TC-036409 → TD-TC-036409.step1.auth-only.json, TD-TC-036409.step2.cancellation.json, TD-TC-036409.step3.cancellation.json<br>TC-036410 → TD-TC-036410.step1.auth-only.json, TD-TC-036410.step2.cancellation.json, TD-TC-036410.step3.totals.json<br>TC-036419 → TD-TC-036419.json<br>TC-036420 → TD-TC-036420.step1.return.json, TD-TC-036420.step2.totals.json<br>TC-036421 → TD-TC-036421.json<br>TC-036423 → TD-TC-036423.json<br>TC-036424 → TD-TC-036424.step1.return.json, TD-TC-036424.step2.totals.json<br>TC-036425 → TD-TC-036425.json<br>TC-036427 → TD-TC-036427.json<br>TC-036428 → TD-TC-036428.step1.return.json, TD-TC-036428.step2.totals.json<br>TC-036430 → TD-TC-036430.json<br>TC-036431 → TD-TC-036431.step1.return.json, TD-TC-036431.step2.totals.json<br>TC-036433 → TD-TC-036433.json<br>TC-036434 → TD-TC-036434.step1.return.json, TD-TC-036434.step2.totals.json<br>TC-036436 → TD-TC-036436.json<br>TC-036437 → TD-TC-036437.step1.return.json, TD-TC-036437.step2.totals.json<br>TC-036439 → TD-TC-036439.json<br>TC-036440 → TD-TC-036440.step1.return.json, TD-TC-036440.step2.totals.json<br>TC-036442 → TD-TC-036442.json<br>TC-036443 → TD-TC-036443.step1.return.json, TD-TC-036443.step2.totals.json<br>TC-036445 → TD-TC-036445.json<br>TC-036446 → TD-TC-036446.step1.balance-inquiry.json, TD-TC-036446.step2.totals.json<br>TC-036447 → TD-TC-036447.json<br>TC-036449 → TD-TC-036449.json<br>TC-036450 → TD-TC-036450.step1.balance-inquiry.json, TD-TC-036450.step2.totals.json<br>TC-036451 → TD-TC-036451.json<br>TC-036453 → TD-TC-036453.json<br>TC-036454 → TD-TC-036454.step1.balance-inquiry.json, TD-TC-036454.step2.totals.json<br>TC-036456 → TD-TC-036456.json<br>TC-036457 → TD-TC-036457.step1.balance-inquiry.json, TD-TC-036457.step2.totals.json<br>TC-036459 → TD-TC-036459.json<br>TC-036460 → TD-TC-036460.step1.balance-inquiry.json, TD-TC-036460.step2.totals.json<br>TC-036462 → TD-TC-036462.json<br>TC-036463 → TD-TC-036463.step1.balance-inquiry.json, TD-TC-036463.step2.totals.json<br>TC-036465 → TD-TC-036465.json<br>TC-036466 → TD-TC-036466.step1.balance-inquiry.json, TD-TC-036466.step2.totals.json<br>TC-036468 → TD-TC-036468.json<br>TC-036469 → TD-TC-036469.step1.balance-inquiry.json, TD-TC-036469.step2.totals.json<br>TC-036471 → TD-TC-036471.json<br>TC-036472 → TD-TC-036472.step1.sv-activation.json, TD-TC-036472.step2.totals.json<br>TC-036476 → TD-TC-036476.json<br>TC-036477 → TD-TC-036477.step1.sv-activation.json, TD-TC-036477.step2.totals.json<br>TC-036479 → TD-TC-036479.json<br>TC-036480 → TD-TC-036480.step1.sv-activation.json, TD-TC-036480.step2.totals.json<br>TC-036482 → TD-TC-036482.json<br>TC-036483 → TD-TC-036483.step1.sv-activation.json, TD-TC-036483.step2.totals.json<br>TC-036485 → TD-TC-036485.json<br>TC-036486 → TD-TC-036486.step1.sv-activation.json, TD-TC-036486.step2.totals.json<br>TC-036488 → TD-TC-036488.json<br>TC-036489 → TD-TC-036489.step1.sv-activation.json, TD-TC-036489.step2.totals.json<br>TC-036491 → TD-TC-036491.json<br>TC-036492 → TD-TC-036492.step1.sv-deactivation.json, TD-TC-036492.step2.totals.json<br>TC-036496 → TD-TC-036496.json<br>TC-036497 → TD-TC-036497.step1.sv-deactivation.json, TD-TC-036497.step2.totals.json<br>TC-036499 → TD-TC-036499.json<br>TC-036500 → TD-TC-036500.step1.sv-deactivation.json, TD-TC-036500.step2.totals.json<br>TC-036502 → TD-TC-036502.json<br>TC-036503 → TD-TC-036503.step1.sv-deactivation.json, TD-TC-036503.step2.totals.json<br>TC-036505 → TD-TC-036505.json<br>TC-036506 → TD-TC-036506.step1.sv-deactivation.json, TD-TC-036506.step2.totals.json<br>TC-036508 → TD-TC-036508.json<br>TC-036509 → TD-TC-036509.step1.sv-deactivation.json, TD-TC-036509.step2.totals.json<br>TC-036511 → TD-TC-036511.json<br>TC-036512 → TD-TC-036512.step1.sv-balance-merge.json, TD-TC-036512.step2.totals.json<br>TC-036516 → TD-TC-036516.json<br>TC-036517 → TD-TC-036517.step1.sv-balance-merge.json, TD-TC-036517.step2.totals.json<br>TC-036519 → TD-TC-036519.json<br>TC-036520 → TD-TC-036520.step1.sv-balance-merge.json, TD-TC-036520.step2.totals.json<br>TC-036522 → TD-TC-036522.json<br>TC-036523 → TD-TC-036523.step1.sv-balance-merge.json, TD-TC-036523.step2.totals.json<br>TC-036525 → TD-TC-036525.json<br>TC-036526 → TD-TC-036526.step1.sv-balance-merge.json, TD-TC-036526.step2.totals.json<br>TC-036528 → TD-TC-036528.json<br>TC-036529 → TD-TC-036529.step1.sv-balance-merge.json, TD-TC-036529.step2.totals.json<br>TC-036531 → TD-TC-036531.json<br>TC-036532 → TD-TC-036532.step1.sv-replace-card.json, TD-TC-036532.step2.totals.json<br>TC-036536 → TD-TC-036536.json<br>TC-036537 → TD-TC-036537.step1.sv-replace-card.json, TD-TC-036537.step2.totals.json<br>TC-036539 → TD-TC-036539.json<br>TC-036540 → TD-TC-036540.step1.sv-replace-card.json, TD-TC-036540.step2.totals.json<br>TC-036542 → TD-TC-036542.json<br>TC-036543 → TD-TC-036543.step1.sv-replace-card.json, TD-TC-036543.step2.totals.json<br>TC-036545 → TD-TC-036545.json<br>TC-036546 → TD-TC-036546.step1.sv-replace-card.json, TD-TC-036546.step2.totals.json<br>TC-036548 → TD-TC-036548.json<br>TC-036549 → TD-TC-036549.step1.sv-replace-card.json, TD-TC-036549.step2.totals.json<br>TC-036551 → TD-TC-036551.json<br>TC-036552 → TD-TC-036552.step1.sv-recharge.json, TD-TC-036552.step2.totals.json<br>TC-036556 → TD-TC-036556.json<br>TC-036557 → TD-TC-036557.step1.sv-recharge.json, TD-TC-036557.step2.totals.json<br>TC-036559 → TD-TC-036559.json<br>TC-036560 → TD-TC-036560.step1.sv-recharge.json, TD-TC-036560.step2.totals.json<br>TC-036562 → TD-TC-036562.json<br>TC-036563 → TD-TC-036563.step1.sv-recharge.json, TD-TC-036563.step2.totals.json<br>TC-036565 → TD-TC-036565.json<br>TC-036566 → TD-TC-036566.step1.sv-recharge.json, TD-TC-036566.step2.totals.json<br>TC-036568 → TD-TC-036568.json<br>TC-036569 → TD-TC-036569.step1.sv-recharge.json, TD-TC-036569.step2.totals.json<br>TC-036586 → TD-TC-036586.step1.purchase.json, TD-TC-036586.step2.reversal.json, TD-TC-036586.step3.reversal.json<br>TC-036588 → TD-TC-036588.step1.purchase.json, TD-TC-036588.step2.reversal.json, TD-TC-036588.step3.reversal.json<br>TC-036590 → TD-TC-036590.step1.purchase.json, TD-TC-036590.step2.reversal.json, TD-TC-036590.step3.reversal.json<br>TC-036592 → TD-TC-036592.step1.purchase.json, TD-TC-036592.step2.reversal.json, TD-TC-036592.step3.reversal.json<br>TC-036594 → TD-TC-036594.step1.purchase.json, TD-TC-036594.step2.reversal.json, TD-TC-036594.step3.reversal.json<br>TC-036596 → TD-TC-036596.step1.purchase.json, TD-TC-036596.step2.reversal.json, TD-TC-036596.step3.reversal.json<br>TC-036598 → TD-TC-036598.step1.purchase.json, TD-TC-036598.step2.reversal.json, TD-TC-036598.step3.reversal.json<br>TC-036615 → TD-TC-036615.json<br>TC-036616 → TD-TC-036616.json<br>TC-036617 → TD-TC-036617.json<br>TC-036618 → TD-TC-036618.json<br>TC-036619 → TD-TC-036619.json<br>TC-036620 → TD-TC-036620.json<br>TC-036621 → TD-TC-036621.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-036019.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036012** (BR60_TS1_TC8)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-036012.step1.purchase.json`, `TD-TC-036012.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036012.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569259870669532`**<br>• **Card Discretionary Block Data** = **`31092018078091403210`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360121`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036012.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5569259870669532`**<br>• **Card Discretionary Block Data** = **`3109`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360121`**<br>• **Approval Number** = **`Y0LNXM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 7](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L7>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-036138 → TD-TC-036138.json<br>TC-036144 → TD-TC-036144.json<br>TC-036145 → TD-TC-036145.json<br>TC-036153 → TD-TC-036153.json<br>TC-036177 → TD-TC-036177.json<br>TC-036183 → TD-TC-036183.json<br>TC-036184 → TD-TC-036184.json<br>TC-036192 → TD-TC-036192.json<br>TC-036216 → TD-TC-036216.json<br>TC-036223 → TD-TC-036223.json<br>TC-036231 → TD-TC-036231.json<br>TC-036254 → TD-TC-036254.json<br>TC-036261 → TD-TC-036261.json<br>TC-036269 → TD-TC-036269.json<br>TC-036287 → TD-TC-036287.json<br>TC-036294 → TD-TC-036294.json<br>TC-036302 → TD-TC-036302.json<br>TC-036320 → TD-TC-036320.json<br>TC-036327 → TD-TC-036327.json<br>TC-036335 → TD-TC-036335.json<br>TC-036353 → TD-TC-036353.json<br>TC-036360 → TD-TC-036360.json<br>TC-036368 → TD-TC-036368.json<br>TC-036386 → TD-TC-036386.json<br>TC-036393 → TD-TC-036393.json<br>TC-036401 → TD-TC-036401.json<br>TC-036629 → TD-TC-036629.json<br>TC-036630 → TD-TC-036630.json<br>TC-036631 → TD-TC-036631.json<br>TC-036632 → TD-TC-036632.json<br>TC-036633 → TD-TC-036633.json<br>TC-036634 → TD-TC-036634.json<br>TC-036636 → TD-TC-036636.json<br>TC-036637 → TD-TC-036637.json<br>TC-036640 → TD-TC-036640.json<br>TC-036641 → TD-TC-036641.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036138** (BR60_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-036138.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5565759502161323`**<br>• **Card Discretionary Block Data** = **`27032017060278866510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`361381`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-036639 → TD-TC-036639.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036639** (BR60_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-036639.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5563424327955373`**<br>• **Card Discretionary Block Data** = **`30012014203786321610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366391`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/the_home_depot_gift_card_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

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

**Rule check of Response Additional Information → Table 034.**<br><br>Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 034 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 034 per ADDINFO-RULE-046<br><br>**Recorded review:** `af0bd9bd`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 034 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 034 per ADDINFO-RULE-046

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

**Rule check of Response Additional Information → Table 038.**<br><br>Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 038 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 038 per ADDINFO-RULE-051<br><br>**Recorded review:** `8acc9944`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 038 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 038 per ADDINFO-RULE-051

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

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 039 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 039 per ADDINFO-RULE-058<br><br>**Recorded review:** `c3cd1d59`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 039 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 039 per ADDINFO-RULE-058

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

**Rule check of Response Additional Information → Table 044.**<br><br>Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 044 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 044 per ADDINFO-RULE-060<br><br>**Recorded review:** `6bdcaa11`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 044 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 044 per ADDINFO-RULE-060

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

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 045 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 045 per ADDINFO-RULE-061<br><br>**Recorded review:** `514a0ca6`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 045 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 045 per ADDINFO-RULE-061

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

**Rule check of Response Additional Information → Table 046.**<br><br>Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 046 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 046 per ADDINFO-RULE-062<br><br>**Recorded review:** `f223b908`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 046 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 046 per ADDINFO-RULE-062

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

**Rule check of Response Additional Information → Table 047.**<br><br>Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 047 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 047 per ADDINFO-RULE-063<br><br>**Recorded review:** `c612efc7`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-036105, TC-036106, TC-036107: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 047 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 047 per ADDINFO-RULE-063

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-036007`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-036007 step1/2 and 'code E-2b 078' (compendium p.275 '078 Phone Stored value'): the validator's expected 020 Credit does not fit a gift card, but 079 'Stored value' also exists and ATL105 names no Home Depot card type - which code the program uses needs SME.<br><br>**Action:** card type for Home Depot gift card (078 or 079?)<br><br>**Recorded review:** `253b3e1a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036007** (BR60_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036007.step1.purchase.json`, `TD-TC-036007.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-036007 step1/2 and 'code E-2b 078' (compendium p.275 '078 Phone Stored value'): the validator's expected 020 Credit does not fit a gift card, but 079 'Stored value' also exists and ATL105 names no Home Depot card type - which code the program uses needs SME. ⚠️<br><br>**Step 4: Action.** card type for Home Depot gift card (078 or 079?)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-036006`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-036006.json and 'code E-2b 078' (compendium p.275 '078 Phone Stored value'): Credit 020 does not fit a stored value gift card, but 079 'Stored value' also exists and ATL105 names no Home Depot card type - needs SME.<br><br>**Action:** card type for Home Depot gift card (078 or 079?)<br><br>**Recorded review:** `fb6c129c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036006** (BR60_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036006.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0078` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-036006.json and 'code E-2b 078' (compendium p.275 '078 Phone Stored value'): Credit 020 does not fit a stored value gift card, but 079 'Stored value' also exists and ATL105 names no Home Depot card type - needs SME. ⚠️<br><br>**Step 4: Action.** card type for Home Depot gift card (078 or 079?)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-036019`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): opened TC-036019 record: Totals Request step has response_code tier INFER, value null, acceptable_values 5/6/B/D/N/W without a stated host setup (precedent C-04).<br><br>**Action:** one stated response code<br><br>**Recorded review:** `543762e9`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036019** (BR60_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-036019.step1.purchase.json`, `TD-TC-036019.step2.reversal.json`, `TD-TC-036019.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable 5,6,B,D,N,W` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-036019 record: Totals Request step has response_code tier INFER, value null, acceptable_values 5/6/B/D/N/W without a stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated response code

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-036105`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TD-TC-036105.json: COF purchase (Table 005 = 101) sends expiry 0827; ATL105 does not state the expiry format for stored credentials (precedent S-xx).<br><br>**Action:** format to confirm<br><br>**Recorded review:** `3d3f85fa`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036105** (BR60_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036105.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0827` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-036105.json: COF purchase (Table 005 = 101) sends expiry 0827; ATL105 does not state the expiry format for stored credentials (precedent S-xx). ⚠️<br><br>**Step 4: Action.** format to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-036151`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened TD-TC-036151 step1 (EMV auth only with Segment 130) and step2 completion (no Segment 130, CDBD 3103); no rule opened decides whether the completion needs chip data (precedent S-xx).<br><br>**Action:** to confirm<br><br>**Recorded review:** `4eaf56a6`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036151** (BR60_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036151.step1.auth-only.json`, `TD-TC-036151.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 130 (step 2)`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TD-TC-036151 step1 (EMV auth only with Segment 130) and step2 completion (no Segment 130, CDBD 3103); no rule opened decides whether the completion needs chip data (precedent S-xx). ⚠️<br><br>**Step 4: Action.** to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-036165`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened TD-TC-036165 steps 1-3 (auth only, completion, totals with CC only); CODE-RULE-053 says the grand total excludes AO but does not decide whether the AO bucket is sent after a completion.<br><br>**Action:** AO bucket to confirm<br><br>**Recorded review:** `a22cc77a`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-053<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036165** (BR60_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-036165.step1.auth-only.json`, `TD-TC-036165.step2.completion.json`, `TD-TC-036165.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `CC only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-036165 steps 1-3 (auth only, completion, totals with CC only); CODE-RULE-053 says the grand total excludes AO but does not decide whether the AO bucket is sent after a completion. ⚠️<br><br>**Step 4: Action.** AO bucket to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-036420`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened TD-TC-036420 steps 1-2: Merchandise Return 1500 then totals; CODE-RULE-052 gives return -amount, so the net is negative, but ATL105 defines no sign for totals amounts.<br><br>**Action:** negative net - sign undefined<br><br>**Recorded review:** `526d85cb`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036420** (BR60_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-036420.step1.return.json`, `TD-TC-036420.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → CC bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TD-TC-036420 steps 1-2: Merchandise Return 1500 then totals; CODE-RULE-052 gives return -amount, so the net is negative, but ATL105 defines no sign for totals amounts. ⚠️<br><br>**Step 4: Action.** negative net - sign undefined

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-036008 → TD-TC-036008.step1.purchase.json, TD-TC-036008.step2.reversal.json<br>TC-036010 → TD-TC-036010.step1.purchase.json, TD-TC-036010.step2.timeout-reversal.json<br>TC-036025 → TD-TC-036025.step1.purchase.json, TD-TC-036025.step2.reversal.json<br>TC-036027 → TD-TC-036027.step1.purchase.json, TD-TC-036027.step2.timeout-reversal.json<br>TC-036043 → TD-TC-036043.step1.purchase.json, TD-TC-036043.step2.reversal.json<br>TC-036045 → TD-TC-036045.step1.purchase.json, TD-TC-036045.step2.timeout-reversal.json<br>TC-036059 → TD-TC-036059.step1.purchase.json, TD-TC-036059.step2.reversal.json<br>TC-036061 → TD-TC-036061.step1.purchase.json, TD-TC-036061.step2.timeout-reversal.json<br>TC-036075 → TD-TC-036075.step1.purchase.json, TD-TC-036075.step2.reversal.json<br>TC-036077 → TD-TC-036077.step1.purchase.json, TD-TC-036077.step2.timeout-reversal.json<br>TC-036091 → TD-TC-036091.step1.purchase.json, TD-TC-036091.step2.reversal.json<br>TC-036093 → TD-TC-036093.step1.purchase.json, TD-TC-036093.step2.timeout-reversal.json<br>TC-036107 → TD-TC-036107.step1.purchase.json, TD-TC-036107.step2.reversal.json<br>TC-036109 → TD-TC-036109.step1.purchase.json, TD-TC-036109.step2.timeout-reversal.json<br>TC-036123 → TD-TC-036123.step1.purchase.json, TD-TC-036123.step2.reversal.json<br>TC-036125 → TD-TC-036125.step1.purchase.json, TD-TC-036125.step2.timeout-reversal.json<br>TC-036150 → TD-TC-036150.step1.auth-only.json, TD-TC-036150.step2.cancellation.json<br>TC-036152 → TD-TC-036152.step1.auth-only.json, TD-TC-036152.step2.completion.json<br>TC-036189 → TD-TC-036189.step1.auth-only.json, TD-TC-036189.step2.cancellation.json<br>TC-036191 → TD-TC-036191.step1.auth-only.json, TD-TC-036191.step2.completion.json<br>TC-036228 → TD-TC-036228.step1.auth-only.json, TD-TC-036228.step2.cancellation.json<br>TC-036230 → TD-TC-036230.step1.auth-only.json, TD-TC-036230.step2.completion.json<br>TC-036266 → TD-TC-036266.step1.auth-only.json, TD-TC-036266.step2.cancellation.json<br>TC-036268 → TD-TC-036268.step1.auth-only.json, TD-TC-036268.step2.completion.json<br>TC-036299 → TD-TC-036299.step1.auth-only.json, TD-TC-036299.step2.cancellation.json<br>TC-036301 → TD-TC-036301.step1.auth-only.json, TD-TC-036301.step2.completion.json<br>TC-036332 → TD-TC-036332.step1.auth-only.json, TD-TC-036332.step2.cancellation.json<br>TC-036334 → TD-TC-036334.step1.auth-only.json, TD-TC-036334.step2.completion.json<br>TC-036365 → TD-TC-036365.step1.auth-only.json, TD-TC-036365.step2.cancellation.json<br>TC-036367 → TD-TC-036367.step1.auth-only.json, TD-TC-036367.step2.completion.json<br>TC-036398 → TD-TC-036398.step1.auth-only.json, TD-TC-036398.step2.cancellation.json<br>TC-036400 → TD-TC-036400.step1.auth-only.json, TD-TC-036400.step2.completion.json<br>TC-036632 → TD-TC-036632.json<br>TC-036638 → TD-TC-036638.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036008** (BR60_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-036008.step1.purchase.json`, `TD-TC-036008.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-036008.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-036252`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-036252 (Transaction Type C, card 078). The validator cites the credit list (10.1.2); ATL105 2026-3 PDF p.126 SVC supported list (Purchase/Capture, Purchase Reversal, Authorization Only, ... Cancellation) has no Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis.<br><br>**Conclusion:** premise grounded in SVC supported list<br><br>**Recorded review:** `1561aa60`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036252** (BR60_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 The Home Depot Gift Card Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-036252.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal not supported for this card` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-036252 (Transaction Type C, card 078). The validator cites the credit list (10.1.2); ATL105 2026-3 PDF p.126 SVC supported list (Purchase/Capture, Purchase Reversal, Authorization Only, ... Cancellation) has no Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise grounded in SVC supported list

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**Main**<br>`TC-036631`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TD-TC-036631.json: the test's objective is 'Required field Terminal Identifier omitted' and the file has no Terminal Identifier, so there is no 'different terminal' (precedent C-07).<br><br>**Conclusion:** no different terminal involved<br><br>**Recorded review:** `ddf8cf30`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/the_home_depot_gift_card_stored_value/The_Home_Depot_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036631** (BR60_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-036631.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `(omitted - deliberate)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-036631.json: the test's objective is 'Required field Terminal Identifier omitted' and the file has no Terminal Identifier, so there is no 'different terminal' (precedent C-07).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** no different terminal involved

</td>
</tr>
</tbody>
</table>
