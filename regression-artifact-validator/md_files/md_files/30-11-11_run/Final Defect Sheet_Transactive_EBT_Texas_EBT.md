# Run Set 30-11-2026: Defect Sheet (Transactive EBT (Texas) EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl>) (365 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data>) (589 files)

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

**Main:** `atl105-full-generated-88e751ce98`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `transactive_ebt_texas_ebt:main:20261201-155900-1b1e69` (status `finalized`)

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

**Main:** [Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md>) · easy-read: [Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md>)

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

Generated from the finalized batch(es) `transactive_ebt_texas_ebt@20261201-155900-1b1e69`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**53 TCs** (Main)<br>TC-035743 → TD-TC-035743.step1.purchase.json, TD-TC-035743.step2.reversal.json<br>TC-035744 → TD-TC-035744.step1.purchase.json, TD-TC-035744.step2.reversal.json<br>TC-035745 → TD-TC-035745.step1.purchase.json, TD-TC-035745.step2.timeout-reversal.json<br>TC-035746 → TD-TC-035746.step1.purchase.json, TD-TC-035746.step2.timeout-reversal.json<br>TC-035751 → TD-TC-035751.step1.purchase.json, TD-TC-035751.step2.reversal.json<br>TC-035752 → TD-TC-035752.step1.purchase.json, TD-TC-035752.step2.timeout-reversal.json<br>TC-035753 → TD-TC-035753.step1.purchase.json, TD-TC-035753.step2.timeout-reversal.json, TD-TC-035753.step3.timeout-reversal.json<br>TC-035754 → TD-TC-035754.step1.purchase.json, TD-TC-035754.step2.timeout-reversal.json<br>TC-035755 → TD-TC-035755.step1.purchase.json, TD-TC-035755.step2.timeout-reversal.json<br>TC-035756 → TD-TC-035756.step1.purchase.json, TD-TC-035756.step2.timeout-reversal.json<br>TC-035757 → TD-TC-035757.step1.purchase.json, TD-TC-035757.step2.timeout-reversal.json, TD-TC-035757.step3.timeout-reversal.json, TD-TC-035757.step4.timeout-reversal.json<br>TC-035758 → TD-TC-035758.step1.purchase.json, TD-TC-035758.step2.reversal.json, TD-TC-035758.step3.totals.json<br>TC-035776 → TD-TC-035776.step1.purchase.json, TD-TC-035776.step2.reversal.json<br>TC-035777 → TD-TC-035777.step1.purchase.json, TD-TC-035777.step2.reversal.json<br>TC-035778 → TD-TC-035778.step1.purchase.json, TD-TC-035778.step2.timeout-reversal.json<br>TC-035779 → TD-TC-035779.step1.purchase.json, TD-TC-035779.step2.timeout-reversal.json<br>TC-035784 → TD-TC-035784.step1.purchase.json, TD-TC-035784.step2.reversal.json<br>TC-035785 → TD-TC-035785.step1.purchase.json, TD-TC-035785.step2.timeout-reversal.json<br>TC-035786 → TD-TC-035786.step1.purchase.json, TD-TC-035786.step2.timeout-reversal.json, TD-TC-035786.step3.timeout-reversal.json<br>TC-035787 → TD-TC-035787.step1.purchase.json, TD-TC-035787.step2.timeout-reversal.json<br>TC-035788 → TD-TC-035788.step1.purchase.json, TD-TC-035788.step2.timeout-reversal.json<br>TC-035789 → TD-TC-035789.step1.purchase.json, TD-TC-035789.step2.timeout-reversal.json<br>TC-035790 → TD-TC-035790.step1.purchase.json, TD-TC-035790.step2.timeout-reversal.json, TD-TC-035790.step3.timeout-reversal.json, TD-TC-035790.step4.timeout-reversal.json<br>TC-035791 → TD-TC-035791.step1.purchase.json, TD-TC-035791.step2.reversal.json, TD-TC-035791.step3.totals.json<br>TC-035809 → TD-TC-035809.step1.purchase.json, TD-TC-035809.step2.reversal.json<br>TC-035810 → TD-TC-035810.step1.purchase.json, TD-TC-035810.step2.reversal.json<br>TC-035811 → TD-TC-035811.step1.purchase.json, TD-TC-035811.step2.timeout-reversal.json<br>TC-035812 → TD-TC-035812.step1.purchase.json, TD-TC-035812.step2.timeout-reversal.json<br>TC-035816 → TD-TC-035816.step1.purchase.json, TD-TC-035816.step2.reversal.json<br>TC-035817 → TD-TC-035817.step1.purchase.json, TD-TC-035817.step2.timeout-reversal.json<br>TC-035818 → TD-TC-035818.step1.purchase.json, TD-TC-035818.step2.timeout-reversal.json, TD-TC-035818.step3.timeout-reversal.json<br>TC-035819 → TD-TC-035819.step1.purchase.json, TD-TC-035819.step2.timeout-reversal.json<br>TC-035820 → TD-TC-035820.step1.purchase.json, TD-TC-035820.step2.timeout-reversal.json<br>TC-035821 → TD-TC-035821.step1.purchase.json, TD-TC-035821.step2.timeout-reversal.json<br>TC-035822 → TD-TC-035822.step1.purchase.json, TD-TC-035822.step2.timeout-reversal.json, TD-TC-035822.step3.timeout-reversal.json, TD-TC-035822.step4.timeout-reversal.json<br>TC-035823 → TD-TC-035823.step1.purchase.json, TD-TC-035823.step2.reversal.json, TD-TC-035823.step3.totals.json<br>TC-035900 → TD-TC-035900.step1.return.json, TD-TC-035900.step2.void-return.json<br>TC-035901 → TD-TC-035901.step1.return.json, TD-TC-035901.step2.void-return.json<br>TC-035902 → TD-TC-035902.step1.return.json, TD-TC-035902.step2.void-return.json<br>TC-035903 → TD-TC-035903.step1.return.json, TD-TC-035903.step2.void-return.json, TD-TC-035903.step3.void-return.json<br>TC-035904 → TD-TC-035904.step1.return.json, TD-TC-035904.step2.void-return.json, TD-TC-035904.step3.totals.json<br>TC-035908 → TD-TC-035908.step1.return.json, TD-TC-035908.step2.void-return.json<br>TC-035909 → TD-TC-035909.step1.return.json, TD-TC-035909.step2.void-return.json<br>TC-035910 → TD-TC-035910.step1.return.json, TD-TC-035910.step2.void-return.json<br>TC-035911 → TD-TC-035911.step1.return.json, TD-TC-035911.step2.void-return.json, TD-TC-035911.step3.void-return.json<br>TC-035912 → TD-TC-035912.step1.return.json, TD-TC-035912.step2.void-return.json, TD-TC-035912.step3.totals.json<br>TC-035916 → TD-TC-035916.step1.return.json, TD-TC-035916.step2.void-return.json<br>TC-035917 → TD-TC-035917.step1.return.json, TD-TC-035917.step2.void-return.json<br>TC-035918 → TD-TC-035918.step1.return.json, TD-TC-035918.step2.void-return.json<br>TC-035919 → TD-TC-035919.step1.return.json, TD-TC-035919.step2.void-return.json, TD-TC-035919.step3.void-return.json<br>TC-035920 → TD-TC-035920.step1.return.json, TD-TC-035920.step2.void-return.json, TD-TC-035920.step3.totals.json<br>TC-035975 → TD-TC-035975.step1.purchase.json, TD-TC-035975.step2.reversal.json, TD-TC-035975.step3.reversal.json<br>TC-035977 → TD-TC-035977.step1.purchase.json, TD-TC-035977.step2.reversal.json, TD-TC-035977.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-035743.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0432' (April 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3204'; the file repeats '0432', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3204 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035743** (BR59_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035743.step1.purchase.json`, `TD-TC-035743.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035743.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569160695878649`**<br>• **Card Discretionary Block Data** = **`0432`**<br>• **Encrypted PIN Block Data** = **`94E0724CB8E71983C47E7335D0E16C2C6880`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`357431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-035743.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5569160695878649`**<br>• **Card Discretionary Block Data** = **`0432`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`XZVE8V`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-035743.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0432' (April 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3204'; the file repeats '0432', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0432` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3204` - the expiry as YYMM (the original's MMYY `0432` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3204 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-035743.step2.reversal.json line 15](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data/TD-TC-035743.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-035869 → TD-TC-035869.step1.return.json, TD-TC-035869.step2.void-return.json, TD-TC-035869.step3.totals.json<br>TC-035878 → TD-TC-035878.step1.return.json, TD-TC-035878.step2.void-return.json, TD-TC-035878.step3.totals.json<br>TC-035888 → TD-TC-035888.step1.return.json, TD-TC-035888.step2.void-return.json, TD-TC-035888.step3.totals.json<br>TC-035896 → TD-TC-035896.step1.return.json, TD-TC-035896.step2.void-return.json, TD-TC-035896.step3.totals.json<br>TC-035904 → TD-TC-035904.step1.return.json, TD-TC-035904.step2.void-return.json, TD-TC-035904.step3.totals.json<br>TC-035912 → TD-TC-035912.step1.return.json, TD-TC-035912.step2.void-return.json, TD-TC-035912.step3.totals.json<br>TC-035920 → TD-TC-035920.step1.return.json, TD-TC-035920.step2.void-return.json, TD-TC-035920.step3.totals.json<br>TC-035928 → TD-TC-035928.step1.return.json, TD-TC-035928.step2.void-return.json, TD-TC-035928.step3.totals.json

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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035869** (BR59_TS9_TC6)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return → Void of a Merchandise Return → Totals Request<br>**File:** `TD-TC-035869.step1.return.json`, `TD-TC-035869.step2.void-return.json`, `TD-TC-035869.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035869.step1.return.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `073`<br>• **Account Number** = **`5564156106144915`**<br>• **Card Discretionary Block Data** = **`30042019635244033310`**<br>• **Encrypted PIN Block Data** = **`2510F9F7E2DDCEC2ABFBC8ACD99FCE1E2B91`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`358691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035869.step2.void-return.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `U` + `073`<br>• **Account Number** = **`5564156106144915`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`358691`**<br>• **Approval Number** = **`DGBHA3`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-035869.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`9K6S5AW4`**<br>• **Software Version** = **`4646U1VO`**<br>• **Firmware Version** = **`0D3DGCAU`**<br>• **Sequence Number** = **`358692`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 return $15.00: count +1, amount -$15.00; step 2 void return $15.00: count -1, amount +$15.00. The EF bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the EF bucket and send Grand Total 00000000<br><br>**Corrected version.** EF bucket left out (net 0), grand total 00000000<br><br>**Check by hand:** step 3, [TD-TC-035869.step3.totals.json line 5](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data/TD-TC-035869.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**87 TCs** (Main)<br>TC-035599 → TD-TC-035599.step1.purchase.json, TD-TC-035599.step2.reversal.json<br>TC-035600 → TD-TC-035600.step1.purchase.json, TD-TC-035600.step2.timeout-reversal.json<br>TC-035601 → TD-TC-035601.step1.purchase.json, TD-TC-035601.step2.timeout-reversal.json<br>TC-035608 → TD-TC-035608.step1.purchase.json, TD-TC-035608.step2.timeout-reversal.json, TD-TC-035608.step3.timeout-reversal.json<br>TC-035609 → TD-TC-035609.step1.purchase.json, TD-TC-035609.step2.timeout-reversal.json<br>TC-035635 → TD-TC-035635.step1.purchase.json, TD-TC-035635.step2.reversal.json<br>TC-035636 → TD-TC-035636.step1.purchase.json, TD-TC-035636.step2.reversal.json<br>TC-035637 → TD-TC-035637.step1.purchase.json, TD-TC-035637.step2.timeout-reversal.json<br>TC-035638 → TD-TC-035638.step1.purchase.json, TD-TC-035638.step2.timeout-reversal.json<br>TC-035646 → TD-TC-035646.step1.purchase.json, TD-TC-035646.step2.timeout-reversal.json, TD-TC-035646.step3.timeout-reversal.json<br>TC-035647 → TD-TC-035647.step1.purchase.json, TD-TC-035647.step2.timeout-reversal.json<br>TC-035671 → TD-TC-035671.step1.purchase.json, TD-TC-035671.step2.reversal.json<br>TC-035672 → TD-TC-035672.step1.purchase.json, TD-TC-035672.step2.reversal.json<br>TC-035673 → TD-TC-035673.step1.purchase.json, TD-TC-035673.step2.timeout-reversal.json<br>TC-035674 → TD-TC-035674.step1.purchase.json, TD-TC-035674.step2.timeout-reversal.json<br>TC-035681 → TD-TC-035681.step1.purchase.json, TD-TC-035681.step2.timeout-reversal.json, TD-TC-035681.step3.timeout-reversal.json<br>TC-035682 → TD-TC-035682.step1.purchase.json, TD-TC-035682.step2.timeout-reversal.json<br>TC-035696 → TD-TC-035696.json<br>TC-035710 → TD-TC-035710.step1.purchase.json, TD-TC-035710.step2.reversal.json<br>TC-035711 → TD-TC-035711.step1.purchase.json, TD-TC-035711.step2.reversal.json<br>TC-035712 → TD-TC-035712.step1.purchase.json, TD-TC-035712.step2.timeout-reversal.json<br>TC-035713 → TD-TC-035713.step1.purchase.json, TD-TC-035713.step2.timeout-reversal.json<br>TC-035720 → TD-TC-035720.step1.purchase.json, TD-TC-035720.step2.timeout-reversal.json, TD-TC-035720.step3.timeout-reversal.json<br>TC-035721 → TD-TC-035721.step1.purchase.json, TD-TC-035721.step2.timeout-reversal.json<br>TC-035743 → TD-TC-035743.step1.purchase.json, TD-TC-035743.step2.reversal.json<br>TC-035744 → TD-TC-035744.step1.purchase.json, TD-TC-035744.step2.reversal.json<br>TC-035745 → TD-TC-035745.step1.purchase.json, TD-TC-035745.step2.timeout-reversal.json<br>TC-035746 → TD-TC-035746.step1.purchase.json, TD-TC-035746.step2.timeout-reversal.json<br>TC-035753 → TD-TC-035753.step1.purchase.json, TD-TC-035753.step2.timeout-reversal.json, TD-TC-035753.step3.timeout-reversal.json<br>TC-035754 → TD-TC-035754.step1.purchase.json, TD-TC-035754.step2.timeout-reversal.json<br>TC-035776 → TD-TC-035776.step1.purchase.json, TD-TC-035776.step2.reversal.json<br>TC-035777 → TD-TC-035777.step1.purchase.json, TD-TC-035777.step2.reversal.json<br>TC-035778 → TD-TC-035778.step1.purchase.json, TD-TC-035778.step2.timeout-reversal.json<br>TC-035779 → TD-TC-035779.step1.purchase.json, TD-TC-035779.step2.timeout-reversal.json<br>TC-035786 → TD-TC-035786.step1.purchase.json, TD-TC-035786.step2.timeout-reversal.json, TD-TC-035786.step3.timeout-reversal.json<br>TC-035787 → TD-TC-035787.step1.purchase.json, TD-TC-035787.step2.timeout-reversal.json<br>TC-035809 → TD-TC-035809.step1.purchase.json, TD-TC-035809.step2.reversal.json<br>TC-035810 → TD-TC-035810.step1.purchase.json, TD-TC-035810.step2.reversal.json<br>TC-035811 → TD-TC-035811.step1.purchase.json, TD-TC-035811.step2.timeout-reversal.json<br>TC-035812 → TD-TC-035812.step1.purchase.json, TD-TC-035812.step2.timeout-reversal.json<br>TC-035818 → TD-TC-035818.step1.purchase.json, TD-TC-035818.step2.timeout-reversal.json, TD-TC-035818.step3.timeout-reversal.json<br>TC-035819 → TD-TC-035819.step1.purchase.json, TD-TC-035819.step2.timeout-reversal.json<br>TC-035842 → TD-TC-035842.step1.purchase.json, TD-TC-035842.step2.reversal.json<br>TC-035843 → TD-TC-035843.step1.purchase.json, TD-TC-035843.step2.reversal.json<br>TC-035844 → TD-TC-035844.step1.purchase.json, TD-TC-035844.step2.timeout-reversal.json<br>TC-035845 → TD-TC-035845.step1.purchase.json, TD-TC-035845.step2.timeout-reversal.json<br>TC-035852 → TD-TC-035852.step1.purchase.json, TD-TC-035852.step2.timeout-reversal.json, TD-TC-035852.step3.timeout-reversal.json<br>TC-035853 → TD-TC-035853.step1.purchase.json, TD-TC-035853.step2.timeout-reversal.json<br>TC-035865 → TD-TC-035865.step1.return.json, TD-TC-035865.step2.void-return.json<br>TC-035866 → TD-TC-035866.step1.return.json, TD-TC-035866.step2.void-return.json<br>TC-035868 → TD-TC-035868.step1.return.json, TD-TC-035868.step2.void-return.json, TD-TC-035868.step3.void-return.json<br>TC-035874 → TD-TC-035874.step1.return.json, TD-TC-035874.step2.void-return.json<br>TC-035875 → TD-TC-035875.step1.return.json, TD-TC-035875.step2.void-return.json<br>TC-035877 → TD-TC-035877.step1.return.json, TD-TC-035877.step2.void-return.json, TD-TC-035877.step3.void-return.json<br>TC-035884 → TD-TC-035884.step1.return.json, TD-TC-035884.step2.void-return.json<br>TC-035885 → TD-TC-035885.step1.return.json, TD-TC-035885.step2.void-return.json<br>TC-035887 → TD-TC-035887.step1.return.json, TD-TC-035887.step2.void-return.json, TD-TC-035887.step3.void-return.json<br>TC-035892 → TD-TC-035892.step1.return.json, TD-TC-035892.step2.void-return.json<br>TC-035893 → TD-TC-035893.step1.return.json, TD-TC-035893.step2.void-return.json<br>TC-035895 → TD-TC-035895.step1.return.json, TD-TC-035895.step2.void-return.json, TD-TC-035895.step3.void-return.json<br>TC-035900 → TD-TC-035900.step1.return.json, TD-TC-035900.step2.void-return.json<br>TC-035901 → TD-TC-035901.step1.return.json, TD-TC-035901.step2.void-return.json<br>TC-035903 → TD-TC-035903.step1.return.json, TD-TC-035903.step2.void-return.json, TD-TC-035903.step3.void-return.json<br>TC-035908 → TD-TC-035908.step1.return.json, TD-TC-035908.step2.void-return.json<br>TC-035909 → TD-TC-035909.step1.return.json, TD-TC-035909.step2.void-return.json<br>TC-035911 → TD-TC-035911.step1.return.json, TD-TC-035911.step2.void-return.json, TD-TC-035911.step3.void-return.json<br>TC-035916 → TD-TC-035916.step1.return.json, TD-TC-035916.step2.void-return.json<br>TC-035917 → TD-TC-035917.step1.return.json, TD-TC-035917.step2.void-return.json<br>TC-035919 → TD-TC-035919.step1.return.json, TD-TC-035919.step2.void-return.json, TD-TC-035919.step3.void-return.json<br>TC-035924 → TD-TC-035924.step1.return.json, TD-TC-035924.step2.void-return.json<br>TC-035925 → TD-TC-035925.step1.return.json, TD-TC-035925.step2.void-return.json<br>TC-035927 → TD-TC-035927.step1.return.json, TD-TC-035927.step2.void-return.json, TD-TC-035927.step3.void-return.json<br>TC-035965 → TD-TC-035965.step1.purchase.json, TD-TC-035965.step2.reversal.json, TD-TC-035965.step3.reversal.json<br>TC-035968 → TD-TC-035968.step1.purchase.json, TD-TC-035968.step2.reversal.json, TD-TC-035968.step3.reversal.json<br>TC-035971 → TD-TC-035971.step1.purchase.json, TD-TC-035971.step2.reversal.json, TD-TC-035971.step3.reversal.json<br>TC-035973 → TD-TC-035973.step1.purchase.json, TD-TC-035973.step2.reversal.json, TD-TC-035973.step3.reversal.json<br>TC-035975 → TD-TC-035975.step1.purchase.json, TD-TC-035975.step2.reversal.json, TD-TC-035975.step3.reversal.json<br>TC-035977 → TD-TC-035977.step1.purchase.json, TD-TC-035977.step2.reversal.json, TD-TC-035977.step3.reversal.json<br>TC-035979 → TD-TC-035979.step1.purchase.json, TD-TC-035979.step2.reversal.json, TD-TC-035979.step3.reversal.json<br>TC-035994 → TD-TC-035994.json<br>TC-035995 → TD-TC-035995.json<br>TC-035996 → TD-TC-035996.json<br>TC-035997 → TD-TC-035997.json<br>TC-035998 → TD-TC-035998.json<br>TC-035999 → TD-TC-035999.json<br>TC-036000 → TD-TC-036000.json<br>TC-036005 → TD-TC-036005.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-035598.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035599** (BR59_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-035599.step1.purchase.json`, `TD-TC-035599.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035599.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5533784590707604`**<br>• **Card Discretionary Block Data** = **`27072016113994633210`**<br>• **Encrypted PIN Block Data** = **`2419CCD36D818746C1B8590237262E1C58B0`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`355991`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035599.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5533784590707604`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`355991`**<br>• **Approval Number** = **`IKSR7T`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-035599.step1.purchase.json line 10](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data/TD-TC-035599.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**9 TCs** (Main)<br>TC-035809 → TD-TC-035809.step1.purchase.json, TD-TC-035809.step2.reversal.json<br>TC-035810 → TD-TC-035810.step1.purchase.json, TD-TC-035810.step2.reversal.json<br>TC-035811 → TD-TC-035811.step1.purchase.json, TD-TC-035811.step2.timeout-reversal.json<br>TC-035812 → TD-TC-035812.step1.purchase.json, TD-TC-035812.step2.timeout-reversal.json<br>TC-035818 → TD-TC-035818.step1.purchase.json, TD-TC-035818.step2.timeout-reversal.json, TD-TC-035818.step3.timeout-reversal.json<br>TC-035819 → TD-TC-035819.step1.purchase.json, TD-TC-035819.step2.timeout-reversal.json<br>TC-035916 → TD-TC-035916.step1.return.json, TD-TC-035916.step2.void-return.json<br>TC-035917 → TD-TC-035917.step1.return.json, TD-TC-035917.step2.void-return.json<br>TC-035919 → TD-TC-035919.step1.return.json, TD-TC-035919.step2.void-return.json, TD-TC-035919.step3.void-return.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035809** (BR59_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035809.step1.purchase.json`, `TD-TC-035809.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035809.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5565089475527312`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Encrypted PIN Block Data** = **`AB09FD5A4AC5D2709D265336DE40ED026C84`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`358091`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-035809.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5565089475527312`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`X0828C`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-035809.step1.purchase.json line 27](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data/TD-TC-035809.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**274 TCs** (Main)<br>TC-035587 → TD-TC-035587.json<br>TC-035588 → TD-TC-035588.json<br>TC-035589 → TD-TC-035589.json<br>TC-035590 → TD-TC-035590.json<br>TC-035591 → TD-TC-035591.json<br>TC-035592 → TD-TC-035592.json<br>TC-035593 → TD-TC-035593.json<br>TC-035594 → TD-TC-035594.json<br>TC-035595 → TD-TC-035595.json<br>TC-035596 → TD-TC-035596.json<br>TC-035597 → TD-TC-035597.json<br>TC-035602 → TD-TC-035602.json<br>TC-035603 → TD-TC-035603.json<br>TC-035604 → TD-TC-035604.json<br>TC-035605 → TD-TC-035605.json<br>TC-035606 → TD-TC-035606.step1.purchase.json, TD-TC-035606.step2.reversal.json<br>TC-035607 → TD-TC-035607.step1.purchase.json, TD-TC-035607.step2.timeout-reversal.json<br>TC-035610 → TD-TC-035610.step1.purchase.json, TD-TC-035610.step2.timeout-reversal.json<br>TC-035611 → TD-TC-035611.step1.purchase.json, TD-TC-035611.step2.timeout-reversal.json<br>TC-035612 → TD-TC-035612.step1.purchase.json, TD-TC-035612.step2.timeout-reversal.json, TD-TC-035612.step3.timeout-reversal.json, TD-TC-035612.step4.timeout-reversal.json<br>TC-035613 → TD-TC-035613.step1.purchase.json, TD-TC-035613.step2.reversal.json, TD-TC-035613.step3.totals.json<br>TC-035614 → TD-TC-035614.step1.purchase.json, TD-TC-035614.step2.totals.json<br>TC-035615 → TD-TC-035615.json<br>TC-035616 → TD-TC-035616.json<br>TC-035617 → TD-TC-035617.json<br>TC-035618 → TD-TC-035618.json<br>TC-035619 → TD-TC-035619.json<br>TC-035620 → TD-TC-035620.json<br>TC-035622 → TD-TC-035622.json<br>TC-035623 → TD-TC-035623.json<br>TC-035624 → TD-TC-035624.json<br>TC-035625 → TD-TC-035625.json<br>TC-035626 → TD-TC-035626.json<br>TC-035627 → TD-TC-035627.json<br>TC-035628 → TD-TC-035628.json<br>TC-035629 → TD-TC-035629.json<br>TC-035630 → TD-TC-035630.json<br>TC-035631 → TD-TC-035631.json<br>TC-035632 → TD-TC-035632.json<br>TC-035633 → TD-TC-035633.json<br>TC-035634 → TD-TC-035634.json<br>TC-035639 → TD-TC-035639.json<br>TC-035640 → TD-TC-035640.json<br>TC-035641 → TD-TC-035641.json<br>TC-035642 → TD-TC-035642.json<br>TC-035643 → TD-TC-035643.json<br>TC-035644 → TD-TC-035644.step1.purchase.json, TD-TC-035644.step2.reversal.json<br>TC-035645 → TD-TC-035645.step1.purchase.json, TD-TC-035645.step2.timeout-reversal.json<br>TC-035648 → TD-TC-035648.step1.purchase.json, TD-TC-035648.step2.timeout-reversal.json<br>TC-035649 → TD-TC-035649.step1.purchase.json, TD-TC-035649.step2.timeout-reversal.json<br>TC-035650 → TD-TC-035650.step1.purchase.json, TD-TC-035650.step2.timeout-reversal.json, TD-TC-035650.step3.timeout-reversal.json, TD-TC-035650.step4.timeout-reversal.json<br>TC-035651 → TD-TC-035651.step1.purchase.json, TD-TC-035651.step2.reversal.json, TD-TC-035651.step3.totals.json<br>TC-035652 → TD-TC-035652.step1.purchase.json, TD-TC-035652.step2.totals.json<br>TC-035653 → TD-TC-035653.json<br>TC-035654 → TD-TC-035654.json<br>TC-035655 → TD-TC-035655.json<br>TC-035656 → TD-TC-035656.json<br>TC-035658 → TD-TC-035658.json<br>TC-035659 → TD-TC-035659.step1.purchase.json, TD-TC-035659.step2.reversal.json<br>TC-035660 → TD-TC-035660.json<br>TC-035662 → TD-TC-035662.json<br>TC-035663 → TD-TC-035663.json<br>TC-035664 → TD-TC-035664.json<br>TC-035665 → TD-TC-035665.json<br>TC-035667 → TD-TC-035667.json<br>TC-035668 → TD-TC-035668.json<br>TC-035669 → TD-TC-035669.json<br>TC-035670 → TD-TC-035670.json<br>TC-035675 → TD-TC-035675.json<br>TC-035677 → TD-TC-035677.json<br>TC-035678 → TD-TC-035678.json<br>TC-035679 → TD-TC-035679.step1.purchase.json, TD-TC-035679.step2.reversal.json<br>TC-035680 → TD-TC-035680.step1.purchase.json, TD-TC-035680.step2.timeout-reversal.json<br>TC-035683 → TD-TC-035683.step1.purchase.json, TD-TC-035683.step2.timeout-reversal.json<br>TC-035684 → TD-TC-035684.step1.purchase.json, TD-TC-035684.step2.timeout-reversal.json<br>TC-035685 → TD-TC-035685.step1.purchase.json, TD-TC-035685.step2.timeout-reversal.json, TD-TC-035685.step3.timeout-reversal.json, TD-TC-035685.step4.timeout-reversal.json<br>TC-035686 → TD-TC-035686.step1.purchase.json, TD-TC-035686.step2.reversal.json, TD-TC-035686.step3.totals.json<br>TC-035687 → TD-TC-035687.step1.purchase.json, TD-TC-035687.step2.totals.json<br>TC-035689 → TD-TC-035689.json<br>TC-035690 → TD-TC-035690.json<br>TC-035693 → TD-TC-035693.json<br>TC-035694 → TD-TC-035694.json<br>TC-035695 → TD-TC-035695.json<br>TC-035697 → TD-TC-035697.json<br>TC-035698 → TD-TC-035698.json<br>TC-035699 → TD-TC-035699.json<br>TC-035701 → TD-TC-035701.json<br>TC-035702 → TD-TC-035702.json<br>TC-035703 → TD-TC-035703.json<br>TC-035704 → TD-TC-035704.json<br>TC-035706 → TD-TC-035706.json<br>TC-035707 → TD-TC-035707.json<br>TC-035708 → TD-TC-035708.json<br>TC-035709 → TD-TC-035709.json<br>TC-035714 → TD-TC-035714.json<br>TC-035716 → TD-TC-035716.json<br>TC-035717 → TD-TC-035717.json<br>TC-035718 → TD-TC-035718.step1.purchase.json, TD-TC-035718.step2.reversal.json<br>TC-035719 → TD-TC-035719.step1.purchase.json, TD-TC-035719.step2.timeout-reversal.json<br>TC-035722 → TD-TC-035722.step1.purchase.json, TD-TC-035722.step2.timeout-reversal.json<br>TC-035723 → TD-TC-035723.step1.purchase.json, TD-TC-035723.step2.timeout-reversal.json<br>TC-035724 → TD-TC-035724.step1.purchase.json, TD-TC-035724.step2.timeout-reversal.json, TD-TC-035724.step3.timeout-reversal.json, TD-TC-035724.step4.timeout-reversal.json<br>TC-035725 → TD-TC-035725.step1.purchase.json, TD-TC-035725.step2.reversal.json, TD-TC-035725.step3.totals.json<br>TC-035726 → TD-TC-035726.step1.purchase.json, TD-TC-035726.step2.totals.json<br>TC-035728 → TD-TC-035728.json<br>TC-035729 → TD-TC-035729.json<br>TC-035732 → TD-TC-035732.json<br>TC-035734 → TD-TC-035734.json<br>TC-035735 → TD-TC-035735.json<br>TC-035736 → TD-TC-035736.json<br>TC-035737 → TD-TC-035737.json<br>TC-035739 → TD-TC-035739.json<br>TC-035740 → TD-TC-035740.json<br>TC-035741 → TD-TC-035741.json<br>TC-035742 → TD-TC-035742.json<br>TC-035747 → TD-TC-035747.json<br>TC-035749 → TD-TC-035749.json<br>TC-035750 → TD-TC-035750.json<br>TC-035751 → TD-TC-035751.step1.purchase.json, TD-TC-035751.step2.reversal.json<br>TC-035752 → TD-TC-035752.step1.purchase.json, TD-TC-035752.step2.timeout-reversal.json<br>TC-035755 → TD-TC-035755.step1.purchase.json, TD-TC-035755.step2.timeout-reversal.json<br>TC-035756 → TD-TC-035756.step1.purchase.json, TD-TC-035756.step2.timeout-reversal.json<br>TC-035757 → TD-TC-035757.step1.purchase.json, TD-TC-035757.step2.timeout-reversal.json, TD-TC-035757.step3.timeout-reversal.json, TD-TC-035757.step4.timeout-reversal.json<br>TC-035758 → TD-TC-035758.step1.purchase.json, TD-TC-035758.step2.reversal.json, TD-TC-035758.step3.totals.json<br>TC-035759 → TD-TC-035759.step1.purchase.json, TD-TC-035759.step2.totals.json<br>TC-035761 → TD-TC-035761.json<br>TC-035762 → TD-TC-035762.json<br>TC-035765 → TD-TC-035765.json<br>TC-035767 → TD-TC-035767.json<br>TC-035768 → TD-TC-035768.json<br>TC-035769 → TD-TC-035769.json<br>TC-035770 → TD-TC-035770.json<br>TC-035772 → TD-TC-035772.json<br>TC-035773 → TD-TC-035773.json<br>TC-035774 → TD-TC-035774.json<br>TC-035775 → TD-TC-035775.json<br>TC-035780 → TD-TC-035780.json<br>TC-035782 → TD-TC-035782.json<br>TC-035783 → TD-TC-035783.json<br>TC-035784 → TD-TC-035784.step1.purchase.json, TD-TC-035784.step2.reversal.json<br>TC-035785 → TD-TC-035785.step1.purchase.json, TD-TC-035785.step2.timeout-reversal.json<br>TC-035788 → TD-TC-035788.step1.purchase.json, TD-TC-035788.step2.timeout-reversal.json<br>TC-035789 → TD-TC-035789.step1.purchase.json, TD-TC-035789.step2.timeout-reversal.json<br>TC-035790 → TD-TC-035790.step1.purchase.json, TD-TC-035790.step2.timeout-reversal.json, TD-TC-035790.step3.timeout-reversal.json, TD-TC-035790.step4.timeout-reversal.json<br>TC-035791 → TD-TC-035791.step1.purchase.json, TD-TC-035791.step2.reversal.json, TD-TC-035791.step3.totals.json<br>TC-035792 → TD-TC-035792.step1.purchase.json, TD-TC-035792.step2.totals.json<br>TC-035794 → TD-TC-035794.json<br>TC-035795 → TD-TC-035795.json<br>TC-035798 → TD-TC-035798.json<br>TC-035800 → TD-TC-035800.json<br>TC-035801 → TD-TC-035801.json<br>TC-035802 → TD-TC-035802.json<br>TC-035803 → TD-TC-035803.json<br>TC-035805 → TD-TC-035805.json<br>TC-035806 → TD-TC-035806.json<br>TC-035807 → TD-TC-035807.json<br>TC-035808 → TD-TC-035808.json<br>TC-035813 → TD-TC-035813.json<br>TC-035814 → TD-TC-035814.json<br>TC-035815 → TD-TC-035815.json<br>TC-035816 → TD-TC-035816.step1.purchase.json, TD-TC-035816.step2.reversal.json<br>TC-035817 → TD-TC-035817.step1.purchase.json, TD-TC-035817.step2.timeout-reversal.json<br>TC-035820 → TD-TC-035820.step1.purchase.json, TD-TC-035820.step2.timeout-reversal.json<br>TC-035821 → TD-TC-035821.step1.purchase.json, TD-TC-035821.step2.timeout-reversal.json<br>TC-035822 → TD-TC-035822.step1.purchase.json, TD-TC-035822.step2.timeout-reversal.json, TD-TC-035822.step3.timeout-reversal.json, TD-TC-035822.step4.timeout-reversal.json<br>TC-035823 → TD-TC-035823.step1.purchase.json, TD-TC-035823.step2.reversal.json, TD-TC-035823.step3.totals.json<br>TC-035824 → TD-TC-035824.step1.purchase.json, TD-TC-035824.step2.totals.json<br>TC-035825 → TD-TC-035825.json<br>TC-035826 → TD-TC-035826.json<br>TC-035830 → TD-TC-035830.json<br>TC-035831 → TD-TC-035831.json<br>TC-035833 → TD-TC-035833.json<br>TC-035834 → TD-TC-035834.json<br>TC-035835 → TD-TC-035835.json<br>TC-035836 → TD-TC-035836.json<br>TC-035838 → TD-TC-035838.json<br>TC-035839 → TD-TC-035839.json<br>TC-035840 → TD-TC-035840.json<br>TC-035841 → TD-TC-035841.json<br>TC-035846 → TD-TC-035846.json<br>TC-035848 → TD-TC-035848.json<br>TC-035849 → TD-TC-035849.json<br>TC-035850 → TD-TC-035850.step1.purchase.json, TD-TC-035850.step2.reversal.json<br>TC-035851 → TD-TC-035851.step1.purchase.json, TD-TC-035851.step2.timeout-reversal.json<br>TC-035854 → TD-TC-035854.step1.purchase.json, TD-TC-035854.step2.timeout-reversal.json<br>TC-035855 → TD-TC-035855.step1.purchase.json, TD-TC-035855.step2.timeout-reversal.json<br>TC-035856 → TD-TC-035856.step1.purchase.json, TD-TC-035856.step2.timeout-reversal.json, TD-TC-035856.step3.timeout-reversal.json, TD-TC-035856.step4.timeout-reversal.json<br>TC-035857 → TD-TC-035857.step1.purchase.json, TD-TC-035857.step2.reversal.json, TD-TC-035857.step3.totals.json<br>TC-035858 → TD-TC-035858.step1.purchase.json, TD-TC-035858.step2.totals.json<br>TC-035860 → TD-TC-035860.json<br>TC-035861 → TD-TC-035861.json<br>TC-035864 → TD-TC-035864.json<br>TC-035867 → TD-TC-035867.step1.return.json, TD-TC-035867.step2.void-return.json<br>TC-035869 → TD-TC-035869.step1.return.json, TD-TC-035869.step2.void-return.json, TD-TC-035869.step3.totals.json<br>TC-035870 → TD-TC-035870.step1.return.json, TD-TC-035870.step2.totals.json<br>TC-035871 → TD-TC-035871.json<br>TC-035873 → TD-TC-035873.json<br>TC-035876 → TD-TC-035876.step1.return.json, TD-TC-035876.step2.void-return.json<br>TC-035878 → TD-TC-035878.step1.return.json, TD-TC-035878.step2.void-return.json, TD-TC-035878.step3.totals.json<br>TC-035879 → TD-TC-035879.step1.return.json, TD-TC-035879.step2.totals.json<br>TC-035880 → TD-TC-035880.json<br>TC-035882 → TD-TC-035882.step1.return.json, TD-TC-035882.step2.void-return.json<br>TC-035883 → TD-TC-035883.json<br>TC-035886 → TD-TC-035886.step1.return.json, TD-TC-035886.step2.void-return.json<br>TC-035888 → TD-TC-035888.step1.return.json, TD-TC-035888.step2.void-return.json, TD-TC-035888.step3.totals.json<br>TC-035889 → TD-TC-035889.step1.return.json, TD-TC-035889.step2.totals.json<br>TC-035891 → TD-TC-035891.json<br>TC-035894 → TD-TC-035894.step1.return.json, TD-TC-035894.step2.void-return.json<br>TC-035896 → TD-TC-035896.step1.return.json, TD-TC-035896.step2.void-return.json, TD-TC-035896.step3.totals.json<br>TC-035897 → TD-TC-035897.step1.return.json, TD-TC-035897.step2.totals.json<br>TC-035899 → TD-TC-035899.json<br>TC-035902 → TD-TC-035902.step1.return.json, TD-TC-035902.step2.void-return.json<br>TC-035904 → TD-TC-035904.step1.return.json, TD-TC-035904.step2.void-return.json, TD-TC-035904.step3.totals.json<br>TC-035905 → TD-TC-035905.step1.return.json, TD-TC-035905.step2.totals.json<br>TC-035907 → TD-TC-035907.json<br>TC-035910 → TD-TC-035910.step1.return.json, TD-TC-035910.step2.void-return.json<br>TC-035912 → TD-TC-035912.step1.return.json, TD-TC-035912.step2.void-return.json, TD-TC-035912.step3.totals.json<br>TC-035913 → TD-TC-035913.step1.return.json, TD-TC-035913.step2.totals.json<br>TC-035915 → TD-TC-035915.json<br>TC-035918 → TD-TC-035918.step1.return.json, TD-TC-035918.step2.void-return.json<br>TC-035920 → TD-TC-035920.step1.return.json, TD-TC-035920.step2.void-return.json, TD-TC-035920.step3.totals.json<br>TC-035921 → TD-TC-035921.step1.return.json, TD-TC-035921.step2.totals.json<br>TC-035923 → TD-TC-035923.json<br>TC-035926 → TD-TC-035926.step1.return.json, TD-TC-035926.step2.void-return.json<br>TC-035928 → TD-TC-035928.step1.return.json, TD-TC-035928.step2.void-return.json, TD-TC-035928.step3.totals.json<br>TC-035929 → TD-TC-035929.step1.return.json, TD-TC-035929.step2.totals.json<br>TC-035931 → TD-TC-035931.json<br>TC-035932 → TD-TC-035932.step1.balance-inquiry.json, TD-TC-035932.step2.totals.json<br>TC-035933 → TD-TC-035933.json<br>TC-035935 → TD-TC-035935.json<br>TC-035936 → TD-TC-035936.step1.balance-inquiry.json, TD-TC-035936.step2.totals.json<br>TC-035937 → TD-TC-035937.json<br>TC-035939 → TD-TC-035939.json<br>TC-035940 → TD-TC-035940.step1.balance-inquiry.json, TD-TC-035940.step2.totals.json<br>TC-035942 → TD-TC-035942.json<br>TC-035943 → TD-TC-035943.step1.balance-inquiry.json, TD-TC-035943.step2.totals.json<br>TC-035945 → TD-TC-035945.json<br>TC-035946 → TD-TC-035946.step1.balance-inquiry.json, TD-TC-035946.step2.totals.json<br>TC-035948 → TD-TC-035948.json<br>TC-035949 → TD-TC-035949.step1.balance-inquiry.json, TD-TC-035949.step2.totals.json<br>TC-035951 → TD-TC-035951.json<br>TC-035952 → TD-TC-035952.step1.balance-inquiry.json, TD-TC-035952.step2.totals.json<br>TC-035954 → TD-TC-035954.json<br>TC-035955 → TD-TC-035955.step1.balance-inquiry.json, TD-TC-035955.step2.totals.json<br>TC-035957 → TD-TC-035957.json<br>TC-035958 → TD-TC-035958.json<br>TC-035959 → TD-TC-035959.json<br>TC-035960 → TD-TC-035960.json<br>TC-035961 → TD-TC-035961.json<br>TC-035962 → TD-TC-035962.json<br>TC-035963 → TD-TC-035963.json<br>TC-035964 → TD-TC-035964.json<br>TC-035966 → TD-TC-035966.json<br>TC-035967 → TD-TC-035967.json<br>TC-035969 → TD-TC-035969.json<br>TC-035970 → TD-TC-035970.json<br>TC-035972 → TD-TC-035972.json<br>TC-035974 → TD-TC-035974.json<br>TC-035976 → TD-TC-035976.json<br>TC-035978 → TD-TC-035978.json<br>TC-035980 → TD-TC-035980.json<br>TC-035981 → TD-TC-035981.json<br>TC-035982 → TD-TC-035982.json<br>TC-035983 → TD-TC-035983.json<br>TC-035984 → TD-TC-035984.json<br>TC-035985 → TD-TC-035985.json<br>TC-035986 → TD-TC-035986.json<br>TC-035987 → TD-TC-035987.json<br>TC-035988 → TD-TC-035988.json<br>TC-035989 → TD-TC-035989.json<br>TC-035990 → TD-TC-035990.json<br>TC-035991 → TD-TC-035991.json<br>TC-035992 → TD-TC-035992.json<br>TC-035993 → TD-TC-035993.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-035586.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035587** (BR59_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-035587.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5564736961175524`**<br>• **Card Discretionary Block Data** = **`29062014797705322510`**<br>• **Encrypted PIN Block Data** = **`6AAFC703C0E26C48593F9B9B9221BC8E5BBD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`355871`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-035587.json line 10](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data/TD-TC-035587.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-035614 → TD-TC-035614.step1.purchase.json, TD-TC-035614.step2.totals.json<br>TC-035652 → TD-TC-035652.step1.purchase.json, TD-TC-035652.step2.totals.json<br>TC-035687 → TD-TC-035687.step1.purchase.json, TD-TC-035687.step2.totals.json<br>TC-035726 → TD-TC-035726.step1.purchase.json, TD-TC-035726.step2.totals.json<br>TC-035759 → TD-TC-035759.step1.purchase.json, TD-TC-035759.step2.totals.json<br>TC-035792 → TD-TC-035792.step1.purchase.json, TD-TC-035792.step2.totals.json<br>TC-035824 → TD-TC-035824.step1.purchase.json, TD-TC-035824.step2.totals.json<br>TC-035858 → TD-TC-035858.step1.purchase.json, TD-TC-035858.step2.totals.json<br>TC-035869 → TD-TC-035869.step1.return.json, TD-TC-035869.step2.void-return.json, TD-TC-035869.step3.totals.json<br>TC-035870 → TD-TC-035870.step1.return.json, TD-TC-035870.step2.totals.json<br>TC-035878 → TD-TC-035878.step1.return.json, TD-TC-035878.step2.void-return.json, TD-TC-035878.step3.totals.json<br>TC-035879 → TD-TC-035879.step1.return.json, TD-TC-035879.step2.totals.json<br>TC-035888 → TD-TC-035888.step1.return.json, TD-TC-035888.step2.void-return.json, TD-TC-035888.step3.totals.json<br>TC-035889 → TD-TC-035889.step1.return.json, TD-TC-035889.step2.totals.json<br>TC-035896 → TD-TC-035896.step1.return.json, TD-TC-035896.step2.void-return.json, TD-TC-035896.step3.totals.json<br>TC-035897 → TD-TC-035897.step1.return.json, TD-TC-035897.step2.totals.json<br>TC-035904 → TD-TC-035904.step1.return.json, TD-TC-035904.step2.void-return.json, TD-TC-035904.step3.totals.json<br>TC-035905 → TD-TC-035905.step1.return.json, TD-TC-035905.step2.totals.json<br>TC-035912 → TD-TC-035912.step1.return.json, TD-TC-035912.step2.void-return.json, TD-TC-035912.step3.totals.json<br>TC-035913 → TD-TC-035913.step1.return.json, TD-TC-035913.step2.totals.json<br>TC-035920 → TD-TC-035920.step1.return.json, TD-TC-035920.step2.void-return.json, TD-TC-035920.step3.totals.json<br>TC-035921 → TD-TC-035921.step1.return.json, TD-TC-035921.step2.totals.json<br>TC-035928 → TD-TC-035928.step1.return.json, TD-TC-035928.step2.void-return.json, TD-TC-035928.step3.totals.json<br>TC-035929 → TD-TC-035929.step1.return.json, TD-TC-035929.step2.totals.json<br>TC-035932 → TD-TC-035932.step1.balance-inquiry.json, TD-TC-035932.step2.totals.json<br>TC-035936 → TD-TC-035936.step1.balance-inquiry.json, TD-TC-035936.step2.totals.json<br>TC-035940 → TD-TC-035940.step1.balance-inquiry.json, TD-TC-035940.step2.totals.json<br>TC-035943 → TD-TC-035943.step1.balance-inquiry.json, TD-TC-035943.step2.totals.json<br>TC-035946 → TD-TC-035946.step1.balance-inquiry.json, TD-TC-035946.step2.totals.json<br>TC-035949 → TD-TC-035949.step1.balance-inquiry.json, TD-TC-035949.step2.totals.json<br>TC-035952 → TD-TC-035952.step1.balance-inquiry.json, TD-TC-035952.step2.totals.json<br>TC-035955 → TD-TC-035955.step1.balance-inquiry.json, TD-TC-035955.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035614** (BR59_TS1_TC32)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-035614.step1.purchase.json`, `TD-TC-035614.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035614.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560869429790875`**<br>• **Card Discretionary Block Data** = **`30032013042390907110`**<br>• **Encrypted PIN Block Data** = **`235CF24FD986ED387D7C93FB94E9BE6C70EA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`356141`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035614.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`B58I7NOA`**<br>• **Software Version** = **`1XNQ9WBE`**<br>• **Firmware Version** = **`BSBT334F`**<br>• **Sequence Number** = **`356142`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-035614.step2.totals.json line 20](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data/TD-TC-035614.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-035798 → TD-TC-035798.json<br>TC-035800 → TD-TC-035800.json<br>TC-035801 → TD-TC-035801.json<br>TC-035802 → TD-TC-035802.json<br>TC-035803 → TD-TC-035803.json<br>TC-035805 → TD-TC-035805.json<br>TC-035806 → TD-TC-035806.json<br>TC-035807 → TD-TC-035807.json<br>TC-035808 → TD-TC-035808.json<br>TC-035813 → TD-TC-035813.json<br>TC-035814 → TD-TC-035814.json<br>TC-035815 → TD-TC-035815.json<br>TC-035816 → TD-TC-035816.step1.purchase.json, TD-TC-035816.step2.reversal.json<br>TC-035817 → TD-TC-035817.step1.purchase.json, TD-TC-035817.step2.timeout-reversal.json<br>TC-035820 → TD-TC-035820.step1.purchase.json, TD-TC-035820.step2.timeout-reversal.json<br>TC-035821 → TD-TC-035821.step1.purchase.json, TD-TC-035821.step2.timeout-reversal.json<br>TC-035822 → TD-TC-035822.step1.purchase.json, TD-TC-035822.step2.timeout-reversal.json, TD-TC-035822.step3.timeout-reversal.json, TD-TC-035822.step4.timeout-reversal.json<br>TC-035823 → TD-TC-035823.step1.purchase.json, TD-TC-035823.step2.reversal.json, TD-TC-035823.step3.totals.json<br>TC-035824 → TD-TC-035824.step1.purchase.json, TD-TC-035824.step2.totals.json<br>TC-035825 → TD-TC-035825.json<br>TC-035826 → TD-TC-035826.json<br>TC-035830 → TD-TC-035830.json<br>TC-035915 → TD-TC-035915.json<br>TC-035918 → TD-TC-035918.step1.return.json, TD-TC-035918.step2.void-return.json<br>TC-035920 → TD-TC-035920.step1.return.json, TD-TC-035920.step2.void-return.json, TD-TC-035920.step3.totals.json<br>TC-035921 → TD-TC-035921.step1.return.json, TD-TC-035921.step2.totals.json<br>TC-035951 → TD-TC-035951.json<br>TC-035952 → TD-TC-035952.step1.balance-inquiry.json, TD-TC-035952.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035798** (BR59_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035798.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568219500965883`**<br>• **Card Discretionary Block Data** = **`0829`**<br>• **Encrypted PIN Block Data** = **`4A50D84B613FA5F01B472CA03EC6D94131D8`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`357981`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-035798.json line 27](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data/TD-TC-035798.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-035697 → TD-TC-035697.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035697** (BR59_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-035697.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `073`<br>• **Account Number** = **`5533162159696551`**<br>• **Card Discretionary Block Data** = **`2703`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`356971`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-035697.json line 23](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_data/TD-TC-035697.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-035995 → TD-TC-035995.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-035696.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035995** (BR59_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-035995.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532960358488618`**<br>• **Card Discretionary Block Data** = **`29112011313386684510`**<br>• **Encrypted PIN Block Data** = **`FD1C2E224E956D6A7CCE947DC2E372A7644F`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`359951`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 357](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl#L357>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**149 TCs** (Main)<br>TC-035606 → TD-TC-035606.step1.purchase.json, TD-TC-035606.step2.reversal.json<br>TC-035607 → TD-TC-035607.step1.purchase.json, TD-TC-035607.step2.timeout-reversal.json<br>TC-035608 → TD-TC-035608.step1.purchase.json, TD-TC-035608.step2.timeout-reversal.json, TD-TC-035608.step3.timeout-reversal.json<br>TC-035610 → TD-TC-035610.step1.purchase.json, TD-TC-035610.step2.timeout-reversal.json<br>TC-035611 → TD-TC-035611.step1.purchase.json, TD-TC-035611.step2.timeout-reversal.json<br>TC-035612 → TD-TC-035612.step1.purchase.json, TD-TC-035612.step2.timeout-reversal.json, TD-TC-035612.step3.timeout-reversal.json, TD-TC-035612.step4.timeout-reversal.json<br>TC-035613 → TD-TC-035613.step1.purchase.json, TD-TC-035613.step2.reversal.json, TD-TC-035613.step3.totals.json<br>TC-035644 → TD-TC-035644.step1.purchase.json, TD-TC-035644.step2.reversal.json<br>TC-035645 → TD-TC-035645.step1.purchase.json, TD-TC-035645.step2.timeout-reversal.json<br>TC-035646 → TD-TC-035646.step1.purchase.json, TD-TC-035646.step2.timeout-reversal.json, TD-TC-035646.step3.timeout-reversal.json<br>TC-035648 → TD-TC-035648.step1.purchase.json, TD-TC-035648.step2.timeout-reversal.json<br>TC-035649 → TD-TC-035649.step1.purchase.json, TD-TC-035649.step2.timeout-reversal.json<br>TC-035650 → TD-TC-035650.step1.purchase.json, TD-TC-035650.step2.timeout-reversal.json, TD-TC-035650.step3.timeout-reversal.json, TD-TC-035650.step4.timeout-reversal.json<br>TC-035651 → TD-TC-035651.step1.purchase.json, TD-TC-035651.step2.reversal.json, TD-TC-035651.step3.totals.json<br>TC-035659 → TD-TC-035659.step1.purchase.json, TD-TC-035659.step2.reversal.json<br>TC-035679 → TD-TC-035679.step1.purchase.json, TD-TC-035679.step2.reversal.json<br>TC-035680 → TD-TC-035680.step1.purchase.json, TD-TC-035680.step2.timeout-reversal.json<br>TC-035681 → TD-TC-035681.step1.purchase.json, TD-TC-035681.step2.timeout-reversal.json, TD-TC-035681.step3.timeout-reversal.json<br>TC-035683 → TD-TC-035683.step1.purchase.json, TD-TC-035683.step2.timeout-reversal.json<br>TC-035684 → TD-TC-035684.step1.purchase.json, TD-TC-035684.step2.timeout-reversal.json<br>TC-035685 → TD-TC-035685.step1.purchase.json, TD-TC-035685.step2.timeout-reversal.json, TD-TC-035685.step3.timeout-reversal.json, TD-TC-035685.step4.timeout-reversal.json<br>TC-035686 → TD-TC-035686.step1.purchase.json, TD-TC-035686.step2.reversal.json, TD-TC-035686.step3.totals.json<br>TC-035698 → TD-TC-035698.json<br>TC-035718 → TD-TC-035718.step1.purchase.json, TD-TC-035718.step2.reversal.json<br>TC-035719 → TD-TC-035719.step1.purchase.json, TD-TC-035719.step2.timeout-reversal.json<br>TC-035720 → TD-TC-035720.step1.purchase.json, TD-TC-035720.step2.timeout-reversal.json, TD-TC-035720.step3.timeout-reversal.json<br>TC-035722 → TD-TC-035722.step1.purchase.json, TD-TC-035722.step2.timeout-reversal.json<br>TC-035723 → TD-TC-035723.step1.purchase.json, TD-TC-035723.step2.timeout-reversal.json<br>TC-035724 → TD-TC-035724.step1.purchase.json, TD-TC-035724.step2.timeout-reversal.json, TD-TC-035724.step3.timeout-reversal.json, TD-TC-035724.step4.timeout-reversal.json<br>TC-035725 → TD-TC-035725.step1.purchase.json, TD-TC-035725.step2.reversal.json, TD-TC-035725.step3.totals.json<br>TC-035751 → TD-TC-035751.step1.purchase.json, TD-TC-035751.step2.reversal.json<br>TC-035752 → TD-TC-035752.step1.purchase.json, TD-TC-035752.step2.timeout-reversal.json<br>TC-035753 → TD-TC-035753.step1.purchase.json, TD-TC-035753.step2.timeout-reversal.json, TD-TC-035753.step3.timeout-reversal.json<br>TC-035755 → TD-TC-035755.step1.purchase.json, TD-TC-035755.step2.timeout-reversal.json<br>TC-035756 → TD-TC-035756.step1.purchase.json, TD-TC-035756.step2.timeout-reversal.json<br>TC-035757 → TD-TC-035757.step1.purchase.json, TD-TC-035757.step2.timeout-reversal.json, TD-TC-035757.step3.timeout-reversal.json, TD-TC-035757.step4.timeout-reversal.json<br>TC-035758 → TD-TC-035758.step1.purchase.json, TD-TC-035758.step2.reversal.json, TD-TC-035758.step3.totals.json<br>TC-035784 → TD-TC-035784.step1.purchase.json, TD-TC-035784.step2.reversal.json<br>TC-035785 → TD-TC-035785.step1.purchase.json, TD-TC-035785.step2.timeout-reversal.json<br>TC-035786 → TD-TC-035786.step1.purchase.json, TD-TC-035786.step2.timeout-reversal.json, TD-TC-035786.step3.timeout-reversal.json<br>TC-035788 → TD-TC-035788.step1.purchase.json, TD-TC-035788.step2.timeout-reversal.json<br>TC-035789 → TD-TC-035789.step1.purchase.json, TD-TC-035789.step2.timeout-reversal.json<br>TC-035790 → TD-TC-035790.step1.purchase.json, TD-TC-035790.step2.timeout-reversal.json, TD-TC-035790.step3.timeout-reversal.json, TD-TC-035790.step4.timeout-reversal.json<br>TC-035791 → TD-TC-035791.step1.purchase.json, TD-TC-035791.step2.reversal.json, TD-TC-035791.step3.totals.json<br>TC-035816 → TD-TC-035816.step1.purchase.json, TD-TC-035816.step2.reversal.json<br>TC-035817 → TD-TC-035817.step1.purchase.json, TD-TC-035817.step2.timeout-reversal.json<br>TC-035818 → TD-TC-035818.step1.purchase.json, TD-TC-035818.step2.timeout-reversal.json, TD-TC-035818.step3.timeout-reversal.json<br>TC-035820 → TD-TC-035820.step1.purchase.json, TD-TC-035820.step2.timeout-reversal.json<br>TC-035821 → TD-TC-035821.step1.purchase.json, TD-TC-035821.step2.timeout-reversal.json<br>TC-035822 → TD-TC-035822.step1.purchase.json, TD-TC-035822.step2.timeout-reversal.json, TD-TC-035822.step3.timeout-reversal.json, TD-TC-035822.step4.timeout-reversal.json<br>TC-035823 → TD-TC-035823.step1.purchase.json, TD-TC-035823.step2.reversal.json, TD-TC-035823.step3.totals.json<br>TC-035850 → TD-TC-035850.step1.purchase.json, TD-TC-035850.step2.reversal.json<br>TC-035851 → TD-TC-035851.step1.purchase.json, TD-TC-035851.step2.timeout-reversal.json<br>TC-035852 → TD-TC-035852.step1.purchase.json, TD-TC-035852.step2.timeout-reversal.json, TD-TC-035852.step3.timeout-reversal.json<br>TC-035854 → TD-TC-035854.step1.purchase.json, TD-TC-035854.step2.timeout-reversal.json<br>TC-035855 → TD-TC-035855.step1.purchase.json, TD-TC-035855.step2.timeout-reversal.json<br>TC-035856 → TD-TC-035856.step1.purchase.json, TD-TC-035856.step2.timeout-reversal.json, TD-TC-035856.step3.timeout-reversal.json, TD-TC-035856.step4.timeout-reversal.json<br>TC-035857 → TD-TC-035857.step1.purchase.json, TD-TC-035857.step2.reversal.json, TD-TC-035857.step3.totals.json<br>TC-035864 → TD-TC-035864.json<br>TC-035865 → TD-TC-035865.step1.return.json, TD-TC-035865.step2.void-return.json<br>TC-035866 → TD-TC-035866.step1.return.json, TD-TC-035866.step2.void-return.json<br>TC-035867 → TD-TC-035867.step1.return.json, TD-TC-035867.step2.void-return.json<br>TC-035868 → TD-TC-035868.step1.return.json, TD-TC-035868.step2.void-return.json, TD-TC-035868.step3.void-return.json<br>TC-035869 → TD-TC-035869.step1.return.json, TD-TC-035869.step2.void-return.json, TD-TC-035869.step3.totals.json<br>TC-035870 → TD-TC-035870.step1.return.json, TD-TC-035870.step2.totals.json<br>TC-035871 → TD-TC-035871.json<br>TC-035873 → TD-TC-035873.json<br>TC-035874 → TD-TC-035874.step1.return.json, TD-TC-035874.step2.void-return.json<br>TC-035875 → TD-TC-035875.step1.return.json, TD-TC-035875.step2.void-return.json<br>TC-035876 → TD-TC-035876.step1.return.json, TD-TC-035876.step2.void-return.json<br>TC-035877 → TD-TC-035877.step1.return.json, TD-TC-035877.step2.void-return.json, TD-TC-035877.step3.void-return.json<br>TC-035878 → TD-TC-035878.step1.return.json, TD-TC-035878.step2.void-return.json, TD-TC-035878.step3.totals.json<br>TC-035879 → TD-TC-035879.step1.return.json, TD-TC-035879.step2.totals.json<br>TC-035880 → TD-TC-035880.json<br>TC-035882 → TD-TC-035882.step1.return.json, TD-TC-035882.step2.void-return.json<br>TC-035883 → TD-TC-035883.json<br>TC-035884 → TD-TC-035884.step1.return.json, TD-TC-035884.step2.void-return.json<br>TC-035885 → TD-TC-035885.step1.return.json, TD-TC-035885.step2.void-return.json<br>TC-035886 → TD-TC-035886.step1.return.json, TD-TC-035886.step2.void-return.json<br>TC-035887 → TD-TC-035887.step1.return.json, TD-TC-035887.step2.void-return.json, TD-TC-035887.step3.void-return.json<br>TC-035888 → TD-TC-035888.step1.return.json, TD-TC-035888.step2.void-return.json, TD-TC-035888.step3.totals.json<br>TC-035889 → TD-TC-035889.step1.return.json, TD-TC-035889.step2.totals.json<br>TC-035891 → TD-TC-035891.json<br>TC-035892 → TD-TC-035892.step1.return.json, TD-TC-035892.step2.void-return.json<br>TC-035893 → TD-TC-035893.step1.return.json, TD-TC-035893.step2.void-return.json<br>TC-035894 → TD-TC-035894.step1.return.json, TD-TC-035894.step2.void-return.json<br>TC-035895 → TD-TC-035895.step1.return.json, TD-TC-035895.step2.void-return.json, TD-TC-035895.step3.void-return.json<br>TC-035896 → TD-TC-035896.step1.return.json, TD-TC-035896.step2.void-return.json, TD-TC-035896.step3.totals.json<br>TC-035897 → TD-TC-035897.step1.return.json, TD-TC-035897.step2.totals.json<br>TC-035899 → TD-TC-035899.json<br>TC-035900 → TD-TC-035900.step1.return.json, TD-TC-035900.step2.void-return.json<br>TC-035901 → TD-TC-035901.step1.return.json, TD-TC-035901.step2.void-return.json<br>TC-035902 → TD-TC-035902.step1.return.json, TD-TC-035902.step2.void-return.json<br>TC-035903 → TD-TC-035903.step1.return.json, TD-TC-035903.step2.void-return.json, TD-TC-035903.step3.void-return.json<br>TC-035904 → TD-TC-035904.step1.return.json, TD-TC-035904.step2.void-return.json, TD-TC-035904.step3.totals.json<br>TC-035905 → TD-TC-035905.step1.return.json, TD-TC-035905.step2.totals.json<br>TC-035907 → TD-TC-035907.json<br>TC-035908 → TD-TC-035908.step1.return.json, TD-TC-035908.step2.void-return.json<br>TC-035909 → TD-TC-035909.step1.return.json, TD-TC-035909.step2.void-return.json<br>TC-035910 → TD-TC-035910.step1.return.json, TD-TC-035910.step2.void-return.json<br>TC-035911 → TD-TC-035911.step1.return.json, TD-TC-035911.step2.void-return.json, TD-TC-035911.step3.void-return.json<br>TC-035912 → TD-TC-035912.step1.return.json, TD-TC-035912.step2.void-return.json, TD-TC-035912.step3.totals.json<br>TC-035913 → TD-TC-035913.step1.return.json, TD-TC-035913.step2.totals.json<br>TC-035915 → TD-TC-035915.json<br>TC-035916 → TD-TC-035916.step1.return.json, TD-TC-035916.step2.void-return.json<br>TC-035917 → TD-TC-035917.step1.return.json, TD-TC-035917.step2.void-return.json<br>TC-035918 → TD-TC-035918.step1.return.json, TD-TC-035918.step2.void-return.json<br>TC-035919 → TD-TC-035919.step1.return.json, TD-TC-035919.step2.void-return.json, TD-TC-035919.step3.void-return.json<br>TC-035920 → TD-TC-035920.step1.return.json, TD-TC-035920.step2.void-return.json, TD-TC-035920.step3.totals.json<br>TC-035921 → TD-TC-035921.step1.return.json, TD-TC-035921.step2.totals.json<br>TC-035923 → TD-TC-035923.json<br>TC-035924 → TD-TC-035924.step1.return.json, TD-TC-035924.step2.void-return.json<br>TC-035925 → TD-TC-035925.step1.return.json, TD-TC-035925.step2.void-return.json<br>TC-035926 → TD-TC-035926.step1.return.json, TD-TC-035926.step2.void-return.json<br>TC-035927 → TD-TC-035927.step1.return.json, TD-TC-035927.step2.void-return.json, TD-TC-035927.step3.void-return.json<br>TC-035928 → TD-TC-035928.step1.return.json, TD-TC-035928.step2.void-return.json, TD-TC-035928.step3.totals.json<br>TC-035929 → TD-TC-035929.step1.return.json, TD-TC-035929.step2.totals.json<br>TC-035931 → TD-TC-035931.json<br>TC-035932 → TD-TC-035932.step1.balance-inquiry.json, TD-TC-035932.step2.totals.json<br>TC-035933 → TD-TC-035933.json<br>TC-035935 → TD-TC-035935.json<br>TC-035936 → TD-TC-035936.step1.balance-inquiry.json, TD-TC-035936.step2.totals.json<br>TC-035937 → TD-TC-035937.json<br>TC-035939 → TD-TC-035939.json<br>TC-035940 → TD-TC-035940.step1.balance-inquiry.json, TD-TC-035940.step2.totals.json<br>TC-035942 → TD-TC-035942.json<br>TC-035943 → TD-TC-035943.step1.balance-inquiry.json, TD-TC-035943.step2.totals.json<br>TC-035945 → TD-TC-035945.json<br>TC-035946 → TD-TC-035946.step1.balance-inquiry.json, TD-TC-035946.step2.totals.json<br>TC-035948 → TD-TC-035948.json<br>TC-035949 → TD-TC-035949.step1.balance-inquiry.json, TD-TC-035949.step2.totals.json<br>TC-035951 → TD-TC-035951.json<br>TC-035952 → TD-TC-035952.step1.balance-inquiry.json, TD-TC-035952.step2.totals.json<br>TC-035954 → TD-TC-035954.json<br>TC-035955 → TD-TC-035955.step1.balance-inquiry.json, TD-TC-035955.step2.totals.json<br>TC-035965 → TD-TC-035965.step1.purchase.json, TD-TC-035965.step2.reversal.json, TD-TC-035965.step3.reversal.json<br>TC-035968 → TD-TC-035968.step1.purchase.json, TD-TC-035968.step2.reversal.json, TD-TC-035968.step3.reversal.json<br>TC-035971 → TD-TC-035971.step1.purchase.json, TD-TC-035971.step2.reversal.json, TD-TC-035971.step3.reversal.json<br>TC-035973 → TD-TC-035973.step1.purchase.json, TD-TC-035973.step2.reversal.json, TD-TC-035973.step3.reversal.json<br>TC-035975 → TD-TC-035975.step1.purchase.json, TD-TC-035975.step2.reversal.json, TD-TC-035975.step3.reversal.json<br>TC-035977 → TD-TC-035977.step1.purchase.json, TD-TC-035977.step2.reversal.json, TD-TC-035977.step3.reversal.json<br>TC-035979 → TD-TC-035979.step1.purchase.json, TD-TC-035979.step2.reversal.json, TD-TC-035979.step3.reversal.json<br>TC-035980 → TD-TC-035980.json<br>TC-035981 → TD-TC-035981.json<br>TC-035982 → TD-TC-035982.json<br>TC-035983 → TD-TC-035983.json<br>TC-035984 → TD-TC-035984.json<br>TC-035985 → TD-TC-035985.json<br>TC-035986 → TD-TC-035986.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-035697.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035606** (BR59_TS1_TC24)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-035606.step1.purchase.json`, `TD-TC-035606.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-035606.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568538493358818`**<br>• **Card Discretionary Block Data** = **`32092012927808112810`**<br>• **Encrypted PIN Block Data** = **`449DEEF3738A3F5D7D3FB77E7EE35B4929E7`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`356061`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-035606.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5568538493358818`**<br>• **Card Discretionary Block Data** = **`3209`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`356061`**<br>• **Approval Number** = **`9RQX4U`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**33 TCs** (Main)<br>TC-035587 → TD-TC-035587.json<br>TC-035593 → TD-TC-035593.json<br>TC-035594 → TD-TC-035594.json<br>TC-035602 → TD-TC-035602.json<br>TC-035624 → TD-TC-035624.json<br>TC-035630 → TD-TC-035630.json<br>TC-035631 → TD-TC-035631.json<br>TC-035639 → TD-TC-035639.json<br>TC-035660 → TD-TC-035660.json<br>TC-035667 → TD-TC-035667.json<br>TC-035675 → TD-TC-035675.json<br>TC-035699 → TD-TC-035699.json<br>TC-035706 → TD-TC-035706.json<br>TC-035714 → TD-TC-035714.json<br>TC-035732 → TD-TC-035732.json<br>TC-035739 → TD-TC-035739.json<br>TC-035747 → TD-TC-035747.json<br>TC-035765 → TD-TC-035765.json<br>TC-035772 → TD-TC-035772.json<br>TC-035780 → TD-TC-035780.json<br>TC-035798 → TD-TC-035798.json<br>TC-035805 → TD-TC-035805.json<br>TC-035813 → TD-TC-035813.json<br>TC-035831 → TD-TC-035831.json<br>TC-035838 → TD-TC-035838.json<br>TC-035846 → TD-TC-035846.json<br>TC-035994 → TD-TC-035994.json<br>TC-035996 → TD-TC-035996.json<br>TC-035997 → TD-TC-035997.json<br>TC-035998 → TD-TC-035998.json<br>TC-035999 → TD-TC-035999.json<br>TC-036000 → TD-TC-036000.json<br>TC-036003 → TD-TC-036003.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035587** (BR59_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-035587.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564736961175524`**<br>• **Card Discretionary Block Data** = **`29062014797705322510`**<br>• **Encrypted PIN Block Data** = **`6AAFC703C0E26C48593F9B9B9221BC8E5BBD`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`355871`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-036005 → TD-TC-036005.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036005** (BR59_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-036005.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5568190062386018`**<br>• **Card Discretionary Block Data** = **`31092010845514066610`**<br>• **Encrypted PIN Block Data** = **`AEBF6109DE538F52238F1EBBEED35E397CE4`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`360051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 365](<../../../../30_11_11_full_run/transactive_ebt_texas_ebt/test_cases/test_cases.jsonl#L365>)) → `test_objective`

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

**Rule check of Response Additional Information → Table 034.**<br><br>Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 034 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 034 per ADDINFO-RULE-046<br><br>**Recorded review:** `c355b580`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): rule ADDINFO-RULE-046 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 034 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 034 per ADDINFO-RULE-046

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

**Rule check of Response Additional Information → Table 038.**<br><br>Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 038 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 038 per ADDINFO-RULE-051<br><br>**Recorded review:** `40b2d934`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): rule ADDINFO-RULE-051 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 038 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 038 per ADDINFO-RULE-051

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

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 039 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 039 per ADDINFO-RULE-058<br><br>**Recorded review:** `dab8b847`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): rule ADDINFO-RULE-058 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 039 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 039 per ADDINFO-RULE-058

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

**Rule check of Response Additional Information → Table 044.**<br><br>Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 044 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 044 per ADDINFO-RULE-060<br><br>**Recorded review:** `2103d08d`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): rule ADDINFO-RULE-060 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 044 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 044 per ADDINFO-RULE-060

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

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 045 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 045 per ADDINFO-RULE-061<br><br>**Recorded review:** `3a6b40a1`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): rule ADDINFO-RULE-061 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 045 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 045 per ADDINFO-RULE-061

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

**Rule check of Response Additional Information → Table 046.**<br><br>Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 046 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 046 per ADDINFO-RULE-062<br><br>**Recorded review:** `e1b9b0ea`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): rule ADDINFO-RULE-062 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 046 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 046 per ADDINFO-RULE-062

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

**Rule check of Response Additional Information → Table 047.**<br><br>Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 047 returned in the response (Appendix K), which a request cannot certify.<br><br>**Action:** Table 047 per ADDINFO-RULE-063<br><br>**Recorded review:** `3a8d03b3`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Example scenario (no single test case):** run-level rule check<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049: T049 L=004 D=021C` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): rule ADDINFO-RULE-063 read; opened TD of TC-035798, TC-035800, TC-035801: requests send Table 049 only with sub-table 02 (T049 L=004 D=021C). The rule is about Table 047 returned in the response (Appendix K), which a request cannot certify. ⚠️<br><br>**Step 4: Action.** Table 047 per ADDINFO-RULE-063

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-035697`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC record of TC-035697 (Cancellation, support to confirm): response_code INFER, value null, acceptable_values 0/2 and an open SME question on EBT support - several codes without stated host setup (precedent C-04).<br><br>**Action:** one stated response code<br><br>**Recorded review:** `87d1d53f`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035697** (BR59_TS3_TC33)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-035697.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC record of TC-035697 (Cancellation, support to confirm): response_code INFER, value null, acceptable_values 0/2 and an open SME question on EBT support - several codes without stated host setup (precedent C-04). ⚠️<br><br>**Step 4: Action.** one stated response code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-035798`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-035798.json: COF purchase (Table 005 = 101) sends expiry 0829; ATL105 does not state the expiry format for stored credentials (precedent S-xx).<br><br>**Action:** format to confirm<br><br>**Recorded review:** `7bf5ba0a`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035798** (BR59_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035798.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0829` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-035798.json: COF purchase (Table 005 = 101) sends expiry 0829; ATL105 does not state the expiry format for stored credentials (precedent S-xx). ⚠️<br><br>**Step 4: Action.** format to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-035870`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TD-TC-035870 steps 1-2: Merchandise Return 1500 then totals (EF count 00001, amount 00000000); the net is negative per CODE-RULE-052 but ATL105 defines no sign for totals amounts.<br><br>**Action:** negative net - sign undefined<br><br>**Recorded review:** `1fd8e5c7`; **NEEDS_SME**; confidence `low`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035870** (BR59_TS9_TC7)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-035870.step1.return.json`, `TD-TC-035870.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → EF bucket`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TD-TC-035870 steps 1-2: Merchandise Return 1500 then totals (EF count 00001, amount 00000000); the net is negative per CODE-RULE-052 but ATL105 defines no sign for totals amounts. ⚠️<br><br>**Step 4: Action.** negative net - sign undefined

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**25 TCs** (Main)<br>TC-035601 → TD-TC-035601.step1.purchase.json, TD-TC-035601.step2.timeout-reversal.json<br>TC-035636 → TD-TC-035636.step1.purchase.json, TD-TC-035636.step2.reversal.json<br>TC-035638 → TD-TC-035638.step1.purchase.json, TD-TC-035638.step2.timeout-reversal.json<br>TC-035672 → TD-TC-035672.step1.purchase.json, TD-TC-035672.step2.reversal.json<br>TC-035674 → TD-TC-035674.step1.purchase.json, TD-TC-035674.step2.timeout-reversal.json<br>TC-035711 → TD-TC-035711.step1.purchase.json, TD-TC-035711.step2.reversal.json<br>TC-035713 → TD-TC-035713.step1.purchase.json, TD-TC-035713.step2.timeout-reversal.json<br>TC-035744 → TD-TC-035744.step1.purchase.json, TD-TC-035744.step2.reversal.json<br>TC-035746 → TD-TC-035746.step1.purchase.json, TD-TC-035746.step2.timeout-reversal.json<br>TC-035777 → TD-TC-035777.step1.purchase.json, TD-TC-035777.step2.reversal.json<br>TC-035779 → TD-TC-035779.step1.purchase.json, TD-TC-035779.step2.timeout-reversal.json<br>TC-035810 → TD-TC-035810.step1.purchase.json, TD-TC-035810.step2.reversal.json<br>TC-035812 → TD-TC-035812.step1.purchase.json, TD-TC-035812.step2.timeout-reversal.json<br>TC-035843 → TD-TC-035843.step1.purchase.json, TD-TC-035843.step2.reversal.json<br>TC-035845 → TD-TC-035845.step1.purchase.json, TD-TC-035845.step2.timeout-reversal.json<br>TC-035866 → TD-TC-035866.step1.return.json, TD-TC-035866.step2.void-return.json<br>TC-035875 → TD-TC-035875.step1.return.json, TD-TC-035875.step2.void-return.json<br>TC-035885 → TD-TC-035885.step1.return.json, TD-TC-035885.step2.void-return.json<br>TC-035893 → TD-TC-035893.step1.return.json, TD-TC-035893.step2.void-return.json<br>TC-035901 → TD-TC-035901.step1.return.json, TD-TC-035901.step2.void-return.json<br>TC-035909 → TD-TC-035909.step1.return.json, TD-TC-035909.step2.void-return.json<br>TC-035917 → TD-TC-035917.step1.return.json, TD-TC-035917.step2.void-return.json<br>TC-035925 → TD-TC-035925.step1.return.json, TD-TC-035925.step2.void-return.json<br>TC-035997 → TD-TC-035997.json<br>TC-036004 → TD-TC-036004.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035601** (BR59_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-035601.step1.purchase.json`, `TD-TC-035601.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-035601.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-035598`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-035598 step1/2 and 'code E-2b 073' (compendium p.274 '073 EBT food stamps EBT'): card type 073 is the EBT card type for this Transactive EBT run; the validator's 020 Credit expectation is wrong, so the Prompt Code is not a second broken rule.<br><br>**Conclusion:** 0073 (EBT food stamps)<br><br>**Recorded review:** `6fdac703`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035598** (BR59_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-035598.step1.purchase.json`, `TD-TC-035598.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-035598 step1/2 and 'code E-2b 073' (compendium p.274 '073 EBT food stamps EBT'): card type 073 is the EBT card type for this Transactive EBT run; the validator's 020 Credit expectation is wrong, so the Prompt Code is not a second broken rule.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** 0073 (EBT food stamps)

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-035696`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-035696 (Transaction Type C, card 073). The validator cites the credit list (10.1.2); ATL105 2026-3 PDF p.112 EBT supported list (Food Stamp / Cash Benefit purchase, reversal (void), return, balance inquiry, voucher, TOR ...) has no Mail/Phone Reversal, so the premise has an ATL105 basis.<br><br>**Conclusion:** premise grounded in EBT supported list<br><br>**Recorded review:** `592f4245`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035696** (BR59_TS3_TC32)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Transactive EBT (Texas) EBT card (transaction not supported) → declined<br>**File:** `TD-TC-035696.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal not supported for this card` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-035696 (Transaction Type C, card 073). The validator cites the credit list (10.1.2); ATL105 2026-3 PDF p.112 EBT supported list (Food Stamp / Cash Benefit purchase, reversal (void), return, balance inquiry, voucher, TOR ...) has no Mail/Phone Reversal, so the premise has an ATL105 basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise grounded in EBT supported list

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-035586`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-035586.json and 'code E-2b 073' (compendium p.274 '073 EBT food stamps EBT'): 073 is the right card type for this Transactive EBT run; the Credit 020 expectation is wrong.<br><br>**Conclusion:** 0073 (EBT food stamps)<br><br>**Recorded review:** `4776fae2`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035586** (BR59_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-035586.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-035586.json and 'code E-2b 073' (compendium p.274 '073 EBT food stamps EBT'): 073 is the right card type for this Transactive EBT run; the Credit 020 expectation is wrong.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** 0073 (EBT food stamps)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-035599`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TD-TC-035599 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br><br>**Conclusion:** generated environment value (not a defect)<br><br>**Recorded review:** `167250a0`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/transactive_ebt_texas_ebt/Transactive_EBT_(Texas)_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-035599** (BR59_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-035599.step1.purchase.json`, `TD-TC-035599.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-035599 steps 1-2: the reversal deliberately uses a second generated terminal JX41894821002 (the test's single broken rule); part D decision [ba_dev_filter] C-07 says this environment value is not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** generated environment value (not a defect)

</td>
</tr>
</tbody>
</table>
