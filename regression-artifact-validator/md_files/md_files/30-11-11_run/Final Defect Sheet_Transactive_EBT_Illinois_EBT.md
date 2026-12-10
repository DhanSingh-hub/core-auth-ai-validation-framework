# Run Set 30-11-2026: Defect Sheet (Transactive EBT (Illinois) EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-014a5eb5b0`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `transactive_ebt_illinois_ebt:main:20261201-155826-d182aa` (status `finalized`)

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

**Main:** [Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md>) · easy-read: [Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `transactive_ebt_illinois_ebt@20261201-155826-d182aa`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-039487 → TD-TC-039487.step1.purchase.json, TD-TC-039487.step2.reversal.json<br>TC-039488 → TD-TC-039488.step1.purchase.json, TD-TC-039488.step2.reversal.json<br>TC-039489 → TD-TC-039489.step1.purchase.json, TD-TC-039489.step2.timeout-reversal.json<br>TC-039490 → TD-TC-039490.step1.purchase.json, TD-TC-039490.step2.timeout-reversal.json<br>TC-039495 → TD-TC-039495.step1.purchase.json, TD-TC-039495.step2.reversal.json<br>TC-039496 → TD-TC-039496.step1.purchase.json, TD-TC-039496.step2.timeout-reversal.json<br>TC-039497 → TD-TC-039497.step1.purchase.json, TD-TC-039497.step2.timeout-reversal.json, TD-TC-039497.step3.timeout-reversal.json<br>TC-039498 → TD-TC-039498.step1.purchase.json, TD-TC-039498.step2.timeout-reversal.json<br>TC-039499 → TD-TC-039499.step1.purchase.json, TD-TC-039499.step2.timeout-reversal.json<br>TC-039500 → TD-TC-039500.step1.purchase.json, TD-TC-039500.step2.timeout-reversal.json<br>TC-039501 → TD-TC-039501.step1.purchase.json, TD-TC-039501.step2.timeout-reversal.json, TD-TC-039501.step3.timeout-reversal.json, TD-TC-039501.step4.timeout-reversal.json<br>TC-039502 → TD-TC-039502.step1.purchase.json, TD-TC-039502.step2.reversal.json, TD-TC-039502.step3.totals.json<br>TC-039520 → TD-TC-039520.step1.purchase.json, TD-TC-039520.step2.reversal.json<br>TC-039521 → TD-TC-039521.step1.purchase.json, TD-TC-039521.step2.reversal.json<br>TC-039522 → TD-TC-039522.step1.purchase.json, TD-TC-039522.step2.timeout-reversal.json<br>TC-039523 → TD-TC-039523.step1.purchase.json, TD-TC-039523.step2.timeout-reversal.json<br>TC-039528 → TD-TC-039528.step1.purchase.json, TD-TC-039528.step2.reversal.json<br>TC-039529 → TD-TC-039529.step1.purchase.json, TD-TC-039529.step2.timeout-reversal.json<br>TC-039530 → TD-TC-039530.step1.purchase.json, TD-TC-039530.step2.timeout-reversal.json, TD-TC-039530.step3.timeout-reversal.json<br>TC-039531 → TD-TC-039531.step1.purchase.json, TD-TC-039531.step2.timeout-reversal.json<br>TC-039532 → TD-TC-039532.step1.purchase.json, TD-TC-039532.step2.timeout-reversal.json<br>TC-039533 → TD-TC-039533.step1.purchase.json, TD-TC-039533.step2.timeout-reversal.json<br>TC-039534 → TD-TC-039534.step1.purchase.json, TD-TC-039534.step2.timeout-reversal.json, TD-TC-039534.step3.timeout-reversal.json, TD-TC-039534.step4.timeout-reversal.json<br>TC-039535 → TD-TC-039535.step1.purchase.json, TD-TC-039535.step2.reversal.json, TD-TC-039535.step3.totals.json<br>TC-039553 → TD-TC-039553.step1.purchase.json, TD-TC-039553.step2.reversal.json<br>TC-039554 → TD-TC-039554.step1.purchase.json, TD-TC-039554.step2.reversal.json<br>TC-039555 → TD-TC-039555.step1.purchase.json, TD-TC-039555.step2.timeout-reversal.json<br>TC-039556 → TD-TC-039556.step1.purchase.json, TD-TC-039556.step2.timeout-reversal.json<br>TC-039560 → TD-TC-039560.step1.purchase.json, TD-TC-039560.step2.reversal.json<br>TC-039561 → TD-TC-039561.step1.purchase.json, TD-TC-039561.step2.timeout-reversal.json<br>TC-039562 → TD-TC-039562.step1.purchase.json, TD-TC-039562.step2.timeout-reversal.json, TD-TC-039562.step3.timeout-reversal.json<br>TC-039563 → TD-TC-039563.step1.purchase.json, TD-TC-039563.step2.timeout-reversal.json<br>TC-039564 → TD-TC-039564.step1.purchase.json, TD-TC-039564.step2.timeout-reversal.json<br>TC-039565 → TD-TC-039565.step1.purchase.json, TD-TC-039565.step2.timeout-reversal.json<br>TC-039566 → TD-TC-039566.step1.purchase.json, TD-TC-039566.step2.timeout-reversal.json, TD-TC-039566.step3.timeout-reversal.json, TD-TC-039566.step4.timeout-reversal.json<br>TC-039567 → TD-TC-039567.step1.purchase.json, TD-TC-039567.step2.reversal.json, TD-TC-039567.step3.totals.json<br>TC-039644 → TD-TC-039644.step1.return.json, TD-TC-039644.step2.void-return.json<br>TC-039645 → TD-TC-039645.step1.return.json, TD-TC-039645.step2.void-return.json<br>TC-039646 → TD-TC-039646.step1.return.json, TD-TC-039646.step2.void-return.json<br>TC-039647 → TD-TC-039647.step1.return.json, TD-TC-039647.step2.void-return.json, TD-TC-039647.step3.void-return.json<br>TC-039648 → TD-TC-039648.step1.return.json, TD-TC-039648.step2.void-return.json, TD-TC-039648.step3.totals.json<br>TC-039652 → TD-TC-039652.step1.return.json, TD-TC-039652.step2.void-return.json<br>TC-039653 → TD-TC-039653.step1.return.json, TD-TC-039653.step2.void-return.json<br>TC-039654 → TD-TC-039654.step1.return.json, TD-TC-039654.step2.void-return.json<br>TC-039655 → TD-TC-039655.step1.return.json, TD-TC-039655.step2.void-return.json, TD-TC-039655.step3.void-return.json<br>TC-039656 → TD-TC-039656.step1.return.json, TD-TC-039656.step2.void-return.json, TD-TC-039656.step3.totals.json<br>TC-039660 → TD-TC-039660.step1.return.json, TD-TC-039660.step2.void-return.json<br>TC-039661 → TD-TC-039661.step1.return.json, TD-TC-039661.step2.void-return.json<br>TC-039662 → TD-TC-039662.step1.return.json, TD-TC-039662.step2.void-return.json<br>TC-039663 → TD-TC-039663.step1.return.json, TD-TC-039663.step2.void-return.json, TD-TC-039663.step3.void-return.json<br>TC-039664 → TD-TC-039664.step1.return.json, TD-TC-039664.step2.void-return.json, TD-TC-039664.step3.totals.json<br>TC-039719 → TD-TC-039719.step1.purchase.json, TD-TC-039719.step2.reversal.json, TD-TC-039719.step3.reversal.json<br>TC-039721 → TD-TC-039721.step1.purchase.json, TD-TC-039721.step2.reversal.json, TD-TC-039721.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-039487.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0630' (June 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3006'; the file repeats '0630', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3006 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039487** (BR67_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-039487.step1.purchase.json`, `TD-TC-039487.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039487.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532678263284605`**<br>• **Card Discretionary Block Data** = **`0630`**<br>• **Encrypted PIN Block Data** = **`2B9BCF72B67E12FA533626DA633B579DF8BF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`394871`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-039487.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5532678263284605`**<br>• **Card Discretionary Block Data** = **`0630`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`C30CYK`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-039487.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0630' (June 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3006'; the file repeats '0630', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `0630` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3006` - the expiry as YYMM (the original's MMYY `0630` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3006 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-039487.step2.reversal.json line 15](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data/TD-TC-039487.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-039613 → TD-TC-039613.step1.return.json, TD-TC-039613.step2.void-return.json, TD-TC-039613.step3.totals.json<br>TC-039622 → TD-TC-039622.step1.return.json, TD-TC-039622.step2.void-return.json, TD-TC-039622.step3.totals.json<br>TC-039632 → TD-TC-039632.step1.return.json, TD-TC-039632.step2.void-return.json, TD-TC-039632.step3.totals.json<br>TC-039640 → TD-TC-039640.step1.return.json, TD-TC-039640.step2.void-return.json, TD-TC-039640.step3.totals.json<br>TC-039648 → TD-TC-039648.step1.return.json, TD-TC-039648.step2.void-return.json, TD-TC-039648.step3.totals.json<br>TC-039656 → TD-TC-039656.step1.return.json, TD-TC-039656.step2.void-return.json, TD-TC-039656.step3.totals.json<br>TC-039664 → TD-TC-039664.step1.return.json, TD-TC-039664.step2.void-return.json, TD-TC-039664.step3.totals.json<br>TC-039672 → TD-TC-039672.step1.return.json, TD-TC-039672.step2.void-return.json, TD-TC-039672.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** EF bucket left out (net 0), grand total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039613** (BR67_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-039613.step1.return.json`, `TD-TC-039613.step2.void-return.json`, `TD-TC-039613.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039613.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5560996600772412`**<br>• **Card Discretionary Block Data** = **`30022016593324517510`**<br>• **Encrypted PIN Block Data** = **`D893C38844227FE59D0599EACB53C10ECB42`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`396131`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-039613.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5560996600772412`**<br>• **Card Discretionary Block Data** = **`3002`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`396131`**<br>• **Approval Number** = **`50M48C`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-039613.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`4W3UGDBQ`**<br>• **Software Version** = **`KM2KKVBI`**<br>• **Firmware Version** = **`DRRWGQY6`**<br>• **Sequence Number** = **`396132`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** EF bucket left out (net 0), grand total 00000000<br><br>**Check by hand:** step 3, [TD-TC-039613.step3.totals.json line 5](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data/TD-TC-039613.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-039343 → TD-TC-039343.step1.purchase.json, TD-TC-039343.step2.reversal.json<br>TC-039344 → TD-TC-039344.step1.purchase.json, TD-TC-039344.step2.timeout-reversal.json<br>TC-039345 → TD-TC-039345.step1.purchase.json, TD-TC-039345.step2.timeout-reversal.json<br>TC-039352 → TD-TC-039352.step1.purchase.json, TD-TC-039352.step2.timeout-reversal.json, TD-TC-039352.step3.timeout-reversal.json<br>TC-039353 → TD-TC-039353.step1.purchase.json, TD-TC-039353.step2.timeout-reversal.json<br>TC-039379 → TD-TC-039379.step1.purchase.json, TD-TC-039379.step2.reversal.json<br>TC-039380 → TD-TC-039380.step1.purchase.json, TD-TC-039380.step2.reversal.json<br>TC-039381 → TD-TC-039381.step1.purchase.json, TD-TC-039381.step2.timeout-reversal.json<br>TC-039382 → TD-TC-039382.step1.purchase.json, TD-TC-039382.step2.timeout-reversal.json<br>TC-039390 → TD-TC-039390.step1.purchase.json, TD-TC-039390.step2.timeout-reversal.json, TD-TC-039390.step3.timeout-reversal.json<br>TC-039391 → TD-TC-039391.step1.purchase.json, TD-TC-039391.step2.timeout-reversal.json<br>TC-039415 → TD-TC-039415.step1.purchase.json, TD-TC-039415.step2.reversal.json<br>TC-039416 → TD-TC-039416.step1.purchase.json, TD-TC-039416.step2.reversal.json<br>TC-039417 → TD-TC-039417.step1.purchase.json, TD-TC-039417.step2.timeout-reversal.json<br>TC-039418 → TD-TC-039418.step1.purchase.json, TD-TC-039418.step2.timeout-reversal.json<br>TC-039425 → TD-TC-039425.step1.purchase.json, TD-TC-039425.step2.timeout-reversal.json, TD-TC-039425.step3.timeout-reversal.json<br>TC-039426 → TD-TC-039426.step1.purchase.json, TD-TC-039426.step2.timeout-reversal.json<br>TC-039440 → TD-TC-039440.json<br>TC-039454 → TD-TC-039454.step1.purchase.json, TD-TC-039454.step2.reversal.json<br>TC-039455 → TD-TC-039455.step1.purchase.json, TD-TC-039455.step2.reversal.json<br>TC-039456 → TD-TC-039456.step1.purchase.json, TD-TC-039456.step2.timeout-reversal.json<br>TC-039457 → TD-TC-039457.step1.purchase.json, TD-TC-039457.step2.timeout-reversal.json<br>TC-039464 → TD-TC-039464.step1.purchase.json, TD-TC-039464.step2.timeout-reversal.json, TD-TC-039464.step3.timeout-reversal.json<br>TC-039465 → TD-TC-039465.step1.purchase.json, TD-TC-039465.step2.timeout-reversal.json<br>TC-039487 → TD-TC-039487.step1.purchase.json, TD-TC-039487.step2.reversal.json<br>TC-039488 → TD-TC-039488.step1.purchase.json, TD-TC-039488.step2.reversal.json<br>TC-039489 → TD-TC-039489.step1.purchase.json, TD-TC-039489.step2.timeout-reversal.json<br>TC-039490 → TD-TC-039490.step1.purchase.json, TD-TC-039490.step2.timeout-reversal.json<br>TC-039497 → TD-TC-039497.step1.purchase.json, TD-TC-039497.step2.timeout-reversal.json, TD-TC-039497.step3.timeout-reversal.json<br>TC-039498 → TD-TC-039498.step1.purchase.json, TD-TC-039498.step2.timeout-reversal.json<br>TC-039520 → TD-TC-039520.step1.purchase.json, TD-TC-039520.step2.reversal.json<br>TC-039521 → TD-TC-039521.step1.purchase.json, TD-TC-039521.step2.reversal.json<br>TC-039522 → TD-TC-039522.step1.purchase.json, TD-TC-039522.step2.timeout-reversal.json<br>TC-039523 → TD-TC-039523.step1.purchase.json, TD-TC-039523.step2.timeout-reversal.json<br>TC-039530 → TD-TC-039530.step1.purchase.json, TD-TC-039530.step2.timeout-reversal.json, TD-TC-039530.step3.timeout-reversal.json<br>TC-039531 → TD-TC-039531.step1.purchase.json, TD-TC-039531.step2.timeout-reversal.json<br>TC-039553 → TD-TC-039553.step1.purchase.json, TD-TC-039553.step2.reversal.json<br>TC-039554 → TD-TC-039554.step1.purchase.json, TD-TC-039554.step2.reversal.json<br>TC-039555 → TD-TC-039555.step1.purchase.json, TD-TC-039555.step2.timeout-reversal.json<br>TC-039556 → TD-TC-039556.step1.purchase.json, TD-TC-039556.step2.timeout-reversal.json<br>TC-039562 → TD-TC-039562.step1.purchase.json, TD-TC-039562.step2.timeout-reversal.json, TD-TC-039562.step3.timeout-reversal.json<br>TC-039563 → TD-TC-039563.step1.purchase.json, TD-TC-039563.step2.timeout-reversal.json<br>TC-039586 → TD-TC-039586.step1.purchase.json, TD-TC-039586.step2.reversal.json<br>TC-039587 → TD-TC-039587.step1.purchase.json, TD-TC-039587.step2.reversal.json<br>TC-039588 → TD-TC-039588.step1.purchase.json, TD-TC-039588.step2.timeout-reversal.json<br>TC-039589 → TD-TC-039589.step1.purchase.json, TD-TC-039589.step2.timeout-reversal.json<br>TC-039596 → TD-TC-039596.step1.purchase.json, TD-TC-039596.step2.timeout-reversal.json, TD-TC-039596.step3.timeout-reversal.json<br>TC-039597 → TD-TC-039597.step1.purchase.json, TD-TC-039597.step2.timeout-reversal.json<br>TC-039609 → TD-TC-039609.step1.return.json, TD-TC-039609.step2.void-return.json<br>TC-039610 → TD-TC-039610.step1.return.json, TD-TC-039610.step2.void-return.json<br>TC-039612 → TD-TC-039612.step1.return.json, TD-TC-039612.step2.void-return.json, TD-TC-039612.step3.void-return.json<br>TC-039618 → TD-TC-039618.step1.return.json, TD-TC-039618.step2.void-return.json<br>TC-039619 → TD-TC-039619.step1.return.json, TD-TC-039619.step2.void-return.json<br>TC-039621 → TD-TC-039621.step1.return.json, TD-TC-039621.step2.void-return.json, TD-TC-039621.step3.void-return.json<br>TC-039628 → TD-TC-039628.step1.return.json, TD-TC-039628.step2.void-return.json<br>TC-039629 → TD-TC-039629.step1.return.json, TD-TC-039629.step2.void-return.json<br>TC-039631 → TD-TC-039631.step1.return.json, TD-TC-039631.step2.void-return.json, TD-TC-039631.step3.void-return.json<br>TC-039636 → TD-TC-039636.step1.return.json, TD-TC-039636.step2.void-return.json<br>TC-039637 → TD-TC-039637.step1.return.json, TD-TC-039637.step2.void-return.json<br>TC-039639 → TD-TC-039639.step1.return.json, TD-TC-039639.step2.void-return.json, TD-TC-039639.step3.void-return.json<br>TC-039644 → TD-TC-039644.step1.return.json, TD-TC-039644.step2.void-return.json<br>TC-039645 → TD-TC-039645.step1.return.json, TD-TC-039645.step2.void-return.json<br>TC-039647 → TD-TC-039647.step1.return.json, TD-TC-039647.step2.void-return.json, TD-TC-039647.step3.void-return.json<br>TC-039652 → TD-TC-039652.step1.return.json, TD-TC-039652.step2.void-return.json<br>TC-039653 → TD-TC-039653.step1.return.json, TD-TC-039653.step2.void-return.json<br>TC-039655 → TD-TC-039655.step1.return.json, TD-TC-039655.step2.void-return.json, TD-TC-039655.step3.void-return.json<br>TC-039660 → TD-TC-039660.step1.return.json, TD-TC-039660.step2.void-return.json<br>TC-039661 → TD-TC-039661.step1.return.json, TD-TC-039661.step2.void-return.json<br>TC-039663 → TD-TC-039663.step1.return.json, TD-TC-039663.step2.void-return.json, TD-TC-039663.step3.void-return.json<br>TC-039668 → TD-TC-039668.step1.return.json, TD-TC-039668.step2.void-return.json<br>TC-039669 → TD-TC-039669.step1.return.json, TD-TC-039669.step2.void-return.json<br>TC-039671 → TD-TC-039671.step1.return.json, TD-TC-039671.step2.void-return.json, TD-TC-039671.step3.void-return.json<br>TC-039709 → TD-TC-039709.step1.purchase.json, TD-TC-039709.step2.reversal.json, TD-TC-039709.step3.reversal.json<br>TC-039712 → TD-TC-039712.step1.purchase.json, TD-TC-039712.step2.reversal.json, TD-TC-039712.step3.reversal.json<br>TC-039715 → TD-TC-039715.step1.purchase.json, TD-TC-039715.step2.reversal.json, TD-TC-039715.step3.reversal.json<br>TC-039717 → TD-TC-039717.step1.purchase.json, TD-TC-039717.step2.reversal.json, TD-TC-039717.step3.reversal.json<br>TC-039719 → TD-TC-039719.step1.purchase.json, TD-TC-039719.step2.reversal.json, TD-TC-039719.step3.reversal.json<br>TC-039721 → TD-TC-039721.step1.purchase.json, TD-TC-039721.step2.reversal.json, TD-TC-039721.step3.reversal.json<br>TC-039723 → TD-TC-039723.step1.purchase.json, TD-TC-039723.step2.reversal.json, TD-TC-039723.step3.reversal.json<br>TC-039738 → TD-TC-039738.json<br>TC-039739 → TD-TC-039739.json<br>TC-039740 → TD-TC-039740.json<br>TC-039741 → TD-TC-039741.json<br>TC-039742 → TD-TC-039742.json<br>TC-039743 → TD-TC-039743.json<br>TC-039744 → TD-TC-039744.json<br>TC-039749 → TD-TC-039749.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-039342.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039343** (BR67_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-039343.step1.purchase.json`, `TD-TC-039343.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039343.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5560923699928556`**<br>• **Card Discretionary Block Data** = **`28092018355837023410`**<br>• **Encrypted PIN Block Data** = **`B31FC7F19522637FBA5278A0CFF90A576F15`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-039343.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560923699928556`**<br>• **Card Discretionary Block Data** = **`2809`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393431`**<br>• **Approval Number** = **`KWDXMY`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-039343.step1.purchase.json line 10](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data/TD-TC-039343.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-039553 → TD-TC-039553.step1.purchase.json, TD-TC-039553.step2.reversal.json<br>TC-039554 → TD-TC-039554.step1.purchase.json, TD-TC-039554.step2.reversal.json<br>TC-039555 → TD-TC-039555.step1.purchase.json, TD-TC-039555.step2.timeout-reversal.json<br>TC-039556 → TD-TC-039556.step1.purchase.json, TD-TC-039556.step2.timeout-reversal.json<br>TC-039562 → TD-TC-039562.step1.purchase.json, TD-TC-039562.step2.timeout-reversal.json, TD-TC-039562.step3.timeout-reversal.json<br>TC-039563 → TD-TC-039563.step1.purchase.json, TD-TC-039563.step2.timeout-reversal.json<br>TC-039660 → TD-TC-039660.step1.return.json, TD-TC-039660.step2.void-return.json<br>TC-039661 → TD-TC-039661.step1.return.json, TD-TC-039661.step2.void-return.json<br>TC-039663 → TD-TC-039663.step1.return.json, TD-TC-039663.step2.void-return.json, TD-TC-039663.step3.void-return.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039553** (BR67_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-039553.step1.purchase.json`, `TD-TC-039553.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039553.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533040429264782`**<br>• **Card Discretionary Block Data** = **`0130`**<br>• **Encrypted PIN Block Data** = **`A765E0680024BA8F3A1D7B3D7E3685DC0A54`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`395531`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-039553.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5533040429264782`**<br>• **Card Discretionary Block Data** = **`0130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`Y8WDQQ`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-039553.step1.purchase.json line 27](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data/TD-TC-039553.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-039331 → TD-TC-039331.json<br>TC-039332 → TD-TC-039332.json<br>TC-039333 → TD-TC-039333.json<br>TC-039334 → TD-TC-039334.json<br>TC-039335 → TD-TC-039335.json<br>TC-039336 → TD-TC-039336.json<br>TC-039337 → TD-TC-039337.json<br>TC-039338 → TD-TC-039338.json<br>TC-039339 → TD-TC-039339.json<br>TC-039340 → TD-TC-039340.json<br>TC-039341 → TD-TC-039341.json<br>TC-039346 → TD-TC-039346.json<br>TC-039347 → TD-TC-039347.json<br>TC-039348 → TD-TC-039348.json<br>TC-039349 → TD-TC-039349.json<br>TC-039350 → TD-TC-039350.step1.purchase.json, TD-TC-039350.step2.reversal.json<br>TC-039351 → TD-TC-039351.step1.purchase.json, TD-TC-039351.step2.timeout-reversal.json<br>TC-039354 → TD-TC-039354.step1.purchase.json, TD-TC-039354.step2.timeout-reversal.json<br>TC-039355 → TD-TC-039355.step1.purchase.json, TD-TC-039355.step2.timeout-reversal.json<br>TC-039356 → TD-TC-039356.step1.purchase.json, TD-TC-039356.step2.timeout-reversal.json, TD-TC-039356.step3.timeout-reversal.json, TD-TC-039356.step4.timeout-reversal.json<br>TC-039357 → TD-TC-039357.step1.purchase.json, TD-TC-039357.step2.reversal.json, TD-TC-039357.step3.totals.json<br>TC-039358 → TD-TC-039358.step1.purchase.json, TD-TC-039358.step2.totals.json<br>TC-039359 → TD-TC-039359.json<br>TC-039360 → TD-TC-039360.json<br>TC-039361 → TD-TC-039361.json<br>TC-039362 → TD-TC-039362.json<br>TC-039363 → TD-TC-039363.json<br>TC-039364 → TD-TC-039364.json<br>TC-039366 → TD-TC-039366.json<br>TC-039367 → TD-TC-039367.json<br>TC-039368 → TD-TC-039368.json<br>TC-039369 → TD-TC-039369.json<br>TC-039370 → TD-TC-039370.json<br>TC-039371 → TD-TC-039371.json<br>TC-039372 → TD-TC-039372.json<br>TC-039373 → TD-TC-039373.json<br>TC-039374 → TD-TC-039374.json<br>TC-039375 → TD-TC-039375.json<br>TC-039376 → TD-TC-039376.json<br>TC-039377 → TD-TC-039377.json<br>TC-039378 → TD-TC-039378.json<br>TC-039383 → TD-TC-039383.json<br>TC-039384 → TD-TC-039384.json<br>TC-039385 → TD-TC-039385.json<br>TC-039386 → TD-TC-039386.json<br>TC-039387 → TD-TC-039387.json<br>TC-039388 → TD-TC-039388.step1.purchase.json, TD-TC-039388.step2.reversal.json<br>TC-039389 → TD-TC-039389.step1.purchase.json, TD-TC-039389.step2.timeout-reversal.json<br>TC-039392 → TD-TC-039392.step1.purchase.json, TD-TC-039392.step2.timeout-reversal.json<br>TC-039393 → TD-TC-039393.step1.purchase.json, TD-TC-039393.step2.timeout-reversal.json<br>TC-039394 → TD-TC-039394.step1.purchase.json, TD-TC-039394.step2.timeout-reversal.json, TD-TC-039394.step3.timeout-reversal.json, TD-TC-039394.step4.timeout-reversal.json<br>TC-039395 → TD-TC-039395.step1.purchase.json, TD-TC-039395.step2.reversal.json, TD-TC-039395.step3.totals.json<br>TC-039396 → TD-TC-039396.step1.purchase.json, TD-TC-039396.step2.totals.json<br>TC-039397 → TD-TC-039397.json<br>TC-039398 → TD-TC-039398.json<br>TC-039399 → TD-TC-039399.json<br>TC-039400 → TD-TC-039400.json<br>TC-039402 → TD-TC-039402.json<br>TC-039403 → TD-TC-039403.step1.purchase.json, TD-TC-039403.step2.reversal.json<br>TC-039404 → TD-TC-039404.json<br>TC-039406 → TD-TC-039406.json<br>TC-039407 → TD-TC-039407.json<br>TC-039408 → TD-TC-039408.json<br>TC-039409 → TD-TC-039409.json<br>TC-039411 → TD-TC-039411.json<br>TC-039412 → TD-TC-039412.json<br>TC-039413 → TD-TC-039413.json<br>TC-039414 → TD-TC-039414.json<br>TC-039419 → TD-TC-039419.json<br>TC-039421 → TD-TC-039421.json<br>TC-039422 → TD-TC-039422.json<br>TC-039423 → TD-TC-039423.step1.purchase.json, TD-TC-039423.step2.reversal.json<br>TC-039424 → TD-TC-039424.step1.purchase.json, TD-TC-039424.step2.timeout-reversal.json<br>TC-039427 → TD-TC-039427.step1.purchase.json, TD-TC-039427.step2.timeout-reversal.json<br>TC-039428 → TD-TC-039428.step1.purchase.json, TD-TC-039428.step2.timeout-reversal.json<br>TC-039429 → TD-TC-039429.step1.purchase.json, TD-TC-039429.step2.timeout-reversal.json, TD-TC-039429.step3.timeout-reversal.json, TD-TC-039429.step4.timeout-reversal.json<br>TC-039430 → TD-TC-039430.step1.purchase.json, TD-TC-039430.step2.reversal.json, TD-TC-039430.step3.totals.json<br>TC-039431 → TD-TC-039431.step1.purchase.json, TD-TC-039431.step2.totals.json<br>TC-039433 → TD-TC-039433.json<br>TC-039434 → TD-TC-039434.json<br>TC-039437 → TD-TC-039437.json<br>TC-039438 → TD-TC-039438.json<br>TC-039439 → TD-TC-039439.json<br>TC-039441 → TD-TC-039441.json<br>TC-039442 → TD-TC-039442.json<br>TC-039443 → TD-TC-039443.json<br>TC-039445 → TD-TC-039445.json<br>TC-039446 → TD-TC-039446.json<br>TC-039447 → TD-TC-039447.json<br>TC-039448 → TD-TC-039448.json<br>TC-039450 → TD-TC-039450.json<br>TC-039451 → TD-TC-039451.json<br>TC-039452 → TD-TC-039452.json<br>TC-039453 → TD-TC-039453.json<br>TC-039458 → TD-TC-039458.json<br>TC-039460 → TD-TC-039460.json<br>TC-039461 → TD-TC-039461.json<br>TC-039462 → TD-TC-039462.step1.purchase.json, TD-TC-039462.step2.reversal.json<br>TC-039463 → TD-TC-039463.step1.purchase.json, TD-TC-039463.step2.timeout-reversal.json<br>TC-039466 → TD-TC-039466.step1.purchase.json, TD-TC-039466.step2.timeout-reversal.json<br>TC-039467 → TD-TC-039467.step1.purchase.json, TD-TC-039467.step2.timeout-reversal.json<br>TC-039468 → TD-TC-039468.step1.purchase.json, TD-TC-039468.step2.timeout-reversal.json, TD-TC-039468.step3.timeout-reversal.json, TD-TC-039468.step4.timeout-reversal.json<br>TC-039469 → TD-TC-039469.step1.purchase.json, TD-TC-039469.step2.reversal.json, TD-TC-039469.step3.totals.json<br>TC-039470 → TD-TC-039470.step1.purchase.json, TD-TC-039470.step2.totals.json<br>TC-039472 → TD-TC-039472.json<br>TC-039473 → TD-TC-039473.json<br>TC-039476 → TD-TC-039476.json<br>TC-039478 → TD-TC-039478.json<br>TC-039479 → TD-TC-039479.json<br>TC-039480 → TD-TC-039480.json<br>TC-039481 → TD-TC-039481.json<br>TC-039483 → TD-TC-039483.json<br>TC-039484 → TD-TC-039484.json<br>TC-039485 → TD-TC-039485.json<br>TC-039486 → TD-TC-039486.json<br>TC-039491 → TD-TC-039491.json<br>TC-039493 → TD-TC-039493.json<br>TC-039494 → TD-TC-039494.json<br>TC-039495 → TD-TC-039495.step1.purchase.json, TD-TC-039495.step2.reversal.json<br>TC-039496 → TD-TC-039496.step1.purchase.json, TD-TC-039496.step2.timeout-reversal.json<br>TC-039499 → TD-TC-039499.step1.purchase.json, TD-TC-039499.step2.timeout-reversal.json<br>TC-039500 → TD-TC-039500.step1.purchase.json, TD-TC-039500.step2.timeout-reversal.json<br>TC-039501 → TD-TC-039501.step1.purchase.json, TD-TC-039501.step2.timeout-reversal.json, TD-TC-039501.step3.timeout-reversal.json, TD-TC-039501.step4.timeout-reversal.json<br>TC-039502 → TD-TC-039502.step1.purchase.json, TD-TC-039502.step2.reversal.json, TD-TC-039502.step3.totals.json<br>TC-039503 → TD-TC-039503.step1.purchase.json, TD-TC-039503.step2.totals.json<br>TC-039505 → TD-TC-039505.json<br>TC-039506 → TD-TC-039506.json<br>TC-039509 → TD-TC-039509.json<br>TC-039511 → TD-TC-039511.json<br>TC-039512 → TD-TC-039512.json<br>TC-039513 → TD-TC-039513.json<br>TC-039514 → TD-TC-039514.json<br>TC-039516 → TD-TC-039516.json<br>TC-039517 → TD-TC-039517.json<br>TC-039518 → TD-TC-039518.json<br>TC-039519 → TD-TC-039519.json<br>TC-039524 → TD-TC-039524.json<br>TC-039526 → TD-TC-039526.json<br>TC-039527 → TD-TC-039527.json<br>TC-039528 → TD-TC-039528.step1.purchase.json, TD-TC-039528.step2.reversal.json<br>TC-039529 → TD-TC-039529.step1.purchase.json, TD-TC-039529.step2.timeout-reversal.json<br>TC-039532 → TD-TC-039532.step1.purchase.json, TD-TC-039532.step2.timeout-reversal.json<br>TC-039533 → TD-TC-039533.step1.purchase.json, TD-TC-039533.step2.timeout-reversal.json<br>TC-039534 → TD-TC-039534.step1.purchase.json, TD-TC-039534.step2.timeout-reversal.json, TD-TC-039534.step3.timeout-reversal.json, TD-TC-039534.step4.timeout-reversal.json<br>TC-039535 → TD-TC-039535.step1.purchase.json, TD-TC-039535.step2.reversal.json, TD-TC-039535.step3.totals.json<br>TC-039536 → TD-TC-039536.step1.purchase.json, TD-TC-039536.step2.totals.json<br>TC-039538 → TD-TC-039538.json<br>TC-039539 → TD-TC-039539.json<br>TC-039542 → TD-TC-039542.json<br>TC-039544 → TD-TC-039544.json<br>TC-039545 → TD-TC-039545.json<br>TC-039546 → TD-TC-039546.json<br>TC-039547 → TD-TC-039547.json<br>TC-039549 → TD-TC-039549.json<br>TC-039550 → TD-TC-039550.json<br>TC-039551 → TD-TC-039551.json<br>TC-039552 → TD-TC-039552.json<br>TC-039557 → TD-TC-039557.json<br>TC-039558 → TD-TC-039558.json<br>TC-039559 → TD-TC-039559.json<br>TC-039560 → TD-TC-039560.step1.purchase.json, TD-TC-039560.step2.reversal.json<br>TC-039561 → TD-TC-039561.step1.purchase.json, TD-TC-039561.step2.timeout-reversal.json<br>TC-039564 → TD-TC-039564.step1.purchase.json, TD-TC-039564.step2.timeout-reversal.json<br>TC-039565 → TD-TC-039565.step1.purchase.json, TD-TC-039565.step2.timeout-reversal.json<br>TC-039566 → TD-TC-039566.step1.purchase.json, TD-TC-039566.step2.timeout-reversal.json, TD-TC-039566.step3.timeout-reversal.json, TD-TC-039566.step4.timeout-reversal.json<br>TC-039567 → TD-TC-039567.step1.purchase.json, TD-TC-039567.step2.reversal.json, TD-TC-039567.step3.totals.json<br>TC-039568 → TD-TC-039568.step1.purchase.json, TD-TC-039568.step2.totals.json<br>TC-039569 → TD-TC-039569.json<br>TC-039570 → TD-TC-039570.json<br>TC-039574 → TD-TC-039574.json<br>TC-039575 → TD-TC-039575.json<br>TC-039577 → TD-TC-039577.json<br>TC-039578 → TD-TC-039578.json<br>TC-039579 → TD-TC-039579.json<br>TC-039580 → TD-TC-039580.json<br>TC-039582 → TD-TC-039582.json<br>TC-039583 → TD-TC-039583.json<br>TC-039584 → TD-TC-039584.json<br>TC-039585 → TD-TC-039585.json<br>TC-039590 → TD-TC-039590.json<br>TC-039592 → TD-TC-039592.json<br>TC-039593 → TD-TC-039593.json<br>TC-039594 → TD-TC-039594.step1.purchase.json, TD-TC-039594.step2.reversal.json<br>TC-039595 → TD-TC-039595.step1.purchase.json, TD-TC-039595.step2.timeout-reversal.json<br>TC-039598 → TD-TC-039598.step1.purchase.json, TD-TC-039598.step2.timeout-reversal.json<br>TC-039599 → TD-TC-039599.step1.purchase.json, TD-TC-039599.step2.timeout-reversal.json<br>TC-039600 → TD-TC-039600.step1.purchase.json, TD-TC-039600.step2.timeout-reversal.json, TD-TC-039600.step3.timeout-reversal.json, TD-TC-039600.step4.timeout-reversal.json<br>TC-039601 → TD-TC-039601.step1.purchase.json, TD-TC-039601.step2.reversal.json, TD-TC-039601.step3.totals.json<br>TC-039602 → TD-TC-039602.step1.purchase.json, TD-TC-039602.step2.totals.json<br>TC-039604 → TD-TC-039604.json<br>TC-039605 → TD-TC-039605.json<br>TC-039608 → TD-TC-039608.json<br>TC-039611 → TD-TC-039611.step1.return.json, TD-TC-039611.step2.void-return.json<br>TC-039613 → TD-TC-039613.step1.return.json, TD-TC-039613.step2.void-return.json, TD-TC-039613.step3.totals.json<br>TC-039614 → TD-TC-039614.step1.return.json, TD-TC-039614.step2.totals.json<br>TC-039615 → TD-TC-039615.json<br>TC-039617 → TD-TC-039617.json<br>TC-039620 → TD-TC-039620.step1.return.json, TD-TC-039620.step2.void-return.json<br>TC-039622 → TD-TC-039622.step1.return.json, TD-TC-039622.step2.void-return.json, TD-TC-039622.step3.totals.json<br>TC-039623 → TD-TC-039623.step1.return.json, TD-TC-039623.step2.totals.json<br>TC-039624 → TD-TC-039624.json<br>TC-039626 → TD-TC-039626.step1.return.json, TD-TC-039626.step2.void-return.json<br>TC-039627 → TD-TC-039627.json<br>TC-039630 → TD-TC-039630.step1.return.json, TD-TC-039630.step2.void-return.json<br>TC-039632 → TD-TC-039632.step1.return.json, TD-TC-039632.step2.void-return.json, TD-TC-039632.step3.totals.json<br>TC-039633 → TD-TC-039633.step1.return.json, TD-TC-039633.step2.totals.json<br>TC-039635 → TD-TC-039635.json<br>TC-039638 → TD-TC-039638.step1.return.json, TD-TC-039638.step2.void-return.json<br>TC-039640 → TD-TC-039640.step1.return.json, TD-TC-039640.step2.void-return.json, TD-TC-039640.step3.totals.json<br>TC-039641 → TD-TC-039641.step1.return.json, TD-TC-039641.step2.totals.json<br>TC-039643 → TD-TC-039643.json<br>TC-039646 → TD-TC-039646.step1.return.json, TD-TC-039646.step2.void-return.json<br>TC-039648 → TD-TC-039648.step1.return.json, TD-TC-039648.step2.void-return.json, TD-TC-039648.step3.totals.json<br>TC-039649 → TD-TC-039649.step1.return.json, TD-TC-039649.step2.totals.json<br>TC-039651 → TD-TC-039651.json<br>TC-039654 → TD-TC-039654.step1.return.json, TD-TC-039654.step2.void-return.json<br>TC-039656 → TD-TC-039656.step1.return.json, TD-TC-039656.step2.void-return.json, TD-TC-039656.step3.totals.json<br>TC-039657 → TD-TC-039657.step1.return.json, TD-TC-039657.step2.totals.json<br>TC-039659 → TD-TC-039659.json<br>TC-039662 → TD-TC-039662.step1.return.json, TD-TC-039662.step2.void-return.json<br>TC-039664 → TD-TC-039664.step1.return.json, TD-TC-039664.step2.void-return.json, TD-TC-039664.step3.totals.json<br>TC-039665 → TD-TC-039665.step1.return.json, TD-TC-039665.step2.totals.json<br>TC-039667 → TD-TC-039667.json<br>TC-039670 → TD-TC-039670.step1.return.json, TD-TC-039670.step2.void-return.json<br>TC-039672 → TD-TC-039672.step1.return.json, TD-TC-039672.step2.void-return.json, TD-TC-039672.step3.totals.json<br>TC-039673 → TD-TC-039673.step1.return.json, TD-TC-039673.step2.totals.json<br>TC-039675 → TD-TC-039675.json<br>TC-039676 → TD-TC-039676.step1.balance-inquiry.json, TD-TC-039676.step2.totals.json<br>TC-039677 → TD-TC-039677.json<br>TC-039679 → TD-TC-039679.json<br>TC-039680 → TD-TC-039680.step1.balance-inquiry.json, TD-TC-039680.step2.totals.json<br>TC-039681 → TD-TC-039681.json<br>TC-039683 → TD-TC-039683.json<br>TC-039684 → TD-TC-039684.step1.balance-inquiry.json, TD-TC-039684.step2.totals.json<br>TC-039686 → TD-TC-039686.json<br>TC-039687 → TD-TC-039687.step1.balance-inquiry.json, TD-TC-039687.step2.totals.json<br>TC-039689 → TD-TC-039689.json<br>TC-039690 → TD-TC-039690.step1.balance-inquiry.json, TD-TC-039690.step2.totals.json<br>TC-039692 → TD-TC-039692.json<br>TC-039693 → TD-TC-039693.step1.balance-inquiry.json, TD-TC-039693.step2.totals.json<br>TC-039695 → TD-TC-039695.json<br>TC-039696 → TD-TC-039696.step1.balance-inquiry.json, TD-TC-039696.step2.totals.json<br>TC-039698 → TD-TC-039698.json<br>TC-039699 → TD-TC-039699.step1.balance-inquiry.json, TD-TC-039699.step2.totals.json<br>TC-039701 → TD-TC-039701.json<br>TC-039702 → TD-TC-039702.json<br>TC-039703 → TD-TC-039703.json<br>TC-039704 → TD-TC-039704.json<br>TC-039705 → TD-TC-039705.json<br>TC-039706 → TD-TC-039706.json<br>TC-039707 → TD-TC-039707.json<br>TC-039708 → TD-TC-039708.json<br>TC-039710 → TD-TC-039710.json<br>TC-039711 → TD-TC-039711.json<br>TC-039713 → TD-TC-039713.json<br>TC-039714 → TD-TC-039714.json<br>TC-039716 → TD-TC-039716.json<br>TC-039718 → TD-TC-039718.json<br>TC-039720 → TD-TC-039720.json<br>TC-039722 → TD-TC-039722.json<br>TC-039724 → TD-TC-039724.json<br>TC-039725 → TD-TC-039725.json<br>TC-039726 → TD-TC-039726.json<br>TC-039727 → TD-TC-039727.json<br>TC-039728 → TD-TC-039728.json<br>TC-039729 → TD-TC-039729.json<br>TC-039730 → TD-TC-039730.json<br>TC-039731 → TD-TC-039731.json<br>TC-039732 → TD-TC-039732.json<br>TC-039733 → TD-TC-039733.json<br>TC-039734 → TD-TC-039734.json<br>TC-039735 → TD-TC-039735.json<br>TC-039736 → TD-TC-039736.json<br>TC-039737 → TD-TC-039737.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-039330.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039331** (BR67_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-039331.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5533730953761456`**<br>• **Card Discretionary Block Data** = **`29112013147602258710`**<br>• **Encrypted PIN Block Data** = **`607556C0A6C3CA5E07B8921464CF83054D58`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393311`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-039331.json line 10](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data/TD-TC-039331.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-039358 → TD-TC-039358.step1.purchase.json, TD-TC-039358.step2.totals.json<br>TC-039396 → TD-TC-039396.step1.purchase.json, TD-TC-039396.step2.totals.json<br>TC-039431 → TD-TC-039431.step1.purchase.json, TD-TC-039431.step2.totals.json<br>TC-039470 → TD-TC-039470.step1.purchase.json, TD-TC-039470.step2.totals.json<br>TC-039503 → TD-TC-039503.step1.purchase.json, TD-TC-039503.step2.totals.json<br>TC-039536 → TD-TC-039536.step1.purchase.json, TD-TC-039536.step2.totals.json<br>TC-039568 → TD-TC-039568.step1.purchase.json, TD-TC-039568.step2.totals.json<br>TC-039602 → TD-TC-039602.step1.purchase.json, TD-TC-039602.step2.totals.json<br>TC-039613 → TD-TC-039613.step1.return.json, TD-TC-039613.step2.void-return.json, TD-TC-039613.step3.totals.json<br>TC-039614 → TD-TC-039614.step1.return.json, TD-TC-039614.step2.totals.json<br>TC-039622 → TD-TC-039622.step1.return.json, TD-TC-039622.step2.void-return.json, TD-TC-039622.step3.totals.json<br>TC-039623 → TD-TC-039623.step1.return.json, TD-TC-039623.step2.totals.json<br>TC-039632 → TD-TC-039632.step1.return.json, TD-TC-039632.step2.void-return.json, TD-TC-039632.step3.totals.json<br>TC-039633 → TD-TC-039633.step1.return.json, TD-TC-039633.step2.totals.json<br>TC-039640 → TD-TC-039640.step1.return.json, TD-TC-039640.step2.void-return.json, TD-TC-039640.step3.totals.json<br>TC-039641 → TD-TC-039641.step1.return.json, TD-TC-039641.step2.totals.json<br>TC-039648 → TD-TC-039648.step1.return.json, TD-TC-039648.step2.void-return.json, TD-TC-039648.step3.totals.json<br>TC-039649 → TD-TC-039649.step1.return.json, TD-TC-039649.step2.totals.json<br>TC-039656 → TD-TC-039656.step1.return.json, TD-TC-039656.step2.void-return.json, TD-TC-039656.step3.totals.json<br>TC-039657 → TD-TC-039657.step1.return.json, TD-TC-039657.step2.totals.json<br>TC-039664 → TD-TC-039664.step1.return.json, TD-TC-039664.step2.void-return.json, TD-TC-039664.step3.totals.json<br>TC-039665 → TD-TC-039665.step1.return.json, TD-TC-039665.step2.totals.json<br>TC-039672 → TD-TC-039672.step1.return.json, TD-TC-039672.step2.void-return.json, TD-TC-039672.step3.totals.json<br>TC-039673 → TD-TC-039673.step1.return.json, TD-TC-039673.step2.totals.json<br>TC-039676 → TD-TC-039676.step1.balance-inquiry.json, TD-TC-039676.step2.totals.json<br>TC-039680 → TD-TC-039680.step1.balance-inquiry.json, TD-TC-039680.step2.totals.json<br>TC-039684 → TD-TC-039684.step1.balance-inquiry.json, TD-TC-039684.step2.totals.json<br>TC-039687 → TD-TC-039687.step1.balance-inquiry.json, TD-TC-039687.step2.totals.json<br>TC-039690 → TD-TC-039690.step1.balance-inquiry.json, TD-TC-039690.step2.totals.json<br>TC-039693 → TD-TC-039693.step1.balance-inquiry.json, TD-TC-039693.step2.totals.json<br>TC-039696 → TD-TC-039696.step1.balance-inquiry.json, TD-TC-039696.step2.totals.json<br>TC-039699 → TD-TC-039699.step1.balance-inquiry.json, TD-TC-039699.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039358** (BR67_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-039358.step1.purchase.json`, `TD-TC-039358.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039358.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5567984929955382`**<br>• **Card Discretionary Block Data** = **`32082015316378511410`**<br>• **Encrypted PIN Block Data** = **`265E7E0B31C81BEA9ACA0888F92E780F652A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393581`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-039358.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`KLXP8VVN`**<br>• **Software Version** = **`9DPWJDYJ`**<br>• **Firmware Version** = **`TR1JYU9E`**<br>• **Sequence Number** = **`393582`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-039358.step2.totals.json line 20](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data/TD-TC-039358.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-039542 → TD-TC-039542.json<br>TC-039544 → TD-TC-039544.json<br>TC-039545 → TD-TC-039545.json<br>TC-039546 → TD-TC-039546.json<br>TC-039547 → TD-TC-039547.json<br>TC-039549 → TD-TC-039549.json<br>TC-039550 → TD-TC-039550.json<br>TC-039551 → TD-TC-039551.json<br>TC-039552 → TD-TC-039552.json<br>TC-039557 → TD-TC-039557.json<br>TC-039558 → TD-TC-039558.json<br>TC-039559 → TD-TC-039559.json<br>TC-039560 → TD-TC-039560.step1.purchase.json, TD-TC-039560.step2.reversal.json<br>TC-039561 → TD-TC-039561.step1.purchase.json, TD-TC-039561.step2.timeout-reversal.json<br>TC-039564 → TD-TC-039564.step1.purchase.json, TD-TC-039564.step2.timeout-reversal.json<br>TC-039565 → TD-TC-039565.step1.purchase.json, TD-TC-039565.step2.timeout-reversal.json<br>TC-039566 → TD-TC-039566.step1.purchase.json, TD-TC-039566.step2.timeout-reversal.json, TD-TC-039566.step3.timeout-reversal.json, TD-TC-039566.step4.timeout-reversal.json<br>TC-039567 → TD-TC-039567.step1.purchase.json, TD-TC-039567.step2.reversal.json, TD-TC-039567.step3.totals.json<br>TC-039568 → TD-TC-039568.step1.purchase.json, TD-TC-039568.step2.totals.json<br>TC-039569 → TD-TC-039569.json<br>TC-039570 → TD-TC-039570.json<br>TC-039574 → TD-TC-039574.json<br>TC-039659 → TD-TC-039659.json<br>TC-039662 → TD-TC-039662.step1.return.json, TD-TC-039662.step2.void-return.json<br>TC-039664 → TD-TC-039664.step1.return.json, TD-TC-039664.step2.void-return.json, TD-TC-039664.step3.totals.json<br>TC-039665 → TD-TC-039665.step1.return.json, TD-TC-039665.step2.totals.json<br>TC-039695 → TD-TC-039695.json<br>TC-039696 → TD-TC-039696.step1.balance-inquiry.json, TD-TC-039696.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039542** (BR67_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039542.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568367196670463`**<br>• **Card Discretionary Block Data** = **`0932`**<br>• **Encrypted PIN Block Data** = **`70CBBCF876A29E451A6605558A4EF1B7475F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`395421`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-039542.json line 27](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data/TD-TC-039542.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-039441 → TD-TC-039441.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039441** (BR67_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-039441.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5568430892360373`**<br>• **Card Discretionary Block Data** = **`2711`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`394411`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-039441.json line 23](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_data/TD-TC-039441.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-039739 → TD-TC-039739.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-039440.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039739** (BR67_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-039739.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560971301634906`**<br>• **Card Discretionary Block Data** = **`27062019943256571210`**<br>• **Encrypted PIN Block Data** = **`E8FF0A8046F1FFDEFB9D7777E38EA6424AAA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`397391`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-039350 → TD-TC-039350.step1.purchase.json, TD-TC-039350.step2.reversal.json<br>TC-039351 → TD-TC-039351.step1.purchase.json, TD-TC-039351.step2.timeout-reversal.json<br>TC-039352 → TD-TC-039352.step1.purchase.json, TD-TC-039352.step2.timeout-reversal.json, TD-TC-039352.step3.timeout-reversal.json<br>TC-039354 → TD-TC-039354.step1.purchase.json, TD-TC-039354.step2.timeout-reversal.json<br>TC-039355 → TD-TC-039355.step1.purchase.json, TD-TC-039355.step2.timeout-reversal.json<br>TC-039356 → TD-TC-039356.step1.purchase.json, TD-TC-039356.step2.timeout-reversal.json, TD-TC-039356.step3.timeout-reversal.json, TD-TC-039356.step4.timeout-reversal.json<br>TC-039357 → TD-TC-039357.step1.purchase.json, TD-TC-039357.step2.reversal.json, TD-TC-039357.step3.totals.json<br>TC-039388 → TD-TC-039388.step1.purchase.json, TD-TC-039388.step2.reversal.json<br>TC-039389 → TD-TC-039389.step1.purchase.json, TD-TC-039389.step2.timeout-reversal.json<br>TC-039390 → TD-TC-039390.step1.purchase.json, TD-TC-039390.step2.timeout-reversal.json, TD-TC-039390.step3.timeout-reversal.json<br>TC-039392 → TD-TC-039392.step1.purchase.json, TD-TC-039392.step2.timeout-reversal.json<br>TC-039393 → TD-TC-039393.step1.purchase.json, TD-TC-039393.step2.timeout-reversal.json<br>TC-039394 → TD-TC-039394.step1.purchase.json, TD-TC-039394.step2.timeout-reversal.json, TD-TC-039394.step3.timeout-reversal.json, TD-TC-039394.step4.timeout-reversal.json<br>TC-039395 → TD-TC-039395.step1.purchase.json, TD-TC-039395.step2.reversal.json, TD-TC-039395.step3.totals.json<br>TC-039403 → TD-TC-039403.step1.purchase.json, TD-TC-039403.step2.reversal.json<br>TC-039423 → TD-TC-039423.step1.purchase.json, TD-TC-039423.step2.reversal.json<br>TC-039424 → TD-TC-039424.step1.purchase.json, TD-TC-039424.step2.timeout-reversal.json<br>TC-039425 → TD-TC-039425.step1.purchase.json, TD-TC-039425.step2.timeout-reversal.json, TD-TC-039425.step3.timeout-reversal.json<br>TC-039427 → TD-TC-039427.step1.purchase.json, TD-TC-039427.step2.timeout-reversal.json<br>TC-039428 → TD-TC-039428.step1.purchase.json, TD-TC-039428.step2.timeout-reversal.json<br>TC-039429 → TD-TC-039429.step1.purchase.json, TD-TC-039429.step2.timeout-reversal.json, TD-TC-039429.step3.timeout-reversal.json, TD-TC-039429.step4.timeout-reversal.json<br>TC-039430 → TD-TC-039430.step1.purchase.json, TD-TC-039430.step2.reversal.json, TD-TC-039430.step3.totals.json<br>TC-039442 → TD-TC-039442.json<br>TC-039462 → TD-TC-039462.step1.purchase.json, TD-TC-039462.step2.reversal.json<br>TC-039463 → TD-TC-039463.step1.purchase.json, TD-TC-039463.step2.timeout-reversal.json<br>TC-039464 → TD-TC-039464.step1.purchase.json, TD-TC-039464.step2.timeout-reversal.json, TD-TC-039464.step3.timeout-reversal.json<br>TC-039466 → TD-TC-039466.step1.purchase.json, TD-TC-039466.step2.timeout-reversal.json<br>TC-039467 → TD-TC-039467.step1.purchase.json, TD-TC-039467.step2.timeout-reversal.json<br>TC-039468 → TD-TC-039468.step1.purchase.json, TD-TC-039468.step2.timeout-reversal.json, TD-TC-039468.step3.timeout-reversal.json, TD-TC-039468.step4.timeout-reversal.json<br>TC-039469 → TD-TC-039469.step1.purchase.json, TD-TC-039469.step2.reversal.json, TD-TC-039469.step3.totals.json<br>TC-039495 → TD-TC-039495.step1.purchase.json, TD-TC-039495.step2.reversal.json<br>TC-039496 → TD-TC-039496.step1.purchase.json, TD-TC-039496.step2.timeout-reversal.json<br>TC-039497 → TD-TC-039497.step1.purchase.json, TD-TC-039497.step2.timeout-reversal.json, TD-TC-039497.step3.timeout-reversal.json<br>TC-039499 → TD-TC-039499.step1.purchase.json, TD-TC-039499.step2.timeout-reversal.json<br>TC-039500 → TD-TC-039500.step1.purchase.json, TD-TC-039500.step2.timeout-reversal.json<br>TC-039501 → TD-TC-039501.step1.purchase.json, TD-TC-039501.step2.timeout-reversal.json, TD-TC-039501.step3.timeout-reversal.json, TD-TC-039501.step4.timeout-reversal.json<br>TC-039502 → TD-TC-039502.step1.purchase.json, TD-TC-039502.step2.reversal.json, TD-TC-039502.step3.totals.json<br>TC-039528 → TD-TC-039528.step1.purchase.json, TD-TC-039528.step2.reversal.json<br>TC-039529 → TD-TC-039529.step1.purchase.json, TD-TC-039529.step2.timeout-reversal.json<br>TC-039530 → TD-TC-039530.step1.purchase.json, TD-TC-039530.step2.timeout-reversal.json, TD-TC-039530.step3.timeout-reversal.json<br>TC-039532 → TD-TC-039532.step1.purchase.json, TD-TC-039532.step2.timeout-reversal.json<br>TC-039533 → TD-TC-039533.step1.purchase.json, TD-TC-039533.step2.timeout-reversal.json<br>TC-039534 → TD-TC-039534.step1.purchase.json, TD-TC-039534.step2.timeout-reversal.json, TD-TC-039534.step3.timeout-reversal.json, TD-TC-039534.step4.timeout-reversal.json<br>TC-039535 → TD-TC-039535.step1.purchase.json, TD-TC-039535.step2.reversal.json, TD-TC-039535.step3.totals.json<br>TC-039560 → TD-TC-039560.step1.purchase.json, TD-TC-039560.step2.reversal.json<br>TC-039561 → TD-TC-039561.step1.purchase.json, TD-TC-039561.step2.timeout-reversal.json<br>TC-039562 → TD-TC-039562.step1.purchase.json, TD-TC-039562.step2.timeout-reversal.json, TD-TC-039562.step3.timeout-reversal.json<br>TC-039564 → TD-TC-039564.step1.purchase.json, TD-TC-039564.step2.timeout-reversal.json<br>TC-039565 → TD-TC-039565.step1.purchase.json, TD-TC-039565.step2.timeout-reversal.json<br>TC-039566 → TD-TC-039566.step1.purchase.json, TD-TC-039566.step2.timeout-reversal.json, TD-TC-039566.step3.timeout-reversal.json, TD-TC-039566.step4.timeout-reversal.json<br>TC-039567 → TD-TC-039567.step1.purchase.json, TD-TC-039567.step2.reversal.json, TD-TC-039567.step3.totals.json<br>TC-039594 → TD-TC-039594.step1.purchase.json, TD-TC-039594.step2.reversal.json<br>TC-039595 → TD-TC-039595.step1.purchase.json, TD-TC-039595.step2.timeout-reversal.json<br>TC-039596 → TD-TC-039596.step1.purchase.json, TD-TC-039596.step2.timeout-reversal.json, TD-TC-039596.step3.timeout-reversal.json<br>TC-039598 → TD-TC-039598.step1.purchase.json, TD-TC-039598.step2.timeout-reversal.json<br>TC-039599 → TD-TC-039599.step1.purchase.json, TD-TC-039599.step2.timeout-reversal.json<br>TC-039600 → TD-TC-039600.step1.purchase.json, TD-TC-039600.step2.timeout-reversal.json, TD-TC-039600.step3.timeout-reversal.json, TD-TC-039600.step4.timeout-reversal.json<br>TC-039601 → TD-TC-039601.step1.purchase.json, TD-TC-039601.step2.reversal.json, TD-TC-039601.step3.totals.json<br>TC-039608 → TD-TC-039608.json<br>TC-039609 → TD-TC-039609.step1.return.json, TD-TC-039609.step2.void-return.json<br>TC-039610 → TD-TC-039610.step1.return.json, TD-TC-039610.step2.void-return.json<br>TC-039611 → TD-TC-039611.step1.return.json, TD-TC-039611.step2.void-return.json<br>TC-039612 → TD-TC-039612.step1.return.json, TD-TC-039612.step2.void-return.json, TD-TC-039612.step3.void-return.json<br>TC-039613 → TD-TC-039613.step1.return.json, TD-TC-039613.step2.void-return.json, TD-TC-039613.step3.totals.json<br>TC-039614 → TD-TC-039614.step1.return.json, TD-TC-039614.step2.totals.json<br>TC-039615 → TD-TC-039615.json<br>TC-039617 → TD-TC-039617.json<br>TC-039618 → TD-TC-039618.step1.return.json, TD-TC-039618.step2.void-return.json<br>TC-039619 → TD-TC-039619.step1.return.json, TD-TC-039619.step2.void-return.json<br>TC-039620 → TD-TC-039620.step1.return.json, TD-TC-039620.step2.void-return.json<br>TC-039621 → TD-TC-039621.step1.return.json, TD-TC-039621.step2.void-return.json, TD-TC-039621.step3.void-return.json<br>TC-039622 → TD-TC-039622.step1.return.json, TD-TC-039622.step2.void-return.json, TD-TC-039622.step3.totals.json<br>TC-039623 → TD-TC-039623.step1.return.json, TD-TC-039623.step2.totals.json<br>TC-039624 → TD-TC-039624.json<br>TC-039626 → TD-TC-039626.step1.return.json, TD-TC-039626.step2.void-return.json<br>TC-039627 → TD-TC-039627.json<br>TC-039628 → TD-TC-039628.step1.return.json, TD-TC-039628.step2.void-return.json<br>TC-039629 → TD-TC-039629.step1.return.json, TD-TC-039629.step2.void-return.json<br>TC-039630 → TD-TC-039630.step1.return.json, TD-TC-039630.step2.void-return.json<br>TC-039631 → TD-TC-039631.step1.return.json, TD-TC-039631.step2.void-return.json, TD-TC-039631.step3.void-return.json<br>TC-039632 → TD-TC-039632.step1.return.json, TD-TC-039632.step2.void-return.json, TD-TC-039632.step3.totals.json<br>TC-039633 → TD-TC-039633.step1.return.json, TD-TC-039633.step2.totals.json<br>TC-039635 → TD-TC-039635.json<br>TC-039636 → TD-TC-039636.step1.return.json, TD-TC-039636.step2.void-return.json<br>TC-039637 → TD-TC-039637.step1.return.json, TD-TC-039637.step2.void-return.json<br>TC-039638 → TD-TC-039638.step1.return.json, TD-TC-039638.step2.void-return.json<br>TC-039639 → TD-TC-039639.step1.return.json, TD-TC-039639.step2.void-return.json, TD-TC-039639.step3.void-return.json<br>TC-039640 → TD-TC-039640.step1.return.json, TD-TC-039640.step2.void-return.json, TD-TC-039640.step3.totals.json<br>TC-039641 → TD-TC-039641.step1.return.json, TD-TC-039641.step2.totals.json<br>TC-039643 → TD-TC-039643.json<br>TC-039644 → TD-TC-039644.step1.return.json, TD-TC-039644.step2.void-return.json<br>TC-039645 → TD-TC-039645.step1.return.json, TD-TC-039645.step2.void-return.json<br>TC-039646 → TD-TC-039646.step1.return.json, TD-TC-039646.step2.void-return.json<br>TC-039647 → TD-TC-039647.step1.return.json, TD-TC-039647.step2.void-return.json, TD-TC-039647.step3.void-return.json<br>TC-039648 → TD-TC-039648.step1.return.json, TD-TC-039648.step2.void-return.json, TD-TC-039648.step3.totals.json<br>TC-039649 → TD-TC-039649.step1.return.json, TD-TC-039649.step2.totals.json<br>TC-039651 → TD-TC-039651.json<br>TC-039652 → TD-TC-039652.step1.return.json, TD-TC-039652.step2.void-return.json<br>TC-039653 → TD-TC-039653.step1.return.json, TD-TC-039653.step2.void-return.json<br>TC-039654 → TD-TC-039654.step1.return.json, TD-TC-039654.step2.void-return.json<br>TC-039655 → TD-TC-039655.step1.return.json, TD-TC-039655.step2.void-return.json, TD-TC-039655.step3.void-return.json<br>TC-039656 → TD-TC-039656.step1.return.json, TD-TC-039656.step2.void-return.json, TD-TC-039656.step3.totals.json<br>TC-039657 → TD-TC-039657.step1.return.json, TD-TC-039657.step2.totals.json<br>TC-039659 → TD-TC-039659.json<br>TC-039660 → TD-TC-039660.step1.return.json, TD-TC-039660.step2.void-return.json<br>TC-039661 → TD-TC-039661.step1.return.json, TD-TC-039661.step2.void-return.json<br>TC-039662 → TD-TC-039662.step1.return.json, TD-TC-039662.step2.void-return.json<br>TC-039663 → TD-TC-039663.step1.return.json, TD-TC-039663.step2.void-return.json, TD-TC-039663.step3.void-return.json<br>TC-039664 → TD-TC-039664.step1.return.json, TD-TC-039664.step2.void-return.json, TD-TC-039664.step3.totals.json<br>TC-039665 → TD-TC-039665.step1.return.json, TD-TC-039665.step2.totals.json<br>TC-039667 → TD-TC-039667.json<br>TC-039668 → TD-TC-039668.step1.return.json, TD-TC-039668.step2.void-return.json<br>TC-039669 → TD-TC-039669.step1.return.json, TD-TC-039669.step2.void-return.json<br>TC-039670 → TD-TC-039670.step1.return.json, TD-TC-039670.step2.void-return.json<br>TC-039671 → TD-TC-039671.step1.return.json, TD-TC-039671.step2.void-return.json, TD-TC-039671.step3.void-return.json<br>TC-039672 → TD-TC-039672.step1.return.json, TD-TC-039672.step2.void-return.json, TD-TC-039672.step3.totals.json<br>TC-039673 → TD-TC-039673.step1.return.json, TD-TC-039673.step2.totals.json<br>TC-039675 → TD-TC-039675.json<br>TC-039676 → TD-TC-039676.step1.balance-inquiry.json, TD-TC-039676.step2.totals.json<br>TC-039677 → TD-TC-039677.json<br>TC-039679 → TD-TC-039679.json<br>TC-039680 → TD-TC-039680.step1.balance-inquiry.json, TD-TC-039680.step2.totals.json<br>TC-039681 → TD-TC-039681.json<br>TC-039683 → TD-TC-039683.json<br>TC-039684 → TD-TC-039684.step1.balance-inquiry.json, TD-TC-039684.step2.totals.json<br>TC-039686 → TD-TC-039686.json<br>TC-039687 → TD-TC-039687.step1.balance-inquiry.json, TD-TC-039687.step2.totals.json<br>TC-039689 → TD-TC-039689.json<br>TC-039690 → TD-TC-039690.step1.balance-inquiry.json, TD-TC-039690.step2.totals.json<br>TC-039692 → TD-TC-039692.json<br>TC-039693 → TD-TC-039693.step1.balance-inquiry.json, TD-TC-039693.step2.totals.json<br>TC-039695 → TD-TC-039695.json<br>TC-039696 → TD-TC-039696.step1.balance-inquiry.json, TD-TC-039696.step2.totals.json<br>TC-039698 → TD-TC-039698.json<br>TC-039699 → TD-TC-039699.step1.balance-inquiry.json, TD-TC-039699.step2.totals.json<br>TC-039709 → TD-TC-039709.step1.purchase.json, TD-TC-039709.step2.reversal.json, TD-TC-039709.step3.reversal.json<br>TC-039712 → TD-TC-039712.step1.purchase.json, TD-TC-039712.step2.reversal.json, TD-TC-039712.step3.reversal.json<br>TC-039715 → TD-TC-039715.step1.purchase.json, TD-TC-039715.step2.reversal.json, TD-TC-039715.step3.reversal.json<br>TC-039717 → TD-TC-039717.step1.purchase.json, TD-TC-039717.step2.reversal.json, TD-TC-039717.step3.reversal.json<br>TC-039719 → TD-TC-039719.step1.purchase.json, TD-TC-039719.step2.reversal.json, TD-TC-039719.step3.reversal.json<br>TC-039721 → TD-TC-039721.step1.purchase.json, TD-TC-039721.step2.reversal.json, TD-TC-039721.step3.reversal.json<br>TC-039723 → TD-TC-039723.step1.purchase.json, TD-TC-039723.step2.reversal.json, TD-TC-039723.step3.reversal.json<br>TC-039724 → TD-TC-039724.json<br>TC-039725 → TD-TC-039725.json<br>TC-039726 → TD-TC-039726.json<br>TC-039727 → TD-TC-039727.json<br>TC-039728 → TD-TC-039728.json<br>TC-039729 → TD-TC-039729.json<br>TC-039730 → TD-TC-039730.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-039441.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039350** (BR67_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-039350.step1.purchase.json`, `TD-TC-039350.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-039350.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5567191707991098`**<br>• **Card Discretionary Block Data** = **`30082018863861814810`**<br>• **Encrypted PIN Block Data** = **`21EEA9917BB5655956A671FC4EFC4ED01DB0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393501`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-039350.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5567191707991098`**<br>• **Card Discretionary Block Data** = **`3008`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393501`**<br>• **Approval Number** = **`7VTZ7I`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-039331 → TD-TC-039331.json<br>TC-039337 → TD-TC-039337.json<br>TC-039338 → TD-TC-039338.json<br>TC-039346 → TD-TC-039346.json<br>TC-039368 → TD-TC-039368.json<br>TC-039374 → TD-TC-039374.json<br>TC-039375 → TD-TC-039375.json<br>TC-039383 → TD-TC-039383.json<br>TC-039404 → TD-TC-039404.json<br>TC-039411 → TD-TC-039411.json<br>TC-039419 → TD-TC-039419.json<br>TC-039443 → TD-TC-039443.json<br>TC-039450 → TD-TC-039450.json<br>TC-039458 → TD-TC-039458.json<br>TC-039476 → TD-TC-039476.json<br>TC-039483 → TD-TC-039483.json<br>TC-039491 → TD-TC-039491.json<br>TC-039509 → TD-TC-039509.json<br>TC-039516 → TD-TC-039516.json<br>TC-039524 → TD-TC-039524.json<br>TC-039542 → TD-TC-039542.json<br>TC-039549 → TD-TC-039549.json<br>TC-039557 → TD-TC-039557.json<br>TC-039575 → TD-TC-039575.json<br>TC-039582 → TD-TC-039582.json<br>TC-039590 → TD-TC-039590.json<br>TC-039738 → TD-TC-039738.json<br>TC-039740 → TD-TC-039740.json<br>TC-039741 → TD-TC-039741.json<br>TC-039742 → TD-TC-039742.json<br>TC-039743 → TD-TC-039743.json<br>TC-039744 → TD-TC-039744.json<br>TC-039747 → TD-TC-039747.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039331** (BR67_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-039331.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533730953761456`**<br>• **Card Discretionary Block Data** = **`29112013147602258710`**<br>• **Encrypted PIN Block Data** = **`607556C0A6C3CA5E07B8921464CF83054D58`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`393311`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-039749 → TD-TC-039749.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039749** (BR67_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-039749.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5565358037499090`**<br>• **Card Discretionary Block Data** = **`28102018859877220110`**<br>• **Encrypted PIN Block Data** = **`50B103A37A0832EF477782F6409BC9C2E0F3`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`397491`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/transactive_ebt_illinois_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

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

**Rule check of Response Additional Information → Table 034.**<br><br>Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 034 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 034 per ADDINFO-RULE-046<br><br>**Recorded review:** `52305f6e`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 034 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 034 per ADDINFO-RULE-046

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

**Rule check of Response Additional Information → Table 038.**<br><br>Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 038 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 038 per ADDINFO-RULE-051<br><br>**Recorded review:** `cb245dab`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 038 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 038 per ADDINFO-RULE-051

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

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 039 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 039 per ADDINFO-RULE-058<br><br>**Recorded review:** `ded91c06`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 039 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 039 per ADDINFO-RULE-058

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

**Rule check of Response Additional Information → Table 044.**<br><br>Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 044 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 044 per ADDINFO-RULE-060<br><br>**Recorded review:** `01306452`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 044 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 044 per ADDINFO-RULE-060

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

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 045 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 045 per ADDINFO-RULE-061<br><br>**Recorded review:** `79eba102`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 045 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 045 per ADDINFO-RULE-061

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

**Rule check of Response Additional Information → Table 046.**<br><br>Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 046 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 046 per ADDINFO-RULE-062<br><br>**Recorded review:** `779df7c7`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 046 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 046 per ADDINFO-RULE-062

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

**Rule check of Response Additional Information → Table 047.**<br><br>Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 047 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 047 per ADDINFO-RULE-063<br><br>**Recorded review:** `52417130`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-039542, TC-039544, TC-039545: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 047 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 047 per ADDINFO-RULE-063

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-039441`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC record of TC-039441 (Cancellation, support to confirm): response_code INFER, value null, acceptable_values 0/2 and an open SME question on EBT support - several codes without stated host setup (precedent C-04).<br><br>**Action:** one stated response code<br><br>**Recorded review:** `d9fae05c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039441** (BR67_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-039441.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC record of TC-039441 (Cancellation, support to confirm): response_code INFER, value null, acceptable_values 0/2 and an open SME question on EBT support - several codes without stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated response code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-039542`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-039542.json: COF purchase (Table 005 = 101) sends expiry 0932; ATL105 does not state the expiry format for stored credentials (precedent S-xx).<br><br>**Action:** format to confirm<br><br>**Recorded review:** `13f65665`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039542** (BR67_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039542.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0932` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-039542.json: COF purchase (Table 005 = 101) sends expiry 0932; ATL105 does not state the expiry format for stored credentials (precedent S-xx). ⚠️<br><br>**Step 4: Action.** format to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-039614`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-039614 steps 1-2: Merchandise Return 1500 then totals (EF count 00001, amount 00000000); the net is negative per CODE-RULE-052 but ATL105 defines no sign for totals amounts.<br><br>**Action:** negative net - sign undefined<br><br>**Recorded review:** `14025db1`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039614** (BR67_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-039614.step1.return.json`, `TD-TC-039614.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → EF bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-039614 steps 1-2: Merchandise Return 1500 then totals (EF count 00001, amount 00000000); the net is negative per CODE-RULE-052 but ATL105 defines no sign for totals amounts. ⚠️<br><br>**Step 4: Action.** negative net - sign undefined

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-039345 → TD-TC-039345.step1.purchase.json, TD-TC-039345.step2.timeout-reversal.json<br>TC-039380 → TD-TC-039380.step1.purchase.json, TD-TC-039380.step2.reversal.json<br>TC-039382 → TD-TC-039382.step1.purchase.json, TD-TC-039382.step2.timeout-reversal.json<br>TC-039416 → TD-TC-039416.step1.purchase.json, TD-TC-039416.step2.reversal.json<br>TC-039418 → TD-TC-039418.step1.purchase.json, TD-TC-039418.step2.timeout-reversal.json<br>TC-039455 → TD-TC-039455.step1.purchase.json, TD-TC-039455.step2.reversal.json<br>TC-039457 → TD-TC-039457.step1.purchase.json, TD-TC-039457.step2.timeout-reversal.json<br>TC-039488 → TD-TC-039488.step1.purchase.json, TD-TC-039488.step2.reversal.json<br>TC-039490 → TD-TC-039490.step1.purchase.json, TD-TC-039490.step2.timeout-reversal.json<br>TC-039521 → TD-TC-039521.step1.purchase.json, TD-TC-039521.step2.reversal.json<br>TC-039523 → TD-TC-039523.step1.purchase.json, TD-TC-039523.step2.timeout-reversal.json<br>TC-039554 → TD-TC-039554.step1.purchase.json, TD-TC-039554.step2.reversal.json<br>TC-039556 → TD-TC-039556.step1.purchase.json, TD-TC-039556.step2.timeout-reversal.json<br>TC-039587 → TD-TC-039587.step1.purchase.json, TD-TC-039587.step2.reversal.json<br>TC-039589 → TD-TC-039589.step1.purchase.json, TD-TC-039589.step2.timeout-reversal.json<br>TC-039610 → TD-TC-039610.step1.return.json, TD-TC-039610.step2.void-return.json<br>TC-039619 → TD-TC-039619.step1.return.json, TD-TC-039619.step2.void-return.json<br>TC-039629 → TD-TC-039629.step1.return.json, TD-TC-039629.step2.void-return.json<br>TC-039637 → TD-TC-039637.step1.return.json, TD-TC-039637.step2.void-return.json<br>TC-039645 → TD-TC-039645.step1.return.json, TD-TC-039645.step2.void-return.json<br>TC-039653 → TD-TC-039653.step1.return.json, TD-TC-039653.step2.void-return.json<br>TC-039661 → TD-TC-039661.step1.return.json, TD-TC-039661.step2.void-return.json<br>TC-039669 → TD-TC-039669.step1.return.json, TD-TC-039669.step2.void-return.json<br>TC-039741 → TD-TC-039741.json<br>TC-039748 → TD-TC-039748.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039345** (BR67_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-039345.step1.purchase.json`, `TD-TC-039345.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-039345.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-039342`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-039342 step1/2 and 'code E-2b 073' (compendium p.274 '073 EBT food stamps EBT'): card type 073 is the EBT card type for this Transactive EBT run; the validator's 020 Credit expectation is wrong, so the Prompt Code is not a second broken rule.<br><br>**Conclusion:** 0073 (EBT food stamps)<br><br>**Recorded review:** `92c469ea`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039342** (BR67_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-039342.step1.purchase.json`, `TD-TC-039342.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-039342 step1/2 and 'code E-2b 073' (compendium p.274 '073 EBT food stamps EBT'): card type 073 is the EBT card type for this Transactive EBT run; the validator's 020 Credit expectation is wrong, so the Prompt Code is not a second broken rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** 0073 (EBT food stamps)

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-039440`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-039440 (Transaction Type C, card 073). The validator cites the credit list (10.1.2); ATL105 2026-3 PDF p.112 EBT supported list (Food Stamp / Cash Benefit purchase, reversal (void), return, balance inquiry, voucher, TOR ...) has no Mail/Phone Reversal, so the premise has an ATL105 basis.<br><br>**Conclusion:** premise grounded in EBT supported list<br><br>**Recorded review:** `4670cdf2`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039440** (BR67_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Transactive EBT (Illinois) EBT card (transaction not supported) → declined<br>**File:** `TD-TC-039440.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal not supported for this card` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-039440 (Transaction Type C, card 073). The validator cites the credit list (10.1.2); ATL105 2026-3 PDF p.112 EBT supported list (Food Stamp / Cash Benefit purchase, reversal (void), return, balance inquiry, voucher, TOR ...) has no Mail/Phone Reversal, so the premise has an ATL105 basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise grounded in EBT supported list

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-039330`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-039330.json and 'code E-2b 073' (compendium p.274 '073 EBT food stamps EBT'): 073 is the right card type for this Transactive EBT run; the Credit 020 expectation is wrong.<br><br>**Conclusion:** 0073 (EBT food stamps)<br><br>**Recorded review:** `b15cc987`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039330** (BR67_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-039330.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-039330.json and 'code E-2b 073' (compendium p.274 '073 EBT food stamps EBT'): 073 is the right card type for this Transactive EBT run; the Credit 020 expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** 0073 (EBT food stamps)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-039343`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-039343 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br><br>**Conclusion:** generated environment value (not a defect)<br><br>**Recorded review:** `df312e71`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_illinois_ebt/Transactive_EBT_(Illinois)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-039343** (BR67_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-039343.step1.purchase.json`, `TD-TC-039343.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-039343 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** generated environment value (not a defect)

</td>
</tr>
</tbody>
</table>
