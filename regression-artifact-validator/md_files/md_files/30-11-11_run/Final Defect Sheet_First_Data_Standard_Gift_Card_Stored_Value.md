# Run Set 30-11-2026: Defect Sheet (First Data Standard Gift Card Stored Value, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl>) (542 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data>) (905 files)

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

**Main:** `atl105-full-generated-e3f92035b0`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `first_data_standard_gift_card_stored_value:main:20261130-222300-35115e` (status `finalized`)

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

**Main:** [First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md>) · easy-read: [First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md>)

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

14-27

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

28-29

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (13 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

14-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

28-29

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 8 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `first_data_standard_gift_card_stored_value@20261130-222300-35115e`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**59 TCs** (Main)<br>TC-036710 → TD-TC-036710.step1.purchase.json, TD-TC-036710.step2.reversal.json<br>TC-036711 → TD-TC-036711.step1.purchase.json, TD-TC-036711.step2.reversal.json<br>TC-036712 → TD-TC-036712.step1.purchase.json, TD-TC-036712.step2.timeout-reversal.json<br>TC-036713 → TD-TC-036713.step1.purchase.json, TD-TC-036713.step2.timeout-reversal.json<br>TC-036715 → TD-TC-036715.step1.purchase.json, TD-TC-036715.step2.reversal.json<br>TC-036716 → TD-TC-036716.step1.purchase.json, TD-TC-036716.step2.timeout-reversal.json<br>TC-036717 → TD-TC-036717.step1.purchase.json, TD-TC-036717.step2.timeout-reversal.json, TD-TC-036717.step3.timeout-reversal.json<br>TC-036718 → TD-TC-036718.step1.purchase.json, TD-TC-036718.step2.timeout-reversal.json<br>TC-036719 → TD-TC-036719.step1.purchase.json, TD-TC-036719.step2.timeout-reversal.json<br>TC-036720 → TD-TC-036720.step1.purchase.json, TD-TC-036720.step2.timeout-reversal.json<br>TC-036721 → TD-TC-036721.step1.purchase.json, TD-TC-036721.step2.timeout-reversal.json, TD-TC-036721.step3.timeout-reversal.json, TD-TC-036721.step4.timeout-reversal.json<br>TC-036722 → TD-TC-036722.step1.purchase.json, TD-TC-036722.step2.reversal.json, TD-TC-036722.step3.totals.json<br>TC-036726 → TD-TC-036726.step1.purchase.json, TD-TC-036726.step2.reversal.json<br>TC-036727 → TD-TC-036727.step1.purchase.json, TD-TC-036727.step2.reversal.json<br>TC-036728 → TD-TC-036728.step1.purchase.json, TD-TC-036728.step2.timeout-reversal.json<br>TC-036729 → TD-TC-036729.step1.purchase.json, TD-TC-036729.step2.timeout-reversal.json<br>TC-036731 → TD-TC-036731.step1.purchase.json, TD-TC-036731.step2.reversal.json<br>TC-036732 → TD-TC-036732.step1.purchase.json, TD-TC-036732.step2.timeout-reversal.json<br>TC-036733 → TD-TC-036733.step1.purchase.json, TD-TC-036733.step2.timeout-reversal.json, TD-TC-036733.step3.timeout-reversal.json<br>TC-036734 → TD-TC-036734.step1.purchase.json, TD-TC-036734.step2.timeout-reversal.json<br>TC-036735 → TD-TC-036735.step1.purchase.json, TD-TC-036735.step2.timeout-reversal.json<br>TC-036736 → TD-TC-036736.step1.purchase.json, TD-TC-036736.step2.timeout-reversal.json<br>TC-036737 → TD-TC-036737.step1.purchase.json, TD-TC-036737.step2.timeout-reversal.json, TD-TC-036737.step3.timeout-reversal.json, TD-TC-036737.step4.timeout-reversal.json<br>TC-036738 → TD-TC-036738.step1.purchase.json, TD-TC-036738.step2.reversal.json, TD-TC-036738.step3.totals.json<br>TC-036742 → TD-TC-036742.step1.purchase.json, TD-TC-036742.step2.reversal.json<br>TC-036743 → TD-TC-036743.step1.purchase.json, TD-TC-036743.step2.reversal.json<br>TC-036744 → TD-TC-036744.step1.purchase.json, TD-TC-036744.step2.timeout-reversal.json<br>TC-036745 → TD-TC-036745.step1.purchase.json, TD-TC-036745.step2.timeout-reversal.json<br>TC-036747 → TD-TC-036747.step1.purchase.json, TD-TC-036747.step2.reversal.json<br>TC-036748 → TD-TC-036748.step1.purchase.json, TD-TC-036748.step2.timeout-reversal.json<br>TC-036749 → TD-TC-036749.step1.purchase.json, TD-TC-036749.step2.timeout-reversal.json, TD-TC-036749.step3.timeout-reversal.json<br>TC-036750 → TD-TC-036750.step1.purchase.json, TD-TC-036750.step2.timeout-reversal.json<br>TC-036751 → TD-TC-036751.step1.purchase.json, TD-TC-036751.step2.timeout-reversal.json<br>TC-036752 → TD-TC-036752.step1.purchase.json, TD-TC-036752.step2.timeout-reversal.json<br>TC-036753 → TD-TC-036753.step1.purchase.json, TD-TC-036753.step2.timeout-reversal.json, TD-TC-036753.step3.timeout-reversal.json, TD-TC-036753.step4.timeout-reversal.json<br>TC-036754 → TD-TC-036754.step1.purchase.json, TD-TC-036754.step2.reversal.json, TD-TC-036754.step3.totals.json<br>TC-036934 → TD-TC-036934.step1.auth-only.json, TD-TC-036934.step2.cancellation.json<br>TC-036935 → TD-TC-036935.step1.auth-only.json, TD-TC-036935.step2.cancellation.json<br>TC-036940 → TD-TC-036940.step1.auth-only.json, TD-TC-036940.step2.cancellation.json<br>TC-036942 → TD-TC-036942.step1.auth-only.json, TD-TC-036942.step2.completion.json, TD-TC-036942.step3.reversal.json<br>TC-036943 → TD-TC-036943.step1.auth-only.json, TD-TC-036943.step2.completion.json, TD-TC-036943.step3.timeout-reversal.json<br>TC-036946 → TD-TC-036946.step1.auth-only.json, TD-TC-036946.step2.cancellation.json, TD-TC-036946.step3.cancellation.json<br>TC-036947 → TD-TC-036947.step1.auth-only.json, TD-TC-036947.step2.cancellation.json, TD-TC-036947.step3.totals.json<br>TC-036967 → TD-TC-036967.step1.auth-only.json, TD-TC-036967.step2.cancellation.json<br>TC-036968 → TD-TC-036968.step1.auth-only.json, TD-TC-036968.step2.cancellation.json<br>TC-036973 → TD-TC-036973.step1.auth-only.json, TD-TC-036973.step2.cancellation.json<br>TC-036975 → TD-TC-036975.step1.auth-only.json, TD-TC-036975.step2.completion.json, TD-TC-036975.step3.reversal.json<br>TC-036976 → TD-TC-036976.step1.auth-only.json, TD-TC-036976.step2.completion.json, TD-TC-036976.step3.timeout-reversal.json<br>TC-036979 → TD-TC-036979.step1.auth-only.json, TD-TC-036979.step2.cancellation.json, TD-TC-036979.step3.cancellation.json<br>TC-036980 → TD-TC-036980.step1.auth-only.json, TD-TC-036980.step2.cancellation.json, TD-TC-036980.step3.totals.json<br>TC-037000 → TD-TC-037000.step1.auth-only.json, TD-TC-037000.step2.cancellation.json<br>TC-037001 → TD-TC-037001.step1.auth-only.json, TD-TC-037001.step2.cancellation.json<br>TC-037005 → TD-TC-037005.step1.auth-only.json, TD-TC-037005.step2.cancellation.json<br>TC-037007 → TD-TC-037007.step1.auth-only.json, TD-TC-037007.step2.completion.json, TD-TC-037007.step3.reversal.json<br>TC-037008 → TD-TC-037008.step1.auth-only.json, TD-TC-037008.step2.completion.json, TD-TC-037008.step3.timeout-reversal.json<br>TC-037011 → TD-TC-037011.step1.auth-only.json, TD-TC-037011.step2.cancellation.json, TD-TC-037011.step3.cancellation.json<br>TC-037012 → TD-TC-037012.step1.auth-only.json, TD-TC-037012.step2.cancellation.json, TD-TC-037012.step3.totals.json<br>TC-037230 → TD-TC-037230.step1.purchase.json, TD-TC-037230.step2.reversal.json, TD-TC-037230.step3.reversal.json<br>TC-037232 → TD-TC-037232.step1.purchase.json, TD-TC-037232.step2.reversal.json, TD-TC-037232.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-036710.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0632' (June 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3206'; the file repeats '0632', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3206 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036710** (BR61_TS5_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036710.step1.purchase.json`, `TD-TC-036710.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036710.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560962461667307`**<br>• **Card Discretionary Block Data** = **`0632`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`367101`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-036710.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5560962461667307`**<br>• **Card Discretionary Block Data** = **`0632`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`KAQ5J3`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-036710.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0632' (June 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3206'; the file repeats '0632', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0632` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3206` - the expiry as YYMM (the original's MMYY `0632` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3206 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-036710.step2.reversal.json line 15](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-036710.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-036655 → TD-TC-036655.step1.purchase.json, TD-TC-036655.step2.reversal.json, TD-TC-036655.step3.totals.json<br>TC-036656 → TD-TC-036656.step1.purchase.json, TD-TC-036656.step2.totals.json<br>TC-036672 → TD-TC-036672.step1.purchase.json, TD-TC-036672.step2.reversal.json, TD-TC-036672.step3.totals.json<br>TC-036673 → TD-TC-036673.step1.purchase.json, TD-TC-036673.step2.totals.json<br>TC-036690 → TD-TC-036690.step1.purchase.json, TD-TC-036690.step2.reversal.json, TD-TC-036690.step3.totals.json<br>TC-036691 → TD-TC-036691.step1.purchase.json, TD-TC-036691.step2.totals.json<br>TC-036706 → TD-TC-036706.step1.purchase.json, TD-TC-036706.step2.reversal.json, TD-TC-036706.step3.totals.json<br>TC-036707 → TD-TC-036707.step1.purchase.json, TD-TC-036707.step2.totals.json<br>TC-036722 → TD-TC-036722.step1.purchase.json, TD-TC-036722.step2.reversal.json, TD-TC-036722.step3.totals.json<br>TC-036723 → TD-TC-036723.step1.purchase.json, TD-TC-036723.step2.totals.json<br>TC-036738 → TD-TC-036738.step1.purchase.json, TD-TC-036738.step2.reversal.json, TD-TC-036738.step3.totals.json<br>TC-036739 → TD-TC-036739.step1.purchase.json, TD-TC-036739.step2.totals.json<br>TC-036754 → TD-TC-036754.step1.purchase.json, TD-TC-036754.step2.reversal.json, TD-TC-036754.step3.totals.json<br>TC-036755 → TD-TC-036755.step1.purchase.json, TD-TC-036755.step2.totals.json<br>TC-036770 → TD-TC-036770.step1.purchase.json, TD-TC-036770.step2.reversal.json, TD-TC-036770.step3.totals.json<br>TC-036771 → TD-TC-036771.step1.purchase.json, TD-TC-036771.step2.totals.json<br>TC-036801 → TD-TC-036801.step1.auth-only.json, TD-TC-036801.step2.completion.json, TD-TC-036801.step3.totals.json<br>TC-036802 → TD-TC-036802.step1.auth-only.json, TD-TC-036802.step2.totals.json<br>TC-036841 → TD-TC-036841.step1.auth-only.json, TD-TC-036841.step2.completion.json, TD-TC-036841.step3.totals.json<br>TC-036842 → TD-TC-036842.step1.auth-only.json, TD-TC-036842.step2.totals.json<br>TC-036877 → TD-TC-036877.step1.auth-only.json, TD-TC-036877.step2.completion.json, TD-TC-036877.step3.totals.json<br>TC-036878 → TD-TC-036878.step1.auth-only.json, TD-TC-036878.step2.totals.json<br>TC-036915 → TD-TC-036915.step1.auth-only.json, TD-TC-036915.step2.completion.json, TD-TC-036915.step3.totals.json<br>TC-036916 → TD-TC-036916.step1.auth-only.json, TD-TC-036916.step2.totals.json<br>TC-036948 → TD-TC-036948.step1.auth-only.json, TD-TC-036948.step2.completion.json, TD-TC-036948.step3.totals.json<br>TC-036949 → TD-TC-036949.step1.auth-only.json, TD-TC-036949.step2.totals.json<br>TC-036981 → TD-TC-036981.step1.auth-only.json, TD-TC-036981.step2.completion.json, TD-TC-036981.step3.totals.json<br>TC-036982 → TD-TC-036982.step1.auth-only.json, TD-TC-036982.step2.totals.json<br>TC-037013 → TD-TC-037013.step1.auth-only.json, TD-TC-037013.step2.completion.json, TD-TC-037013.step3.totals.json<br>TC-037014 → TD-TC-037014.step1.auth-only.json, TD-TC-037014.step2.totals.json<br>TC-037047 → TD-TC-037047.step1.auth-only.json, TD-TC-037047.step2.completion.json, TD-TC-037047.step3.totals.json<br>TC-037048 → TD-TC-037048.step1.auth-only.json, TD-TC-037048.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** purchase +1/+1500 and reversal -1/-1500 net to 0: bucket not sent, Grand Total 00000000<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036655** (BR61_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-036655.step1.purchase.json`, `TD-TC-036655.step2.reversal.json`, `TD-TC-036655.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036655.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`29102017064244108710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366551`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036655.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366551`**<br>• **Approval Number** = **`DYQ28U`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-036655.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`57IGUO8K`**<br>• **Software Version** = **`2BKE2I93`**<br>• **Firmware Version** = **`L7Y1AMQS`**<br>• **Sequence Number** = **`366552`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 purchase $15.00: count +1, amount +$15.00; step 2 reversal $15.00: count -1, amount -$15.00. The CC bucket nets to count 0 and amount 0 (so it is not sent at all), but the file has count 00001 and amount 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Leave out the CC bucket and send Grand Total 00000000<br><br>**Corrected version.** purchase +1/+1500 and reversal -1/-1500 net to 0: bucket not sent, Grand Total 00000000<br><br>**Check by hand:** step 3, [TD-TC-036655.step3.totals.json line 5](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-036655.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-037277 → TD-TC-037277.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Positive boundary test: the value is not at the documented limit or is not a valid value)<br>`D-15`

</td>
<td align="left" valign="top">

**Positive boundary test: the value is not at the documented limit or is not a valid value.**<br><br>Note: test_data_meta/TD-TC-037277.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533529812438615' has 16, so the boundary is not tested.<br><br>**Review:** ❌ confirmed for this example (high confidence).<br><br>**Fix:** Account Number of exactly 24 characters<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.357** (printed 13-24), Element 2 Account Number (Chapter 13): "a variable length (up to 24 alphanumeric bytes) Account Number" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=357>)<br>
**ATL105 2026-3, PDF p.356** (printed 13-23): definition of Element 2 Account Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=356>)<br>
**Compendium p.56**: Element 2 Account Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=56>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037277** (BR61_TS2_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Account Number exactly at its documented maximum length (24 bytes) is accepted → approved"*<br>**Goal:** Account Number exactly at its documented maximum length (24 bytes) is accepted<br>**File:** `TD-TC-037277.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533529812438615`** ❌<br>• **Card Discretionary Block Data** = **`27022014604606810410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`372771`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-037277.meta.json declares AccountNumber as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). The test is meant to send Account Number at exactly 24 characters, but '5533529812438615' has 16, so the boundary is not tested. ❌<br>• **Actual** = `5533529812438615` ❌<br>• **Expected** = A valid Account Number of exactly 24 characters, or drop the test if no such value can be approved.<br><br>**Corrected version.** Account Number of exactly 24 characters<br><br>**Check by hand:** step 1, [TD-TC-037277.json line 14](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-037277.json#L14>) → Standard Message Data Segment (Segment 100) → `AccountNumber` - this is Element 2 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**124 TCs** (Main)<br>TC-036644 → TD-TC-036644.step1.purchase.json, TD-TC-036644.step2.reversal.json<br>TC-036645 → TD-TC-036645.step1.purchase.json, TD-TC-036645.step2.timeout-reversal.json<br>TC-036646 → TD-TC-036646.step1.purchase.json, TD-TC-036646.step2.timeout-reversal.json<br>TC-036650 → TD-TC-036650.step1.purchase.json, TD-TC-036650.step2.timeout-reversal.json, TD-TC-036650.step3.timeout-reversal.json<br>TC-036651 → TD-TC-036651.step1.purchase.json, TD-TC-036651.step2.timeout-reversal.json<br>TC-036660 → TD-TC-036660.step1.purchase.json, TD-TC-036660.step2.reversal.json<br>TC-036661 → TD-TC-036661.step1.purchase.json, TD-TC-036661.step2.reversal.json<br>TC-036662 → TD-TC-036662.step1.purchase.json, TD-TC-036662.step2.timeout-reversal.json<br>TC-036663 → TD-TC-036663.step1.purchase.json, TD-TC-036663.step2.timeout-reversal.json<br>TC-036667 → TD-TC-036667.step1.purchase.json, TD-TC-036667.step2.timeout-reversal.json, TD-TC-036667.step3.timeout-reversal.json<br>TC-036668 → TD-TC-036668.step1.purchase.json, TD-TC-036668.step2.timeout-reversal.json<br>TC-036678 → TD-TC-036678.step1.purchase.json, TD-TC-036678.step2.reversal.json<br>TC-036679 → TD-TC-036679.step1.purchase.json, TD-TC-036679.step2.reversal.json<br>TC-036680 → TD-TC-036680.step1.purchase.json, TD-TC-036680.step2.timeout-reversal.json<br>TC-036681 → TD-TC-036681.step1.purchase.json, TD-TC-036681.step2.timeout-reversal.json<br>TC-036685 → TD-TC-036685.step1.purchase.json, TD-TC-036685.step2.timeout-reversal.json, TD-TC-036685.step3.timeout-reversal.json<br>TC-036686 → TD-TC-036686.step1.purchase.json, TD-TC-036686.step2.timeout-reversal.json<br>TC-036694 → TD-TC-036694.step1.purchase.json, TD-TC-036694.step2.reversal.json<br>TC-036695 → TD-TC-036695.step1.purchase.json, TD-TC-036695.step2.reversal.json<br>TC-036696 → TD-TC-036696.step1.purchase.json, TD-TC-036696.step2.timeout-reversal.json<br>TC-036697 → TD-TC-036697.step1.purchase.json, TD-TC-036697.step2.timeout-reversal.json<br>TC-036701 → TD-TC-036701.step1.purchase.json, TD-TC-036701.step2.timeout-reversal.json, TD-TC-036701.step3.timeout-reversal.json<br>TC-036702 → TD-TC-036702.step1.purchase.json, TD-TC-036702.step2.timeout-reversal.json<br>TC-036710 → TD-TC-036710.step1.purchase.json, TD-TC-036710.step2.reversal.json<br>TC-036711 → TD-TC-036711.step1.purchase.json, TD-TC-036711.step2.reversal.json<br>TC-036712 → TD-TC-036712.step1.purchase.json, TD-TC-036712.step2.timeout-reversal.json<br>TC-036713 → TD-TC-036713.step1.purchase.json, TD-TC-036713.step2.timeout-reversal.json<br>TC-036717 → TD-TC-036717.step1.purchase.json, TD-TC-036717.step2.timeout-reversal.json, TD-TC-036717.step3.timeout-reversal.json<br>TC-036718 → TD-TC-036718.step1.purchase.json, TD-TC-036718.step2.timeout-reversal.json<br>TC-036726 → TD-TC-036726.step1.purchase.json, TD-TC-036726.step2.reversal.json<br>TC-036727 → TD-TC-036727.step1.purchase.json, TD-TC-036727.step2.reversal.json<br>TC-036728 → TD-TC-036728.step1.purchase.json, TD-TC-036728.step2.timeout-reversal.json<br>TC-036729 → TD-TC-036729.step1.purchase.json, TD-TC-036729.step2.timeout-reversal.json<br>TC-036733 → TD-TC-036733.step1.purchase.json, TD-TC-036733.step2.timeout-reversal.json, TD-TC-036733.step3.timeout-reversal.json<br>TC-036734 → TD-TC-036734.step1.purchase.json, TD-TC-036734.step2.timeout-reversal.json<br>TC-036742 → TD-TC-036742.step1.purchase.json, TD-TC-036742.step2.reversal.json<br>TC-036743 → TD-TC-036743.step1.purchase.json, TD-TC-036743.step2.reversal.json<br>TC-036744 → TD-TC-036744.step1.purchase.json, TD-TC-036744.step2.timeout-reversal.json<br>TC-036745 → TD-TC-036745.step1.purchase.json, TD-TC-036745.step2.timeout-reversal.json<br>TC-036749 → TD-TC-036749.step1.purchase.json, TD-TC-036749.step2.timeout-reversal.json, TD-TC-036749.step3.timeout-reversal.json<br>TC-036750 → TD-TC-036750.step1.purchase.json, TD-TC-036750.step2.timeout-reversal.json<br>TC-036758 → TD-TC-036758.step1.purchase.json, TD-TC-036758.step2.reversal.json<br>TC-036759 → TD-TC-036759.step1.purchase.json, TD-TC-036759.step2.reversal.json<br>TC-036760 → TD-TC-036760.step1.purchase.json, TD-TC-036760.step2.timeout-reversal.json<br>TC-036761 → TD-TC-036761.step1.purchase.json, TD-TC-036761.step2.timeout-reversal.json<br>TC-036765 → TD-TC-036765.step1.purchase.json, TD-TC-036765.step2.timeout-reversal.json, TD-TC-036765.step3.timeout-reversal.json<br>TC-036766 → TD-TC-036766.step1.purchase.json, TD-TC-036766.step2.timeout-reversal.json<br>TC-036785 → TD-TC-036785.step1.auth-only.json, TD-TC-036785.step2.cancellation.json<br>TC-036786 → TD-TC-036786.step1.auth-only.json, TD-TC-036786.step2.cancellation.json<br>TC-036787 → TD-TC-036787.step1.auth-only.json, TD-TC-036787.step2.completion.json<br>TC-036788 → TD-TC-036788.step1.auth-only.json, TD-TC-036788.step2.completion.json<br>TC-036799 → TD-TC-036799.step1.auth-only.json, TD-TC-036799.step2.cancellation.json, TD-TC-036799.step3.cancellation.json<br>TC-036807 → TD-TC-036807.step1.auth-only.json, TD-TC-036807.step2.completion.json<br>TC-036824 → TD-TC-036824.step1.auth-only.json, TD-TC-036824.step2.cancellation.json<br>TC-036825 → TD-TC-036825.step1.auth-only.json, TD-TC-036825.step2.cancellation.json<br>TC-036826 → TD-TC-036826.step1.auth-only.json, TD-TC-036826.step2.completion.json<br>TC-036827 → TD-TC-036827.step1.auth-only.json, TD-TC-036827.step2.completion.json<br>TC-036839 → TD-TC-036839.step1.auth-only.json, TD-TC-036839.step2.cancellation.json, TD-TC-036839.step3.cancellation.json<br>TC-036845 → TD-TC-036845.step1.auth-only.json, TD-TC-036845.step2.completion.json<br>TC-036863 → TD-TC-036863.step1.auth-only.json, TD-TC-036863.step2.cancellation.json<br>TC-036864 → TD-TC-036864.step1.auth-only.json, TD-TC-036864.step2.cancellation.json<br>TC-036865 → TD-TC-036865.step1.auth-only.json, TD-TC-036865.step2.completion.json<br>TC-036866 → TD-TC-036866.step1.auth-only.json, TD-TC-036866.step2.completion.json<br>TC-036875 → TD-TC-036875.step1.auth-only.json, TD-TC-036875.step2.cancellation.json, TD-TC-036875.step3.cancellation.json<br>TC-036880 → TD-TC-036880.step1.auth-only.json, TD-TC-036880.step2.completion.json<br>TC-036887 → TD-TC-036887.json<br>TC-036888 → TD-TC-036888.json<br>TC-036901 → TD-TC-036901.step1.auth-only.json, TD-TC-036901.step2.cancellation.json<br>TC-036902 → TD-TC-036902.step1.auth-only.json, TD-TC-036902.step2.cancellation.json<br>TC-036903 → TD-TC-036903.step1.auth-only.json, TD-TC-036903.step2.completion.json<br>TC-036904 → TD-TC-036904.step1.auth-only.json, TD-TC-036904.step2.completion.json<br>TC-036913 → TD-TC-036913.step1.auth-only.json, TD-TC-036913.step2.cancellation.json, TD-TC-036913.step3.cancellation.json<br>TC-036918 → TD-TC-036918.step1.auth-only.json, TD-TC-036918.step2.completion.json<br>TC-036934 → TD-TC-036934.step1.auth-only.json, TD-TC-036934.step2.cancellation.json<br>TC-036935 → TD-TC-036935.step1.auth-only.json, TD-TC-036935.step2.cancellation.json<br>TC-036936 → TD-TC-036936.step1.auth-only.json, TD-TC-036936.step2.completion.json<br>TC-036937 → TD-TC-036937.step1.auth-only.json, TD-TC-036937.step2.completion.json<br>TC-036946 → TD-TC-036946.step1.auth-only.json, TD-TC-036946.step2.cancellation.json, TD-TC-036946.step3.cancellation.json<br>TC-036951 → TD-TC-036951.step1.auth-only.json, TD-TC-036951.step2.completion.json<br>TC-036967 → TD-TC-036967.step1.auth-only.json, TD-TC-036967.step2.cancellation.json<br>TC-036968 → TD-TC-036968.step1.auth-only.json, TD-TC-036968.step2.cancellation.json<br>TC-036969 → TD-TC-036969.step1.auth-only.json, TD-TC-036969.step2.completion.json<br>TC-036970 → TD-TC-036970.step1.auth-only.json, TD-TC-036970.step2.completion.json<br>TC-036979 → TD-TC-036979.step1.auth-only.json, TD-TC-036979.step2.cancellation.json, TD-TC-036979.step3.cancellation.json<br>TC-036984 → TD-TC-036984.step1.auth-only.json, TD-TC-036984.step2.completion.json<br>TC-037000 → TD-TC-037000.step1.auth-only.json, TD-TC-037000.step2.cancellation.json<br>TC-037001 → TD-TC-037001.step1.auth-only.json, TD-TC-037001.step2.cancellation.json<br>TC-037002 → TD-TC-037002.step1.auth-only.json, TD-TC-037002.step2.completion.json<br>TC-037003 → TD-TC-037003.step1.auth-only.json, TD-TC-037003.step2.completion.json<br>TC-037011 → TD-TC-037011.step1.auth-only.json, TD-TC-037011.step2.cancellation.json, TD-TC-037011.step3.cancellation.json<br>TC-037015 → TD-TC-037015.step1.auth-only.json, TD-TC-037015.step2.completion.json<br>TC-037033 → TD-TC-037033.step1.auth-only.json, TD-TC-037033.step2.cancellation.json<br>TC-037034 → TD-TC-037034.step1.auth-only.json, TD-TC-037034.step2.cancellation.json<br>TC-037035 → TD-TC-037035.step1.auth-only.json, TD-TC-037035.step2.completion.json<br>TC-037036 → TD-TC-037036.step1.auth-only.json, TD-TC-037036.step2.completion.json<br>TC-037045 → TD-TC-037045.step1.auth-only.json, TD-TC-037045.step2.cancellation.json, TD-TC-037045.step3.cancellation.json<br>TC-037050 → TD-TC-037050.step1.auth-only.json, TD-TC-037050.step2.completion.json<br>TC-037110 → TD-TC-037110.json<br>TC-037111 → TD-TC-037111.json<br>TC-037130 → TD-TC-037130.json<br>TC-037131 → TD-TC-037131.json<br>TC-037150 → TD-TC-037150.json<br>TC-037151 → TD-TC-037151.json<br>TC-037170 → TD-TC-037170.json<br>TC-037171 → TD-TC-037171.json<br>TC-037190 → TD-TC-037190.json<br>TC-037191 → TD-TC-037191.json<br>TC-037222 → TD-TC-037222.step1.purchase.json, TD-TC-037222.step2.reversal.json, TD-TC-037222.step3.reversal.json<br>TC-037224 → TD-TC-037224.step1.purchase.json, TD-TC-037224.step2.reversal.json, TD-TC-037224.step3.reversal.json<br>TC-037226 → TD-TC-037226.step1.purchase.json, TD-TC-037226.step2.reversal.json, TD-TC-037226.step3.reversal.json<br>TC-037228 → TD-TC-037228.step1.purchase.json, TD-TC-037228.step2.reversal.json, TD-TC-037228.step3.reversal.json<br>TC-037230 → TD-TC-037230.step1.purchase.json, TD-TC-037230.step2.reversal.json, TD-TC-037230.step3.reversal.json<br>TC-037232 → TD-TC-037232.step1.purchase.json, TD-TC-037232.step2.reversal.json, TD-TC-037232.step3.reversal.json<br>TC-037234 → TD-TC-037234.step1.purchase.json, TD-TC-037234.step2.reversal.json, TD-TC-037234.step3.reversal.json<br>TC-037265 → TD-TC-037265.json<br>TC-037266 → TD-TC-037266.json<br>TC-037267 → TD-TC-037267.json<br>TC-037268 → TD-TC-037268.json<br>TC-037269 → TD-TC-037269.json<br>TC-037270 → TD-TC-037270.json<br>TC-037272 → TD-TC-037272.json<br>TC-037273 → TD-TC-037273.json<br>TC-037275 → TD-TC-037275.json<br>TC-037276 → TD-TC-037276.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-036643.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036644** (BR61_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-036644.step1.purchase.json`, `TD-TC-036644.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036644.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5561297874113287`**<br>• **Card Discretionary Block Data** = **`28052018754766425910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366441`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036644.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5561297874113287`**<br>• **Card Discretionary Block Data** = **`2805`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366441`**<br>• **Approval Number** = **`S1LUDS`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-036644.step1.purchase.json line 10](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-036644.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**13 TCs** (Main)<br>TC-036742 → TD-TC-036742.step1.purchase.json, TD-TC-036742.step2.reversal.json<br>TC-036743 → TD-TC-036743.step1.purchase.json, TD-TC-036743.step2.reversal.json<br>TC-036744 → TD-TC-036744.step1.purchase.json, TD-TC-036744.step2.timeout-reversal.json<br>TC-036745 → TD-TC-036745.step1.purchase.json, TD-TC-036745.step2.timeout-reversal.json<br>TC-036749 → TD-TC-036749.step1.purchase.json, TD-TC-036749.step2.timeout-reversal.json, TD-TC-036749.step3.timeout-reversal.json<br>TC-036750 → TD-TC-036750.step1.purchase.json, TD-TC-036750.step2.timeout-reversal.json<br>TC-037000 → TD-TC-037000.step1.auth-only.json, TD-TC-037000.step2.cancellation.json<br>TC-037001 → TD-TC-037001.step1.auth-only.json, TD-TC-037001.step2.cancellation.json<br>TC-037002 → TD-TC-037002.step1.auth-only.json, TD-TC-037002.step2.completion.json<br>TC-037003 → TD-TC-037003.step1.auth-only.json, TD-TC-037003.step2.completion.json<br>TC-037011 → TD-TC-037011.step1.auth-only.json, TD-TC-037011.step2.cancellation.json, TD-TC-037011.step3.cancellation.json<br>TC-037015 → TD-TC-037015.step1.auth-only.json, TD-TC-037015.step2.completion.json<br>TC-037267 → TD-TC-037267.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036742** (BR61_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036742.step1.purchase.json`, `TD-TC-036742.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036742.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5533371589373299`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`367421`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-036742.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5533371589373299`**<br>• **Card Discretionary Block Data** = **`0827`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`6H2DEC`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-036742.step1.purchase.json line 27](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-036742.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-037267 → TD-TC-037267.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037267** (BR61_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-037267.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `055`.**<br>• **Information Byte** = **`0`**<br>• **Prompt Code** = `Q` + `078`<br>• **Account Number** = **`5563071405622282`**<br>• **Card Discretionary Block Data** = **`0431`**<br>• **Sequence Number** = **`372671`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-037267.json line 27](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-037267.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-037276 → TD-TC-037276.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037276** (BR61_TS26_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Account Number one byte over its documented maximum length (24) → declined"*<br>**Goal:** Account Number one byte over its documented maximum length (24)<br>**File:** `TD-TC-037276.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `073`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `E` + `078`<br>• **Account Number** = **`AAAAAAAAAAAAAAAAAAAAAAAAA`**<br>• **Sequence Number** = **`372761`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** This balance inquiry must carry the data read from the card (entry mode 07 = contactless chip read), but Card Discretionary Block Data is empty, so BUYPASS cannot identify the card. The Card Discretionary Block Data is marked as an omitted conditional field, although it is needed here. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Corrected version.** Fill in the data read from the card (entry mode 07 = contactless chip read) from the client's MasterCard Credit test card. Until the card profile is supplied, keep the test case blocked and write an explicit placeholder instead of an empty field.<br><br>**Check by hand:** step 1, [TD-TC-037276.json line 15](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-037276.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**415 TCs** (Main)<br>TC-036647 → TD-TC-036647.json<br>TC-036648 → TD-TC-036648.step1.purchase.json, TD-TC-036648.step2.reversal.json<br>TC-036649 → TD-TC-036649.step1.purchase.json, TD-TC-036649.step2.timeout-reversal.json<br>TC-036652 → TD-TC-036652.step1.purchase.json, TD-TC-036652.step2.timeout-reversal.json<br>TC-036653 → TD-TC-036653.step1.purchase.json, TD-TC-036653.step2.timeout-reversal.json<br>TC-036654 → TD-TC-036654.step1.purchase.json, TD-TC-036654.step2.timeout-reversal.json, TD-TC-036654.step3.timeout-reversal.json, TD-TC-036654.step4.timeout-reversal.json<br>TC-036655 → TD-TC-036655.step1.purchase.json, TD-TC-036655.step2.reversal.json, TD-TC-036655.step3.totals.json<br>TC-036656 → TD-TC-036656.step1.purchase.json, TD-TC-036656.step2.totals.json<br>TC-036657 → TD-TC-036657.json<br>TC-036659 → TD-TC-036659.json<br>TC-036664 → TD-TC-036664.json<br>TC-036665 → TD-TC-036665.step1.purchase.json, TD-TC-036665.step2.reversal.json<br>TC-036666 → TD-TC-036666.step1.purchase.json, TD-TC-036666.step2.timeout-reversal.json<br>TC-036669 → TD-TC-036669.step1.purchase.json, TD-TC-036669.step2.timeout-reversal.json<br>TC-036670 → TD-TC-036670.step1.purchase.json, TD-TC-036670.step2.timeout-reversal.json<br>TC-036671 → TD-TC-036671.step1.purchase.json, TD-TC-036671.step2.timeout-reversal.json, TD-TC-036671.step3.timeout-reversal.json, TD-TC-036671.step4.timeout-reversal.json<br>TC-036672 → TD-TC-036672.step1.purchase.json, TD-TC-036672.step2.reversal.json, TD-TC-036672.step3.totals.json<br>TC-036673 → TD-TC-036673.step1.purchase.json, TD-TC-036673.step2.totals.json<br>TC-036674 → TD-TC-036674.json<br>TC-036676 → TD-TC-036676.step1.purchase.json, TD-TC-036676.step2.reversal.json<br>TC-036677 → TD-TC-036677.json<br>TC-036682 → TD-TC-036682.json<br>TC-036683 → TD-TC-036683.step1.purchase.json, TD-TC-036683.step2.reversal.json<br>TC-036684 → TD-TC-036684.step1.purchase.json, TD-TC-036684.step2.timeout-reversal.json<br>TC-036687 → TD-TC-036687.step1.purchase.json, TD-TC-036687.step2.timeout-reversal.json<br>TC-036688 → TD-TC-036688.step1.purchase.json, TD-TC-036688.step2.timeout-reversal.json<br>TC-036689 → TD-TC-036689.step1.purchase.json, TD-TC-036689.step2.timeout-reversal.json, TD-TC-036689.step3.timeout-reversal.json, TD-TC-036689.step4.timeout-reversal.json<br>TC-036690 → TD-TC-036690.step1.purchase.json, TD-TC-036690.step2.reversal.json, TD-TC-036690.step3.totals.json<br>TC-036691 → TD-TC-036691.step1.purchase.json, TD-TC-036691.step2.totals.json<br>TC-036693 → TD-TC-036693.json<br>TC-036698 → TD-TC-036698.json<br>TC-036699 → TD-TC-036699.step1.purchase.json, TD-TC-036699.step2.reversal.json<br>TC-036700 → TD-TC-036700.step1.purchase.json, TD-TC-036700.step2.timeout-reversal.json<br>TC-036703 → TD-TC-036703.step1.purchase.json, TD-TC-036703.step2.timeout-reversal.json<br>TC-036704 → TD-TC-036704.step1.purchase.json, TD-TC-036704.step2.timeout-reversal.json<br>TC-036705 → TD-TC-036705.step1.purchase.json, TD-TC-036705.step2.timeout-reversal.json, TD-TC-036705.step3.timeout-reversal.json, TD-TC-036705.step4.timeout-reversal.json<br>TC-036706 → TD-TC-036706.step1.purchase.json, TD-TC-036706.step2.reversal.json, TD-TC-036706.step3.totals.json<br>TC-036707 → TD-TC-036707.step1.purchase.json, TD-TC-036707.step2.totals.json<br>TC-036709 → TD-TC-036709.json<br>TC-036714 → TD-TC-036714.json<br>TC-036715 → TD-TC-036715.step1.purchase.json, TD-TC-036715.step2.reversal.json<br>TC-036716 → TD-TC-036716.step1.purchase.json, TD-TC-036716.step2.timeout-reversal.json<br>TC-036719 → TD-TC-036719.step1.purchase.json, TD-TC-036719.step2.timeout-reversal.json<br>TC-036720 → TD-TC-036720.step1.purchase.json, TD-TC-036720.step2.timeout-reversal.json<br>TC-036721 → TD-TC-036721.step1.purchase.json, TD-TC-036721.step2.timeout-reversal.json, TD-TC-036721.step3.timeout-reversal.json, TD-TC-036721.step4.timeout-reversal.json<br>TC-036722 → TD-TC-036722.step1.purchase.json, TD-TC-036722.step2.reversal.json, TD-TC-036722.step3.totals.json<br>TC-036723 → TD-TC-036723.step1.purchase.json, TD-TC-036723.step2.totals.json<br>TC-036725 → TD-TC-036725.json<br>TC-036730 → TD-TC-036730.json<br>TC-036731 → TD-TC-036731.step1.purchase.json, TD-TC-036731.step2.reversal.json<br>TC-036732 → TD-TC-036732.step1.purchase.json, TD-TC-036732.step2.timeout-reversal.json<br>TC-036735 → TD-TC-036735.step1.purchase.json, TD-TC-036735.step2.timeout-reversal.json<br>TC-036736 → TD-TC-036736.step1.purchase.json, TD-TC-036736.step2.timeout-reversal.json<br>TC-036737 → TD-TC-036737.step1.purchase.json, TD-TC-036737.step2.timeout-reversal.json, TD-TC-036737.step3.timeout-reversal.json, TD-TC-036737.step4.timeout-reversal.json<br>TC-036738 → TD-TC-036738.step1.purchase.json, TD-TC-036738.step2.reversal.json, TD-TC-036738.step3.totals.json<br>TC-036739 → TD-TC-036739.step1.purchase.json, TD-TC-036739.step2.totals.json<br>TC-036741 → TD-TC-036741.json<br>TC-036746 → TD-TC-036746.json<br>TC-036747 → TD-TC-036747.step1.purchase.json, TD-TC-036747.step2.reversal.json<br>TC-036748 → TD-TC-036748.step1.purchase.json, TD-TC-036748.step2.timeout-reversal.json<br>TC-036751 → TD-TC-036751.step1.purchase.json, TD-TC-036751.step2.timeout-reversal.json<br>TC-036752 → TD-TC-036752.step1.purchase.json, TD-TC-036752.step2.timeout-reversal.json<br>TC-036753 → TD-TC-036753.step1.purchase.json, TD-TC-036753.step2.timeout-reversal.json, TD-TC-036753.step3.timeout-reversal.json, TD-TC-036753.step4.timeout-reversal.json<br>TC-036754 → TD-TC-036754.step1.purchase.json, TD-TC-036754.step2.reversal.json, TD-TC-036754.step3.totals.json<br>TC-036755 → TD-TC-036755.step1.purchase.json, TD-TC-036755.step2.totals.json<br>TC-036757 → TD-TC-036757.json<br>TC-036762 → TD-TC-036762.json<br>TC-036763 → TD-TC-036763.step1.purchase.json, TD-TC-036763.step2.reversal.json<br>TC-036764 → TD-TC-036764.step1.purchase.json, TD-TC-036764.step2.timeout-reversal.json<br>TC-036767 → TD-TC-036767.step1.purchase.json, TD-TC-036767.step2.timeout-reversal.json<br>TC-036768 → TD-TC-036768.step1.purchase.json, TD-TC-036768.step2.timeout-reversal.json<br>TC-036769 → TD-TC-036769.step1.purchase.json, TD-TC-036769.step2.timeout-reversal.json, TD-TC-036769.step3.timeout-reversal.json, TD-TC-036769.step4.timeout-reversal.json<br>TC-036770 → TD-TC-036770.step1.purchase.json, TD-TC-036770.step2.reversal.json, TD-TC-036770.step3.totals.json<br>TC-036771 → TD-TC-036771.step1.purchase.json, TD-TC-036771.step2.totals.json<br>TC-036773 → TD-TC-036773.json<br>TC-036774 → TD-TC-036774.json<br>TC-036775 → TD-TC-036775.json<br>TC-036776 → TD-TC-036776.json<br>TC-036777 → TD-TC-036777.json<br>TC-036778 → TD-TC-036778.json<br>TC-036779 → TD-TC-036779.json<br>TC-036780 → TD-TC-036780.json<br>TC-036781 → TD-TC-036781.json<br>TC-036782 → TD-TC-036782.json<br>TC-036783 → TD-TC-036783.json<br>TC-036784 → TD-TC-036784.json<br>TC-036789 → TD-TC-036789.json<br>TC-036790 → TD-TC-036790.json<br>TC-036791 → TD-TC-036791.step1.auth-only.json, TD-TC-036791.step2.cancellation.json<br>TC-036792 → TD-TC-036792.step1.auth-only.json, TD-TC-036792.step2.completion.json<br>TC-036793 → TD-TC-036793.step1.auth-only.json, TD-TC-036793.step2.completion.json, TD-TC-036793.step3.reversal.json<br>TC-036794 → TD-TC-036794.step1.auth-only.json, TD-TC-036794.step2.completion.json, TD-TC-036794.step3.timeout-reversal.json<br>TC-036795 → TD-TC-036795.step1.auth-only.json, TD-TC-036795.step2.completion.json<br>TC-036796 → TD-TC-036796.step1.auth-only.json, TD-TC-036796.step2.completion.json<br>TC-036797 → TD-TC-036797.step1.auth-only.json, TD-TC-036797.step2.completion.json<br>TC-036798 → TD-TC-036798.step1.auth-only.json, TD-TC-036798.step2.completion.json<br>TC-036800 → TD-TC-036800.step1.auth-only.json, TD-TC-036800.step2.cancellation.json, TD-TC-036800.step3.totals.json<br>TC-036801 → TD-TC-036801.step1.auth-only.json, TD-TC-036801.step2.completion.json, TD-TC-036801.step3.totals.json<br>TC-036802 → TD-TC-036802.step1.auth-only.json, TD-TC-036802.step2.totals.json<br>TC-036803 → TD-TC-036803.json<br>TC-036804 → TD-TC-036804.json<br>TC-036805 → TD-TC-036805.json<br>TC-036806 → TD-TC-036806.json<br>TC-036808 → TD-TC-036808.json<br>TC-036809 → TD-TC-036809.json<br>TC-036811 → TD-TC-036811.json<br>TC-036812 → TD-TC-036812.json<br>TC-036813 → TD-TC-036813.json<br>TC-036814 → TD-TC-036814.json<br>TC-036815 → TD-TC-036815.json<br>TC-036816 → TD-TC-036816.json<br>TC-036817 → TD-TC-036817.json<br>TC-036818 → TD-TC-036818.json<br>TC-036819 → TD-TC-036819.json<br>TC-036820 → TD-TC-036820.json<br>TC-036821 → TD-TC-036821.json<br>TC-036822 → TD-TC-036822.json<br>TC-036823 → TD-TC-036823.json<br>TC-036828 → TD-TC-036828.json<br>TC-036829 → TD-TC-036829.json<br>TC-036830 → TD-TC-036830.json<br>TC-036831 → TD-TC-036831.step1.auth-only.json, TD-TC-036831.step2.cancellation.json<br>TC-036832 → TD-TC-036832.step1.auth-only.json, TD-TC-036832.step2.completion.json<br>TC-036833 → TD-TC-036833.step1.auth-only.json, TD-TC-036833.step2.completion.json, TD-TC-036833.step3.reversal.json<br>TC-036834 → TD-TC-036834.step1.auth-only.json, TD-TC-036834.step2.completion.json, TD-TC-036834.step3.timeout-reversal.json<br>TC-036835 → TD-TC-036835.step1.auth-only.json, TD-TC-036835.step2.completion.json<br>TC-036836 → TD-TC-036836.step1.auth-only.json, TD-TC-036836.step2.completion.json<br>TC-036837 → TD-TC-036837.step1.auth-only.json, TD-TC-036837.step2.completion.json<br>TC-036838 → TD-TC-036838.step1.auth-only.json, TD-TC-036838.step2.completion.json<br>TC-036840 → TD-TC-036840.step1.auth-only.json, TD-TC-036840.step2.cancellation.json, TD-TC-036840.step3.totals.json<br>TC-036841 → TD-TC-036841.step1.auth-only.json, TD-TC-036841.step2.completion.json, TD-TC-036841.step3.totals.json<br>TC-036842 → TD-TC-036842.step1.auth-only.json, TD-TC-036842.step2.totals.json<br>TC-036843 → TD-TC-036843.json<br>TC-036844 → TD-TC-036844.json<br>TC-036846 → TD-TC-036846.json<br>TC-036847 → TD-TC-036847.json<br>TC-036849 → TD-TC-036849.json<br>TC-036850 → TD-TC-036850.step1.auth-only.json, TD-TC-036850.step2.cancellation.json<br>TC-036851 → TD-TC-036851.step1.auth-only.json, TD-TC-036851.step2.completion.json<br>TC-036852 → TD-TC-036852.json<br>TC-036854 → TD-TC-036854.json<br>TC-036855 → TD-TC-036855.json<br>TC-036856 → TD-TC-036856.json<br>TC-036857 → TD-TC-036857.json<br>TC-036859 → TD-TC-036859.json<br>TC-036860 → TD-TC-036860.json<br>TC-036861 → TD-TC-036861.json<br>TC-036862 → TD-TC-036862.json<br>TC-036867 → TD-TC-036867.json<br>TC-036869 → TD-TC-036869.step1.auth-only.json, TD-TC-036869.step2.cancellation.json<br>TC-036870 → TD-TC-036870.step1.auth-only.json, TD-TC-036870.step2.completion.json<br>TC-036871 → TD-TC-036871.step1.auth-only.json, TD-TC-036871.step2.completion.json, TD-TC-036871.step3.reversal.json<br>TC-036872 → TD-TC-036872.step1.auth-only.json, TD-TC-036872.step2.completion.json, TD-TC-036872.step3.timeout-reversal.json<br>TC-036873 → TD-TC-036873.step1.auth-only.json, TD-TC-036873.step2.completion.json<br>TC-036874 → TD-TC-036874.step1.auth-only.json, TD-TC-036874.step2.completion.json<br>TC-036876 → TD-TC-036876.step1.auth-only.json, TD-TC-036876.step2.cancellation.json, TD-TC-036876.step3.totals.json<br>TC-036877 → TD-TC-036877.step1.auth-only.json, TD-TC-036877.step2.completion.json, TD-TC-036877.step3.totals.json<br>TC-036878 → TD-TC-036878.step1.auth-only.json, TD-TC-036878.step2.totals.json<br>TC-036879 → TD-TC-036879.json<br>TC-036881 → TD-TC-036881.json<br>TC-036882 → TD-TC-036882.json<br>TC-036885 → TD-TC-036885.json<br>TC-036886 → TD-TC-036886.json<br>TC-036889 → TD-TC-036889.json<br>TC-036890 → TD-TC-036890.json<br>TC-036892 → TD-TC-036892.json<br>TC-036893 → TD-TC-036893.json<br>TC-036894 → TD-TC-036894.json<br>TC-036895 → TD-TC-036895.json<br>TC-036897 → TD-TC-036897.json<br>TC-036898 → TD-TC-036898.json<br>TC-036899 → TD-TC-036899.json<br>TC-036900 → TD-TC-036900.json<br>TC-036905 → TD-TC-036905.json<br>TC-036907 → TD-TC-036907.step1.auth-only.json, TD-TC-036907.step2.cancellation.json<br>TC-036908 → TD-TC-036908.step1.auth-only.json, TD-TC-036908.step2.completion.json<br>TC-036909 → TD-TC-036909.step1.auth-only.json, TD-TC-036909.step2.completion.json, TD-TC-036909.step3.reversal.json<br>TC-036910 → TD-TC-036910.step1.auth-only.json, TD-TC-036910.step2.completion.json, TD-TC-036910.step3.timeout-reversal.json<br>TC-036911 → TD-TC-036911.step1.auth-only.json, TD-TC-036911.step2.completion.json<br>TC-036912 → TD-TC-036912.step1.auth-only.json, TD-TC-036912.step2.completion.json<br>TC-036914 → TD-TC-036914.step1.auth-only.json, TD-TC-036914.step2.cancellation.json, TD-TC-036914.step3.totals.json<br>TC-036915 → TD-TC-036915.step1.auth-only.json, TD-TC-036915.step2.completion.json, TD-TC-036915.step3.totals.json<br>TC-036916 → TD-TC-036916.step1.auth-only.json, TD-TC-036916.step2.totals.json<br>TC-036917 → TD-TC-036917.json<br>TC-036919 → TD-TC-036919.json<br>TC-036920 → TD-TC-036920.json<br>TC-036923 → TD-TC-036923.json<br>TC-036925 → TD-TC-036925.json<br>TC-036926 → TD-TC-036926.json<br>TC-036927 → TD-TC-036927.json<br>TC-036928 → TD-TC-036928.json<br>TC-036930 → TD-TC-036930.json<br>TC-036931 → TD-TC-036931.json<br>TC-036932 → TD-TC-036932.json<br>TC-036933 → TD-TC-036933.json<br>TC-036938 → TD-TC-036938.json<br>TC-036940 → TD-TC-036940.step1.auth-only.json, TD-TC-036940.step2.cancellation.json<br>TC-036941 → TD-TC-036941.step1.auth-only.json, TD-TC-036941.step2.completion.json<br>TC-036942 → TD-TC-036942.step1.auth-only.json, TD-TC-036942.step2.completion.json, TD-TC-036942.step3.reversal.json<br>TC-036943 → TD-TC-036943.step1.auth-only.json, TD-TC-036943.step2.completion.json, TD-TC-036943.step3.timeout-reversal.json<br>TC-036944 → TD-TC-036944.step1.auth-only.json, TD-TC-036944.step2.completion.json<br>TC-036945 → TD-TC-036945.step1.auth-only.json, TD-TC-036945.step2.completion.json<br>TC-036947 → TD-TC-036947.step1.auth-only.json, TD-TC-036947.step2.cancellation.json, TD-TC-036947.step3.totals.json<br>TC-036948 → TD-TC-036948.step1.auth-only.json, TD-TC-036948.step2.completion.json, TD-TC-036948.step3.totals.json<br>TC-036949 → TD-TC-036949.step1.auth-only.json, TD-TC-036949.step2.totals.json<br>TC-036950 → TD-TC-036950.json<br>TC-036952 → TD-TC-036952.json<br>TC-036953 → TD-TC-036953.json<br>TC-036956 → TD-TC-036956.json<br>TC-036958 → TD-TC-036958.json<br>TC-036959 → TD-TC-036959.json<br>TC-036960 → TD-TC-036960.json<br>TC-036961 → TD-TC-036961.json<br>TC-036963 → TD-TC-036963.json<br>TC-036964 → TD-TC-036964.json<br>TC-036965 → TD-TC-036965.json<br>TC-036966 → TD-TC-036966.json<br>TC-036971 → TD-TC-036971.json<br>TC-036973 → TD-TC-036973.step1.auth-only.json, TD-TC-036973.step2.cancellation.json<br>TC-036974 → TD-TC-036974.step1.auth-only.json, TD-TC-036974.step2.completion.json<br>TC-036975 → TD-TC-036975.step1.auth-only.json, TD-TC-036975.step2.completion.json, TD-TC-036975.step3.reversal.json<br>TC-036976 → TD-TC-036976.step1.auth-only.json, TD-TC-036976.step2.completion.json, TD-TC-036976.step3.timeout-reversal.json<br>TC-036977 → TD-TC-036977.step1.auth-only.json, TD-TC-036977.step2.completion.json<br>TC-036978 → TD-TC-036978.step1.auth-only.json, TD-TC-036978.step2.completion.json<br>TC-036980 → TD-TC-036980.step1.auth-only.json, TD-TC-036980.step2.cancellation.json, TD-TC-036980.step3.totals.json<br>TC-036981 → TD-TC-036981.step1.auth-only.json, TD-TC-036981.step2.completion.json, TD-TC-036981.step3.totals.json<br>TC-036982 → TD-TC-036982.step1.auth-only.json, TD-TC-036982.step2.totals.json<br>TC-036983 → TD-TC-036983.json<br>TC-036985 → TD-TC-036985.json<br>TC-036986 → TD-TC-036986.json<br>TC-036989 → TD-TC-036989.json<br>TC-036991 → TD-TC-036991.json<br>TC-036992 → TD-TC-036992.json<br>TC-036993 → TD-TC-036993.json<br>TC-036994 → TD-TC-036994.json<br>TC-036996 → TD-TC-036996.json<br>TC-036997 → TD-TC-036997.json<br>TC-036998 → TD-TC-036998.json<br>TC-036999 → TD-TC-036999.json<br>TC-037004 → TD-TC-037004.json<br>TC-037005 → TD-TC-037005.step1.auth-only.json, TD-TC-037005.step2.cancellation.json<br>TC-037006 → TD-TC-037006.step1.auth-only.json, TD-TC-037006.step2.completion.json<br>TC-037007 → TD-TC-037007.step1.auth-only.json, TD-TC-037007.step2.completion.json, TD-TC-037007.step3.reversal.json<br>TC-037008 → TD-TC-037008.step1.auth-only.json, TD-TC-037008.step2.completion.json, TD-TC-037008.step3.timeout-reversal.json<br>TC-037009 → TD-TC-037009.step1.auth-only.json, TD-TC-037009.step2.completion.json<br>TC-037010 → TD-TC-037010.step1.auth-only.json, TD-TC-037010.step2.completion.json<br>TC-037012 → TD-TC-037012.step1.auth-only.json, TD-TC-037012.step2.cancellation.json, TD-TC-037012.step3.totals.json<br>TC-037013 → TD-TC-037013.step1.auth-only.json, TD-TC-037013.step2.completion.json, TD-TC-037013.step3.totals.json<br>TC-037014 → TD-TC-037014.step1.auth-only.json, TD-TC-037014.step2.totals.json<br>TC-037016 → TD-TC-037016.json<br>TC-037017 → TD-TC-037017.json<br>TC-037021 → TD-TC-037021.json<br>TC-037022 → TD-TC-037022.json<br>TC-037024 → TD-TC-037024.json<br>TC-037025 → TD-TC-037025.json<br>TC-037026 → TD-TC-037026.json<br>TC-037027 → TD-TC-037027.json<br>TC-037029 → TD-TC-037029.json<br>TC-037030 → TD-TC-037030.json<br>TC-037031 → TD-TC-037031.json<br>TC-037032 → TD-TC-037032.json<br>TC-037037 → TD-TC-037037.json<br>TC-037039 → TD-TC-037039.step1.auth-only.json, TD-TC-037039.step2.cancellation.json<br>TC-037040 → TD-TC-037040.step1.auth-only.json, TD-TC-037040.step2.completion.json<br>TC-037041 → TD-TC-037041.step1.auth-only.json, TD-TC-037041.step2.completion.json, TD-TC-037041.step3.reversal.json<br>TC-037042 → TD-TC-037042.step1.auth-only.json, TD-TC-037042.step2.completion.json, TD-TC-037042.step3.timeout-reversal.json<br>TC-037043 → TD-TC-037043.step1.auth-only.json, TD-TC-037043.step2.completion.json<br>TC-037044 → TD-TC-037044.step1.auth-only.json, TD-TC-037044.step2.completion.json<br>TC-037046 → TD-TC-037046.step1.auth-only.json, TD-TC-037046.step2.cancellation.json, TD-TC-037046.step3.totals.json<br>TC-037047 → TD-TC-037047.step1.auth-only.json, TD-TC-037047.step2.completion.json, TD-TC-037047.step3.totals.json<br>TC-037048 → TD-TC-037048.step1.auth-only.json, TD-TC-037048.step2.totals.json<br>TC-037049 → TD-TC-037049.json<br>TC-037051 → TD-TC-037051.json<br>TC-037052 → TD-TC-037052.json<br>TC-037055 → TD-TC-037055.json<br>TC-037056 → TD-TC-037056.step1.return.json, TD-TC-037056.step2.totals.json<br>TC-037057 → TD-TC-037057.json<br>TC-037059 → TD-TC-037059.json<br>TC-037060 → TD-TC-037060.step1.return.json, TD-TC-037060.step2.totals.json<br>TC-037061 → TD-TC-037061.json<br>TC-037063 → TD-TC-037063.json<br>TC-037064 → TD-TC-037064.step1.return.json, TD-TC-037064.step2.totals.json<br>TC-037066 → TD-TC-037066.json<br>TC-037067 → TD-TC-037067.step1.return.json, TD-TC-037067.step2.totals.json<br>TC-037069 → TD-TC-037069.json<br>TC-037070 → TD-TC-037070.step1.return.json, TD-TC-037070.step2.totals.json<br>TC-037072 → TD-TC-037072.json<br>TC-037073 → TD-TC-037073.step1.return.json, TD-TC-037073.step2.totals.json<br>TC-037075 → TD-TC-037075.json<br>TC-037076 → TD-TC-037076.step1.return.json, TD-TC-037076.step2.totals.json<br>TC-037078 → TD-TC-037078.json<br>TC-037079 → TD-TC-037079.step1.return.json, TD-TC-037079.step2.totals.json<br>TC-037081 → TD-TC-037081.json<br>TC-037082 → TD-TC-037082.step1.balance-inquiry.json, TD-TC-037082.step2.totals.json<br>TC-037083 → TD-TC-037083.json<br>TC-037085 → TD-TC-037085.json<br>TC-037086 → TD-TC-037086.step1.balance-inquiry.json, TD-TC-037086.step2.totals.json<br>TC-037087 → TD-TC-037087.json<br>TC-037089 → TD-TC-037089.json<br>TC-037090 → TD-TC-037090.step1.balance-inquiry.json, TD-TC-037090.step2.totals.json<br>TC-037092 → TD-TC-037092.json<br>TC-037093 → TD-TC-037093.step1.balance-inquiry.json, TD-TC-037093.step2.totals.json<br>TC-037095 → TD-TC-037095.json<br>TC-037096 → TD-TC-037096.step1.balance-inquiry.json, TD-TC-037096.step2.totals.json<br>TC-037098 → TD-TC-037098.json<br>TC-037099 → TD-TC-037099.step1.balance-inquiry.json, TD-TC-037099.step2.totals.json<br>TC-037101 → TD-TC-037101.json<br>TC-037102 → TD-TC-037102.step1.balance-inquiry.json, TD-TC-037102.step2.totals.json<br>TC-037104 → TD-TC-037104.json<br>TC-037105 → TD-TC-037105.step1.balance-inquiry.json, TD-TC-037105.step2.totals.json<br>TC-037107 → TD-TC-037107.json<br>TC-037108 → TD-TC-037108.step1.sv-activation.json, TD-TC-037108.step2.totals.json<br>TC-037112 → TD-TC-037112.json<br>TC-037113 → TD-TC-037113.step1.sv-activation.json, TD-TC-037113.step2.totals.json<br>TC-037115 → TD-TC-037115.json<br>TC-037116 → TD-TC-037116.step1.sv-activation.json, TD-TC-037116.step2.totals.json<br>TC-037118 → TD-TC-037118.json<br>TC-037119 → TD-TC-037119.step1.sv-activation.json, TD-TC-037119.step2.totals.json<br>TC-037121 → TD-TC-037121.json<br>TC-037122 → TD-TC-037122.step1.sv-activation.json, TD-TC-037122.step2.totals.json<br>TC-037124 → TD-TC-037124.json<br>TC-037125 → TD-TC-037125.step1.sv-activation.json, TD-TC-037125.step2.totals.json<br>TC-037127 → TD-TC-037127.json<br>TC-037128 → TD-TC-037128.step1.sv-deactivation.json, TD-TC-037128.step2.totals.json<br>TC-037132 → TD-TC-037132.json<br>TC-037133 → TD-TC-037133.step1.sv-deactivation.json, TD-TC-037133.step2.totals.json<br>TC-037135 → TD-TC-037135.json<br>TC-037136 → TD-TC-037136.step1.sv-deactivation.json, TD-TC-037136.step2.totals.json<br>TC-037138 → TD-TC-037138.json<br>TC-037139 → TD-TC-037139.step1.sv-deactivation.json, TD-TC-037139.step2.totals.json<br>TC-037141 → TD-TC-037141.json<br>TC-037142 → TD-TC-037142.step1.sv-deactivation.json, TD-TC-037142.step2.totals.json<br>TC-037144 → TD-TC-037144.json<br>TC-037145 → TD-TC-037145.step1.sv-deactivation.json, TD-TC-037145.step2.totals.json<br>TC-037147 → TD-TC-037147.json<br>TC-037148 → TD-TC-037148.step1.sv-balance-merge.json, TD-TC-037148.step2.totals.json<br>TC-037152 → TD-TC-037152.json<br>TC-037153 → TD-TC-037153.step1.sv-balance-merge.json, TD-TC-037153.step2.totals.json<br>TC-037155 → TD-TC-037155.json<br>TC-037156 → TD-TC-037156.step1.sv-balance-merge.json, TD-TC-037156.step2.totals.json<br>TC-037158 → TD-TC-037158.json<br>TC-037159 → TD-TC-037159.step1.sv-balance-merge.json, TD-TC-037159.step2.totals.json<br>TC-037161 → TD-TC-037161.json<br>TC-037162 → TD-TC-037162.step1.sv-balance-merge.json, TD-TC-037162.step2.totals.json<br>TC-037164 → TD-TC-037164.json<br>TC-037165 → TD-TC-037165.step1.sv-balance-merge.json, TD-TC-037165.step2.totals.json<br>TC-037167 → TD-TC-037167.json<br>TC-037168 → TD-TC-037168.step1.sv-replace-card.json, TD-TC-037168.step2.totals.json<br>TC-037172 → TD-TC-037172.json<br>TC-037173 → TD-TC-037173.step1.sv-replace-card.json, TD-TC-037173.step2.totals.json<br>TC-037175 → TD-TC-037175.json<br>TC-037176 → TD-TC-037176.step1.sv-replace-card.json, TD-TC-037176.step2.totals.json<br>TC-037178 → TD-TC-037178.json<br>TC-037179 → TD-TC-037179.step1.sv-replace-card.json, TD-TC-037179.step2.totals.json<br>TC-037181 → TD-TC-037181.json<br>TC-037182 → TD-TC-037182.step1.sv-replace-card.json, TD-TC-037182.step2.totals.json<br>TC-037184 → TD-TC-037184.json<br>TC-037185 → TD-TC-037185.step1.sv-replace-card.json, TD-TC-037185.step2.totals.json<br>TC-037187 → TD-TC-037187.json<br>TC-037188 → TD-TC-037188.step1.sv-recharge.json, TD-TC-037188.step2.totals.json<br>TC-037192 → TD-TC-037192.json<br>TC-037193 → TD-TC-037193.step1.sv-recharge.json, TD-TC-037193.step2.totals.json<br>TC-037195 → TD-TC-037195.json<br>TC-037196 → TD-TC-037196.step1.sv-recharge.json, TD-TC-037196.step2.totals.json<br>TC-037198 → TD-TC-037198.json<br>TC-037199 → TD-TC-037199.step1.sv-recharge.json, TD-TC-037199.step2.totals.json<br>TC-037201 → TD-TC-037201.json<br>TC-037202 → TD-TC-037202.step1.sv-recharge.json, TD-TC-037202.step2.totals.json<br>TC-037204 → TD-TC-037204.json<br>TC-037205 → TD-TC-037205.step1.sv-recharge.json, TD-TC-037205.step2.totals.json<br>TC-037207 → TD-TC-037207.json<br>TC-037208 → TD-TC-037208.json<br>TC-037209 → TD-TC-037209.json<br>TC-037210 → TD-TC-037210.json<br>TC-037211 → TD-TC-037211.json<br>TC-037212 → TD-TC-037212.json<br>TC-037213 → TD-TC-037213.json<br>TC-037214 → TD-TC-037214.json<br>TC-037215 → TD-TC-037215.json<br>TC-037216 → TD-TC-037216.json<br>TC-037217 → TD-TC-037217.json<br>TC-037218 → TD-TC-037218.json<br>TC-037219 → TD-TC-037219.json<br>TC-037220 → TD-TC-037220.json<br>TC-037221 → TD-TC-037221.json<br>TC-037223 → TD-TC-037223.json<br>TC-037225 → TD-TC-037225.json<br>TC-037227 → TD-TC-037227.json<br>TC-037229 → TD-TC-037229.json<br>TC-037231 → TD-TC-037231.json<br>TC-037233 → TD-TC-037233.json<br>TC-037235 → TD-TC-037235.json<br>TC-037236 → TD-TC-037236.json<br>TC-037238 → TD-TC-037238.json<br>TC-037239 → TD-TC-037239.json<br>TC-037241 → TD-TC-037241.json<br>TC-037243 → TD-TC-037243.json<br>TC-037245 → TD-TC-037245.json<br>TC-037247 → TD-TC-037247.json<br>TC-037249 → TD-TC-037249.json<br>… and 15 more (full list in `Defects_in_the_run.csv`)

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0078' has Card Type '078', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-036642.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036647** (BR61_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-036647.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078` ⚠️<br>• **Account Number** = **`5560854884524332`**<br>• **Card Discretionary Block Data** = **`29102012335189719410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `052`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• Table `082` **Incremental Auth Data**: Length = **`004`**, Data = **`6813`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0078' has Card Type '078', not 020 (Credit). ⚠️<br>• **Actual** = `0078` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '078' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-036647.json line 10](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-036647.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**45 TCs** (Main)<br>TC-036741 → TD-TC-036741.json<br>TC-036746 → TD-TC-036746.json<br>TC-036747 → TD-TC-036747.step1.purchase.json, TD-TC-036747.step2.reversal.json<br>TC-036748 → TD-TC-036748.step1.purchase.json, TD-TC-036748.step2.timeout-reversal.json<br>TC-036751 → TD-TC-036751.step1.purchase.json, TD-TC-036751.step2.timeout-reversal.json<br>TC-036752 → TD-TC-036752.step1.purchase.json, TD-TC-036752.step2.timeout-reversal.json<br>TC-036753 → TD-TC-036753.step1.purchase.json, TD-TC-036753.step2.timeout-reversal.json, TD-TC-036753.step3.timeout-reversal.json, TD-TC-036753.step4.timeout-reversal.json<br>TC-036754 → TD-TC-036754.step1.purchase.json, TD-TC-036754.step2.reversal.json, TD-TC-036754.step3.totals.json<br>TC-036755 → TD-TC-036755.step1.purchase.json, TD-TC-036755.step2.totals.json<br>TC-036989 → TD-TC-036989.json<br>TC-036991 → TD-TC-036991.json<br>TC-036992 → TD-TC-036992.json<br>TC-036993 → TD-TC-036993.json<br>TC-036994 → TD-TC-036994.json<br>TC-036996 → TD-TC-036996.json<br>TC-036997 → TD-TC-036997.json<br>TC-036998 → TD-TC-036998.json<br>TC-036999 → TD-TC-036999.json<br>TC-037004 → TD-TC-037004.json<br>TC-037005 → TD-TC-037005.step1.auth-only.json, TD-TC-037005.step2.cancellation.json<br>TC-037006 → TD-TC-037006.step1.auth-only.json, TD-TC-037006.step2.completion.json<br>TC-037007 → TD-TC-037007.step1.auth-only.json, TD-TC-037007.step2.completion.json, TD-TC-037007.step3.reversal.json<br>TC-037008 → TD-TC-037008.step1.auth-only.json, TD-TC-037008.step2.completion.json, TD-TC-037008.step3.timeout-reversal.json<br>TC-037009 → TD-TC-037009.step1.auth-only.json, TD-TC-037009.step2.completion.json<br>TC-037010 → TD-TC-037010.step1.auth-only.json, TD-TC-037010.step2.completion.json<br>TC-037012 → TD-TC-037012.step1.auth-only.json, TD-TC-037012.step2.cancellation.json, TD-TC-037012.step3.totals.json<br>TC-037013 → TD-TC-037013.step1.auth-only.json, TD-TC-037013.step2.completion.json, TD-TC-037013.step3.totals.json<br>TC-037014 → TD-TC-037014.step1.auth-only.json, TD-TC-037014.step2.totals.json<br>TC-037016 → TD-TC-037016.json<br>TC-037017 → TD-TC-037017.json<br>TC-037021 → TD-TC-037021.json<br>TC-037075 → TD-TC-037075.json<br>TC-037076 → TD-TC-037076.step1.return.json, TD-TC-037076.step2.totals.json<br>TC-037101 → TD-TC-037101.json<br>TC-037102 → TD-TC-037102.step1.balance-inquiry.json, TD-TC-037102.step2.totals.json<br>TC-037121 → TD-TC-037121.json<br>TC-037122 → TD-TC-037122.step1.sv-activation.json, TD-TC-037122.step2.totals.json<br>TC-037141 → TD-TC-037141.json<br>TC-037142 → TD-TC-037142.step1.sv-deactivation.json, TD-TC-037142.step2.totals.json<br>TC-037161 → TD-TC-037161.json<br>TC-037162 → TD-TC-037162.step1.sv-balance-merge.json, TD-TC-037162.step2.totals.json<br>TC-037181 → TD-TC-037181.json<br>TC-037182 → TD-TC-037182.step1.sv-replace-card.json, TD-TC-037182.step2.totals.json<br>TC-037201 → TD-TC-037201.json<br>TC-037202 → TD-TC-037202.step1.sv-recharge.json, TD-TC-037202.step2.totals.json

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
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5569253141346848`**<br>• **Card Discretionary Block Data** = **`0227`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`367411`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-036741.json line 27](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-036741.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-036802 → TD-TC-036802.step1.auth-only.json, TD-TC-036802.step2.totals.json<br>TC-036842 → TD-TC-036842.step1.auth-only.json, TD-TC-036842.step2.totals.json<br>TC-036878 → TD-TC-036878.step1.auth-only.json, TD-TC-036878.step2.totals.json<br>TC-036916 → TD-TC-036916.step1.auth-only.json, TD-TC-036916.step2.totals.json<br>TC-036949 → TD-TC-036949.step1.auth-only.json, TD-TC-036949.step2.totals.json<br>TC-036982 → TD-TC-036982.step1.auth-only.json, TD-TC-036982.step2.totals.json<br>TC-037014 → TD-TC-037014.step1.auth-only.json, TD-TC-037014.step2.totals.json<br>TC-037048 → TD-TC-037048.step1.auth-only.json, TD-TC-037048.step2.totals.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036802** (BR61_TS9_TC31)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-036802.step1.auth-only.json`, `TD-TC-036802.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036802.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5564519033883741`**<br>• **Card Discretionary Block Data** = **`29082012922334054910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`368021`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036802.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`SA1072LK`**<br>• **Software Version** = **`CCV3RIU2`**<br>• **Firmware Version** = **`44SFGT0Y`**<br>• **Sequence Number** = **`368022`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-036802.step2.totals.json line 20](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_data/TD-TC-036802.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**209 TCs** (Main)<br>TC-036648 → TD-TC-036648.step1.purchase.json, TD-TC-036648.step2.reversal.json<br>TC-036649 → TD-TC-036649.step1.purchase.json, TD-TC-036649.step2.timeout-reversal.json<br>TC-036650 → TD-TC-036650.step1.purchase.json, TD-TC-036650.step2.timeout-reversal.json, TD-TC-036650.step3.timeout-reversal.json<br>TC-036652 → TD-TC-036652.step1.purchase.json, TD-TC-036652.step2.timeout-reversal.json<br>TC-036653 → TD-TC-036653.step1.purchase.json, TD-TC-036653.step2.timeout-reversal.json<br>TC-036654 → TD-TC-036654.step1.purchase.json, TD-TC-036654.step2.timeout-reversal.json, TD-TC-036654.step3.timeout-reversal.json, TD-TC-036654.step4.timeout-reversal.json<br>TC-036655 → TD-TC-036655.step1.purchase.json, TD-TC-036655.step2.reversal.json, TD-TC-036655.step3.totals.json<br>TC-036665 → TD-TC-036665.step1.purchase.json, TD-TC-036665.step2.reversal.json<br>TC-036666 → TD-TC-036666.step1.purchase.json, TD-TC-036666.step2.timeout-reversal.json<br>TC-036667 → TD-TC-036667.step1.purchase.json, TD-TC-036667.step2.timeout-reversal.json, TD-TC-036667.step3.timeout-reversal.json<br>TC-036669 → TD-TC-036669.step1.purchase.json, TD-TC-036669.step2.timeout-reversal.json<br>TC-036670 → TD-TC-036670.step1.purchase.json, TD-TC-036670.step2.timeout-reversal.json<br>TC-036671 → TD-TC-036671.step1.purchase.json, TD-TC-036671.step2.timeout-reversal.json, TD-TC-036671.step3.timeout-reversal.json, TD-TC-036671.step4.timeout-reversal.json<br>TC-036672 → TD-TC-036672.step1.purchase.json, TD-TC-036672.step2.reversal.json, TD-TC-036672.step3.totals.json<br>TC-036676 → TD-TC-036676.step1.purchase.json, TD-TC-036676.step2.reversal.json<br>TC-036683 → TD-TC-036683.step1.purchase.json, TD-TC-036683.step2.reversal.json<br>TC-036684 → TD-TC-036684.step1.purchase.json, TD-TC-036684.step2.timeout-reversal.json<br>TC-036685 → TD-TC-036685.step1.purchase.json, TD-TC-036685.step2.timeout-reversal.json, TD-TC-036685.step3.timeout-reversal.json<br>TC-036687 → TD-TC-036687.step1.purchase.json, TD-TC-036687.step2.timeout-reversal.json<br>TC-036688 → TD-TC-036688.step1.purchase.json, TD-TC-036688.step2.timeout-reversal.json<br>TC-036689 → TD-TC-036689.step1.purchase.json, TD-TC-036689.step2.timeout-reversal.json, TD-TC-036689.step3.timeout-reversal.json, TD-TC-036689.step4.timeout-reversal.json<br>TC-036690 → TD-TC-036690.step1.purchase.json, TD-TC-036690.step2.reversal.json, TD-TC-036690.step3.totals.json<br>TC-036699 → TD-TC-036699.step1.purchase.json, TD-TC-036699.step2.reversal.json<br>TC-036700 → TD-TC-036700.step1.purchase.json, TD-TC-036700.step2.timeout-reversal.json<br>TC-036701 → TD-TC-036701.step1.purchase.json, TD-TC-036701.step2.timeout-reversal.json, TD-TC-036701.step3.timeout-reversal.json<br>TC-036703 → TD-TC-036703.step1.purchase.json, TD-TC-036703.step2.timeout-reversal.json<br>TC-036704 → TD-TC-036704.step1.purchase.json, TD-TC-036704.step2.timeout-reversal.json<br>TC-036705 → TD-TC-036705.step1.purchase.json, TD-TC-036705.step2.timeout-reversal.json, TD-TC-036705.step3.timeout-reversal.json, TD-TC-036705.step4.timeout-reversal.json<br>TC-036706 → TD-TC-036706.step1.purchase.json, TD-TC-036706.step2.reversal.json, TD-TC-036706.step3.totals.json<br>TC-036715 → TD-TC-036715.step1.purchase.json, TD-TC-036715.step2.reversal.json<br>TC-036716 → TD-TC-036716.step1.purchase.json, TD-TC-036716.step2.timeout-reversal.json<br>TC-036717 → TD-TC-036717.step1.purchase.json, TD-TC-036717.step2.timeout-reversal.json, TD-TC-036717.step3.timeout-reversal.json<br>TC-036719 → TD-TC-036719.step1.purchase.json, TD-TC-036719.step2.timeout-reversal.json<br>TC-036720 → TD-TC-036720.step1.purchase.json, TD-TC-036720.step2.timeout-reversal.json<br>TC-036721 → TD-TC-036721.step1.purchase.json, TD-TC-036721.step2.timeout-reversal.json, TD-TC-036721.step3.timeout-reversal.json, TD-TC-036721.step4.timeout-reversal.json<br>TC-036722 → TD-TC-036722.step1.purchase.json, TD-TC-036722.step2.reversal.json, TD-TC-036722.step3.totals.json<br>TC-036731 → TD-TC-036731.step1.purchase.json, TD-TC-036731.step2.reversal.json<br>TC-036732 → TD-TC-036732.step1.purchase.json, TD-TC-036732.step2.timeout-reversal.json<br>TC-036733 → TD-TC-036733.step1.purchase.json, TD-TC-036733.step2.timeout-reversal.json, TD-TC-036733.step3.timeout-reversal.json<br>TC-036735 → TD-TC-036735.step1.purchase.json, TD-TC-036735.step2.timeout-reversal.json<br>TC-036736 → TD-TC-036736.step1.purchase.json, TD-TC-036736.step2.timeout-reversal.json<br>TC-036737 → TD-TC-036737.step1.purchase.json, TD-TC-036737.step2.timeout-reversal.json, TD-TC-036737.step3.timeout-reversal.json, TD-TC-036737.step4.timeout-reversal.json<br>TC-036738 → TD-TC-036738.step1.purchase.json, TD-TC-036738.step2.reversal.json, TD-TC-036738.step3.totals.json<br>TC-036747 → TD-TC-036747.step1.purchase.json, TD-TC-036747.step2.reversal.json<br>TC-036748 → TD-TC-036748.step1.purchase.json, TD-TC-036748.step2.timeout-reversal.json<br>TC-036749 → TD-TC-036749.step1.purchase.json, TD-TC-036749.step2.timeout-reversal.json, TD-TC-036749.step3.timeout-reversal.json<br>TC-036751 → TD-TC-036751.step1.purchase.json, TD-TC-036751.step2.timeout-reversal.json<br>TC-036752 → TD-TC-036752.step1.purchase.json, TD-TC-036752.step2.timeout-reversal.json<br>TC-036753 → TD-TC-036753.step1.purchase.json, TD-TC-036753.step2.timeout-reversal.json, TD-TC-036753.step3.timeout-reversal.json, TD-TC-036753.step4.timeout-reversal.json<br>TC-036754 → TD-TC-036754.step1.purchase.json, TD-TC-036754.step2.reversal.json, TD-TC-036754.step3.totals.json<br>TC-036763 → TD-TC-036763.step1.purchase.json, TD-TC-036763.step2.reversal.json<br>TC-036764 → TD-TC-036764.step1.purchase.json, TD-TC-036764.step2.timeout-reversal.json<br>TC-036765 → TD-TC-036765.step1.purchase.json, TD-TC-036765.step2.timeout-reversal.json, TD-TC-036765.step3.timeout-reversal.json<br>TC-036767 → TD-TC-036767.step1.purchase.json, TD-TC-036767.step2.timeout-reversal.json<br>TC-036768 → TD-TC-036768.step1.purchase.json, TD-TC-036768.step2.timeout-reversal.json<br>TC-036769 → TD-TC-036769.step1.purchase.json, TD-TC-036769.step2.timeout-reversal.json, TD-TC-036769.step3.timeout-reversal.json, TD-TC-036769.step4.timeout-reversal.json<br>TC-036770 → TD-TC-036770.step1.purchase.json, TD-TC-036770.step2.reversal.json, TD-TC-036770.step3.totals.json<br>TC-036791 → TD-TC-036791.step1.auth-only.json, TD-TC-036791.step2.cancellation.json<br>TC-036793 → TD-TC-036793.step1.auth-only.json, TD-TC-036793.step2.completion.json, TD-TC-036793.step3.reversal.json<br>TC-036794 → TD-TC-036794.step1.auth-only.json, TD-TC-036794.step2.completion.json, TD-TC-036794.step3.timeout-reversal.json<br>TC-036799 → TD-TC-036799.step1.auth-only.json, TD-TC-036799.step2.cancellation.json, TD-TC-036799.step3.cancellation.json<br>TC-036800 → TD-TC-036800.step1.auth-only.json, TD-TC-036800.step2.cancellation.json, TD-TC-036800.step3.totals.json<br>TC-036831 → TD-TC-036831.step1.auth-only.json, TD-TC-036831.step2.cancellation.json<br>TC-036833 → TD-TC-036833.step1.auth-only.json, TD-TC-036833.step2.completion.json, TD-TC-036833.step3.reversal.json<br>TC-036834 → TD-TC-036834.step1.auth-only.json, TD-TC-036834.step2.completion.json, TD-TC-036834.step3.timeout-reversal.json<br>TC-036839 → TD-TC-036839.step1.auth-only.json, TD-TC-036839.step2.cancellation.json, TD-TC-036839.step3.cancellation.json<br>TC-036840 → TD-TC-036840.step1.auth-only.json, TD-TC-036840.step2.cancellation.json, TD-TC-036840.step3.totals.json<br>TC-036850 → TD-TC-036850.step1.auth-only.json, TD-TC-036850.step2.cancellation.json<br>TC-036869 → TD-TC-036869.step1.auth-only.json, TD-TC-036869.step2.cancellation.json<br>TC-036871 → TD-TC-036871.step1.auth-only.json, TD-TC-036871.step2.completion.json, TD-TC-036871.step3.reversal.json<br>TC-036872 → TD-TC-036872.step1.auth-only.json, TD-TC-036872.step2.completion.json, TD-TC-036872.step3.timeout-reversal.json<br>TC-036875 → TD-TC-036875.step1.auth-only.json, TD-TC-036875.step2.cancellation.json, TD-TC-036875.step3.cancellation.json<br>TC-036876 → TD-TC-036876.step1.auth-only.json, TD-TC-036876.step2.cancellation.json, TD-TC-036876.step3.totals.json<br>TC-036889 → TD-TC-036889.json<br>TC-036907 → TD-TC-036907.step1.auth-only.json, TD-TC-036907.step2.cancellation.json<br>TC-036909 → TD-TC-036909.step1.auth-only.json, TD-TC-036909.step2.completion.json, TD-TC-036909.step3.reversal.json<br>TC-036910 → TD-TC-036910.step1.auth-only.json, TD-TC-036910.step2.completion.json, TD-TC-036910.step3.timeout-reversal.json<br>TC-036913 → TD-TC-036913.step1.auth-only.json, TD-TC-036913.step2.cancellation.json, TD-TC-036913.step3.cancellation.json<br>TC-036914 → TD-TC-036914.step1.auth-only.json, TD-TC-036914.step2.cancellation.json, TD-TC-036914.step3.totals.json<br>TC-036940 → TD-TC-036940.step1.auth-only.json, TD-TC-036940.step2.cancellation.json<br>TC-036942 → TD-TC-036942.step1.auth-only.json, TD-TC-036942.step2.completion.json, TD-TC-036942.step3.reversal.json<br>TC-036943 → TD-TC-036943.step1.auth-only.json, TD-TC-036943.step2.completion.json, TD-TC-036943.step3.timeout-reversal.json<br>TC-036946 → TD-TC-036946.step1.auth-only.json, TD-TC-036946.step2.cancellation.json, TD-TC-036946.step3.cancellation.json<br>TC-036947 → TD-TC-036947.step1.auth-only.json, TD-TC-036947.step2.cancellation.json, TD-TC-036947.step3.totals.json<br>TC-036973 → TD-TC-036973.step1.auth-only.json, TD-TC-036973.step2.cancellation.json<br>TC-036975 → TD-TC-036975.step1.auth-only.json, TD-TC-036975.step2.completion.json, TD-TC-036975.step3.reversal.json<br>TC-036976 → TD-TC-036976.step1.auth-only.json, TD-TC-036976.step2.completion.json, TD-TC-036976.step3.timeout-reversal.json<br>TC-036979 → TD-TC-036979.step1.auth-only.json, TD-TC-036979.step2.cancellation.json, TD-TC-036979.step3.cancellation.json<br>TC-036980 → TD-TC-036980.step1.auth-only.json, TD-TC-036980.step2.cancellation.json, TD-TC-036980.step3.totals.json<br>TC-037005 → TD-TC-037005.step1.auth-only.json, TD-TC-037005.step2.cancellation.json<br>TC-037007 → TD-TC-037007.step1.auth-only.json, TD-TC-037007.step2.completion.json, TD-TC-037007.step3.reversal.json<br>TC-037008 → TD-TC-037008.step1.auth-only.json, TD-TC-037008.step2.completion.json, TD-TC-037008.step3.timeout-reversal.json<br>TC-037011 → TD-TC-037011.step1.auth-only.json, TD-TC-037011.step2.cancellation.json, TD-TC-037011.step3.cancellation.json<br>TC-037012 → TD-TC-037012.step1.auth-only.json, TD-TC-037012.step2.cancellation.json, TD-TC-037012.step3.totals.json<br>TC-037039 → TD-TC-037039.step1.auth-only.json, TD-TC-037039.step2.cancellation.json<br>TC-037041 → TD-TC-037041.step1.auth-only.json, TD-TC-037041.step2.completion.json, TD-TC-037041.step3.reversal.json<br>TC-037042 → TD-TC-037042.step1.auth-only.json, TD-TC-037042.step2.completion.json, TD-TC-037042.step3.timeout-reversal.json<br>TC-037045 → TD-TC-037045.step1.auth-only.json, TD-TC-037045.step2.cancellation.json, TD-TC-037045.step3.cancellation.json<br>TC-037046 → TD-TC-037046.step1.auth-only.json, TD-TC-037046.step2.cancellation.json, TD-TC-037046.step3.totals.json<br>TC-037055 → TD-TC-037055.json<br>TC-037056 → TD-TC-037056.step1.return.json, TD-TC-037056.step2.totals.json<br>TC-037057 → TD-TC-037057.json<br>TC-037059 → TD-TC-037059.json<br>TC-037060 → TD-TC-037060.step1.return.json, TD-TC-037060.step2.totals.json<br>TC-037061 → TD-TC-037061.json<br>TC-037063 → TD-TC-037063.json<br>TC-037064 → TD-TC-037064.step1.return.json, TD-TC-037064.step2.totals.json<br>TC-037066 → TD-TC-037066.json<br>TC-037067 → TD-TC-037067.step1.return.json, TD-TC-037067.step2.totals.json<br>TC-037069 → TD-TC-037069.json<br>TC-037070 → TD-TC-037070.step1.return.json, TD-TC-037070.step2.totals.json<br>TC-037072 → TD-TC-037072.json<br>TC-037073 → TD-TC-037073.step1.return.json, TD-TC-037073.step2.totals.json<br>TC-037075 → TD-TC-037075.json<br>TC-037076 → TD-TC-037076.step1.return.json, TD-TC-037076.step2.totals.json<br>TC-037078 → TD-TC-037078.json<br>TC-037079 → TD-TC-037079.step1.return.json, TD-TC-037079.step2.totals.json<br>TC-037081 → TD-TC-037081.json<br>TC-037082 → TD-TC-037082.step1.balance-inquiry.json, TD-TC-037082.step2.totals.json<br>TC-037083 → TD-TC-037083.json<br>TC-037085 → TD-TC-037085.json<br>TC-037086 → TD-TC-037086.step1.balance-inquiry.json, TD-TC-037086.step2.totals.json<br>TC-037087 → TD-TC-037087.json<br>TC-037089 → TD-TC-037089.json<br>TC-037090 → TD-TC-037090.step1.balance-inquiry.json, TD-TC-037090.step2.totals.json<br>TC-037092 → TD-TC-037092.json<br>TC-037093 → TD-TC-037093.step1.balance-inquiry.json, TD-TC-037093.step2.totals.json<br>TC-037095 → TD-TC-037095.json<br>TC-037096 → TD-TC-037096.step1.balance-inquiry.json, TD-TC-037096.step2.totals.json<br>TC-037098 → TD-TC-037098.json<br>TC-037099 → TD-TC-037099.step1.balance-inquiry.json, TD-TC-037099.step2.totals.json<br>TC-037101 → TD-TC-037101.json<br>TC-037102 → TD-TC-037102.step1.balance-inquiry.json, TD-TC-037102.step2.totals.json<br>TC-037104 → TD-TC-037104.json<br>TC-037105 → TD-TC-037105.step1.balance-inquiry.json, TD-TC-037105.step2.totals.json<br>TC-037107 → TD-TC-037107.json<br>TC-037108 → TD-TC-037108.step1.sv-activation.json, TD-TC-037108.step2.totals.json<br>TC-037112 → TD-TC-037112.json<br>TC-037113 → TD-TC-037113.step1.sv-activation.json, TD-TC-037113.step2.totals.json<br>TC-037115 → TD-TC-037115.json<br>TC-037116 → TD-TC-037116.step1.sv-activation.json, TD-TC-037116.step2.totals.json<br>TC-037118 → TD-TC-037118.json<br>TC-037119 → TD-TC-037119.step1.sv-activation.json, TD-TC-037119.step2.totals.json<br>TC-037121 → TD-TC-037121.json<br>TC-037122 → TD-TC-037122.step1.sv-activation.json, TD-TC-037122.step2.totals.json<br>TC-037124 → TD-TC-037124.json<br>TC-037125 → TD-TC-037125.step1.sv-activation.json, TD-TC-037125.step2.totals.json<br>TC-037127 → TD-TC-037127.json<br>TC-037128 → TD-TC-037128.step1.sv-deactivation.json, TD-TC-037128.step2.totals.json<br>TC-037132 → TD-TC-037132.json<br>TC-037133 → TD-TC-037133.step1.sv-deactivation.json, TD-TC-037133.step2.totals.json<br>TC-037135 → TD-TC-037135.json<br>TC-037136 → TD-TC-037136.step1.sv-deactivation.json, TD-TC-037136.step2.totals.json<br>TC-037138 → TD-TC-037138.json<br>TC-037139 → TD-TC-037139.step1.sv-deactivation.json, TD-TC-037139.step2.totals.json<br>TC-037141 → TD-TC-037141.json<br>TC-037142 → TD-TC-037142.step1.sv-deactivation.json, TD-TC-037142.step2.totals.json<br>TC-037144 → TD-TC-037144.json<br>TC-037145 → TD-TC-037145.step1.sv-deactivation.json, TD-TC-037145.step2.totals.json<br>TC-037147 → TD-TC-037147.json<br>TC-037148 → TD-TC-037148.step1.sv-balance-merge.json, TD-TC-037148.step2.totals.json<br>TC-037152 → TD-TC-037152.json<br>TC-037153 → TD-TC-037153.step1.sv-balance-merge.json, TD-TC-037153.step2.totals.json<br>TC-037155 → TD-TC-037155.json<br>TC-037156 → TD-TC-037156.step1.sv-balance-merge.json, TD-TC-037156.step2.totals.json<br>TC-037158 → TD-TC-037158.json<br>TC-037159 → TD-TC-037159.step1.sv-balance-merge.json, TD-TC-037159.step2.totals.json<br>TC-037161 → TD-TC-037161.json<br>TC-037162 → TD-TC-037162.step1.sv-balance-merge.json, TD-TC-037162.step2.totals.json<br>TC-037164 → TD-TC-037164.json<br>TC-037165 → TD-TC-037165.step1.sv-balance-merge.json, TD-TC-037165.step2.totals.json<br>TC-037167 → TD-TC-037167.json<br>TC-037168 → TD-TC-037168.step1.sv-replace-card.json, TD-TC-037168.step2.totals.json<br>TC-037172 → TD-TC-037172.json<br>TC-037173 → TD-TC-037173.step1.sv-replace-card.json, TD-TC-037173.step2.totals.json<br>TC-037175 → TD-TC-037175.json<br>TC-037176 → TD-TC-037176.step1.sv-replace-card.json, TD-TC-037176.step2.totals.json<br>TC-037178 → TD-TC-037178.json<br>TC-037179 → TD-TC-037179.step1.sv-replace-card.json, TD-TC-037179.step2.totals.json<br>TC-037181 → TD-TC-037181.json<br>TC-037182 → TD-TC-037182.step1.sv-replace-card.json, TD-TC-037182.step2.totals.json<br>TC-037184 → TD-TC-037184.json<br>TC-037185 → TD-TC-037185.step1.sv-replace-card.json, TD-TC-037185.step2.totals.json<br>TC-037187 → TD-TC-037187.json<br>TC-037188 → TD-TC-037188.step1.sv-recharge.json, TD-TC-037188.step2.totals.json<br>TC-037192 → TD-TC-037192.json<br>TC-037193 → TD-TC-037193.step1.sv-recharge.json, TD-TC-037193.step2.totals.json<br>TC-037195 → TD-TC-037195.json<br>TC-037196 → TD-TC-037196.step1.sv-recharge.json, TD-TC-037196.step2.totals.json<br>TC-037198 → TD-TC-037198.json<br>TC-037199 → TD-TC-037199.step1.sv-recharge.json, TD-TC-037199.step2.totals.json<br>TC-037201 → TD-TC-037201.json<br>TC-037202 → TD-TC-037202.step1.sv-recharge.json, TD-TC-037202.step2.totals.json<br>TC-037204 → TD-TC-037204.json<br>TC-037205 → TD-TC-037205.step1.sv-recharge.json, TD-TC-037205.step2.totals.json<br>TC-037222 → TD-TC-037222.step1.purchase.json, TD-TC-037222.step2.reversal.json, TD-TC-037222.step3.reversal.json<br>TC-037224 → TD-TC-037224.step1.purchase.json, TD-TC-037224.step2.reversal.json, TD-TC-037224.step3.reversal.json<br>TC-037226 → TD-TC-037226.step1.purchase.json, TD-TC-037226.step2.reversal.json, TD-TC-037226.step3.reversal.json<br>TC-037228 → TD-TC-037228.step1.purchase.json, TD-TC-037228.step2.reversal.json, TD-TC-037228.step3.reversal.json<br>TC-037230 → TD-TC-037230.step1.purchase.json, TD-TC-037230.step2.reversal.json, TD-TC-037230.step3.reversal.json<br>TC-037232 → TD-TC-037232.step1.purchase.json, TD-TC-037232.step2.reversal.json, TD-TC-037232.step3.reversal.json<br>TC-037234 → TD-TC-037234.step1.purchase.json, TD-TC-037234.step2.reversal.json, TD-TC-037234.step3.reversal.json<br>TC-037251 → TD-TC-037251.json<br>TC-037252 → TD-TC-037252.json<br>TC-037253 → TD-TC-037253.json<br>TC-037254 → TD-TC-037254.json<br>TC-037255 → TD-TC-037255.json<br>TC-037256 → TD-TC-037256.json<br>TC-037257 → TD-TC-037257.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** one stated Response Code per step<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036655** (BR61_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-036655.step1.purchase.json`, `TD-TC-036655.step2.reversal.json`, `TD-TC-036655.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-036655.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`29102017064244108710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366551`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-036655.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `078`<br>• **Account Number** = **`5563561456405371`**<br>• **Card Discretionary Block Data** = **`2910`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`366551`**<br>• **Approval Number** = **`DYQ28U`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-036655.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`57IGUO8K`**<br>• **Software Version** = **`2BKE2I93`**<br>• **Firmware Version** = **`L7Y1AMQS`**<br>• **Sequence Number** = **`366552`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`**<br><br>**What is wrong.** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction. ❌<br>• **Actual** = `step 2 expected_response` = `null` ❌<br>• **Expected** = State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** one stated Response Code per step<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 14](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L14>)) → `step 2 expected_response`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**36 TCs** (Main)<br>TC-036774 → TD-TC-036774.json<br>TC-036780 → TD-TC-036780.json<br>TC-036781 → TD-TC-036781.json<br>TC-036789 → TD-TC-036789.json<br>TC-036813 → TD-TC-036813.json<br>TC-036819 → TD-TC-036819.json<br>TC-036820 → TD-TC-036820.json<br>TC-036828 → TD-TC-036828.json<br>TC-036852 → TD-TC-036852.json<br>TC-036859 → TD-TC-036859.json<br>TC-036867 → TD-TC-036867.json<br>TC-036890 → TD-TC-036890.json<br>TC-036897 → TD-TC-036897.json<br>TC-036905 → TD-TC-036905.json<br>TC-036923 → TD-TC-036923.json<br>TC-036930 → TD-TC-036930.json<br>TC-036938 → TD-TC-036938.json<br>TC-036956 → TD-TC-036956.json<br>TC-036963 → TD-TC-036963.json<br>TC-036971 → TD-TC-036971.json<br>TC-036989 → TD-TC-036989.json<br>TC-036996 → TD-TC-036996.json<br>TC-037004 → TD-TC-037004.json<br>TC-037022 → TD-TC-037022.json<br>TC-037029 → TD-TC-037029.json<br>TC-037037 → TD-TC-037037.json<br>TC-037265 → TD-TC-037265.json<br>TC-037266 → TD-TC-037266.json<br>TC-037267 → TD-TC-037267.json<br>TC-037268 → TD-TC-037268.json<br>TC-037269 → TD-TC-037269.json<br>TC-037270 → TD-TC-037270.json<br>TC-037272 → TD-TC-037272.json<br>TC-037273 → TD-TC-037273.json<br>TC-037276 → TD-TC-037276.json<br>TC-037277 → TD-TC-037277.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036774** (BR61_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Authorization Only sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-036774.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `078`<br>• **Account Number** = **`5532734164195331`**<br>• **Card Discretionary Block Data** = **`30032012385379966010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`367741`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 125](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L125>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-037275 → TD-TC-037275.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 13](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Sheet_Easy_Read.md#p13>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037275** (BR61_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-037275.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `078`<br>• **Account Number** = **`5560834906321180`**<br>• **Card Discretionary Block Data** = **`32022019673772505310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`372751`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 540](<../../../../30_11_11_full_run/first_data_standard_gift_card_stored_value/test_cases/test_cases.jsonl#L540>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-036741`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 034 (response); request Segment 111 Table 049.**<br><br>Worklist main A7 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-046 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 034 returned by the host only under the rule's condition<br><br>**Recorded review:** `6cd0bee1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 034 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-046 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 034 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-036741`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 038 (response); request Segment 111 Table 049.**<br><br>Worklist main A8 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-051 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 038 returned by the host only under the rule's condition<br><br>**Recorded review:** `c9e3634f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 038 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-051 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 038 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-036741`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 039 (response); request Segment 111 Table 049.**<br><br>Worklist main A9 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 039 returned by the host only under the rule's condition<br><br>**Recorded review:** `5d7c763e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 039 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-058 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 039 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-036741`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 044 (response); request Segment 111 Table 049.**<br><br>Worklist main A10 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-060 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 044 returned by the host only under the rule's condition<br><br>**Recorded review:** `460b0da2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 044 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-060 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 044 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-036741`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 045 (response); request Segment 111 Table 049.**<br><br>Worklist main A11 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 045 returned by the host only under the rule's condition<br><br>**Recorded review:** `b7f0ef5b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 045 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-061 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 045 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-036741`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 046 (response); request Segment 111 Table 049.**<br><br>Worklist main A12 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-062 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 046 returned by the host only under the rule's condition<br><br>**Recorded review:** `560d4171`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 046 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-062 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 046 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-036741`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 112 → Table 047 (response); request Segment 111 Table 049.**<br><br>Worklist main A13 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-063 is about data returned in the response (K-tables), which cannot be certified from a request.<br><br>**Action:** Table 047 returned by the host only under the rule's condition<br><br>**Recorded review:** `e49d32ce`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 112 → Table 047 (response); request Segment 111 Table 049`<br><br>**Step 2: What the test data sends / setup.** `request T049 L=004 D=021C (sub-table 02 = C only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-036741, TC-036742, TC-036743; the requests carry Table 049 sub-table 02 only. ADDINFO-RULE-063 is about data returned in the response (K-tables), which cannot be certified from a request. ⚠️<br><br>**Step 4: Action.** Table 047 returned by the host only under the rule's condition

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-036643`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-036643; 078 is an Appendix E 2b code ('Phone Stored value', compendium p.275), so the validator's expectation of 020 Credit does not fit a stored value card, but 079 'Stored value' also exists - which card type this program uses needs SME.<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `e5acdd44`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036643** (BR61_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036643.step1.purchase.json`, `TD-TC-036643.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-036643; 078 is an Appendix E 2b code ('Phone Stored value', compendium p.275), so the validator's expectation of 020 Credit does not fit a stored value card, but 079 'Stored value' also exists - which card type this program uses needs SME. ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-036642`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-036642; 078 is an Appendix E 2b code ('Phone Stored value', compendium p.275), so the validator's expectation of 020 Credit does not fit a stored value card, but 079 'Stored value' also exists - which card type this program uses needs SME.<br><br>**Action:** validator expects card type 020 (Credit)<br><br>**Recorded review:** `33f864d4`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036642** (BR61_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036642.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0078 (card type 078)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-036642; 078 is an Appendix E 2b code ('Phone Stored value', compendium p.275), so the validator's expectation of 020 Credit does not fit a stored value card, but 079 'Stored value' also exists - which card type this program uses needs SME. ⚠️<br><br>**Step 4: Action.** validator expects card type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-036741`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): opened TC-036741 (Table 005 entry mode 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS.<br><br>**Action:** expiry format for stored credentials<br><br>**Recorded review:** `08540599`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036741** (BR61_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-036741.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0227` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-036741 (Table 005 entry mode 101, Table 032 08001C); the expiry format for credential-on-file is not decided by a rule - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-036787`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened both steps of TC-036787; step 1 auth-only has Segment 130, the completion has none; no rule opened decides it.<br><br>**Action:** BUYPASS to state whether a completion of an EMV authorization carries Segment 130<br><br>**Recorded review:** `60c92f8e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036787** (BR61_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Authorization Only → Purchase/Capture with Sequence Number not matching the original → declined<br>**File:** `TD-TC-036787.step1.auth-only.json`, `TD-TC-036787.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened both steps of TC-036787; step 1 auth-only has Segment 130, the completion has none; no rule opened decides it. ⚠️<br><br>**Step 4: Action.** BUYPASS to state whether a completion of an EMV authorization carries Segment 130

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-036801`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened all steps of TC-036801 (auth-only, completion, totals); CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion.<br><br>**Action:** BUYPASS to state whether the AO bucket is sent after completion<br><br>**Recorded review:** `8d28595e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036801** (BR61_TS9_TC30)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-036801.step1.auth-only.json`, `TD-TC-036801.step2.completion.json`, `TD-TC-036801.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Segment 105 → Card Label`<br><br>**Step 2: What the test data sends / setup.** `CC  count 00001 amount 00000000 (no AO bucket)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened all steps of TC-036801 (auth-only, completion, totals); CODE-RULE-053 excludes AO from the grand total but does not say whether AO is reported after completion. ⚠️<br><br>**Step 4: Action.** BUYPASS to state whether the AO bucket is sent after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-037056`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened TC-037056; Merchandise Return gives +count/-amount (CODE-RULE-052), a negative net amount whose sign ATL105 does not define - to confirm with BUYPASS.<br><br>**Action:** sign of a negative net amount not defined<br><br>**Recorded review:** `26691324`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037056** (BR61_TS17_TC3)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-037056.step1.return.json`, `TD-TC-037056.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 Segment 105 → Card Type Total Amount`<br><br>**Step 2: What the test data sends / setup.** `CC count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TC-037056; Merchandise Return gives +count/-amount (CODE-RULE-052), a negative net amount whose sign ATL105 does not define - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** sign of a negative net amount not defined

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**34 TCs** (Main)<br>TC-036644 → TD-TC-036644.step1.purchase.json, TD-TC-036644.step2.reversal.json<br>TC-036646 → TD-TC-036646.step1.purchase.json, TD-TC-036646.step2.timeout-reversal.json<br>TC-036661 → TD-TC-036661.step1.purchase.json, TD-TC-036661.step2.reversal.json<br>TC-036663 → TD-TC-036663.step1.purchase.json, TD-TC-036663.step2.timeout-reversal.json<br>TC-036679 → TD-TC-036679.step1.purchase.json, TD-TC-036679.step2.reversal.json<br>TC-036681 → TD-TC-036681.step1.purchase.json, TD-TC-036681.step2.timeout-reversal.json<br>TC-036695 → TD-TC-036695.step1.purchase.json, TD-TC-036695.step2.reversal.json<br>TC-036697 → TD-TC-036697.step1.purchase.json, TD-TC-036697.step2.timeout-reversal.json<br>TC-036711 → TD-TC-036711.step1.purchase.json, TD-TC-036711.step2.reversal.json<br>TC-036713 → TD-TC-036713.step1.purchase.json, TD-TC-036713.step2.timeout-reversal.json<br>TC-036727 → TD-TC-036727.step1.purchase.json, TD-TC-036727.step2.reversal.json<br>TC-036729 → TD-TC-036729.step1.purchase.json, TD-TC-036729.step2.timeout-reversal.json<br>TC-036743 → TD-TC-036743.step1.purchase.json, TD-TC-036743.step2.reversal.json<br>TC-036745 → TD-TC-036745.step1.purchase.json, TD-TC-036745.step2.timeout-reversal.json<br>TC-036759 → TD-TC-036759.step1.purchase.json, TD-TC-036759.step2.reversal.json<br>TC-036761 → TD-TC-036761.step1.purchase.json, TD-TC-036761.step2.timeout-reversal.json<br>TC-036786 → TD-TC-036786.step1.auth-only.json, TD-TC-036786.step2.cancellation.json<br>TC-036788 → TD-TC-036788.step1.auth-only.json, TD-TC-036788.step2.completion.json<br>TC-036825 → TD-TC-036825.step1.auth-only.json, TD-TC-036825.step2.cancellation.json<br>TC-036827 → TD-TC-036827.step1.auth-only.json, TD-TC-036827.step2.completion.json<br>TC-036864 → TD-TC-036864.step1.auth-only.json, TD-TC-036864.step2.cancellation.json<br>TC-036866 → TD-TC-036866.step1.auth-only.json, TD-TC-036866.step2.completion.json<br>TC-036902 → TD-TC-036902.step1.auth-only.json, TD-TC-036902.step2.cancellation.json<br>TC-036904 → TD-TC-036904.step1.auth-only.json, TD-TC-036904.step2.completion.json<br>TC-036935 → TD-TC-036935.step1.auth-only.json, TD-TC-036935.step2.cancellation.json<br>TC-036937 → TD-TC-036937.step1.auth-only.json, TD-TC-036937.step2.completion.json<br>TC-036968 → TD-TC-036968.step1.auth-only.json, TD-TC-036968.step2.cancellation.json<br>TC-036970 → TD-TC-036970.step1.auth-only.json, TD-TC-036970.step2.completion.json<br>TC-037001 → TD-TC-037001.step1.auth-only.json, TD-TC-037001.step2.cancellation.json<br>TC-037003 → TD-TC-037003.step1.auth-only.json, TD-TC-037003.step2.completion.json<br>TC-037034 → TD-TC-037034.step1.auth-only.json, TD-TC-037034.step2.cancellation.json<br>TC-037036 → TD-TC-037036.step1.auth-only.json, TD-TC-037036.step2.completion.json<br>TC-037268 → TD-TC-037268.json<br>TC-037274 → TD-TC-037274.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036644** (BR61_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-036644.step1.purchase.json`, `TD-TC-036644.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-036644.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-036888`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-036888 (Transaction Type C, card type 078). The validator cites the credit-card list (Section 10.1.2); ATL105 2026-3 Section 10.7.3 (PDF p.126) lists the transactions supported for SVC processing and Mail/Phone Reversal is not among them, so the test's premise is in ATL105.<br><br>**Conclusion:** premise stated by ATL105 for SVC processing<br><br>**Recorded review:** `4050597d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-036888** (BR61_TS11_TC34)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 First Data Standard Gift Card Stored Value card (transaction not supported) → declined<br>**File:** `TD-TC-036888.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal declared not supported on a stored value card` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-036888 (Transaction Type C, card type 078). The validator cites the credit-card list (Section 10.1.2); ATL105 2026-3 Section 10.7.3 (PDF p.126) lists the transactions supported for SVC processing and Mail/Phone Reversal is not among them, so the test's premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated by ATL105 for SVC processing

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**Main**<br>`TC-037267`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TC-037267; its objective is 'Required field Terminal Identifier omitted' and the field is absent, so there is no generated different terminal (precedent: C-07 on omission tests is rejected).<br><br>**Conclusion:** no 'different terminal' in this test<br><br>**Recorded review:** `a2c56321`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/first_data_standard_gift_card_stored_value/First_Data_Standard_Gift_Card_Stored_Value_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-037267** (BR61_TS61_TC1)<br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS Credential on File Recharge Card Required field Terminal Identifier omitted → declined"*<br>**Goal:** Required field Terminal Identifier omitted<br>**File:** `TD-TC-037267.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `(absent - deliberately omitted)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-037267; its objective is 'Required field Terminal Identifier omitted' and the field is absent, so there is no generated different terminal (precedent: C-07 on omission tests is rejected).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** no 'different terminal' in this test

</td>
</tr>
</tbody>
</table>
