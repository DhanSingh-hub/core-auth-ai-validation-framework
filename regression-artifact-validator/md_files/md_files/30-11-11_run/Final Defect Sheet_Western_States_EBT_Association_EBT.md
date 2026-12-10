# Run Set 30-11-2026: Defect Sheet (Western States EBT Association EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-490637b508`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `western_states_ebt_association_ebt:main:20261201-160653-85ede4` (status `finalized`)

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

**Main:** [Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md>) · easy-read: [Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `western_states_ebt_association_ebt@20261201-160653-85ede4`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-041366 → TD-TC-041366.step1.purchase.json, TD-TC-041366.step2.reversal.json<br>TC-041367 → TD-TC-041367.step1.purchase.json, TD-TC-041367.step2.reversal.json<br>TC-041368 → TD-TC-041368.step1.purchase.json, TD-TC-041368.step2.timeout-reversal.json<br>TC-041369 → TD-TC-041369.step1.purchase.json, TD-TC-041369.step2.timeout-reversal.json<br>TC-041374 → TD-TC-041374.step1.purchase.json, TD-TC-041374.step2.reversal.json<br>TC-041375 → TD-TC-041375.step1.purchase.json, TD-TC-041375.step2.timeout-reversal.json<br>TC-041376 → TD-TC-041376.step1.purchase.json, TD-TC-041376.step2.timeout-reversal.json, TD-TC-041376.step3.timeout-reversal.json<br>TC-041377 → TD-TC-041377.step1.purchase.json, TD-TC-041377.step2.timeout-reversal.json<br>TC-041378 → TD-TC-041378.step1.purchase.json, TD-TC-041378.step2.timeout-reversal.json<br>TC-041379 → TD-TC-041379.step1.purchase.json, TD-TC-041379.step2.timeout-reversal.json<br>TC-041380 → TD-TC-041380.step1.purchase.json, TD-TC-041380.step2.timeout-reversal.json, TD-TC-041380.step3.timeout-reversal.json, TD-TC-041380.step4.timeout-reversal.json<br>TC-041381 → TD-TC-041381.step1.purchase.json, TD-TC-041381.step2.reversal.json, TD-TC-041381.step3.totals.json<br>TC-041399 → TD-TC-041399.step1.purchase.json, TD-TC-041399.step2.reversal.json<br>TC-041400 → TD-TC-041400.step1.purchase.json, TD-TC-041400.step2.reversal.json<br>TC-041401 → TD-TC-041401.step1.purchase.json, TD-TC-041401.step2.timeout-reversal.json<br>TC-041402 → TD-TC-041402.step1.purchase.json, TD-TC-041402.step2.timeout-reversal.json<br>TC-041407 → TD-TC-041407.step1.purchase.json, TD-TC-041407.step2.reversal.json<br>TC-041408 → TD-TC-041408.step1.purchase.json, TD-TC-041408.step2.timeout-reversal.json<br>TC-041409 → TD-TC-041409.step1.purchase.json, TD-TC-041409.step2.timeout-reversal.json, TD-TC-041409.step3.timeout-reversal.json<br>TC-041410 → TD-TC-041410.step1.purchase.json, TD-TC-041410.step2.timeout-reversal.json<br>TC-041411 → TD-TC-041411.step1.purchase.json, TD-TC-041411.step2.timeout-reversal.json<br>TC-041412 → TD-TC-041412.step1.purchase.json, TD-TC-041412.step2.timeout-reversal.json<br>TC-041413 → TD-TC-041413.step1.purchase.json, TD-TC-041413.step2.timeout-reversal.json, TD-TC-041413.step3.timeout-reversal.json, TD-TC-041413.step4.timeout-reversal.json<br>TC-041414 → TD-TC-041414.step1.purchase.json, TD-TC-041414.step2.reversal.json, TD-TC-041414.step3.totals.json<br>TC-041432 → TD-TC-041432.step1.purchase.json, TD-TC-041432.step2.reversal.json<br>TC-041433 → TD-TC-041433.step1.purchase.json, TD-TC-041433.step2.reversal.json<br>TC-041434 → TD-TC-041434.step1.purchase.json, TD-TC-041434.step2.timeout-reversal.json<br>TC-041435 → TD-TC-041435.step1.purchase.json, TD-TC-041435.step2.timeout-reversal.json<br>TC-041439 → TD-TC-041439.step1.purchase.json, TD-TC-041439.step2.reversal.json<br>TC-041440 → TD-TC-041440.step1.purchase.json, TD-TC-041440.step2.timeout-reversal.json<br>TC-041441 → TD-TC-041441.step1.purchase.json, TD-TC-041441.step2.timeout-reversal.json, TD-TC-041441.step3.timeout-reversal.json<br>TC-041442 → TD-TC-041442.step1.purchase.json, TD-TC-041442.step2.timeout-reversal.json<br>TC-041443 → TD-TC-041443.step1.purchase.json, TD-TC-041443.step2.timeout-reversal.json<br>TC-041444 → TD-TC-041444.step1.purchase.json, TD-TC-041444.step2.timeout-reversal.json<br>TC-041445 → TD-TC-041445.step1.purchase.json, TD-TC-041445.step2.timeout-reversal.json, TD-TC-041445.step3.timeout-reversal.json, TD-TC-041445.step4.timeout-reversal.json<br>TC-041446 → TD-TC-041446.step1.purchase.json, TD-TC-041446.step2.reversal.json, TD-TC-041446.step3.totals.json<br>TC-041523 → TD-TC-041523.step1.return.json, TD-TC-041523.step2.void-return.json<br>TC-041524 → TD-TC-041524.step1.return.json, TD-TC-041524.step2.void-return.json<br>TC-041525 → TD-TC-041525.step1.return.json, TD-TC-041525.step2.void-return.json<br>TC-041526 → TD-TC-041526.step1.return.json, TD-TC-041526.step2.void-return.json, TD-TC-041526.step3.void-return.json<br>TC-041527 → TD-TC-041527.step1.return.json, TD-TC-041527.step2.void-return.json, TD-TC-041527.step3.totals.json<br>TC-041531 → TD-TC-041531.step1.return.json, TD-TC-041531.step2.void-return.json<br>TC-041532 → TD-TC-041532.step1.return.json, TD-TC-041532.step2.void-return.json<br>TC-041533 → TD-TC-041533.step1.return.json, TD-TC-041533.step2.void-return.json<br>TC-041534 → TD-TC-041534.step1.return.json, TD-TC-041534.step2.void-return.json, TD-TC-041534.step3.void-return.json<br>TC-041535 → TD-TC-041535.step1.return.json, TD-TC-041535.step2.void-return.json, TD-TC-041535.step3.totals.json<br>TC-041539 → TD-TC-041539.step1.return.json, TD-TC-041539.step2.void-return.json<br>TC-041540 → TD-TC-041540.step1.return.json, TD-TC-041540.step2.void-return.json<br>TC-041541 → TD-TC-041541.step1.return.json, TD-TC-041541.step2.void-return.json<br>TC-041542 → TD-TC-041542.step1.return.json, TD-TC-041542.step2.void-return.json, TD-TC-041542.step3.void-return.json<br>TC-041543 → TD-TC-041543.step1.return.json, TD-TC-041543.step2.void-return.json, TD-TC-041543.step3.totals.json<br>TC-041598 → TD-TC-041598.step1.purchase.json, TD-TC-041598.step2.reversal.json, TD-TC-041598.step3.reversal.json<br>TC-041600 → TD-TC-041600.step1.purchase.json, TD-TC-041600.step2.reversal.json, TD-TC-041600.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-041366.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0231' (February 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3102'; the file repeats '0231', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3102 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041366** (BR72_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-041366.step1.purchase.json`, `TD-TC-041366.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041366.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560981175949264`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Encrypted PIN Block Data** = **`C8A7846159C5C82E2A422965F5A7D96D4AEC`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`413661`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-041366.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560981175949264`**<br>• **Card Discretionary Block Data** = **`0231`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`GTZF5Y`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-041366.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0231' (February 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3102'; the file repeats '0231', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0231` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3102` - the expiry as YYMM (the original's MMYY `0231` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3102 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-041366.step2.reversal.json line 15](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data/TD-TC-041366.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-041492 → TD-TC-041492.step1.return.json, TD-TC-041492.step2.void-return.json, TD-TC-041492.step3.totals.json<br>TC-041501 → TD-TC-041501.step1.return.json, TD-TC-041501.step2.void-return.json, TD-TC-041501.step3.totals.json<br>TC-041511 → TD-TC-041511.step1.return.json, TD-TC-041511.step2.void-return.json, TD-TC-041511.step3.totals.json<br>TC-041519 → TD-TC-041519.step1.return.json, TD-TC-041519.step2.void-return.json, TD-TC-041519.step3.totals.json<br>TC-041527 → TD-TC-041527.step1.return.json, TD-TC-041527.step2.void-return.json, TD-TC-041527.step3.totals.json<br>TC-041535 → TD-TC-041535.step1.return.json, TD-TC-041535.step2.void-return.json, TD-TC-041535.step3.totals.json<br>TC-041543 → TD-TC-041543.step1.return.json, TD-TC-041543.step2.void-return.json, TD-TC-041543.step3.totals.json<br>TC-041551 → TD-TC-041551.step1.return.json, TD-TC-041551.step2.void-return.json, TD-TC-041551.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** Return +1/−1500 then its void: either no EF bucket (net 0) or count 1 with −1500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041492** (BR72_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-041492.step1.return.json`, `TD-TC-041492.step2.void-return.json`, `TD-TC-041492.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041492.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5567191475455094`**<br>• **Card Discretionary Block Data** = **`32072010781030981810`**<br>• **Encrypted PIN Block Data** = **`A339170DEF426B26926E54BFE6747FB36D08`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`414921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041492.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5567191475455094`**<br>• **Card Discretionary Block Data** = **`3207`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`414921`**<br>• **Approval Number** = **`IDW3UW`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-041492.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`G9B4S06E`**<br>• **Software Version** = **`QSTDMNRN`**<br>• **Firmware Version** = **`RIENMCOW`**<br>• **Sequence Number** = **`414922`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** Return +1/−1500 then its void: either no EF bucket (net 0) or count 1 with −1500<br><br>**Check by hand:** step 3, [TD-TC-041492.step3.totals.json line 5](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data/TD-TC-041492.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-041222 → TD-TC-041222.step1.purchase.json, TD-TC-041222.step2.reversal.json<br>TC-041223 → TD-TC-041223.step1.purchase.json, TD-TC-041223.step2.timeout-reversal.json<br>TC-041224 → TD-TC-041224.step1.purchase.json, TD-TC-041224.step2.timeout-reversal.json<br>TC-041231 → TD-TC-041231.step1.purchase.json, TD-TC-041231.step2.timeout-reversal.json, TD-TC-041231.step3.timeout-reversal.json<br>TC-041232 → TD-TC-041232.step1.purchase.json, TD-TC-041232.step2.timeout-reversal.json<br>TC-041258 → TD-TC-041258.step1.purchase.json, TD-TC-041258.step2.reversal.json<br>TC-041259 → TD-TC-041259.step1.purchase.json, TD-TC-041259.step2.reversal.json<br>TC-041260 → TD-TC-041260.step1.purchase.json, TD-TC-041260.step2.timeout-reversal.json<br>TC-041261 → TD-TC-041261.step1.purchase.json, TD-TC-041261.step2.timeout-reversal.json<br>TC-041269 → TD-TC-041269.step1.purchase.json, TD-TC-041269.step2.timeout-reversal.json, TD-TC-041269.step3.timeout-reversal.json<br>TC-041270 → TD-TC-041270.step1.purchase.json, TD-TC-041270.step2.timeout-reversal.json<br>TC-041294 → TD-TC-041294.step1.purchase.json, TD-TC-041294.step2.reversal.json<br>TC-041295 → TD-TC-041295.step1.purchase.json, TD-TC-041295.step2.reversal.json<br>TC-041296 → TD-TC-041296.step1.purchase.json, TD-TC-041296.step2.timeout-reversal.json<br>TC-041297 → TD-TC-041297.step1.purchase.json, TD-TC-041297.step2.timeout-reversal.json<br>TC-041304 → TD-TC-041304.step1.purchase.json, TD-TC-041304.step2.timeout-reversal.json, TD-TC-041304.step3.timeout-reversal.json<br>TC-041305 → TD-TC-041305.step1.purchase.json, TD-TC-041305.step2.timeout-reversal.json<br>TC-041319 → TD-TC-041319.json<br>TC-041333 → TD-TC-041333.step1.purchase.json, TD-TC-041333.step2.reversal.json<br>TC-041334 → TD-TC-041334.step1.purchase.json, TD-TC-041334.step2.reversal.json<br>TC-041335 → TD-TC-041335.step1.purchase.json, TD-TC-041335.step2.timeout-reversal.json<br>TC-041336 → TD-TC-041336.step1.purchase.json, TD-TC-041336.step2.timeout-reversal.json<br>TC-041343 → TD-TC-041343.step1.purchase.json, TD-TC-041343.step2.timeout-reversal.json, TD-TC-041343.step3.timeout-reversal.json<br>TC-041344 → TD-TC-041344.step1.purchase.json, TD-TC-041344.step2.timeout-reversal.json<br>TC-041366 → TD-TC-041366.step1.purchase.json, TD-TC-041366.step2.reversal.json<br>TC-041367 → TD-TC-041367.step1.purchase.json, TD-TC-041367.step2.reversal.json<br>TC-041368 → TD-TC-041368.step1.purchase.json, TD-TC-041368.step2.timeout-reversal.json<br>TC-041369 → TD-TC-041369.step1.purchase.json, TD-TC-041369.step2.timeout-reversal.json<br>TC-041376 → TD-TC-041376.step1.purchase.json, TD-TC-041376.step2.timeout-reversal.json, TD-TC-041376.step3.timeout-reversal.json<br>TC-041377 → TD-TC-041377.step1.purchase.json, TD-TC-041377.step2.timeout-reversal.json<br>TC-041399 → TD-TC-041399.step1.purchase.json, TD-TC-041399.step2.reversal.json<br>TC-041400 → TD-TC-041400.step1.purchase.json, TD-TC-041400.step2.reversal.json<br>TC-041401 → TD-TC-041401.step1.purchase.json, TD-TC-041401.step2.timeout-reversal.json<br>TC-041402 → TD-TC-041402.step1.purchase.json, TD-TC-041402.step2.timeout-reversal.json<br>TC-041409 → TD-TC-041409.step1.purchase.json, TD-TC-041409.step2.timeout-reversal.json, TD-TC-041409.step3.timeout-reversal.json<br>TC-041410 → TD-TC-041410.step1.purchase.json, TD-TC-041410.step2.timeout-reversal.json<br>TC-041432 → TD-TC-041432.step1.purchase.json, TD-TC-041432.step2.reversal.json<br>TC-041433 → TD-TC-041433.step1.purchase.json, TD-TC-041433.step2.reversal.json<br>TC-041434 → TD-TC-041434.step1.purchase.json, TD-TC-041434.step2.timeout-reversal.json<br>TC-041435 → TD-TC-041435.step1.purchase.json, TD-TC-041435.step2.timeout-reversal.json<br>TC-041441 → TD-TC-041441.step1.purchase.json, TD-TC-041441.step2.timeout-reversal.json, TD-TC-041441.step3.timeout-reversal.json<br>TC-041442 → TD-TC-041442.step1.purchase.json, TD-TC-041442.step2.timeout-reversal.json<br>TC-041465 → TD-TC-041465.step1.purchase.json, TD-TC-041465.step2.reversal.json<br>TC-041466 → TD-TC-041466.step1.purchase.json, TD-TC-041466.step2.reversal.json<br>TC-041467 → TD-TC-041467.step1.purchase.json, TD-TC-041467.step2.timeout-reversal.json<br>TC-041468 → TD-TC-041468.step1.purchase.json, TD-TC-041468.step2.timeout-reversal.json<br>TC-041475 → TD-TC-041475.step1.purchase.json, TD-TC-041475.step2.timeout-reversal.json, TD-TC-041475.step3.timeout-reversal.json<br>TC-041476 → TD-TC-041476.step1.purchase.json, TD-TC-041476.step2.timeout-reversal.json<br>TC-041488 → TD-TC-041488.step1.return.json, TD-TC-041488.step2.void-return.json<br>TC-041489 → TD-TC-041489.step1.return.json, TD-TC-041489.step2.void-return.json<br>TC-041491 → TD-TC-041491.step1.return.json, TD-TC-041491.step2.void-return.json, TD-TC-041491.step3.void-return.json<br>TC-041497 → TD-TC-041497.step1.return.json, TD-TC-041497.step2.void-return.json<br>TC-041498 → TD-TC-041498.step1.return.json, TD-TC-041498.step2.void-return.json<br>TC-041500 → TD-TC-041500.step1.return.json, TD-TC-041500.step2.void-return.json, TD-TC-041500.step3.void-return.json<br>TC-041507 → TD-TC-041507.step1.return.json, TD-TC-041507.step2.void-return.json<br>TC-041508 → TD-TC-041508.step1.return.json, TD-TC-041508.step2.void-return.json<br>TC-041510 → TD-TC-041510.step1.return.json, TD-TC-041510.step2.void-return.json, TD-TC-041510.step3.void-return.json<br>TC-041515 → TD-TC-041515.step1.return.json, TD-TC-041515.step2.void-return.json<br>TC-041516 → TD-TC-041516.step1.return.json, TD-TC-041516.step2.void-return.json<br>TC-041518 → TD-TC-041518.step1.return.json, TD-TC-041518.step2.void-return.json, TD-TC-041518.step3.void-return.json<br>TC-041523 → TD-TC-041523.step1.return.json, TD-TC-041523.step2.void-return.json<br>TC-041524 → TD-TC-041524.step1.return.json, TD-TC-041524.step2.void-return.json<br>TC-041526 → TD-TC-041526.step1.return.json, TD-TC-041526.step2.void-return.json, TD-TC-041526.step3.void-return.json<br>TC-041531 → TD-TC-041531.step1.return.json, TD-TC-041531.step2.void-return.json<br>TC-041532 → TD-TC-041532.step1.return.json, TD-TC-041532.step2.void-return.json<br>TC-041534 → TD-TC-041534.step1.return.json, TD-TC-041534.step2.void-return.json, TD-TC-041534.step3.void-return.json<br>TC-041539 → TD-TC-041539.step1.return.json, TD-TC-041539.step2.void-return.json<br>TC-041540 → TD-TC-041540.step1.return.json, TD-TC-041540.step2.void-return.json<br>TC-041542 → TD-TC-041542.step1.return.json, TD-TC-041542.step2.void-return.json, TD-TC-041542.step3.void-return.json<br>TC-041547 → TD-TC-041547.step1.return.json, TD-TC-041547.step2.void-return.json<br>TC-041548 → TD-TC-041548.step1.return.json, TD-TC-041548.step2.void-return.json<br>TC-041550 → TD-TC-041550.step1.return.json, TD-TC-041550.step2.void-return.json, TD-TC-041550.step3.void-return.json<br>TC-041588 → TD-TC-041588.step1.purchase.json, TD-TC-041588.step2.reversal.json, TD-TC-041588.step3.reversal.json<br>TC-041591 → TD-TC-041591.step1.purchase.json, TD-TC-041591.step2.reversal.json, TD-TC-041591.step3.reversal.json<br>TC-041594 → TD-TC-041594.step1.purchase.json, TD-TC-041594.step2.reversal.json, TD-TC-041594.step3.reversal.json<br>TC-041596 → TD-TC-041596.step1.purchase.json, TD-TC-041596.step2.reversal.json, TD-TC-041596.step3.reversal.json<br>TC-041598 → TD-TC-041598.step1.purchase.json, TD-TC-041598.step2.reversal.json, TD-TC-041598.step3.reversal.json<br>TC-041600 → TD-TC-041600.step1.purchase.json, TD-TC-041600.step2.reversal.json, TD-TC-041600.step3.reversal.json<br>TC-041602 → TD-TC-041602.step1.purchase.json, TD-TC-041602.step2.reversal.json, TD-TC-041602.step3.reversal.json<br>TC-041617 → TD-TC-041617.json<br>TC-041618 → TD-TC-041618.json<br>TC-041619 → TD-TC-041619.json<br>TC-041620 → TD-TC-041620.json<br>TC-041621 → TD-TC-041621.json<br>TC-041622 → TD-TC-041622.json<br>TC-041623 → TD-TC-041623.json<br>TC-041628 → TD-TC-041628.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-041221.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041222** (BR72_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-041222.step1.purchase.json`, `TD-TC-041222.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041222.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5564304508690438`**<br>• **Card Discretionary Block Data** = **`29042012192118811610`**<br>• **Encrypted PIN Block Data** = **`25C32FA944CD2AD6A78724229A32EC540495`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`412221`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041222.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5564304508690438`**<br>• **Card Discretionary Block Data** = **`2904`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`412221`**<br>• **Approval Number** = **`ZV47NP`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-041222.step1.purchase.json line 10](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data/TD-TC-041222.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-041432 → TD-TC-041432.step1.purchase.json, TD-TC-041432.step2.reversal.json<br>TC-041433 → TD-TC-041433.step1.purchase.json, TD-TC-041433.step2.reversal.json<br>TC-041434 → TD-TC-041434.step1.purchase.json, TD-TC-041434.step2.timeout-reversal.json<br>TC-041435 → TD-TC-041435.step1.purchase.json, TD-TC-041435.step2.timeout-reversal.json<br>TC-041441 → TD-TC-041441.step1.purchase.json, TD-TC-041441.step2.timeout-reversal.json, TD-TC-041441.step3.timeout-reversal.json<br>TC-041442 → TD-TC-041442.step1.purchase.json, TD-TC-041442.step2.timeout-reversal.json<br>TC-041539 → TD-TC-041539.step1.return.json, TD-TC-041539.step2.void-return.json<br>TC-041540 → TD-TC-041540.step1.return.json, TD-TC-041540.step2.void-return.json<br>TC-041542 → TD-TC-041542.step1.return.json, TD-TC-041542.step2.void-return.json, TD-TC-041542.step3.void-return.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041432** (BR72_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-041432.step1.purchase.json`, `TD-TC-041432.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041432.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569688523851552`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Encrypted PIN Block Data** = **`53AED0C79F722515F95615FA6AAB025F5819`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`414321`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-041432.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5569688523851552`**<br>• **Card Discretionary Block Data** = **`0132`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`SV958L`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-041432.step1.purchase.json line 27](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data/TD-TC-041432.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-041210 → TD-TC-041210.json<br>TC-041211 → TD-TC-041211.json<br>TC-041212 → TD-TC-041212.json<br>TC-041213 → TD-TC-041213.json<br>TC-041214 → TD-TC-041214.json<br>TC-041215 → TD-TC-041215.json<br>TC-041216 → TD-TC-041216.json<br>TC-041217 → TD-TC-041217.json<br>TC-041218 → TD-TC-041218.json<br>TC-041219 → TD-TC-041219.json<br>TC-041220 → TD-TC-041220.json<br>TC-041225 → TD-TC-041225.json<br>TC-041226 → TD-TC-041226.json<br>TC-041227 → TD-TC-041227.json<br>TC-041228 → TD-TC-041228.json<br>TC-041229 → TD-TC-041229.step1.purchase.json, TD-TC-041229.step2.reversal.json<br>TC-041230 → TD-TC-041230.step1.purchase.json, TD-TC-041230.step2.timeout-reversal.json<br>TC-041233 → TD-TC-041233.step1.purchase.json, TD-TC-041233.step2.timeout-reversal.json<br>TC-041234 → TD-TC-041234.step1.purchase.json, TD-TC-041234.step2.timeout-reversal.json<br>TC-041235 → TD-TC-041235.step1.purchase.json, TD-TC-041235.step2.timeout-reversal.json, TD-TC-041235.step3.timeout-reversal.json, TD-TC-041235.step4.timeout-reversal.json<br>TC-041236 → TD-TC-041236.step1.purchase.json, TD-TC-041236.step2.reversal.json, TD-TC-041236.step3.totals.json<br>TC-041237 → TD-TC-041237.step1.purchase.json, TD-TC-041237.step2.totals.json<br>TC-041238 → TD-TC-041238.json<br>TC-041239 → TD-TC-041239.json<br>TC-041240 → TD-TC-041240.json<br>TC-041241 → TD-TC-041241.json<br>TC-041242 → TD-TC-041242.json<br>TC-041243 → TD-TC-041243.json<br>TC-041245 → TD-TC-041245.json<br>TC-041246 → TD-TC-041246.json<br>TC-041247 → TD-TC-041247.json<br>TC-041248 → TD-TC-041248.json<br>TC-041249 → TD-TC-041249.json<br>TC-041250 → TD-TC-041250.json<br>TC-041251 → TD-TC-041251.json<br>TC-041252 → TD-TC-041252.json<br>TC-041253 → TD-TC-041253.json<br>TC-041254 → TD-TC-041254.json<br>TC-041255 → TD-TC-041255.json<br>TC-041256 → TD-TC-041256.json<br>TC-041257 → TD-TC-041257.json<br>TC-041262 → TD-TC-041262.json<br>TC-041263 → TD-TC-041263.json<br>TC-041264 → TD-TC-041264.json<br>TC-041265 → TD-TC-041265.json<br>TC-041266 → TD-TC-041266.json<br>TC-041267 → TD-TC-041267.step1.purchase.json, TD-TC-041267.step2.reversal.json<br>TC-041268 → TD-TC-041268.step1.purchase.json, TD-TC-041268.step2.timeout-reversal.json<br>TC-041271 → TD-TC-041271.step1.purchase.json, TD-TC-041271.step2.timeout-reversal.json<br>TC-041272 → TD-TC-041272.step1.purchase.json, TD-TC-041272.step2.timeout-reversal.json<br>TC-041273 → TD-TC-041273.step1.purchase.json, TD-TC-041273.step2.timeout-reversal.json, TD-TC-041273.step3.timeout-reversal.json, TD-TC-041273.step4.timeout-reversal.json<br>TC-041274 → TD-TC-041274.step1.purchase.json, TD-TC-041274.step2.reversal.json, TD-TC-041274.step3.totals.json<br>TC-041275 → TD-TC-041275.step1.purchase.json, TD-TC-041275.step2.totals.json<br>TC-041276 → TD-TC-041276.json<br>TC-041277 → TD-TC-041277.json<br>TC-041278 → TD-TC-041278.json<br>TC-041279 → TD-TC-041279.json<br>TC-041281 → TD-TC-041281.json<br>TC-041282 → TD-TC-041282.step1.purchase.json, TD-TC-041282.step2.reversal.json<br>TC-041283 → TD-TC-041283.json<br>TC-041285 → TD-TC-041285.json<br>TC-041286 → TD-TC-041286.json<br>TC-041287 → TD-TC-041287.json<br>TC-041288 → TD-TC-041288.json<br>TC-041290 → TD-TC-041290.json<br>TC-041291 → TD-TC-041291.json<br>TC-041292 → TD-TC-041292.json<br>TC-041293 → TD-TC-041293.json<br>TC-041298 → TD-TC-041298.json<br>TC-041300 → TD-TC-041300.json<br>TC-041301 → TD-TC-041301.json<br>TC-041302 → TD-TC-041302.step1.purchase.json, TD-TC-041302.step2.reversal.json<br>TC-041303 → TD-TC-041303.step1.purchase.json, TD-TC-041303.step2.timeout-reversal.json<br>TC-041306 → TD-TC-041306.step1.purchase.json, TD-TC-041306.step2.timeout-reversal.json<br>TC-041307 → TD-TC-041307.step1.purchase.json, TD-TC-041307.step2.timeout-reversal.json<br>TC-041308 → TD-TC-041308.step1.purchase.json, TD-TC-041308.step2.timeout-reversal.json, TD-TC-041308.step3.timeout-reversal.json, TD-TC-041308.step4.timeout-reversal.json<br>TC-041309 → TD-TC-041309.step1.purchase.json, TD-TC-041309.step2.reversal.json, TD-TC-041309.step3.totals.json<br>TC-041310 → TD-TC-041310.step1.purchase.json, TD-TC-041310.step2.totals.json<br>TC-041312 → TD-TC-041312.json<br>TC-041313 → TD-TC-041313.json<br>TC-041316 → TD-TC-041316.json<br>TC-041317 → TD-TC-041317.json<br>TC-041318 → TD-TC-041318.json<br>TC-041320 → TD-TC-041320.json<br>TC-041321 → TD-TC-041321.json<br>TC-041322 → TD-TC-041322.json<br>TC-041324 → TD-TC-041324.json<br>TC-041325 → TD-TC-041325.json<br>TC-041326 → TD-TC-041326.json<br>TC-041327 → TD-TC-041327.json<br>TC-041329 → TD-TC-041329.json<br>TC-041330 → TD-TC-041330.json<br>TC-041331 → TD-TC-041331.json<br>TC-041332 → TD-TC-041332.json<br>TC-041337 → TD-TC-041337.json<br>TC-041339 → TD-TC-041339.json<br>TC-041340 → TD-TC-041340.json<br>TC-041341 → TD-TC-041341.step1.purchase.json, TD-TC-041341.step2.reversal.json<br>TC-041342 → TD-TC-041342.step1.purchase.json, TD-TC-041342.step2.timeout-reversal.json<br>TC-041345 → TD-TC-041345.step1.purchase.json, TD-TC-041345.step2.timeout-reversal.json<br>TC-041346 → TD-TC-041346.step1.purchase.json, TD-TC-041346.step2.timeout-reversal.json<br>TC-041347 → TD-TC-041347.step1.purchase.json, TD-TC-041347.step2.timeout-reversal.json, TD-TC-041347.step3.timeout-reversal.json, TD-TC-041347.step4.timeout-reversal.json<br>TC-041348 → TD-TC-041348.step1.purchase.json, TD-TC-041348.step2.reversal.json, TD-TC-041348.step3.totals.json<br>TC-041349 → TD-TC-041349.step1.purchase.json, TD-TC-041349.step2.totals.json<br>TC-041351 → TD-TC-041351.json<br>TC-041352 → TD-TC-041352.json<br>TC-041355 → TD-TC-041355.json<br>TC-041357 → TD-TC-041357.json<br>TC-041358 → TD-TC-041358.json<br>TC-041359 → TD-TC-041359.json<br>TC-041360 → TD-TC-041360.json<br>TC-041362 → TD-TC-041362.json<br>TC-041363 → TD-TC-041363.json<br>TC-041364 → TD-TC-041364.json<br>TC-041365 → TD-TC-041365.json<br>TC-041370 → TD-TC-041370.json<br>TC-041372 → TD-TC-041372.json<br>TC-041373 → TD-TC-041373.json<br>TC-041374 → TD-TC-041374.step1.purchase.json, TD-TC-041374.step2.reversal.json<br>TC-041375 → TD-TC-041375.step1.purchase.json, TD-TC-041375.step2.timeout-reversal.json<br>TC-041378 → TD-TC-041378.step1.purchase.json, TD-TC-041378.step2.timeout-reversal.json<br>TC-041379 → TD-TC-041379.step1.purchase.json, TD-TC-041379.step2.timeout-reversal.json<br>TC-041380 → TD-TC-041380.step1.purchase.json, TD-TC-041380.step2.timeout-reversal.json, TD-TC-041380.step3.timeout-reversal.json, TD-TC-041380.step4.timeout-reversal.json<br>TC-041381 → TD-TC-041381.step1.purchase.json, TD-TC-041381.step2.reversal.json, TD-TC-041381.step3.totals.json<br>TC-041382 → TD-TC-041382.step1.purchase.json, TD-TC-041382.step2.totals.json<br>TC-041384 → TD-TC-041384.json<br>TC-041385 → TD-TC-041385.json<br>TC-041388 → TD-TC-041388.json<br>TC-041390 → TD-TC-041390.json<br>TC-041391 → TD-TC-041391.json<br>TC-041392 → TD-TC-041392.json<br>TC-041393 → TD-TC-041393.json<br>TC-041395 → TD-TC-041395.json<br>TC-041396 → TD-TC-041396.json<br>TC-041397 → TD-TC-041397.json<br>TC-041398 → TD-TC-041398.json<br>TC-041403 → TD-TC-041403.json<br>TC-041405 → TD-TC-041405.json<br>TC-041406 → TD-TC-041406.json<br>TC-041407 → TD-TC-041407.step1.purchase.json, TD-TC-041407.step2.reversal.json<br>TC-041408 → TD-TC-041408.step1.purchase.json, TD-TC-041408.step2.timeout-reversal.json<br>TC-041411 → TD-TC-041411.step1.purchase.json, TD-TC-041411.step2.timeout-reversal.json<br>TC-041412 → TD-TC-041412.step1.purchase.json, TD-TC-041412.step2.timeout-reversal.json<br>TC-041413 → TD-TC-041413.step1.purchase.json, TD-TC-041413.step2.timeout-reversal.json, TD-TC-041413.step3.timeout-reversal.json, TD-TC-041413.step4.timeout-reversal.json<br>TC-041414 → TD-TC-041414.step1.purchase.json, TD-TC-041414.step2.reversal.json, TD-TC-041414.step3.totals.json<br>TC-041415 → TD-TC-041415.step1.purchase.json, TD-TC-041415.step2.totals.json<br>TC-041417 → TD-TC-041417.json<br>TC-041418 → TD-TC-041418.json<br>TC-041421 → TD-TC-041421.json<br>TC-041423 → TD-TC-041423.json<br>TC-041424 → TD-TC-041424.json<br>TC-041425 → TD-TC-041425.json<br>TC-041426 → TD-TC-041426.json<br>TC-041428 → TD-TC-041428.json<br>TC-041429 → TD-TC-041429.json<br>TC-041430 → TD-TC-041430.json<br>TC-041431 → TD-TC-041431.json<br>TC-041436 → TD-TC-041436.json<br>TC-041437 → TD-TC-041437.json<br>TC-041438 → TD-TC-041438.json<br>TC-041439 → TD-TC-041439.step1.purchase.json, TD-TC-041439.step2.reversal.json<br>TC-041440 → TD-TC-041440.step1.purchase.json, TD-TC-041440.step2.timeout-reversal.json<br>TC-041443 → TD-TC-041443.step1.purchase.json, TD-TC-041443.step2.timeout-reversal.json<br>TC-041444 → TD-TC-041444.step1.purchase.json, TD-TC-041444.step2.timeout-reversal.json<br>TC-041445 → TD-TC-041445.step1.purchase.json, TD-TC-041445.step2.timeout-reversal.json, TD-TC-041445.step3.timeout-reversal.json, TD-TC-041445.step4.timeout-reversal.json<br>TC-041446 → TD-TC-041446.step1.purchase.json, TD-TC-041446.step2.reversal.json, TD-TC-041446.step3.totals.json<br>TC-041447 → TD-TC-041447.step1.purchase.json, TD-TC-041447.step2.totals.json<br>TC-041448 → TD-TC-041448.json<br>TC-041449 → TD-TC-041449.json<br>TC-041453 → TD-TC-041453.json<br>TC-041454 → TD-TC-041454.json<br>TC-041456 → TD-TC-041456.json<br>TC-041457 → TD-TC-041457.json<br>TC-041458 → TD-TC-041458.json<br>TC-041459 → TD-TC-041459.json<br>TC-041461 → TD-TC-041461.json<br>TC-041462 → TD-TC-041462.json<br>TC-041463 → TD-TC-041463.json<br>TC-041464 → TD-TC-041464.json<br>TC-041469 → TD-TC-041469.json<br>TC-041471 → TD-TC-041471.json<br>TC-041472 → TD-TC-041472.json<br>TC-041473 → TD-TC-041473.step1.purchase.json, TD-TC-041473.step2.reversal.json<br>TC-041474 → TD-TC-041474.step1.purchase.json, TD-TC-041474.step2.timeout-reversal.json<br>TC-041477 → TD-TC-041477.step1.purchase.json, TD-TC-041477.step2.timeout-reversal.json<br>TC-041478 → TD-TC-041478.step1.purchase.json, TD-TC-041478.step2.timeout-reversal.json<br>TC-041479 → TD-TC-041479.step1.purchase.json, TD-TC-041479.step2.timeout-reversal.json, TD-TC-041479.step3.timeout-reversal.json, TD-TC-041479.step4.timeout-reversal.json<br>TC-041480 → TD-TC-041480.step1.purchase.json, TD-TC-041480.step2.reversal.json, TD-TC-041480.step3.totals.json<br>TC-041481 → TD-TC-041481.step1.purchase.json, TD-TC-041481.step2.totals.json<br>TC-041483 → TD-TC-041483.json<br>TC-041484 → TD-TC-041484.json<br>TC-041487 → TD-TC-041487.json<br>TC-041490 → TD-TC-041490.step1.return.json, TD-TC-041490.step2.void-return.json<br>TC-041492 → TD-TC-041492.step1.return.json, TD-TC-041492.step2.void-return.json, TD-TC-041492.step3.totals.json<br>TC-041493 → TD-TC-041493.step1.return.json, TD-TC-041493.step2.totals.json<br>TC-041494 → TD-TC-041494.json<br>TC-041496 → TD-TC-041496.json<br>TC-041499 → TD-TC-041499.step1.return.json, TD-TC-041499.step2.void-return.json<br>TC-041501 → TD-TC-041501.step1.return.json, TD-TC-041501.step2.void-return.json, TD-TC-041501.step3.totals.json<br>TC-041502 → TD-TC-041502.step1.return.json, TD-TC-041502.step2.totals.json<br>TC-041503 → TD-TC-041503.json<br>TC-041505 → TD-TC-041505.step1.return.json, TD-TC-041505.step2.void-return.json<br>TC-041506 → TD-TC-041506.json<br>TC-041509 → TD-TC-041509.step1.return.json, TD-TC-041509.step2.void-return.json<br>TC-041511 → TD-TC-041511.step1.return.json, TD-TC-041511.step2.void-return.json, TD-TC-041511.step3.totals.json<br>TC-041512 → TD-TC-041512.step1.return.json, TD-TC-041512.step2.totals.json<br>TC-041514 → TD-TC-041514.json<br>TC-041517 → TD-TC-041517.step1.return.json, TD-TC-041517.step2.void-return.json<br>TC-041519 → TD-TC-041519.step1.return.json, TD-TC-041519.step2.void-return.json, TD-TC-041519.step3.totals.json<br>TC-041520 → TD-TC-041520.step1.return.json, TD-TC-041520.step2.totals.json<br>TC-041522 → TD-TC-041522.json<br>TC-041525 → TD-TC-041525.step1.return.json, TD-TC-041525.step2.void-return.json<br>TC-041527 → TD-TC-041527.step1.return.json, TD-TC-041527.step2.void-return.json, TD-TC-041527.step3.totals.json<br>TC-041528 → TD-TC-041528.step1.return.json, TD-TC-041528.step2.totals.json<br>TC-041530 → TD-TC-041530.json<br>TC-041533 → TD-TC-041533.step1.return.json, TD-TC-041533.step2.void-return.json<br>TC-041535 → TD-TC-041535.step1.return.json, TD-TC-041535.step2.void-return.json, TD-TC-041535.step3.totals.json<br>TC-041536 → TD-TC-041536.step1.return.json, TD-TC-041536.step2.totals.json<br>TC-041538 → TD-TC-041538.json<br>TC-041541 → TD-TC-041541.step1.return.json, TD-TC-041541.step2.void-return.json<br>TC-041543 → TD-TC-041543.step1.return.json, TD-TC-041543.step2.void-return.json, TD-TC-041543.step3.totals.json<br>TC-041544 → TD-TC-041544.step1.return.json, TD-TC-041544.step2.totals.json<br>TC-041546 → TD-TC-041546.json<br>TC-041549 → TD-TC-041549.step1.return.json, TD-TC-041549.step2.void-return.json<br>TC-041551 → TD-TC-041551.step1.return.json, TD-TC-041551.step2.void-return.json, TD-TC-041551.step3.totals.json<br>TC-041552 → TD-TC-041552.step1.return.json, TD-TC-041552.step2.totals.json<br>TC-041554 → TD-TC-041554.json<br>TC-041555 → TD-TC-041555.step1.balance-inquiry.json, TD-TC-041555.step2.totals.json<br>TC-041556 → TD-TC-041556.json<br>TC-041558 → TD-TC-041558.json<br>TC-041559 → TD-TC-041559.step1.balance-inquiry.json, TD-TC-041559.step2.totals.json<br>TC-041560 → TD-TC-041560.json<br>TC-041562 → TD-TC-041562.json<br>TC-041563 → TD-TC-041563.step1.balance-inquiry.json, TD-TC-041563.step2.totals.json<br>TC-041565 → TD-TC-041565.json<br>TC-041566 → TD-TC-041566.step1.balance-inquiry.json, TD-TC-041566.step2.totals.json<br>TC-041568 → TD-TC-041568.json<br>TC-041569 → TD-TC-041569.step1.balance-inquiry.json, TD-TC-041569.step2.totals.json<br>TC-041571 → TD-TC-041571.json<br>TC-041572 → TD-TC-041572.step1.balance-inquiry.json, TD-TC-041572.step2.totals.json<br>TC-041574 → TD-TC-041574.json<br>TC-041575 → TD-TC-041575.step1.balance-inquiry.json, TD-TC-041575.step2.totals.json<br>TC-041577 → TD-TC-041577.json<br>TC-041578 → TD-TC-041578.step1.balance-inquiry.json, TD-TC-041578.step2.totals.json<br>TC-041580 → TD-TC-041580.json<br>TC-041581 → TD-TC-041581.json<br>TC-041582 → TD-TC-041582.json<br>TC-041583 → TD-TC-041583.json<br>TC-041584 → TD-TC-041584.json<br>TC-041585 → TD-TC-041585.json<br>TC-041586 → TD-TC-041586.json<br>TC-041587 → TD-TC-041587.json<br>TC-041589 → TD-TC-041589.json<br>TC-041590 → TD-TC-041590.json<br>TC-041592 → TD-TC-041592.json<br>TC-041593 → TD-TC-041593.json<br>TC-041595 → TD-TC-041595.json<br>TC-041597 → TD-TC-041597.json<br>TC-041599 → TD-TC-041599.json<br>TC-041601 → TD-TC-041601.json<br>TC-041603 → TD-TC-041603.json<br>TC-041604 → TD-TC-041604.json<br>TC-041605 → TD-TC-041605.json<br>TC-041606 → TD-TC-041606.json<br>TC-041607 → TD-TC-041607.json<br>TC-041608 → TD-TC-041608.json<br>TC-041609 → TD-TC-041609.json<br>TC-041610 → TD-TC-041610.json<br>TC-041611 → TD-TC-041611.json<br>TC-041612 → TD-TC-041612.json<br>TC-041613 → TD-TC-041613.json<br>TC-041614 → TD-TC-041614.json<br>TC-041615 → TD-TC-041615.json<br>TC-041616 → TD-TC-041616.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-041209.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041210** (BR72_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-041210.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5532566316493747`**<br>• **Card Discretionary Block Data** = **`32042017654726341510`**<br>• **Encrypted PIN Block Data** = **`71404B1D6EAEA908EFFD8EAB32A7AA498331`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`412101`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-041210.json line 10](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data/TD-TC-041210.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-041237 → TD-TC-041237.step1.purchase.json, TD-TC-041237.step2.totals.json<br>TC-041275 → TD-TC-041275.step1.purchase.json, TD-TC-041275.step2.totals.json<br>TC-041310 → TD-TC-041310.step1.purchase.json, TD-TC-041310.step2.totals.json<br>TC-041349 → TD-TC-041349.step1.purchase.json, TD-TC-041349.step2.totals.json<br>TC-041382 → TD-TC-041382.step1.purchase.json, TD-TC-041382.step2.totals.json<br>TC-041415 → TD-TC-041415.step1.purchase.json, TD-TC-041415.step2.totals.json<br>TC-041447 → TD-TC-041447.step1.purchase.json, TD-TC-041447.step2.totals.json<br>TC-041481 → TD-TC-041481.step1.purchase.json, TD-TC-041481.step2.totals.json<br>TC-041492 → TD-TC-041492.step1.return.json, TD-TC-041492.step2.void-return.json, TD-TC-041492.step3.totals.json<br>TC-041493 → TD-TC-041493.step1.return.json, TD-TC-041493.step2.totals.json<br>TC-041501 → TD-TC-041501.step1.return.json, TD-TC-041501.step2.void-return.json, TD-TC-041501.step3.totals.json<br>TC-041502 → TD-TC-041502.step1.return.json, TD-TC-041502.step2.totals.json<br>TC-041511 → TD-TC-041511.step1.return.json, TD-TC-041511.step2.void-return.json, TD-TC-041511.step3.totals.json<br>TC-041512 → TD-TC-041512.step1.return.json, TD-TC-041512.step2.totals.json<br>TC-041519 → TD-TC-041519.step1.return.json, TD-TC-041519.step2.void-return.json, TD-TC-041519.step3.totals.json<br>TC-041520 → TD-TC-041520.step1.return.json, TD-TC-041520.step2.totals.json<br>TC-041527 → TD-TC-041527.step1.return.json, TD-TC-041527.step2.void-return.json, TD-TC-041527.step3.totals.json<br>TC-041528 → TD-TC-041528.step1.return.json, TD-TC-041528.step2.totals.json<br>TC-041535 → TD-TC-041535.step1.return.json, TD-TC-041535.step2.void-return.json, TD-TC-041535.step3.totals.json<br>TC-041536 → TD-TC-041536.step1.return.json, TD-TC-041536.step2.totals.json<br>TC-041543 → TD-TC-041543.step1.return.json, TD-TC-041543.step2.void-return.json, TD-TC-041543.step3.totals.json<br>TC-041544 → TD-TC-041544.step1.return.json, TD-TC-041544.step2.totals.json<br>TC-041551 → TD-TC-041551.step1.return.json, TD-TC-041551.step2.void-return.json, TD-TC-041551.step3.totals.json<br>TC-041552 → TD-TC-041552.step1.return.json, TD-TC-041552.step2.totals.json<br>TC-041555 → TD-TC-041555.step1.balance-inquiry.json, TD-TC-041555.step2.totals.json<br>TC-041559 → TD-TC-041559.step1.balance-inquiry.json, TD-TC-041559.step2.totals.json<br>TC-041563 → TD-TC-041563.step1.balance-inquiry.json, TD-TC-041563.step2.totals.json<br>TC-041566 → TD-TC-041566.step1.balance-inquiry.json, TD-TC-041566.step2.totals.json<br>TC-041569 → TD-TC-041569.step1.balance-inquiry.json, TD-TC-041569.step2.totals.json<br>TC-041572 → TD-TC-041572.step1.balance-inquiry.json, TD-TC-041572.step2.totals.json<br>TC-041575 → TD-TC-041575.step1.balance-inquiry.json, TD-TC-041575.step2.totals.json<br>TC-041578 → TD-TC-041578.step1.balance-inquiry.json, TD-TC-041578.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041237** (BR72_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-041237.step1.purchase.json`, `TD-TC-041237.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041237.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5565236883523850`**<br>• **Card Discretionary Block Data** = **`29122012804274755610`**<br>• **Encrypted PIN Block Data** = **`16283EB886FFFDD81396773C1B24D5E88E72`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`412371`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041237.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`V29DBV0T`**<br>• **Software Version** = **`RHLXFG2Q`**<br>• **Firmware Version** = **`YZS5GCJ0`**<br>• **Sequence Number** = **`412372`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-041237.step2.totals.json line 20](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data/TD-TC-041237.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-041421 → TD-TC-041421.json<br>TC-041423 → TD-TC-041423.json<br>TC-041424 → TD-TC-041424.json<br>TC-041425 → TD-TC-041425.json<br>TC-041426 → TD-TC-041426.json<br>TC-041428 → TD-TC-041428.json<br>TC-041429 → TD-TC-041429.json<br>TC-041430 → TD-TC-041430.json<br>TC-041431 → TD-TC-041431.json<br>TC-041436 → TD-TC-041436.json<br>TC-041437 → TD-TC-041437.json<br>TC-041438 → TD-TC-041438.json<br>TC-041439 → TD-TC-041439.step1.purchase.json, TD-TC-041439.step2.reversal.json<br>TC-041440 → TD-TC-041440.step1.purchase.json, TD-TC-041440.step2.timeout-reversal.json<br>TC-041443 → TD-TC-041443.step1.purchase.json, TD-TC-041443.step2.timeout-reversal.json<br>TC-041444 → TD-TC-041444.step1.purchase.json, TD-TC-041444.step2.timeout-reversal.json<br>TC-041445 → TD-TC-041445.step1.purchase.json, TD-TC-041445.step2.timeout-reversal.json, TD-TC-041445.step3.timeout-reversal.json, TD-TC-041445.step4.timeout-reversal.json<br>TC-041446 → TD-TC-041446.step1.purchase.json, TD-TC-041446.step2.reversal.json, TD-TC-041446.step3.totals.json<br>TC-041447 → TD-TC-041447.step1.purchase.json, TD-TC-041447.step2.totals.json<br>TC-041448 → TD-TC-041448.json<br>TC-041449 → TD-TC-041449.json<br>TC-041453 → TD-TC-041453.json<br>TC-041538 → TD-TC-041538.json<br>TC-041541 → TD-TC-041541.step1.return.json, TD-TC-041541.step2.void-return.json<br>TC-041543 → TD-TC-041543.step1.return.json, TD-TC-041543.step2.void-return.json, TD-TC-041543.step3.totals.json<br>TC-041544 → TD-TC-041544.step1.return.json, TD-TC-041544.step2.totals.json<br>TC-041574 → TD-TC-041574.json<br>TC-041575 → TD-TC-041575.step1.balance-inquiry.json, TD-TC-041575.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560834961285841`**<br>• **Card Discretionary Block Data** = **`1031`**<br>• **Encrypted PIN Block Data** = **`05D3ED53DD388152AEE1A5F1A69D603149C0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`414211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-041421.json line 27](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data/TD-TC-041421.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-041320 → TD-TC-041320.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041320** (BR72_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-041320.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5532630275004950`**<br>• **Card Discretionary Block Data** = **`2705`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`413201`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-041320.json line 23](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_data/TD-TC-041320.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-041618 → TD-TC-041618.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-041319.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041618** (BR72_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-041618.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564376076225045`**<br>• **Card Discretionary Block Data** = **`31052015676744570210`**<br>• **Encrypted PIN Block Data** = **`999B0B91B2E33A36F2747FCFD9299B289326`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-041229 → TD-TC-041229.step1.purchase.json, TD-TC-041229.step2.reversal.json<br>TC-041230 → TD-TC-041230.step1.purchase.json, TD-TC-041230.step2.timeout-reversal.json<br>TC-041231 → TD-TC-041231.step1.purchase.json, TD-TC-041231.step2.timeout-reversal.json, TD-TC-041231.step3.timeout-reversal.json<br>TC-041233 → TD-TC-041233.step1.purchase.json, TD-TC-041233.step2.timeout-reversal.json<br>TC-041234 → TD-TC-041234.step1.purchase.json, TD-TC-041234.step2.timeout-reversal.json<br>TC-041235 → TD-TC-041235.step1.purchase.json, TD-TC-041235.step2.timeout-reversal.json, TD-TC-041235.step3.timeout-reversal.json, TD-TC-041235.step4.timeout-reversal.json<br>TC-041236 → TD-TC-041236.step1.purchase.json, TD-TC-041236.step2.reversal.json, TD-TC-041236.step3.totals.json<br>TC-041267 → TD-TC-041267.step1.purchase.json, TD-TC-041267.step2.reversal.json<br>TC-041268 → TD-TC-041268.step1.purchase.json, TD-TC-041268.step2.timeout-reversal.json<br>TC-041269 → TD-TC-041269.step1.purchase.json, TD-TC-041269.step2.timeout-reversal.json, TD-TC-041269.step3.timeout-reversal.json<br>TC-041271 → TD-TC-041271.step1.purchase.json, TD-TC-041271.step2.timeout-reversal.json<br>TC-041272 → TD-TC-041272.step1.purchase.json, TD-TC-041272.step2.timeout-reversal.json<br>TC-041273 → TD-TC-041273.step1.purchase.json, TD-TC-041273.step2.timeout-reversal.json, TD-TC-041273.step3.timeout-reversal.json, TD-TC-041273.step4.timeout-reversal.json<br>TC-041274 → TD-TC-041274.step1.purchase.json, TD-TC-041274.step2.reversal.json, TD-TC-041274.step3.totals.json<br>TC-041282 → TD-TC-041282.step1.purchase.json, TD-TC-041282.step2.reversal.json<br>TC-041302 → TD-TC-041302.step1.purchase.json, TD-TC-041302.step2.reversal.json<br>TC-041303 → TD-TC-041303.step1.purchase.json, TD-TC-041303.step2.timeout-reversal.json<br>TC-041304 → TD-TC-041304.step1.purchase.json, TD-TC-041304.step2.timeout-reversal.json, TD-TC-041304.step3.timeout-reversal.json<br>TC-041306 → TD-TC-041306.step1.purchase.json, TD-TC-041306.step2.timeout-reversal.json<br>TC-041307 → TD-TC-041307.step1.purchase.json, TD-TC-041307.step2.timeout-reversal.json<br>TC-041308 → TD-TC-041308.step1.purchase.json, TD-TC-041308.step2.timeout-reversal.json, TD-TC-041308.step3.timeout-reversal.json, TD-TC-041308.step4.timeout-reversal.json<br>TC-041309 → TD-TC-041309.step1.purchase.json, TD-TC-041309.step2.reversal.json, TD-TC-041309.step3.totals.json<br>TC-041321 → TD-TC-041321.json<br>TC-041341 → TD-TC-041341.step1.purchase.json, TD-TC-041341.step2.reversal.json<br>TC-041342 → TD-TC-041342.step1.purchase.json, TD-TC-041342.step2.timeout-reversal.json<br>TC-041343 → TD-TC-041343.step1.purchase.json, TD-TC-041343.step2.timeout-reversal.json, TD-TC-041343.step3.timeout-reversal.json<br>TC-041345 → TD-TC-041345.step1.purchase.json, TD-TC-041345.step2.timeout-reversal.json<br>TC-041346 → TD-TC-041346.step1.purchase.json, TD-TC-041346.step2.timeout-reversal.json<br>TC-041347 → TD-TC-041347.step1.purchase.json, TD-TC-041347.step2.timeout-reversal.json, TD-TC-041347.step3.timeout-reversal.json, TD-TC-041347.step4.timeout-reversal.json<br>TC-041348 → TD-TC-041348.step1.purchase.json, TD-TC-041348.step2.reversal.json, TD-TC-041348.step3.totals.json<br>TC-041374 → TD-TC-041374.step1.purchase.json, TD-TC-041374.step2.reversal.json<br>TC-041375 → TD-TC-041375.step1.purchase.json, TD-TC-041375.step2.timeout-reversal.json<br>TC-041376 → TD-TC-041376.step1.purchase.json, TD-TC-041376.step2.timeout-reversal.json, TD-TC-041376.step3.timeout-reversal.json<br>TC-041378 → TD-TC-041378.step1.purchase.json, TD-TC-041378.step2.timeout-reversal.json<br>TC-041379 → TD-TC-041379.step1.purchase.json, TD-TC-041379.step2.timeout-reversal.json<br>TC-041380 → TD-TC-041380.step1.purchase.json, TD-TC-041380.step2.timeout-reversal.json, TD-TC-041380.step3.timeout-reversal.json, TD-TC-041380.step4.timeout-reversal.json<br>TC-041381 → TD-TC-041381.step1.purchase.json, TD-TC-041381.step2.reversal.json, TD-TC-041381.step3.totals.json<br>TC-041407 → TD-TC-041407.step1.purchase.json, TD-TC-041407.step2.reversal.json<br>TC-041408 → TD-TC-041408.step1.purchase.json, TD-TC-041408.step2.timeout-reversal.json<br>TC-041409 → TD-TC-041409.step1.purchase.json, TD-TC-041409.step2.timeout-reversal.json, TD-TC-041409.step3.timeout-reversal.json<br>TC-041411 → TD-TC-041411.step1.purchase.json, TD-TC-041411.step2.timeout-reversal.json<br>TC-041412 → TD-TC-041412.step1.purchase.json, TD-TC-041412.step2.timeout-reversal.json<br>TC-041413 → TD-TC-041413.step1.purchase.json, TD-TC-041413.step2.timeout-reversal.json, TD-TC-041413.step3.timeout-reversal.json, TD-TC-041413.step4.timeout-reversal.json<br>TC-041414 → TD-TC-041414.step1.purchase.json, TD-TC-041414.step2.reversal.json, TD-TC-041414.step3.totals.json<br>TC-041439 → TD-TC-041439.step1.purchase.json, TD-TC-041439.step2.reversal.json<br>TC-041440 → TD-TC-041440.step1.purchase.json, TD-TC-041440.step2.timeout-reversal.json<br>TC-041441 → TD-TC-041441.step1.purchase.json, TD-TC-041441.step2.timeout-reversal.json, TD-TC-041441.step3.timeout-reversal.json<br>TC-041443 → TD-TC-041443.step1.purchase.json, TD-TC-041443.step2.timeout-reversal.json<br>TC-041444 → TD-TC-041444.step1.purchase.json, TD-TC-041444.step2.timeout-reversal.json<br>TC-041445 → TD-TC-041445.step1.purchase.json, TD-TC-041445.step2.timeout-reversal.json, TD-TC-041445.step3.timeout-reversal.json, TD-TC-041445.step4.timeout-reversal.json<br>TC-041446 → TD-TC-041446.step1.purchase.json, TD-TC-041446.step2.reversal.json, TD-TC-041446.step3.totals.json<br>TC-041473 → TD-TC-041473.step1.purchase.json, TD-TC-041473.step2.reversal.json<br>TC-041474 → TD-TC-041474.step1.purchase.json, TD-TC-041474.step2.timeout-reversal.json<br>TC-041475 → TD-TC-041475.step1.purchase.json, TD-TC-041475.step2.timeout-reversal.json, TD-TC-041475.step3.timeout-reversal.json<br>TC-041477 → TD-TC-041477.step1.purchase.json, TD-TC-041477.step2.timeout-reversal.json<br>TC-041478 → TD-TC-041478.step1.purchase.json, TD-TC-041478.step2.timeout-reversal.json<br>TC-041479 → TD-TC-041479.step1.purchase.json, TD-TC-041479.step2.timeout-reversal.json, TD-TC-041479.step3.timeout-reversal.json, TD-TC-041479.step4.timeout-reversal.json<br>TC-041480 → TD-TC-041480.step1.purchase.json, TD-TC-041480.step2.reversal.json, TD-TC-041480.step3.totals.json<br>TC-041487 → TD-TC-041487.json<br>TC-041488 → TD-TC-041488.step1.return.json, TD-TC-041488.step2.void-return.json<br>TC-041489 → TD-TC-041489.step1.return.json, TD-TC-041489.step2.void-return.json<br>TC-041490 → TD-TC-041490.step1.return.json, TD-TC-041490.step2.void-return.json<br>TC-041491 → TD-TC-041491.step1.return.json, TD-TC-041491.step2.void-return.json, TD-TC-041491.step3.void-return.json<br>TC-041492 → TD-TC-041492.step1.return.json, TD-TC-041492.step2.void-return.json, TD-TC-041492.step3.totals.json<br>TC-041493 → TD-TC-041493.step1.return.json, TD-TC-041493.step2.totals.json<br>TC-041494 → TD-TC-041494.json<br>TC-041496 → TD-TC-041496.json<br>TC-041497 → TD-TC-041497.step1.return.json, TD-TC-041497.step2.void-return.json<br>TC-041498 → TD-TC-041498.step1.return.json, TD-TC-041498.step2.void-return.json<br>TC-041499 → TD-TC-041499.step1.return.json, TD-TC-041499.step2.void-return.json<br>TC-041500 → TD-TC-041500.step1.return.json, TD-TC-041500.step2.void-return.json, TD-TC-041500.step3.void-return.json<br>TC-041501 → TD-TC-041501.step1.return.json, TD-TC-041501.step2.void-return.json, TD-TC-041501.step3.totals.json<br>TC-041502 → TD-TC-041502.step1.return.json, TD-TC-041502.step2.totals.json<br>TC-041503 → TD-TC-041503.json<br>TC-041505 → TD-TC-041505.step1.return.json, TD-TC-041505.step2.void-return.json<br>TC-041506 → TD-TC-041506.json<br>TC-041507 → TD-TC-041507.step1.return.json, TD-TC-041507.step2.void-return.json<br>TC-041508 → TD-TC-041508.step1.return.json, TD-TC-041508.step2.void-return.json<br>TC-041509 → TD-TC-041509.step1.return.json, TD-TC-041509.step2.void-return.json<br>TC-041510 → TD-TC-041510.step1.return.json, TD-TC-041510.step2.void-return.json, TD-TC-041510.step3.void-return.json<br>TC-041511 → TD-TC-041511.step1.return.json, TD-TC-041511.step2.void-return.json, TD-TC-041511.step3.totals.json<br>TC-041512 → TD-TC-041512.step1.return.json, TD-TC-041512.step2.totals.json<br>TC-041514 → TD-TC-041514.json<br>TC-041515 → TD-TC-041515.step1.return.json, TD-TC-041515.step2.void-return.json<br>TC-041516 → TD-TC-041516.step1.return.json, TD-TC-041516.step2.void-return.json<br>TC-041517 → TD-TC-041517.step1.return.json, TD-TC-041517.step2.void-return.json<br>TC-041518 → TD-TC-041518.step1.return.json, TD-TC-041518.step2.void-return.json, TD-TC-041518.step3.void-return.json<br>TC-041519 → TD-TC-041519.step1.return.json, TD-TC-041519.step2.void-return.json, TD-TC-041519.step3.totals.json<br>TC-041520 → TD-TC-041520.step1.return.json, TD-TC-041520.step2.totals.json<br>TC-041522 → TD-TC-041522.json<br>TC-041523 → TD-TC-041523.step1.return.json, TD-TC-041523.step2.void-return.json<br>TC-041524 → TD-TC-041524.step1.return.json, TD-TC-041524.step2.void-return.json<br>TC-041525 → TD-TC-041525.step1.return.json, TD-TC-041525.step2.void-return.json<br>TC-041526 → TD-TC-041526.step1.return.json, TD-TC-041526.step2.void-return.json, TD-TC-041526.step3.void-return.json<br>TC-041527 → TD-TC-041527.step1.return.json, TD-TC-041527.step2.void-return.json, TD-TC-041527.step3.totals.json<br>TC-041528 → TD-TC-041528.step1.return.json, TD-TC-041528.step2.totals.json<br>TC-041530 → TD-TC-041530.json<br>TC-041531 → TD-TC-041531.step1.return.json, TD-TC-041531.step2.void-return.json<br>TC-041532 → TD-TC-041532.step1.return.json, TD-TC-041532.step2.void-return.json<br>TC-041533 → TD-TC-041533.step1.return.json, TD-TC-041533.step2.void-return.json<br>TC-041534 → TD-TC-041534.step1.return.json, TD-TC-041534.step2.void-return.json, TD-TC-041534.step3.void-return.json<br>TC-041535 → TD-TC-041535.step1.return.json, TD-TC-041535.step2.void-return.json, TD-TC-041535.step3.totals.json<br>TC-041536 → TD-TC-041536.step1.return.json, TD-TC-041536.step2.totals.json<br>TC-041538 → TD-TC-041538.json<br>TC-041539 → TD-TC-041539.step1.return.json, TD-TC-041539.step2.void-return.json<br>TC-041540 → TD-TC-041540.step1.return.json, TD-TC-041540.step2.void-return.json<br>TC-041541 → TD-TC-041541.step1.return.json, TD-TC-041541.step2.void-return.json<br>TC-041542 → TD-TC-041542.step1.return.json, TD-TC-041542.step2.void-return.json, TD-TC-041542.step3.void-return.json<br>TC-041543 → TD-TC-041543.step1.return.json, TD-TC-041543.step2.void-return.json, TD-TC-041543.step3.totals.json<br>TC-041544 → TD-TC-041544.step1.return.json, TD-TC-041544.step2.totals.json<br>TC-041546 → TD-TC-041546.json<br>TC-041547 → TD-TC-041547.step1.return.json, TD-TC-041547.step2.void-return.json<br>TC-041548 → TD-TC-041548.step1.return.json, TD-TC-041548.step2.void-return.json<br>TC-041549 → TD-TC-041549.step1.return.json, TD-TC-041549.step2.void-return.json<br>TC-041550 → TD-TC-041550.step1.return.json, TD-TC-041550.step2.void-return.json, TD-TC-041550.step3.void-return.json<br>TC-041551 → TD-TC-041551.step1.return.json, TD-TC-041551.step2.void-return.json, TD-TC-041551.step3.totals.json<br>TC-041552 → TD-TC-041552.step1.return.json, TD-TC-041552.step2.totals.json<br>TC-041554 → TD-TC-041554.json<br>TC-041555 → TD-TC-041555.step1.balance-inquiry.json, TD-TC-041555.step2.totals.json<br>TC-041556 → TD-TC-041556.json<br>TC-041558 → TD-TC-041558.json<br>TC-041559 → TD-TC-041559.step1.balance-inquiry.json, TD-TC-041559.step2.totals.json<br>TC-041560 → TD-TC-041560.json<br>TC-041562 → TD-TC-041562.json<br>TC-041563 → TD-TC-041563.step1.balance-inquiry.json, TD-TC-041563.step2.totals.json<br>TC-041565 → TD-TC-041565.json<br>TC-041566 → TD-TC-041566.step1.balance-inquiry.json, TD-TC-041566.step2.totals.json<br>TC-041568 → TD-TC-041568.json<br>TC-041569 → TD-TC-041569.step1.balance-inquiry.json, TD-TC-041569.step2.totals.json<br>TC-041571 → TD-TC-041571.json<br>TC-041572 → TD-TC-041572.step1.balance-inquiry.json, TD-TC-041572.step2.totals.json<br>TC-041574 → TD-TC-041574.json<br>TC-041575 → TD-TC-041575.step1.balance-inquiry.json, TD-TC-041575.step2.totals.json<br>TC-041577 → TD-TC-041577.json<br>TC-041578 → TD-TC-041578.step1.balance-inquiry.json, TD-TC-041578.step2.totals.json<br>TC-041588 → TD-TC-041588.step1.purchase.json, TD-TC-041588.step2.reversal.json, TD-TC-041588.step3.reversal.json<br>TC-041591 → TD-TC-041591.step1.purchase.json, TD-TC-041591.step2.reversal.json, TD-TC-041591.step3.reversal.json<br>TC-041594 → TD-TC-041594.step1.purchase.json, TD-TC-041594.step2.reversal.json, TD-TC-041594.step3.reversal.json<br>TC-041596 → TD-TC-041596.step1.purchase.json, TD-TC-041596.step2.reversal.json, TD-TC-041596.step3.reversal.json<br>TC-041598 → TD-TC-041598.step1.purchase.json, TD-TC-041598.step2.reversal.json, TD-TC-041598.step3.reversal.json<br>TC-041600 → TD-TC-041600.step1.purchase.json, TD-TC-041600.step2.reversal.json, TD-TC-041600.step3.reversal.json<br>TC-041602 → TD-TC-041602.step1.purchase.json, TD-TC-041602.step2.reversal.json, TD-TC-041602.step3.reversal.json<br>TC-041603 → TD-TC-041603.json<br>TC-041604 → TD-TC-041604.json<br>TC-041605 → TD-TC-041605.json<br>TC-041606 → TD-TC-041606.json<br>TC-041607 → TD-TC-041607.json<br>TC-041608 → TD-TC-041608.json<br>TC-041609 → TD-TC-041609.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-041320.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041229** (BR72_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-041229.step1.purchase.json`, `TD-TC-041229.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-041229.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560887072354617`**<br>• **Card Discretionary Block Data** = **`27042016039895013510`**<br>• **Encrypted PIN Block Data** = **`64EF4EA2A1F185EB7050A9D152C427720FE4`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`412291`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-041229.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560887072354617`**<br>• **Card Discretionary Block Data** = **`2704`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`412291`**<br>• **Approval Number** = **`NGIZCH`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-041210 → TD-TC-041210.json<br>TC-041216 → TD-TC-041216.json<br>TC-041217 → TD-TC-041217.json<br>TC-041225 → TD-TC-041225.json<br>TC-041247 → TD-TC-041247.json<br>TC-041253 → TD-TC-041253.json<br>TC-041254 → TD-TC-041254.json<br>TC-041262 → TD-TC-041262.json<br>TC-041283 → TD-TC-041283.json<br>TC-041290 → TD-TC-041290.json<br>TC-041298 → TD-TC-041298.json<br>TC-041322 → TD-TC-041322.json<br>TC-041329 → TD-TC-041329.json<br>TC-041337 → TD-TC-041337.json<br>TC-041355 → TD-TC-041355.json<br>TC-041362 → TD-TC-041362.json<br>TC-041370 → TD-TC-041370.json<br>TC-041388 → TD-TC-041388.json<br>TC-041395 → TD-TC-041395.json<br>TC-041403 → TD-TC-041403.json<br>TC-041421 → TD-TC-041421.json<br>TC-041428 → TD-TC-041428.json<br>TC-041436 → TD-TC-041436.json<br>TC-041454 → TD-TC-041454.json<br>TC-041461 → TD-TC-041461.json<br>TC-041469 → TD-TC-041469.json<br>TC-041617 → TD-TC-041617.json<br>TC-041619 → TD-TC-041619.json<br>TC-041620 → TD-TC-041620.json<br>TC-041621 → TD-TC-041621.json<br>TC-041622 → TD-TC-041622.json<br>TC-041623 → TD-TC-041623.json<br>TC-041626 → TD-TC-041626.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041210** (BR72_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-041210.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532566316493747`**<br>• **Card Discretionary Block Data** = **`32042017654726341510`**<br>• **Encrypted PIN Block Data** = **`71404B1D6EAEA908EFFD8EAB32A7AA498331`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`412101`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-041628 → TD-TC-041628.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041628** (BR72_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-041628.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5563719219325423`**<br>• **Card Discretionary Block Data** = **`32052010083059074810`**<br>• **Encrypted PIN Block Data** = **`280B1C20939E8C9414749C850380D86A72A1`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`416281`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/western_states_ebt_association_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-041421`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A7 (30-11): ran 'rule ADDINFO-RULE-046' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `9525afd8`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): ran 'rule ADDINFO-RULE-046' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-041421`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A8 (30-11): ran 'rule ADDINFO-RULE-051' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `4ba8c0da`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): ran 'rule ADDINFO-RULE-051' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-041421`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A9 (30-11): ran 'rule ADDINFO-RULE-058' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `da36dec4`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): ran 'rule ADDINFO-RULE-058' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-041421`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A10 (30-11): ran 'rule ADDINFO-RULE-060' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `b39d3ad5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): ran 'rule ADDINFO-RULE-060' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-041421`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A11 (30-11): ran 'rule ADDINFO-RULE-061' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `1be28bcd`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): ran 'rule ADDINFO-RULE-061' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-041421`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A12 (30-11): ran 'rule ADDINFO-RULE-062' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `c9fee105`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): ran 'rule ADDINFO-RULE-062' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-041421`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 049 (request) / Additional Information table (response).**<br><br>Worklist main A13 (30-11): ran 'rule ADDINFO-RULE-063' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify.<br><br>**Action:** response table returned only under the rule's request condition<br><br>**Recorded review:** `7dcde828`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 049 (request) / Additional Information table (response)`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only); response not in the delivery` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): ran 'rule ADDINFO-RULE-063' and scanned every TD file of the run - Table 049 is sent only as 021C, card type 073 (EBT food stamps); the rule is about data returned in a response, which a request cannot certify. ⚠️<br><br>**Step 4: Action.** response table returned only under the rule's request condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-041320`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-041320 and its TD (Cancellation S073) - several approval codes are accepted with no stated host setup and the test itself flags support as to confirm (precedent C-04).<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `b94a5927`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041320** (BR72_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-041320.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `acceptable_values 0, 2 (note: support list omits this transaction)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-041320 and its TD (Cancellation S073) - several approval codes are accepted with no stated host setup and the test itself flags support as to confirm (precedent C-04). ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-041421`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-041421.json (T005 101, T032 08001C) - no rule opened states the expiry format for entry mode 10; to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `d7c448f8`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041421** (BR72_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041421.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `1031` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-041421.json (T005 101, T032 08001C) - no rule opened states the expiry format for entry mode 10; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-041493`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened the return and totals TD and the sidecar (declared stand-in, representation not stated) - ATL105 defines no sign for a negative bucket amount; to confirm with BUYPASS.<br><br>**Action:** sign of a negative net totals amount<br><br>**Recorded review:** `4ee59651`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041493** (BR72_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-041493.step1.return.json`, `TD-TC-041493.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-041493.step2.totals.json → Segment 105 → EF bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened the return and totals TD and the sidecar (declared stand-in, representation not stated) - ATL105 defines no sign for a negative bucket amount; to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** sign of a negative net totals amount

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-041224 → TD-TC-041224.step1.purchase.json, TD-TC-041224.step2.timeout-reversal.json<br>TC-041259 → TD-TC-041259.step1.purchase.json, TD-TC-041259.step2.reversal.json<br>TC-041261 → TD-TC-041261.step1.purchase.json, TD-TC-041261.step2.timeout-reversal.json<br>TC-041295 → TD-TC-041295.step1.purchase.json, TD-TC-041295.step2.reversal.json<br>TC-041297 → TD-TC-041297.step1.purchase.json, TD-TC-041297.step2.timeout-reversal.json<br>TC-041334 → TD-TC-041334.step1.purchase.json, TD-TC-041334.step2.reversal.json<br>TC-041336 → TD-TC-041336.step1.purchase.json, TD-TC-041336.step2.timeout-reversal.json<br>TC-041367 → TD-TC-041367.step1.purchase.json, TD-TC-041367.step2.reversal.json<br>TC-041369 → TD-TC-041369.step1.purchase.json, TD-TC-041369.step2.timeout-reversal.json<br>TC-041400 → TD-TC-041400.step1.purchase.json, TD-TC-041400.step2.reversal.json<br>TC-041402 → TD-TC-041402.step1.purchase.json, TD-TC-041402.step2.timeout-reversal.json<br>TC-041433 → TD-TC-041433.step1.purchase.json, TD-TC-041433.step2.reversal.json<br>TC-041435 → TD-TC-041435.step1.purchase.json, TD-TC-041435.step2.timeout-reversal.json<br>TC-041466 → TD-TC-041466.step1.purchase.json, TD-TC-041466.step2.reversal.json<br>TC-041468 → TD-TC-041468.step1.purchase.json, TD-TC-041468.step2.timeout-reversal.json<br>TC-041489 → TD-TC-041489.step1.return.json, TD-TC-041489.step2.void-return.json<br>TC-041498 → TD-TC-041498.step1.return.json, TD-TC-041498.step2.void-return.json<br>TC-041508 → TD-TC-041508.step1.return.json, TD-TC-041508.step2.void-return.json<br>TC-041516 → TD-TC-041516.step1.return.json, TD-TC-041516.step2.void-return.json<br>TC-041524 → TD-TC-041524.step1.return.json, TD-TC-041524.step2.void-return.json<br>TC-041532 → TD-TC-041532.step1.return.json, TD-TC-041532.step2.void-return.json<br>TC-041540 → TD-TC-041540.step1.return.json, TD-TC-041540.step2.void-return.json<br>TC-041548 → TD-TC-041548.step1.return.json, TD-TC-041548.step2.void-return.json<br>TC-041620 → TD-TC-041620.json<br>TC-041627 → TD-TC-041627.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041224** (BR72_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-041224.step1.purchase.json`, `TD-TC-041224.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-041224.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-041221`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-041221 step1/step2 and ran 'code E-2b 073' (EBT food stamps) - the validator wants 020 Credit, but 073 is the valid EBT card type for this Western States EBT BR, so the Prompt Code is not a second broken rule.<br><br>**Conclusion:** Transaction Type 0 + a valid Appendix E card type (073 EBT food stamps is one)<br><br>**Recorded review:** `8417b0f6`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041221** (BR72_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-041221.step1.purchase.json`, `TD-TC-041221.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-041221.step1.purchase.json → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-041221 step1/step2 and ran 'code E-2b 073' (EBT food stamps) - the validator wants 020 Credit, but 073 is the valid EBT card type for this Western States EBT BR, so the Prompt Code is not a second broken rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type 0 + a valid Appendix E card type (073 EBT food stamps is one)

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-041319`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-041319 and TD-TC-041319.json and ran spec-find - ATL105 2026-3 PDF p.112 (10.5.3) lists the transaction types supported for EBT processing and Mail/Phone Reversal is not among them, so the negative premise is in ATL105.<br><br>**Conclusion:** premise grounded in ATL105<br><br>**Recorded review:** `c42fdd45`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041319** (BR72_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Western States EBT Association EBT card (transaction not supported) → declined<br>**File:** `TD-TC-041319.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C073) on an EBT card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-041319 and TD-TC-041319.json and ran spec-find - ATL105 2026-3 PDF p.112 (10.5.3) lists the transaction types supported for EBT processing and Mail/Phone Reversal is not among them, so the negative premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise grounded in ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-041209`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-041209.json and ran 'code E-2b 073' - 073 is EBT food stamps in Appendix E and the BR is an EBT BR; the validator's expected 020 Credit is not required.<br><br>**Conclusion:** Transaction Type 0 + valid Appendix E card type (073 EBT food stamps)<br><br>**Recorded review:** `cf45f664`; **REJECTED**; confidence `medium`; rules read: ELEM-A-RULE-040<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041209** (BR72_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-041209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-041209.json → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-041209.json and ran 'code E-2b 073' - 073 is EBT food stamps in Appendix E and the BR is an EBT BR; the validator's expected 020 Credit is not required.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Transaction Type 0 + valid Appendix E card type (073 EBT food stamps)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-041222`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened both steps - step 2 deliberately uses a different Terminal Identifier (the test's single broken rule); per the recorded BA/dev decision (part D, C-07) the generated terminal is an environment value, not a test data defect.<br><br>**Conclusion:** second terminal assigned by BUYPASS at execution<br><br>**Recorded review:** `915260dc`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/western_states_ebt_association_ebt/Western_States_EBT_Association_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-041222** (BR72_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-041222.step1.purchase.json`, `TD-TC-041222.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-041222.step2.reversal.json → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened both steps - step 2 deliberately uses a different Terminal Identifier (the test's single broken rule); per the recorded BA/dev decision (part D, C-07) the generated terminal is an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second terminal assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
