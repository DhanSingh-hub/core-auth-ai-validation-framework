# Run Set 30-11-2026: Defect Sheet (Sun Oil Proprietary, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/sun_oil_proprietary/test_cases/test_cases.jsonl>) (373 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data>) (663 files)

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

**Main:** `atl105-full-generated-b7e394e828`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `sun_oil_proprietary:main:20261201-155643-5ec3ca` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 1 · FAIL 372

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Sun_Oil_Proprietary_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md>) · easy-read: [Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md>)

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

11-12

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

13-28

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (16 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

13-28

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

5 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `sun_oil_proprietary@20261201-155643-5ec3ca`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**80 TCs** (Main)<br>TC-025520 → TD-TC-025520.step1.purchase.json, TD-TC-025520.step2.reversal.json<br>TC-025521 → TD-TC-025521.step1.purchase.json, TD-TC-025521.step2.reversal.json<br>TC-025522 → TD-TC-025522.step1.purchase.json, TD-TC-025522.step2.timeout-reversal.json<br>TC-025523 → TD-TC-025523.step1.purchase.json, TD-TC-025523.step2.timeout-reversal.json<br>TC-025528 → TD-TC-025528.step1.purchase.json, TD-TC-025528.step2.reversal.json<br>TC-025529 → TD-TC-025529.step1.purchase.json, TD-TC-025529.step2.timeout-reversal.json<br>TC-025530 → TD-TC-025530.step1.purchase.json, TD-TC-025530.step2.timeout-reversal.json, TD-TC-025530.step3.timeout-reversal.json<br>TC-025531 → TD-TC-025531.step1.purchase.json, TD-TC-025531.step2.timeout-reversal.json<br>TC-025532 → TD-TC-025532.step1.purchase.json, TD-TC-025532.step2.timeout-reversal.json<br>TC-025533 → TD-TC-025533.step1.purchase.json, TD-TC-025533.step2.timeout-reversal.json<br>TC-025534 → TD-TC-025534.step1.purchase.json, TD-TC-025534.step2.timeout-reversal.json, TD-TC-025534.step3.timeout-reversal.json, TD-TC-025534.step4.timeout-reversal.json<br>TC-025535 → TD-TC-025535.step1.purchase.json, TD-TC-025535.step2.reversal.json, TD-TC-025535.step3.totals.json<br>TC-025550 → TD-TC-025550.step1.purchase.json, TD-TC-025550.step2.reversal.json<br>TC-025551 → TD-TC-025551.step1.purchase.json, TD-TC-025551.step2.reversal.json<br>TC-025552 → TD-TC-025552.step1.purchase.json, TD-TC-025552.step2.timeout-reversal.json<br>TC-025553 → TD-TC-025553.step1.purchase.json, TD-TC-025553.step2.timeout-reversal.json<br>TC-025558 → TD-TC-025558.step1.purchase.json, TD-TC-025558.step2.reversal.json<br>TC-025559 → TD-TC-025559.step1.purchase.json, TD-TC-025559.step2.timeout-reversal.json<br>TC-025560 → TD-TC-025560.step1.purchase.json, TD-TC-025560.step2.timeout-reversal.json, TD-TC-025560.step3.timeout-reversal.json<br>TC-025561 → TD-TC-025561.step1.purchase.json, TD-TC-025561.step2.timeout-reversal.json<br>TC-025562 → TD-TC-025562.step1.purchase.json, TD-TC-025562.step2.timeout-reversal.json<br>TC-025563 → TD-TC-025563.step1.purchase.json, TD-TC-025563.step2.timeout-reversal.json<br>TC-025564 → TD-TC-025564.step1.purchase.json, TD-TC-025564.step2.timeout-reversal.json, TD-TC-025564.step3.timeout-reversal.json, TD-TC-025564.step4.timeout-reversal.json<br>TC-025565 → TD-TC-025565.step1.purchase.json, TD-TC-025565.step2.reversal.json, TD-TC-025565.step3.totals.json<br>TC-025580 → TD-TC-025580.step1.purchase.json, TD-TC-025580.step2.reversal.json<br>TC-025581 → TD-TC-025581.step1.purchase.json, TD-TC-025581.step2.reversal.json<br>TC-025582 → TD-TC-025582.step1.purchase.json, TD-TC-025582.step2.timeout-reversal.json<br>TC-025583 → TD-TC-025583.step1.purchase.json, TD-TC-025583.step2.timeout-reversal.json<br>TC-025586 → TD-TC-025586.step1.purchase.json, TD-TC-025586.step2.reversal.json<br>TC-025587 → TD-TC-025587.step1.purchase.json, TD-TC-025587.step2.timeout-reversal.json<br>TC-025588 → TD-TC-025588.step1.purchase.json, TD-TC-025588.step2.timeout-reversal.json, TD-TC-025588.step3.timeout-reversal.json<br>TC-025589 → TD-TC-025589.step1.purchase.json, TD-TC-025589.step2.timeout-reversal.json<br>TC-025590 → TD-TC-025590.step1.purchase.json, TD-TC-025590.step2.timeout-reversal.json<br>TC-025591 → TD-TC-025591.step1.purchase.json, TD-TC-025591.step2.timeout-reversal.json<br>TC-025592 → TD-TC-025592.step1.purchase.json, TD-TC-025592.step2.timeout-reversal.json, TD-TC-025592.step3.timeout-reversal.json, TD-TC-025592.step4.timeout-reversal.json<br>TC-025593 → TD-TC-025593.step1.purchase.json, TD-TC-025593.step2.reversal.json, TD-TC-025593.step3.totals.json<br>TC-025630 → TD-TC-025630.step1.moto-purchase.json, TD-TC-025630.step2.moto-reversal.json<br>TC-025632 → TD-TC-025632.step1.moto-purchase.json, TD-TC-025632.step2.moto-reversal.json<br>TC-025633 → TD-TC-025633.step1.moto-purchase.json, TD-TC-025633.step2.moto-reversal.json<br>TC-025634 → TD-TC-025634.step1.moto-purchase.json, TD-TC-025634.step2.timeout-reversal.json<br>TC-025635 → TD-TC-025635.step1.moto-purchase.json, TD-TC-025635.step2.timeout-reversal.json<br>TC-025637 → TD-TC-025637.step1.moto-purchase.json, TD-TC-025637.step2.moto-reversal.json<br>TC-025638 → TD-TC-025638.step1.moto-purchase.json, TD-TC-025638.step2.timeout-reversal.json<br>TC-025639 → TD-TC-025639.step1.moto-purchase.json, TD-TC-025639.step2.moto-reversal.json, TD-TC-025639.step3.moto-reversal.json<br>TC-025640 → TD-TC-025640.step1.moto-purchase.json, TD-TC-025640.step2.timeout-reversal.json, TD-TC-025640.step3.timeout-reversal.json<br>TC-025641 → TD-TC-025641.step1.moto-purchase.json, TD-TC-025641.step2.timeout-reversal.json<br>TC-025642 → TD-TC-025642.step1.moto-purchase.json, TD-TC-025642.step2.moto-reversal.json, TD-TC-025642.step3.totals.json<br>TC-025647 → TD-TC-025647.step1.moto-purchase.json, TD-TC-025647.step2.moto-reversal.json<br>TC-025648 → TD-TC-025648.step1.moto-purchase.json, TD-TC-025648.step2.moto-reversal.json<br>TC-025649 → TD-TC-025649.step1.moto-purchase.json, TD-TC-025649.step2.timeout-reversal.json<br>TC-025650 → TD-TC-025650.step1.moto-purchase.json, TD-TC-025650.step2.timeout-reversal.json<br>TC-025652 → TD-TC-025652.step1.moto-purchase.json, TD-TC-025652.step2.moto-reversal.json<br>TC-025653 → TD-TC-025653.step1.moto-purchase.json, TD-TC-025653.step2.timeout-reversal.json<br>TC-025654 → TD-TC-025654.step1.moto-purchase.json, TD-TC-025654.step2.moto-reversal.json, TD-TC-025654.step3.moto-reversal.json<br>TC-025655 → TD-TC-025655.step1.moto-purchase.json, TD-TC-025655.step2.timeout-reversal.json, TD-TC-025655.step3.timeout-reversal.json<br>TC-025656 → TD-TC-025656.step1.moto-purchase.json, TD-TC-025656.step2.timeout-reversal.json<br>TC-025657 → TD-TC-025657.step1.moto-purchase.json, TD-TC-025657.step2.moto-reversal.json, TD-TC-025657.step3.totals.json<br>TC-025691 → TD-TC-025691.step1.auth-only.json, TD-TC-025691.step2.completion.json, TD-TC-025691.step3.reversal.json<br>TC-025692 → TD-TC-025692.step1.auth-only.json, TD-TC-025692.step2.completion.json, TD-TC-025692.step3.timeout-reversal.json<br>TC-025704 → TD-TC-025704.step1.auth-only.json, TD-TC-025704.step2.completion.json, TD-TC-025704.step3.reversal.json<br>TC-025705 → TD-TC-025705.step1.auth-only.json, TD-TC-025705.step2.completion.json, TD-TC-025705.step3.timeout-reversal.json<br>TC-025717 → TD-TC-025717.step1.auth-only.json, TD-TC-025717.step2.completion.json, TD-TC-025717.step3.reversal.json<br>TC-025718 → TD-TC-025718.step1.auth-only.json, TD-TC-025718.step2.completion.json, TD-TC-025718.step3.timeout-reversal.json<br>TC-025779 → TD-TC-025779.step1.return.json, TD-TC-025779.step2.void-return.json<br>TC-025780 → TD-TC-025780.step1.return.json, TD-TC-025780.step2.void-return.json<br>TC-025781 → TD-TC-025781.step1.return.json, TD-TC-025781.step2.void-return.json<br>TC-025782 → TD-TC-025782.step1.return.json, TD-TC-025782.step2.void-return.json, TD-TC-025782.step3.void-return.json<br>TC-025783 → TD-TC-025783.step1.return.json, TD-TC-025783.step2.void-return.json, TD-TC-025783.step3.totals.json<br>TC-025788 → TD-TC-025788.step1.return.json, TD-TC-025788.step2.void-return.json<br>TC-025789 → TD-TC-025789.step1.return.json, TD-TC-025789.step2.void-return.json<br>TC-025790 → TD-TC-025790.step1.return.json, TD-TC-025790.step2.void-return.json<br>TC-025791 → TD-TC-025791.step1.return.json, TD-TC-025791.step2.void-return.json, TD-TC-025791.step3.void-return.json<br>TC-025792 → TD-TC-025792.step1.return.json, TD-TC-025792.step2.void-return.json, TD-TC-025792.step3.totals.json<br>TC-025797 → TD-TC-025797.step1.return.json, TD-TC-025797.step2.void-return.json<br>TC-025798 → TD-TC-025798.step1.return.json, TD-TC-025798.step2.void-return.json<br>TC-025799 → TD-TC-025799.step1.return.json, TD-TC-025799.step2.void-return.json<br>TC-025800 → TD-TC-025800.step1.return.json, TD-TC-025800.step2.void-return.json, TD-TC-025800.step3.void-return.json<br>TC-025801 → TD-TC-025801.step1.return.json, TD-TC-025801.step2.void-return.json, TD-TC-025801.step3.totals.json<br>TC-025848 → TD-TC-025848.step1.purchase.json, TD-TC-025848.step2.reversal.json, TD-TC-025848.step3.reversal.json<br>TC-025851 → TD-TC-025851.step1.purchase.json, TD-TC-025851.step2.reversal.json, TD-TC-025851.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-025520.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0231' (February 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3102'; the file repeats '0231', which read as YYMM is month '31' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3102 (YYMM)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025520** (BR32_TS3_TC10)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025520.step1.purchase.json`, `TD-TC-025520.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025520.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5565443900611391`**<br>• **Card Discretionary Block Data** = **`0231`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`255201`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025520.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5565443900611391`**<br>• **Card Discretionary Block Data** = **`0231`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`67WC4Q`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-025520.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0231' (February 2031). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3102'; the file repeats '0231', which read as YYMM is month '31' - not a valid month. ❌<br>• **Actual** = `0231` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3102` - the expiry as YYMM (the original's MMYY `0231` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3102 (YYMM)<br><br>**Check by hand:** step 2, [TD-TC-025520.step2.reversal.json line 15](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025520.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-025669 → TD-TC-025669.step1.auth-only.json, TD-TC-025669.step2.completion.json, TD-TC-025669.step3.totals.json<br>TC-025670 → TD-TC-025670.step1.auth-only.json, TD-TC-025670.step2.totals.json<br>TC-025682 → TD-TC-025682.step1.auth-only.json, TD-TC-025682.step2.completion.json, TD-TC-025682.step3.totals.json<br>TC-025683 → TD-TC-025683.step1.auth-only.json, TD-TC-025683.step2.totals.json<br>TC-025695 → TD-TC-025695.step1.auth-only.json, TD-TC-025695.step2.completion.json, TD-TC-025695.step3.totals.json<br>TC-025696 → TD-TC-025696.step1.auth-only.json, TD-TC-025696.step2.totals.json<br>TC-025708 → TD-TC-025708.step1.auth-only.json, TD-TC-025708.step2.completion.json, TD-TC-025708.step3.totals.json<br>TC-025709 → TD-TC-025709.step1.auth-only.json, TD-TC-025709.step2.totals.json<br>TC-025721 → TD-TC-025721.step1.auth-only.json, TD-TC-025721.step2.completion.json, TD-TC-025721.step3.totals.json<br>TC-025722 → TD-TC-025722.step1.auth-only.json, TD-TC-025722.step2.totals.json<br>TC-025733 → TD-TC-025733.step1.auth-only.json, TD-TC-025733.step2.completion.json, TD-TC-025733.step3.totals.json<br>TC-025734 → TD-TC-025734.step1.auth-only.json, TD-TC-025734.step2.totals.json<br>TC-025742 → TD-TC-025742.step1.moto-auth-only.json, TD-TC-025742.step2.completion.json, TD-TC-025742.step3.totals.json<br>TC-025743 → TD-TC-025743.step1.moto-auth-only.json, TD-TC-025743.step2.totals.json<br>TC-025755 → TD-TC-025755.step1.moto-auth-only.json, TD-TC-025755.step2.completion.json, TD-TC-025755.step3.totals.json<br>TC-025756 → TD-TC-025756.step1.moto-auth-only.json, TD-TC-025756.step2.totals.json<br>TC-025765 → TD-TC-025765.step1.return.json, TD-TC-025765.step2.void-return.json, TD-TC-025765.step3.totals.json<br>TC-025774 → TD-TC-025774.step1.return.json, TD-TC-025774.step2.void-return.json, TD-TC-025774.step3.totals.json<br>TC-025783 → TD-TC-025783.step1.return.json, TD-TC-025783.step2.void-return.json, TD-TC-025783.step3.totals.json<br>TC-025792 → TD-TC-025792.step1.return.json, TD-TC-025792.step2.void-return.json, TD-TC-025792.step3.totals.json<br>TC-025801 → TD-TC-025801.step1.return.json, TD-TC-025801.step2.void-return.json, TD-TC-025801.step3.totals.json<br>TC-025809 → TD-TC-025809.step1.return.json, TD-TC-025809.step2.void-return.json, TD-TC-025809.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** PR count 00001; amount and grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025669** (BR32_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-025669.step1.auth-only.json`, `TD-TC-025669.step2.completion.json`, `TD-TC-025669.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025669.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `050`<br>• **Account Number** = **`5568407934390592`**<br>• **Card Discretionary Block Data** = **`27071018153386135010`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`256691`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025669.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568407934390592`**<br>• **Card Discretionary Block Data** = **`2707`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`256691`**<br>• **Approval Number** = **`ODIPM6`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-025669.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`MTVHEQ8Y`**<br>• **Software Version** = **`CGFMLZNK`**<br>• **Firmware Version** = **`VZTJ6J08`**<br>• **Sequence Number** = **`256692`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`PR  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** PR count 00001; amount and grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-025669.step3.totals.json line 5](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025669.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**101 TCs** (Main)<br>TC-025459 → TD-TC-025459.step1.purchase.json, TD-TC-025459.step2.reversal.json<br>TC-025460 → TD-TC-025460.step1.purchase.json, TD-TC-025460.step2.timeout-reversal.json<br>TC-025461 → TD-TC-025461.step1.purchase.json, TD-TC-025461.step2.timeout-reversal.json<br>TC-025468 → TD-TC-025468.step1.purchase.json, TD-TC-025468.step2.timeout-reversal.json, TD-TC-025468.step3.timeout-reversal.json<br>TC-025469 → TD-TC-025469.step1.purchase.json, TD-TC-025469.step2.timeout-reversal.json<br>TC-025479 → TD-TC-025479.json<br>TC-025490 → TD-TC-025490.step1.purchase.json, TD-TC-025490.step2.reversal.json<br>TC-025491 → TD-TC-025491.step1.purchase.json, TD-TC-025491.step2.reversal.json<br>TC-025492 → TD-TC-025492.step1.purchase.json, TD-TC-025492.step2.timeout-reversal.json<br>TC-025493 → TD-TC-025493.step1.purchase.json, TD-TC-025493.step2.timeout-reversal.json<br>TC-025500 → TD-TC-025500.step1.purchase.json, TD-TC-025500.step2.timeout-reversal.json, TD-TC-025500.step3.timeout-reversal.json<br>TC-025501 → TD-TC-025501.step1.purchase.json, TD-TC-025501.step2.timeout-reversal.json<br>TC-025520 → TD-TC-025520.step1.purchase.json, TD-TC-025520.step2.reversal.json<br>TC-025521 → TD-TC-025521.step1.purchase.json, TD-TC-025521.step2.reversal.json<br>TC-025522 → TD-TC-025522.step1.purchase.json, TD-TC-025522.step2.timeout-reversal.json<br>TC-025523 → TD-TC-025523.step1.purchase.json, TD-TC-025523.step2.timeout-reversal.json<br>TC-025530 → TD-TC-025530.step1.purchase.json, TD-TC-025530.step2.timeout-reversal.json, TD-TC-025530.step3.timeout-reversal.json<br>TC-025531 → TD-TC-025531.step1.purchase.json, TD-TC-025531.step2.timeout-reversal.json<br>TC-025550 → TD-TC-025550.step1.purchase.json, TD-TC-025550.step2.reversal.json<br>TC-025551 → TD-TC-025551.step1.purchase.json, TD-TC-025551.step2.reversal.json<br>TC-025552 → TD-TC-025552.step1.purchase.json, TD-TC-025552.step2.timeout-reversal.json<br>TC-025553 → TD-TC-025553.step1.purchase.json, TD-TC-025553.step2.timeout-reversal.json<br>TC-025560 → TD-TC-025560.step1.purchase.json, TD-TC-025560.step2.timeout-reversal.json, TD-TC-025560.step3.timeout-reversal.json<br>TC-025561 → TD-TC-025561.step1.purchase.json, TD-TC-025561.step2.timeout-reversal.json<br>TC-025580 → TD-TC-025580.step1.purchase.json, TD-TC-025580.step2.reversal.json<br>TC-025581 → TD-TC-025581.step1.purchase.json, TD-TC-025581.step2.reversal.json<br>TC-025582 → TD-TC-025582.step1.purchase.json, TD-TC-025582.step2.timeout-reversal.json<br>TC-025583 → TD-TC-025583.step1.purchase.json, TD-TC-025583.step2.timeout-reversal.json<br>TC-025588 → TD-TC-025588.step1.purchase.json, TD-TC-025588.step2.timeout-reversal.json, TD-TC-025588.step3.timeout-reversal.json<br>TC-025589 → TD-TC-025589.step1.purchase.json, TD-TC-025589.step2.timeout-reversal.json<br>TC-025610 → TD-TC-025610.step1.purchase.json, TD-TC-025610.step2.reversal.json<br>TC-025611 → TD-TC-025611.step1.purchase.json, TD-TC-025611.step2.reversal.json<br>TC-025612 → TD-TC-025612.step1.purchase.json, TD-TC-025612.step2.timeout-reversal.json<br>TC-025613 → TD-TC-025613.step1.purchase.json, TD-TC-025613.step2.timeout-reversal.json<br>TC-025620 → TD-TC-025620.step1.purchase.json, TD-TC-025620.step2.timeout-reversal.json, TD-TC-025620.step3.timeout-reversal.json<br>TC-025621 → TD-TC-025621.step1.purchase.json, TD-TC-025621.step2.timeout-reversal.json<br>TC-025632 → TD-TC-025632.step1.moto-purchase.json, TD-TC-025632.step2.moto-reversal.json<br>TC-025633 → TD-TC-025633.step1.moto-purchase.json, TD-TC-025633.step2.moto-reversal.json<br>TC-025634 → TD-TC-025634.step1.moto-purchase.json, TD-TC-025634.step2.timeout-reversal.json<br>TC-025635 → TD-TC-025635.step1.moto-purchase.json, TD-TC-025635.step2.timeout-reversal.json<br>TC-025639 → TD-TC-025639.step1.moto-purchase.json, TD-TC-025639.step2.moto-reversal.json, TD-TC-025639.step3.moto-reversal.json<br>TC-025640 → TD-TC-025640.step1.moto-purchase.json, TD-TC-025640.step2.timeout-reversal.json, TD-TC-025640.step3.timeout-reversal.json<br>TC-025647 → TD-TC-025647.step1.moto-purchase.json, TD-TC-025647.step2.moto-reversal.json<br>TC-025648 → TD-TC-025648.step1.moto-purchase.json, TD-TC-025648.step2.moto-reversal.json<br>TC-025649 → TD-TC-025649.step1.moto-purchase.json, TD-TC-025649.step2.timeout-reversal.json<br>TC-025650 → TD-TC-025650.step1.moto-purchase.json, TD-TC-025650.step2.timeout-reversal.json<br>TC-025654 → TD-TC-025654.step1.moto-purchase.json, TD-TC-025654.step2.moto-reversal.json, TD-TC-025654.step3.moto-reversal.json<br>TC-025655 → TD-TC-025655.step1.moto-purchase.json, TD-TC-025655.step2.timeout-reversal.json, TD-TC-025655.step3.timeout-reversal.json<br>TC-025662 → TD-TC-025662.step1.auth-only.json, TD-TC-025662.step2.completion.json<br>TC-025663 → TD-TC-025663.step1.auth-only.json, TD-TC-025663.step2.completion.json<br>TC-025672 → TD-TC-025672.step1.auth-only.json, TD-TC-025672.step2.completion.json<br>TC-025675 → TD-TC-025675.step1.auth-only.json, TD-TC-025675.step2.completion.json<br>TC-025676 → TD-TC-025676.step1.auth-only.json, TD-TC-025676.step2.completion.json<br>TC-025685 → TD-TC-025685.step1.auth-only.json, TD-TC-025685.step2.completion.json<br>TC-025688 → TD-TC-025688.step1.auth-only.json, TD-TC-025688.step2.completion.json<br>TC-025689 → TD-TC-025689.step1.auth-only.json, TD-TC-025689.step2.completion.json<br>TC-025698 → TD-TC-025698.step1.auth-only.json, TD-TC-025698.step2.completion.json<br>TC-025701 → TD-TC-025701.step1.auth-only.json, TD-TC-025701.step2.completion.json<br>TC-025702 → TD-TC-025702.step1.auth-only.json, TD-TC-025702.step2.completion.json<br>TC-025711 → TD-TC-025711.step1.auth-only.json, TD-TC-025711.step2.completion.json<br>TC-025714 → TD-TC-025714.step1.auth-only.json, TD-TC-025714.step2.completion.json<br>TC-025715 → TD-TC-025715.step1.auth-only.json, TD-TC-025715.step2.completion.json<br>TC-025723 → TD-TC-025723.step1.auth-only.json, TD-TC-025723.step2.completion.json<br>TC-025726 → TD-TC-025726.step1.auth-only.json, TD-TC-025726.step2.completion.json<br>TC-025727 → TD-TC-025727.step1.auth-only.json, TD-TC-025727.step2.completion.json<br>TC-025736 → TD-TC-025736.step1.auth-only.json, TD-TC-025736.step2.completion.json<br>TC-025739 → TD-TC-025739.step1.moto-auth-only.json, TD-TC-025739.step2.completion.json<br>TC-025740 → TD-TC-025740.step1.moto-auth-only.json, TD-TC-025740.step2.completion.json<br>TC-025745 → TD-TC-025745.step1.moto-auth-only.json, TD-TC-025745.step2.completion.json<br>TC-025747 → TD-TC-025747.json<br>TC-025748 → TD-TC-025748.json<br>TC-025749 → TD-TC-025749.json<br>TC-025750 → TD-TC-025750.json<br>TC-025752 → TD-TC-025752.step1.moto-auth-only.json, TD-TC-025752.step2.completion.json<br>TC-025753 → TD-TC-025753.step1.moto-auth-only.json, TD-TC-025753.step2.completion.json<br>TC-025757 → TD-TC-025757.step1.moto-auth-only.json, TD-TC-025757.step2.completion.json<br>TC-025761 → TD-TC-025761.step1.return.json, TD-TC-025761.step2.void-return.json<br>TC-025762 → TD-TC-025762.step1.return.json, TD-TC-025762.step2.void-return.json<br>TC-025764 → TD-TC-025764.step1.return.json, TD-TC-025764.step2.void-return.json, TD-TC-025764.step3.void-return.json<br>TC-025770 → TD-TC-025770.step1.return.json, TD-TC-025770.step2.void-return.json<br>TC-025771 → TD-TC-025771.step1.return.json, TD-TC-025771.step2.void-return.json<br>TC-025773 → TD-TC-025773.step1.return.json, TD-TC-025773.step2.void-return.json, TD-TC-025773.step3.void-return.json<br>TC-025779 → TD-TC-025779.step1.return.json, TD-TC-025779.step2.void-return.json<br>TC-025780 → TD-TC-025780.step1.return.json, TD-TC-025780.step2.void-return.json<br>TC-025782 → TD-TC-025782.step1.return.json, TD-TC-025782.step2.void-return.json, TD-TC-025782.step3.void-return.json<br>TC-025788 → TD-TC-025788.step1.return.json, TD-TC-025788.step2.void-return.json<br>TC-025789 → TD-TC-025789.step1.return.json, TD-TC-025789.step2.void-return.json<br>TC-025791 → TD-TC-025791.step1.return.json, TD-TC-025791.step2.void-return.json, TD-TC-025791.step3.void-return.json<br>TC-025797 → TD-TC-025797.step1.return.json, TD-TC-025797.step2.void-return.json<br>TC-025798 → TD-TC-025798.step1.return.json, TD-TC-025798.step2.void-return.json<br>TC-025800 → TD-TC-025800.step1.return.json, TD-TC-025800.step2.void-return.json, TD-TC-025800.step3.void-return.json<br>TC-025805 → TD-TC-025805.step1.return.json, TD-TC-025805.step2.void-return.json<br>TC-025806 → TD-TC-025806.step1.return.json, TD-TC-025806.step2.void-return.json<br>TC-025808 → TD-TC-025808.step1.return.json, TD-TC-025808.step2.void-return.json, TD-TC-025808.step3.void-return.json<br>TC-025842 → TD-TC-025842.step1.purchase.json, TD-TC-025842.step2.reversal.json, TD-TC-025842.step3.reversal.json<br>TC-025845 → TD-TC-025845.step1.purchase.json, TD-TC-025845.step2.reversal.json, TD-TC-025845.step3.reversal.json<br>TC-025848 → TD-TC-025848.step1.purchase.json, TD-TC-025848.step2.reversal.json, TD-TC-025848.step3.reversal.json<br>TC-025851 → TD-TC-025851.step1.purchase.json, TD-TC-025851.step2.reversal.json, TD-TC-025851.step3.reversal.json<br>TC-025854 → TD-TC-025854.step1.purchase.json, TD-TC-025854.step2.reversal.json, TD-TC-025854.step3.reversal.json<br>TC-025871 → TD-TC-025871.json<br>TC-025872 → TD-TC-025872.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-025458.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025459** (BR32_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025459.step1.purchase.json`, `TD-TC-025459.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025459.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5533085830746679`**<br>• **Card Discretionary Block Data** = **`27011011502604014810`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254591`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025459.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5533085830746679`**<br>• **Card Discretionary Block Data** = **`2701`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254591`**<br>• **Approval Number** = **`RBE9IB`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-025459.step1.purchase.json line 10](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025459.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-025580 → TD-TC-025580.step1.purchase.json, TD-TC-025580.step2.reversal.json<br>TC-025581 → TD-TC-025581.step1.purchase.json, TD-TC-025581.step2.reversal.json<br>TC-025582 → TD-TC-025582.step1.purchase.json, TD-TC-025582.step2.timeout-reversal.json<br>TC-025583 → TD-TC-025583.step1.purchase.json, TD-TC-025583.step2.timeout-reversal.json<br>TC-025588 → TD-TC-025588.step1.purchase.json, TD-TC-025588.step2.timeout-reversal.json, TD-TC-025588.step3.timeout-reversal.json<br>TC-025589 → TD-TC-025589.step1.purchase.json, TD-TC-025589.step2.timeout-reversal.json<br>TC-025647 → TD-TC-025647.step1.moto-purchase.json, TD-TC-025647.step2.moto-reversal.json<br>TC-025648 → TD-TC-025648.step1.moto-purchase.json, TD-TC-025648.step2.moto-reversal.json<br>TC-025649 → TD-TC-025649.step1.moto-purchase.json, TD-TC-025649.step2.timeout-reversal.json<br>TC-025650 → TD-TC-025650.step1.moto-purchase.json, TD-TC-025650.step2.timeout-reversal.json<br>TC-025654 → TD-TC-025654.step1.moto-purchase.json, TD-TC-025654.step2.moto-reversal.json, TD-TC-025654.step3.moto-reversal.json<br>TC-025655 → TD-TC-025655.step1.moto-purchase.json, TD-TC-025655.step2.timeout-reversal.json, TD-TC-025655.step3.timeout-reversal.json<br>TC-025714 → TD-TC-025714.step1.auth-only.json, TD-TC-025714.step2.completion.json<br>TC-025715 → TD-TC-025715.step1.auth-only.json, TD-TC-025715.step2.completion.json<br>TC-025723 → TD-TC-025723.step1.auth-only.json, TD-TC-025723.step2.completion.json<br>TC-025752 → TD-TC-025752.step1.moto-auth-only.json, TD-TC-025752.step2.completion.json<br>TC-025753 → TD-TC-025753.step1.moto-auth-only.json, TD-TC-025753.step2.completion.json<br>TC-025757 → TD-TC-025757.step1.moto-auth-only.json, TD-TC-025757.step2.completion.json<br>TC-025797 → TD-TC-025797.step1.return.json, TD-TC-025797.step2.void-return.json<br>TC-025798 → TD-TC-025798.step1.return.json, TD-TC-025798.step2.void-return.json<br>TC-025800 → TD-TC-025800.step1.return.json, TD-TC-025800.step2.void-return.json, TD-TC-025800.step3.void-return.json<br>TC-025871 → TD-TC-025871.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025580** (BR32_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025580.step1.purchase.json`, `TD-TC-025580.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025580.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5532704163198859`**<br>• **Card Discretionary Block Data** = **`0429`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`255801`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-025580.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5532704163198859`**<br>• **Card Discretionary Block Data** = **`0429`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`3L8E8M`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-025580.step1.purchase.json line 27](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025580.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-025871 → TD-TC-025871.json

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
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025871** (BR32_TS21_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Merchandise Return Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-025871.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `050`<br>• **Account Number** = **`5532682135545722`**<br>• **Card Discretionary Block Data** = **`1129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** This step is a Credential on File transaction. Table 030 identifies the device class, presentation data, security condition and terminal type, and ATL105 requires it for all EMV and all Credential on File transactions. ⚠️<br>• **Actual** = `tables sent: 005, 031` ⚠️<br>• **Expected** = Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Corrected version.** Add Table 030 (10 digits, values from Appendix Q) for the certified terminal.<br><br>**Check by hand:** step 1, [TD-TC-025871.json line 27](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025871.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-025873 → TD-TC-025873.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025873** (BR32_TS89_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary SAMPLE Petroleum POS Magnetic Stripe Merchandise Return Required field Prompt Code omitted → declined"*<br>**Goal:** Required field Prompt Code omitted<br>**File:** `TD-TC-025873.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `084`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`KC47645707001`**<br>• **Account Number** = **`5561399697996995`**<br>• **Card Discretionary Block Data** = **`31101013602443581710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`258731`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-025873.json line 24](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025873.json#L24>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**268 TCs** (Main)<br>TC-025448 → TD-TC-025448.json<br>TC-025449 → TD-TC-025449.json<br>TC-025450 → TD-TC-025450.json<br>TC-025451 → TD-TC-025451.json<br>TC-025452 → TD-TC-025452.json<br>TC-025454 → TD-TC-025454.json<br>TC-025455 → TD-TC-025455.json<br>TC-025456 → TD-TC-025456.json<br>TC-025457 → TD-TC-025457.json<br>TC-025462 → TD-TC-025462.json<br>TC-025464 → TD-TC-025464.json<br>TC-025465 → TD-TC-025465.json<br>TC-025466 → TD-TC-025466.step1.purchase.json, TD-TC-025466.step2.reversal.json<br>TC-025467 → TD-TC-025467.step1.purchase.json, TD-TC-025467.step2.timeout-reversal.json<br>TC-025470 → TD-TC-025470.step1.purchase.json, TD-TC-025470.step2.timeout-reversal.json<br>TC-025471 → TD-TC-025471.step1.purchase.json, TD-TC-025471.step2.timeout-reversal.json<br>TC-025472 → TD-TC-025472.step1.purchase.json, TD-TC-025472.step2.timeout-reversal.json, TD-TC-025472.step3.timeout-reversal.json, TD-TC-025472.step4.timeout-reversal.json<br>TC-025473 → TD-TC-025473.step1.purchase.json, TD-TC-025473.step2.reversal.json, TD-TC-025473.step3.totals.json<br>TC-025474 → TD-TC-025474.step1.purchase.json, TD-TC-025474.step2.totals.json<br>TC-025475 → TD-TC-025475.json<br>TC-025476 → TD-TC-025476.json<br>TC-025478 → TD-TC-025478.json<br>TC-025480 → TD-TC-025480.json<br>TC-025481 → TD-TC-025481.json<br>TC-025482 → TD-TC-025482.json<br>TC-025483 → TD-TC-025483.json<br>TC-025484 → TD-TC-025484.json<br>TC-025486 → TD-TC-025486.json<br>TC-025487 → TD-TC-025487.json<br>TC-025488 → TD-TC-025488.json<br>TC-025489 → TD-TC-025489.json<br>TC-025494 → TD-TC-025494.json<br>TC-025496 → TD-TC-025496.json<br>TC-025497 → TD-TC-025497.json<br>TC-025498 → TD-TC-025498.step1.purchase.json, TD-TC-025498.step2.reversal.json<br>TC-025499 → TD-TC-025499.step1.purchase.json, TD-TC-025499.step2.timeout-reversal.json<br>TC-025502 → TD-TC-025502.step1.purchase.json, TD-TC-025502.step2.timeout-reversal.json<br>TC-025503 → TD-TC-025503.step1.purchase.json, TD-TC-025503.step2.timeout-reversal.json<br>TC-025504 → TD-TC-025504.step1.purchase.json, TD-TC-025504.step2.timeout-reversal.json, TD-TC-025504.step3.timeout-reversal.json, TD-TC-025504.step4.timeout-reversal.json<br>TC-025505 → TD-TC-025505.step1.purchase.json, TD-TC-025505.step2.reversal.json, TD-TC-025505.step3.totals.json<br>TC-025506 → TD-TC-025506.step1.purchase.json, TD-TC-025506.step2.totals.json<br>TC-025507 → TD-TC-025507.json<br>TC-025508 → TD-TC-025508.json<br>TC-025510 → TD-TC-025510.json<br>TC-025511 → TD-TC-025511.json<br>TC-025512 → TD-TC-025512.json<br>TC-025513 → TD-TC-025513.json<br>TC-025514 → TD-TC-025514.json<br>TC-025516 → TD-TC-025516.json<br>TC-025517 → TD-TC-025517.json<br>TC-025518 → TD-TC-025518.json<br>TC-025519 → TD-TC-025519.json<br>TC-025524 → TD-TC-025524.json<br>TC-025526 → TD-TC-025526.json<br>TC-025527 → TD-TC-025527.json<br>TC-025528 → TD-TC-025528.step1.purchase.json, TD-TC-025528.step2.reversal.json<br>TC-025529 → TD-TC-025529.step1.purchase.json, TD-TC-025529.step2.timeout-reversal.json<br>TC-025532 → TD-TC-025532.step1.purchase.json, TD-TC-025532.step2.timeout-reversal.json<br>TC-025533 → TD-TC-025533.step1.purchase.json, TD-TC-025533.step2.timeout-reversal.json<br>TC-025534 → TD-TC-025534.step1.purchase.json, TD-TC-025534.step2.timeout-reversal.json, TD-TC-025534.step3.timeout-reversal.json, TD-TC-025534.step4.timeout-reversal.json<br>TC-025535 → TD-TC-025535.step1.purchase.json, TD-TC-025535.step2.reversal.json, TD-TC-025535.step3.totals.json<br>TC-025536 → TD-TC-025536.step1.purchase.json, TD-TC-025536.step2.totals.json<br>TC-025537 → TD-TC-025537.json<br>TC-025538 → TD-TC-025538.json<br>TC-025540 → TD-TC-025540.json<br>TC-025541 → TD-TC-025541.json<br>TC-025542 → TD-TC-025542.json<br>TC-025543 → TD-TC-025543.json<br>TC-025544 → TD-TC-025544.json<br>TC-025546 → TD-TC-025546.json<br>TC-025547 → TD-TC-025547.json<br>TC-025548 → TD-TC-025548.json<br>TC-025549 → TD-TC-025549.json<br>TC-025554 → TD-TC-025554.json<br>TC-025556 → TD-TC-025556.json<br>TC-025557 → TD-TC-025557.json<br>TC-025558 → TD-TC-025558.step1.purchase.json, TD-TC-025558.step2.reversal.json<br>TC-025559 → TD-TC-025559.step1.purchase.json, TD-TC-025559.step2.timeout-reversal.json<br>TC-025562 → TD-TC-025562.step1.purchase.json, TD-TC-025562.step2.timeout-reversal.json<br>TC-025563 → TD-TC-025563.step1.purchase.json, TD-TC-025563.step2.timeout-reversal.json<br>TC-025564 → TD-TC-025564.step1.purchase.json, TD-TC-025564.step2.timeout-reversal.json, TD-TC-025564.step3.timeout-reversal.json, TD-TC-025564.step4.timeout-reversal.json<br>TC-025565 → TD-TC-025565.step1.purchase.json, TD-TC-025565.step2.reversal.json, TD-TC-025565.step3.totals.json<br>TC-025566 → TD-TC-025566.step1.purchase.json, TD-TC-025566.step2.totals.json<br>TC-025567 → TD-TC-025567.json<br>TC-025568 → TD-TC-025568.json<br>TC-025570 → TD-TC-025570.json<br>TC-025571 → TD-TC-025571.json<br>TC-025572 → TD-TC-025572.json<br>TC-025573 → TD-TC-025573.json<br>TC-025574 → TD-TC-025574.json<br>TC-025576 → TD-TC-025576.json<br>TC-025577 → TD-TC-025577.json<br>TC-025578 → TD-TC-025578.json<br>TC-025579 → TD-TC-025579.json<br>TC-025584 → TD-TC-025584.json<br>TC-025585 → TD-TC-025585.json<br>TC-025586 → TD-TC-025586.step1.purchase.json, TD-TC-025586.step2.reversal.json<br>TC-025587 → TD-TC-025587.step1.purchase.json, TD-TC-025587.step2.timeout-reversal.json<br>TC-025590 → TD-TC-025590.step1.purchase.json, TD-TC-025590.step2.timeout-reversal.json<br>TC-025591 → TD-TC-025591.step1.purchase.json, TD-TC-025591.step2.timeout-reversal.json<br>TC-025592 → TD-TC-025592.step1.purchase.json, TD-TC-025592.step2.timeout-reversal.json, TD-TC-025592.step3.timeout-reversal.json, TD-TC-025592.step4.timeout-reversal.json<br>TC-025593 → TD-TC-025593.step1.purchase.json, TD-TC-025593.step2.reversal.json, TD-TC-025593.step3.totals.json<br>TC-025594 → TD-TC-025594.step1.purchase.json, TD-TC-025594.step2.totals.json<br>TC-025595 → TD-TC-025595.json<br>TC-025596 → TD-TC-025596.json<br>TC-025599 → TD-TC-025599.json<br>TC-025600 → TD-TC-025600.json<br>TC-025601 → TD-TC-025601.json<br>TC-025602 → TD-TC-025602.json<br>TC-025603 → TD-TC-025603.json<br>TC-025604 → TD-TC-025604.json<br>TC-025606 → TD-TC-025606.json<br>TC-025607 → TD-TC-025607.json<br>TC-025608 → TD-TC-025608.json<br>TC-025609 → TD-TC-025609.json<br>TC-025614 → TD-TC-025614.json<br>TC-025616 → TD-TC-025616.json<br>TC-025617 → TD-TC-025617.json<br>TC-025618 → TD-TC-025618.step1.purchase.json, TD-TC-025618.step2.reversal.json<br>TC-025619 → TD-TC-025619.step1.purchase.json, TD-TC-025619.step2.timeout-reversal.json<br>TC-025622 → TD-TC-025622.step1.purchase.json, TD-TC-025622.step2.timeout-reversal.json<br>TC-025623 → TD-TC-025623.step1.purchase.json, TD-TC-025623.step2.timeout-reversal.json<br>TC-025624 → TD-TC-025624.step1.purchase.json, TD-TC-025624.step2.timeout-reversal.json, TD-TC-025624.step3.timeout-reversal.json, TD-TC-025624.step4.timeout-reversal.json<br>TC-025625 → TD-TC-025625.step1.purchase.json, TD-TC-025625.step2.reversal.json, TD-TC-025625.step3.totals.json<br>TC-025626 → TD-TC-025626.step1.purchase.json, TD-TC-025626.step2.totals.json<br>TC-025627 → TD-TC-025627.json<br>TC-025628 → TD-TC-025628.json<br>TC-025630 → TD-TC-025630.step1.moto-purchase.json, TD-TC-025630.step2.moto-reversal.json<br>TC-025631 → TD-TC-025631.json<br>TC-025636 → TD-TC-025636.json<br>TC-025637 → TD-TC-025637.step1.moto-purchase.json, TD-TC-025637.step2.moto-reversal.json<br>TC-025638 → TD-TC-025638.step1.moto-purchase.json, TD-TC-025638.step2.timeout-reversal.json<br>TC-025641 → TD-TC-025641.step1.moto-purchase.json, TD-TC-025641.step2.timeout-reversal.json<br>TC-025642 → TD-TC-025642.step1.moto-purchase.json, TD-TC-025642.step2.moto-reversal.json, TD-TC-025642.step3.totals.json<br>TC-025643 → TD-TC-025643.step1.moto-purchase.json, TD-TC-025643.step2.totals.json<br>TC-025646 → TD-TC-025646.json<br>TC-025651 → TD-TC-025651.json<br>TC-025652 → TD-TC-025652.step1.moto-purchase.json, TD-TC-025652.step2.moto-reversal.json<br>TC-025653 → TD-TC-025653.step1.moto-purchase.json, TD-TC-025653.step2.timeout-reversal.json<br>TC-025656 → TD-TC-025656.step1.moto-purchase.json, TD-TC-025656.step2.timeout-reversal.json<br>TC-025657 → TD-TC-025657.step1.moto-purchase.json, TD-TC-025657.step2.moto-reversal.json, TD-TC-025657.step3.totals.json<br>TC-025658 → TD-TC-025658.step1.moto-purchase.json, TD-TC-025658.step2.totals.json<br>TC-025660 → TD-TC-025660.step1.auth-only.json, TD-TC-025660.step2.completion.json<br>TC-025661 → TD-TC-025661.json<br>TC-025664 → TD-TC-025664.step1.auth-only.json, TD-TC-025664.step2.completion.json<br>TC-025665 → TD-TC-025665.step1.auth-only.json, TD-TC-025665.step2.completion.json, TD-TC-025665.step3.reversal.json<br>TC-025666 → TD-TC-025666.step1.auth-only.json, TD-TC-025666.step2.completion.json, TD-TC-025666.step3.timeout-reversal.json<br>TC-025667 → TD-TC-025667.step1.auth-only.json, TD-TC-025667.step2.completion.json<br>TC-025668 → TD-TC-025668.step1.auth-only.json, TD-TC-025668.step2.completion.json<br>TC-025669 → TD-TC-025669.step1.auth-only.json, TD-TC-025669.step2.completion.json, TD-TC-025669.step3.totals.json<br>TC-025670 → TD-TC-025670.step1.auth-only.json, TD-TC-025670.step2.totals.json<br>TC-025674 → TD-TC-025674.json<br>TC-025677 → TD-TC-025677.step1.auth-only.json, TD-TC-025677.step2.completion.json<br>TC-025678 → TD-TC-025678.step1.auth-only.json, TD-TC-025678.step2.completion.json, TD-TC-025678.step3.reversal.json<br>TC-025679 → TD-TC-025679.step1.auth-only.json, TD-TC-025679.step2.completion.json, TD-TC-025679.step3.timeout-reversal.json<br>TC-025680 → TD-TC-025680.step1.auth-only.json, TD-TC-025680.step2.completion.json<br>TC-025681 → TD-TC-025681.step1.auth-only.json, TD-TC-025681.step2.completion.json<br>TC-025682 → TD-TC-025682.step1.auth-only.json, TD-TC-025682.step2.completion.json, TD-TC-025682.step3.totals.json<br>TC-025683 → TD-TC-025683.step1.auth-only.json, TD-TC-025683.step2.totals.json<br>TC-025687 → TD-TC-025687.json<br>TC-025690 → TD-TC-025690.step1.auth-only.json, TD-TC-025690.step2.completion.json<br>TC-025691 → TD-TC-025691.step1.auth-only.json, TD-TC-025691.step2.completion.json, TD-TC-025691.step3.reversal.json<br>TC-025692 → TD-TC-025692.step1.auth-only.json, TD-TC-025692.step2.completion.json, TD-TC-025692.step3.timeout-reversal.json<br>TC-025693 → TD-TC-025693.step1.auth-only.json, TD-TC-025693.step2.completion.json<br>TC-025694 → TD-TC-025694.step1.auth-only.json, TD-TC-025694.step2.completion.json<br>TC-025695 → TD-TC-025695.step1.auth-only.json, TD-TC-025695.step2.completion.json, TD-TC-025695.step3.totals.json<br>TC-025696 → TD-TC-025696.step1.auth-only.json, TD-TC-025696.step2.totals.json<br>TC-025700 → TD-TC-025700.json<br>TC-025703 → TD-TC-025703.step1.auth-only.json, TD-TC-025703.step2.completion.json<br>TC-025704 → TD-TC-025704.step1.auth-only.json, TD-TC-025704.step2.completion.json, TD-TC-025704.step3.reversal.json<br>TC-025705 → TD-TC-025705.step1.auth-only.json, TD-TC-025705.step2.completion.json, TD-TC-025705.step3.timeout-reversal.json<br>TC-025706 → TD-TC-025706.step1.auth-only.json, TD-TC-025706.step2.completion.json<br>TC-025707 → TD-TC-025707.step1.auth-only.json, TD-TC-025707.step2.completion.json<br>TC-025708 → TD-TC-025708.step1.auth-only.json, TD-TC-025708.step2.completion.json, TD-TC-025708.step3.totals.json<br>TC-025709 → TD-TC-025709.step1.auth-only.json, TD-TC-025709.step2.totals.json<br>TC-025713 → TD-TC-025713.json<br>TC-025716 → TD-TC-025716.step1.auth-only.json, TD-TC-025716.step2.completion.json<br>TC-025717 → TD-TC-025717.step1.auth-only.json, TD-TC-025717.step2.completion.json, TD-TC-025717.step3.reversal.json<br>TC-025718 → TD-TC-025718.step1.auth-only.json, TD-TC-025718.step2.completion.json, TD-TC-025718.step3.timeout-reversal.json<br>TC-025719 → TD-TC-025719.step1.auth-only.json, TD-TC-025719.step2.completion.json<br>TC-025720 → TD-TC-025720.step1.auth-only.json, TD-TC-025720.step2.completion.json<br>TC-025721 → TD-TC-025721.step1.auth-only.json, TD-TC-025721.step2.completion.json, TD-TC-025721.step3.totals.json<br>TC-025722 → TD-TC-025722.step1.auth-only.json, TD-TC-025722.step2.totals.json<br>TC-025725 → TD-TC-025725.json<br>TC-025728 → TD-TC-025728.step1.auth-only.json, TD-TC-025728.step2.completion.json<br>TC-025729 → TD-TC-025729.step1.auth-only.json, TD-TC-025729.step2.completion.json, TD-TC-025729.step3.reversal.json<br>TC-025730 → TD-TC-025730.step1.auth-only.json, TD-TC-025730.step2.completion.json, TD-TC-025730.step3.timeout-reversal.json<br>TC-025731 → TD-TC-025731.step1.auth-only.json, TD-TC-025731.step2.completion.json<br>TC-025732 → TD-TC-025732.step1.auth-only.json, TD-TC-025732.step2.completion.json<br>TC-025733 → TD-TC-025733.step1.auth-only.json, TD-TC-025733.step2.completion.json, TD-TC-025733.step3.totals.json<br>TC-025734 → TD-TC-025734.step1.auth-only.json, TD-TC-025734.step2.totals.json<br>TC-025738 → TD-TC-025738.json<br>TC-025741 → TD-TC-025741.step1.moto-auth-only.json, TD-TC-025741.step2.completion.json<br>TC-025742 → TD-TC-025742.step1.moto-auth-only.json, TD-TC-025742.step2.completion.json, TD-TC-025742.step3.totals.json<br>TC-025743 → TD-TC-025743.step1.moto-auth-only.json, TD-TC-025743.step2.totals.json<br>TC-025751 → TD-TC-025751.json<br>TC-025754 → TD-TC-025754.step1.moto-auth-only.json, TD-TC-025754.step2.completion.json<br>TC-025755 → TD-TC-025755.step1.moto-auth-only.json, TD-TC-025755.step2.completion.json, TD-TC-025755.step3.totals.json<br>TC-025756 → TD-TC-025756.step1.moto-auth-only.json, TD-TC-025756.step2.totals.json<br>TC-025759 → TD-TC-025759.step1.return.json, TD-TC-025759.step2.void-return.json<br>TC-025760 → TD-TC-025760.json<br>TC-025763 → TD-TC-025763.step1.return.json, TD-TC-025763.step2.void-return.json<br>TC-025765 → TD-TC-025765.step1.return.json, TD-TC-025765.step2.void-return.json, TD-TC-025765.step3.totals.json<br>TC-025766 → TD-TC-025766.step1.return.json, TD-TC-025766.step2.totals.json<br>TC-025769 → TD-TC-025769.json<br>TC-025772 → TD-TC-025772.step1.return.json, TD-TC-025772.step2.void-return.json<br>TC-025774 → TD-TC-025774.step1.return.json, TD-TC-025774.step2.void-return.json, TD-TC-025774.step3.totals.json<br>TC-025775 → TD-TC-025775.step1.return.json, TD-TC-025775.step2.totals.json<br>TC-025778 → TD-TC-025778.json<br>TC-025781 → TD-TC-025781.step1.return.json, TD-TC-025781.step2.void-return.json<br>TC-025783 → TD-TC-025783.step1.return.json, TD-TC-025783.step2.void-return.json, TD-TC-025783.step3.totals.json<br>TC-025784 → TD-TC-025784.step1.return.json, TD-TC-025784.step2.totals.json<br>TC-025787 → TD-TC-025787.json<br>TC-025790 → TD-TC-025790.step1.return.json, TD-TC-025790.step2.void-return.json<br>TC-025792 → TD-TC-025792.step1.return.json, TD-TC-025792.step2.void-return.json, TD-TC-025792.step3.totals.json<br>TC-025793 → TD-TC-025793.step1.return.json, TD-TC-025793.step2.totals.json<br>TC-025796 → TD-TC-025796.json<br>TC-025799 → TD-TC-025799.step1.return.json, TD-TC-025799.step2.void-return.json<br>TC-025801 → TD-TC-025801.step1.return.json, TD-TC-025801.step2.void-return.json, TD-TC-025801.step3.totals.json<br>TC-025802 → TD-TC-025802.step1.return.json, TD-TC-025802.step2.totals.json<br>TC-025804 → TD-TC-025804.json<br>TC-025807 → TD-TC-025807.step1.return.json, TD-TC-025807.step2.void-return.json<br>TC-025809 → TD-TC-025809.step1.return.json, TD-TC-025809.step2.void-return.json, TD-TC-025809.step3.totals.json<br>TC-025810 → TD-TC-025810.step1.return.json, TD-TC-025810.step2.totals.json<br>TC-025813 → TD-TC-025813.json<br>TC-025814 → TD-TC-025814.step1.account-verification.json, TD-TC-025814.step2.totals.json<br>TC-025817 → TD-TC-025817.json<br>TC-025818 → TD-TC-025818.step1.account-verification.json, TD-TC-025818.step2.totals.json<br>TC-025821 → TD-TC-025821.json<br>TC-025822 → TD-TC-025822.step1.account-verification.json, TD-TC-025822.step2.totals.json<br>TC-025825 → TD-TC-025825.json<br>TC-025826 → TD-TC-025826.step1.account-verification.json, TD-TC-025826.step2.totals.json<br>TC-025829 → TD-TC-025829.json<br>TC-025830 → TD-TC-025830.step1.account-verification.json, TD-TC-025830.step2.totals.json<br>TC-025832 → TD-TC-025832.json<br>TC-025833 → TD-TC-025833.step1.account-verification.json, TD-TC-025833.step2.totals.json<br>TC-025836 → TD-TC-025836.json<br>TC-025837 → TD-TC-025837.json<br>TC-025838 → TD-TC-025838.json<br>TC-025839 → TD-TC-025839.json<br>TC-025840 → TD-TC-025840.json<br>TC-025841 → TD-TC-025841.json<br>TC-025844 → TD-TC-025844.json<br>TC-025847 → TD-TC-025847.json<br>TC-025850 → TD-TC-025850.json<br>TC-025853 → TD-TC-025853.json<br>TC-025856 → TD-TC-025856.json<br>TC-025858 → TD-TC-025858.json<br>TC-025860 → TD-TC-025860.json<br>TC-025862 → TD-TC-025862.json<br>TC-025864 → TD-TC-025864.json<br>TC-025866 → TD-TC-025866.json<br>TC-025867 → TD-TC-025867.json<br>TC-025868 → TD-TC-025868.json<br>TC-025869 → TD-TC-025869.json<br>TC-025870 → TD-TC-025870.json<br>TC-025877 → TD-TC-025877.json<br>TC-025878 → TD-TC-025878.json<br>TC-025879 → TD-TC-025879.json<br>TC-025880 → TD-TC-025880.json<br>TC-025881 → TD-TC-025881.json<br>TC-025882 → TD-TC-025882.json<br>TC-025883 → TD-TC-025883.json<br>TC-025884 → TD-TC-025884.json<br>TC-025885 → TD-TC-025885.json<br>TC-025886 → TD-TC-025886.json<br>TC-025887 → TD-TC-025887.json<br>TC-025888 → TD-TC-025888.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0050' has Card Type '050', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-025447.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025448** (BR32_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025448.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050` ⚠️<br>• **Account Number** = **`5568213367824523`**<br>• **Card Discretionary Block Data** = **`32121018366515189110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254481`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0050' has Card Type '050', not 020 (Credit). ⚠️<br>• **Actual** = `0050` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '050' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-025448.json line 10](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025448.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**46 TCs** (Main)<br>TC-025570 → TD-TC-025570.json<br>TC-025571 → TD-TC-025571.json<br>TC-025572 → TD-TC-025572.json<br>TC-025573 → TD-TC-025573.json<br>TC-025574 → TD-TC-025574.json<br>TC-025576 → TD-TC-025576.json<br>TC-025577 → TD-TC-025577.json<br>TC-025578 → TD-TC-025578.json<br>TC-025579 → TD-TC-025579.json<br>TC-025584 → TD-TC-025584.json<br>TC-025585 → TD-TC-025585.json<br>TC-025586 → TD-TC-025586.step1.purchase.json, TD-TC-025586.step2.reversal.json<br>TC-025587 → TD-TC-025587.step1.purchase.json, TD-TC-025587.step2.timeout-reversal.json<br>TC-025590 → TD-TC-025590.step1.purchase.json, TD-TC-025590.step2.timeout-reversal.json<br>TC-025591 → TD-TC-025591.step1.purchase.json, TD-TC-025591.step2.timeout-reversal.json<br>TC-025592 → TD-TC-025592.step1.purchase.json, TD-TC-025592.step2.timeout-reversal.json, TD-TC-025592.step3.timeout-reversal.json, TD-TC-025592.step4.timeout-reversal.json<br>TC-025593 → TD-TC-025593.step1.purchase.json, TD-TC-025593.step2.reversal.json, TD-TC-025593.step3.totals.json<br>TC-025594 → TD-TC-025594.step1.purchase.json, TD-TC-025594.step2.totals.json<br>TC-025595 → TD-TC-025595.json<br>TC-025596 → TD-TC-025596.json<br>TC-025599 → TD-TC-025599.json<br>TC-025646 → TD-TC-025646.json<br>TC-025651 → TD-TC-025651.json<br>TC-025652 → TD-TC-025652.step1.moto-purchase.json, TD-TC-025652.step2.moto-reversal.json<br>TC-025653 → TD-TC-025653.step1.moto-purchase.json, TD-TC-025653.step2.timeout-reversal.json<br>TC-025656 → TD-TC-025656.step1.moto-purchase.json, TD-TC-025656.step2.timeout-reversal.json<br>TC-025657 → TD-TC-025657.step1.moto-purchase.json, TD-TC-025657.step2.moto-reversal.json, TD-TC-025657.step3.totals.json<br>TC-025658 → TD-TC-025658.step1.moto-purchase.json, TD-TC-025658.step2.totals.json<br>TC-025713 → TD-TC-025713.json<br>TC-025716 → TD-TC-025716.step1.auth-only.json, TD-TC-025716.step2.completion.json<br>TC-025717 → TD-TC-025717.step1.auth-only.json, TD-TC-025717.step2.completion.json, TD-TC-025717.step3.reversal.json<br>TC-025718 → TD-TC-025718.step1.auth-only.json, TD-TC-025718.step2.completion.json, TD-TC-025718.step3.timeout-reversal.json<br>TC-025719 → TD-TC-025719.step1.auth-only.json, TD-TC-025719.step2.completion.json<br>TC-025720 → TD-TC-025720.step1.auth-only.json, TD-TC-025720.step2.completion.json<br>TC-025721 → TD-TC-025721.step1.auth-only.json, TD-TC-025721.step2.completion.json, TD-TC-025721.step3.totals.json<br>TC-025722 → TD-TC-025722.step1.auth-only.json, TD-TC-025722.step2.totals.json<br>TC-025751 → TD-TC-025751.json<br>TC-025754 → TD-TC-025754.step1.moto-auth-only.json, TD-TC-025754.step2.completion.json<br>TC-025755 → TD-TC-025755.step1.moto-auth-only.json, TD-TC-025755.step2.completion.json, TD-TC-025755.step3.totals.json<br>TC-025756 → TD-TC-025756.step1.moto-auth-only.json, TD-TC-025756.step2.totals.json<br>TC-025796 → TD-TC-025796.json<br>TC-025799 → TD-TC-025799.step1.return.json, TD-TC-025799.step2.void-return.json<br>TC-025801 → TD-TC-025801.step1.return.json, TD-TC-025801.step2.void-return.json, TD-TC-025801.step3.totals.json<br>TC-025802 → TD-TC-025802.step1.return.json, TD-TC-025802.step2.totals.json<br>TC-025829 → TD-TC-025829.json<br>TC-025830 → TD-TC-025830.step1.account-verification.json, TD-TC-025830.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5562400006730684`**<br>• **Card Discretionary Block Data** = **`0628`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`255701`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-025570.json line 27](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025570.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**42 TCs** (Main)<br>TC-025474 → TD-TC-025474.step1.purchase.json, TD-TC-025474.step2.totals.json<br>TC-025506 → TD-TC-025506.step1.purchase.json, TD-TC-025506.step2.totals.json<br>TC-025536 → TD-TC-025536.step1.purchase.json, TD-TC-025536.step2.totals.json<br>TC-025566 → TD-TC-025566.step1.purchase.json, TD-TC-025566.step2.totals.json<br>TC-025594 → TD-TC-025594.step1.purchase.json, TD-TC-025594.step2.totals.json<br>TC-025626 → TD-TC-025626.step1.purchase.json, TD-TC-025626.step2.totals.json<br>TC-025643 → TD-TC-025643.step1.moto-purchase.json, TD-TC-025643.step2.totals.json<br>TC-025658 → TD-TC-025658.step1.moto-purchase.json, TD-TC-025658.step2.totals.json<br>TC-025669 → TD-TC-025669.step1.auth-only.json, TD-TC-025669.step2.completion.json, TD-TC-025669.step3.totals.json<br>TC-025670 → TD-TC-025670.step1.auth-only.json, TD-TC-025670.step2.totals.json<br>TC-025682 → TD-TC-025682.step1.auth-only.json, TD-TC-025682.step2.completion.json, TD-TC-025682.step3.totals.json<br>TC-025683 → TD-TC-025683.step1.auth-only.json, TD-TC-025683.step2.totals.json<br>TC-025695 → TD-TC-025695.step1.auth-only.json, TD-TC-025695.step2.completion.json, TD-TC-025695.step3.totals.json<br>TC-025696 → TD-TC-025696.step1.auth-only.json, TD-TC-025696.step2.totals.json<br>TC-025708 → TD-TC-025708.step1.auth-only.json, TD-TC-025708.step2.completion.json, TD-TC-025708.step3.totals.json<br>TC-025709 → TD-TC-025709.step1.auth-only.json, TD-TC-025709.step2.totals.json<br>TC-025721 → TD-TC-025721.step1.auth-only.json, TD-TC-025721.step2.completion.json, TD-TC-025721.step3.totals.json<br>TC-025722 → TD-TC-025722.step1.auth-only.json, TD-TC-025722.step2.totals.json<br>TC-025733 → TD-TC-025733.step1.auth-only.json, TD-TC-025733.step2.completion.json, TD-TC-025733.step3.totals.json<br>TC-025734 → TD-TC-025734.step1.auth-only.json, TD-TC-025734.step2.totals.json<br>TC-025742 → TD-TC-025742.step1.moto-auth-only.json, TD-TC-025742.step2.completion.json, TD-TC-025742.step3.totals.json<br>TC-025743 → TD-TC-025743.step1.moto-auth-only.json, TD-TC-025743.step2.totals.json<br>TC-025755 → TD-TC-025755.step1.moto-auth-only.json, TD-TC-025755.step2.completion.json, TD-TC-025755.step3.totals.json<br>TC-025756 → TD-TC-025756.step1.moto-auth-only.json, TD-TC-025756.step2.totals.json<br>TC-025765 → TD-TC-025765.step1.return.json, TD-TC-025765.step2.void-return.json, TD-TC-025765.step3.totals.json<br>TC-025766 → TD-TC-025766.step1.return.json, TD-TC-025766.step2.totals.json<br>TC-025774 → TD-TC-025774.step1.return.json, TD-TC-025774.step2.void-return.json, TD-TC-025774.step3.totals.json<br>TC-025775 → TD-TC-025775.step1.return.json, TD-TC-025775.step2.totals.json<br>TC-025783 → TD-TC-025783.step1.return.json, TD-TC-025783.step2.void-return.json, TD-TC-025783.step3.totals.json<br>TC-025784 → TD-TC-025784.step1.return.json, TD-TC-025784.step2.totals.json<br>TC-025792 → TD-TC-025792.step1.return.json, TD-TC-025792.step2.void-return.json, TD-TC-025792.step3.totals.json<br>TC-025793 → TD-TC-025793.step1.return.json, TD-TC-025793.step2.totals.json<br>TC-025801 → TD-TC-025801.step1.return.json, TD-TC-025801.step2.void-return.json, TD-TC-025801.step3.totals.json<br>TC-025802 → TD-TC-025802.step1.return.json, TD-TC-025802.step2.totals.json<br>TC-025809 → TD-TC-025809.step1.return.json, TD-TC-025809.step2.void-return.json, TD-TC-025809.step3.totals.json<br>TC-025810 → TD-TC-025810.step1.return.json, TD-TC-025810.step2.totals.json<br>TC-025814 → TD-TC-025814.step1.account-verification.json, TD-TC-025814.step2.totals.json<br>TC-025818 → TD-TC-025818.step1.account-verification.json, TD-TC-025818.step2.totals.json<br>TC-025822 → TD-TC-025822.step1.account-verification.json, TD-TC-025822.step2.totals.json<br>TC-025826 → TD-TC-025826.step1.account-verification.json, TD-TC-025826.step2.totals.json<br>TC-025830 → TD-TC-025830.step1.account-verification.json, TD-TC-025830.step2.totals.json<br>TC-025833 → TD-TC-025833.step1.account-verification.json, TD-TC-025833.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'PR  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025474** (BR32_TS1_TC26)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-025474.step1.purchase.json`, `TD-TC-025474.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025474.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568695975267949`**<br>• **Card Discretionary Block Data** = **`31081012490760018410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254741`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025474.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`OCWY3R2O`**<br>• **Software Version** = **`86BMG2BI`**<br>• **Firmware Version** = **`PEMJ9YZ1`**<br>• **Sequence Number** = **`254742`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`PR  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'PR  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `PR  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-025474.step2.totals.json line 20](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025474.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**3 TCs** (Main)<br>TC-025478 → TD-TC-025478.json<br>TC-025878 → TD-TC-025878.json<br>TC-025884 → TD-TC-025884.json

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
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025478** (BR32_TS1_TC29)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → approved"*<br>**Goal:** Happy path: Cancellation as described on p.85 (support to confirm)<br>**File:** `TD-TC-025478.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `S` + `050`<br>• **Account Number** = **`5569009608205194`**<br>• **Card Discretionary Block Data** = **`2702`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254781`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a cancellation. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-025478.json line 23](<../../../../30_11_11_full_run/sun_oil_proprietary/test_data/TD-TC-025478.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**135 TCs** (Main)<br>TC-025466 → TD-TC-025466.step1.purchase.json, TD-TC-025466.step2.reversal.json<br>TC-025467 → TD-TC-025467.step1.purchase.json, TD-TC-025467.step2.timeout-reversal.json<br>TC-025468 → TD-TC-025468.step1.purchase.json, TD-TC-025468.step2.timeout-reversal.json, TD-TC-025468.step3.timeout-reversal.json<br>TC-025470 → TD-TC-025470.step1.purchase.json, TD-TC-025470.step2.timeout-reversal.json<br>TC-025471 → TD-TC-025471.step1.purchase.json, TD-TC-025471.step2.timeout-reversal.json<br>TC-025472 → TD-TC-025472.step1.purchase.json, TD-TC-025472.step2.timeout-reversal.json, TD-TC-025472.step3.timeout-reversal.json, TD-TC-025472.step4.timeout-reversal.json<br>TC-025473 → TD-TC-025473.step1.purchase.json, TD-TC-025473.step2.reversal.json, TD-TC-025473.step3.totals.json<br>TC-025478 → TD-TC-025478.json<br>TC-025498 → TD-TC-025498.step1.purchase.json, TD-TC-025498.step2.reversal.json<br>TC-025499 → TD-TC-025499.step1.purchase.json, TD-TC-025499.step2.timeout-reversal.json<br>TC-025500 → TD-TC-025500.step1.purchase.json, TD-TC-025500.step2.timeout-reversal.json, TD-TC-025500.step3.timeout-reversal.json<br>TC-025502 → TD-TC-025502.step1.purchase.json, TD-TC-025502.step2.timeout-reversal.json<br>TC-025503 → TD-TC-025503.step1.purchase.json, TD-TC-025503.step2.timeout-reversal.json<br>TC-025504 → TD-TC-025504.step1.purchase.json, TD-TC-025504.step2.timeout-reversal.json, TD-TC-025504.step3.timeout-reversal.json, TD-TC-025504.step4.timeout-reversal.json<br>TC-025505 → TD-TC-025505.step1.purchase.json, TD-TC-025505.step2.reversal.json, TD-TC-025505.step3.totals.json<br>TC-025528 → TD-TC-025528.step1.purchase.json, TD-TC-025528.step2.reversal.json<br>TC-025529 → TD-TC-025529.step1.purchase.json, TD-TC-025529.step2.timeout-reversal.json<br>TC-025530 → TD-TC-025530.step1.purchase.json, TD-TC-025530.step2.timeout-reversal.json, TD-TC-025530.step3.timeout-reversal.json<br>TC-025532 → TD-TC-025532.step1.purchase.json, TD-TC-025532.step2.timeout-reversal.json<br>TC-025533 → TD-TC-025533.step1.purchase.json, TD-TC-025533.step2.timeout-reversal.json<br>TC-025534 → TD-TC-025534.step1.purchase.json, TD-TC-025534.step2.timeout-reversal.json, TD-TC-025534.step3.timeout-reversal.json, TD-TC-025534.step4.timeout-reversal.json<br>TC-025535 → TD-TC-025535.step1.purchase.json, TD-TC-025535.step2.reversal.json, TD-TC-025535.step3.totals.json<br>TC-025558 → TD-TC-025558.step1.purchase.json, TD-TC-025558.step2.reversal.json<br>TC-025559 → TD-TC-025559.step1.purchase.json, TD-TC-025559.step2.timeout-reversal.json<br>TC-025560 → TD-TC-025560.step1.purchase.json, TD-TC-025560.step2.timeout-reversal.json, TD-TC-025560.step3.timeout-reversal.json<br>TC-025562 → TD-TC-025562.step1.purchase.json, TD-TC-025562.step2.timeout-reversal.json<br>TC-025563 → TD-TC-025563.step1.purchase.json, TD-TC-025563.step2.timeout-reversal.json<br>TC-025564 → TD-TC-025564.step1.purchase.json, TD-TC-025564.step2.timeout-reversal.json, TD-TC-025564.step3.timeout-reversal.json, TD-TC-025564.step4.timeout-reversal.json<br>TC-025565 → TD-TC-025565.step1.purchase.json, TD-TC-025565.step2.reversal.json, TD-TC-025565.step3.totals.json<br>TC-025586 → TD-TC-025586.step1.purchase.json, TD-TC-025586.step2.reversal.json<br>TC-025587 → TD-TC-025587.step1.purchase.json, TD-TC-025587.step2.timeout-reversal.json<br>TC-025588 → TD-TC-025588.step1.purchase.json, TD-TC-025588.step2.timeout-reversal.json, TD-TC-025588.step3.timeout-reversal.json<br>TC-025590 → TD-TC-025590.step1.purchase.json, TD-TC-025590.step2.timeout-reversal.json<br>TC-025591 → TD-TC-025591.step1.purchase.json, TD-TC-025591.step2.timeout-reversal.json<br>TC-025592 → TD-TC-025592.step1.purchase.json, TD-TC-025592.step2.timeout-reversal.json, TD-TC-025592.step3.timeout-reversal.json, TD-TC-025592.step4.timeout-reversal.json<br>TC-025593 → TD-TC-025593.step1.purchase.json, TD-TC-025593.step2.reversal.json, TD-TC-025593.step3.totals.json<br>TC-025618 → TD-TC-025618.step1.purchase.json, TD-TC-025618.step2.reversal.json<br>TC-025619 → TD-TC-025619.step1.purchase.json, TD-TC-025619.step2.timeout-reversal.json<br>TC-025620 → TD-TC-025620.step1.purchase.json, TD-TC-025620.step2.timeout-reversal.json, TD-TC-025620.step3.timeout-reversal.json<br>TC-025622 → TD-TC-025622.step1.purchase.json, TD-TC-025622.step2.timeout-reversal.json<br>TC-025623 → TD-TC-025623.step1.purchase.json, TD-TC-025623.step2.timeout-reversal.json<br>TC-025624 → TD-TC-025624.step1.purchase.json, TD-TC-025624.step2.timeout-reversal.json, TD-TC-025624.step3.timeout-reversal.json, TD-TC-025624.step4.timeout-reversal.json<br>TC-025625 → TD-TC-025625.step1.purchase.json, TD-TC-025625.step2.reversal.json, TD-TC-025625.step3.totals.json<br>TC-025630 → TD-TC-025630.step1.moto-purchase.json, TD-TC-025630.step2.moto-reversal.json<br>TC-025637 → TD-TC-025637.step1.moto-purchase.json, TD-TC-025637.step2.moto-reversal.json<br>TC-025638 → TD-TC-025638.step1.moto-purchase.json, TD-TC-025638.step2.timeout-reversal.json<br>TC-025639 → TD-TC-025639.step1.moto-purchase.json, TD-TC-025639.step2.moto-reversal.json, TD-TC-025639.step3.moto-reversal.json<br>TC-025640 → TD-TC-025640.step1.moto-purchase.json, TD-TC-025640.step2.timeout-reversal.json, TD-TC-025640.step3.timeout-reversal.json<br>TC-025641 → TD-TC-025641.step1.moto-purchase.json, TD-TC-025641.step2.timeout-reversal.json<br>TC-025642 → TD-TC-025642.step1.moto-purchase.json, TD-TC-025642.step2.moto-reversal.json, TD-TC-025642.step3.totals.json<br>TC-025652 → TD-TC-025652.step1.moto-purchase.json, TD-TC-025652.step2.moto-reversal.json<br>TC-025653 → TD-TC-025653.step1.moto-purchase.json, TD-TC-025653.step2.timeout-reversal.json<br>TC-025654 → TD-TC-025654.step1.moto-purchase.json, TD-TC-025654.step2.moto-reversal.json, TD-TC-025654.step3.moto-reversal.json<br>TC-025655 → TD-TC-025655.step1.moto-purchase.json, TD-TC-025655.step2.timeout-reversal.json, TD-TC-025655.step3.timeout-reversal.json<br>TC-025656 → TD-TC-025656.step1.moto-purchase.json, TD-TC-025656.step2.timeout-reversal.json<br>TC-025657 → TD-TC-025657.step1.moto-purchase.json, TD-TC-025657.step2.moto-reversal.json, TD-TC-025657.step3.totals.json<br>TC-025665 → TD-TC-025665.step1.auth-only.json, TD-TC-025665.step2.completion.json, TD-TC-025665.step3.reversal.json<br>TC-025666 → TD-TC-025666.step1.auth-only.json, TD-TC-025666.step2.completion.json, TD-TC-025666.step3.timeout-reversal.json<br>TC-025678 → TD-TC-025678.step1.auth-only.json, TD-TC-025678.step2.completion.json, TD-TC-025678.step3.reversal.json<br>TC-025679 → TD-TC-025679.step1.auth-only.json, TD-TC-025679.step2.completion.json, TD-TC-025679.step3.timeout-reversal.json<br>TC-025691 → TD-TC-025691.step1.auth-only.json, TD-TC-025691.step2.completion.json, TD-TC-025691.step3.reversal.json<br>TC-025692 → TD-TC-025692.step1.auth-only.json, TD-TC-025692.step2.completion.json, TD-TC-025692.step3.timeout-reversal.json<br>TC-025704 → TD-TC-025704.step1.auth-only.json, TD-TC-025704.step2.completion.json, TD-TC-025704.step3.reversal.json<br>TC-025705 → TD-TC-025705.step1.auth-only.json, TD-TC-025705.step2.completion.json, TD-TC-025705.step3.timeout-reversal.json<br>TC-025717 → TD-TC-025717.step1.auth-only.json, TD-TC-025717.step2.completion.json, TD-TC-025717.step3.reversal.json<br>TC-025718 → TD-TC-025718.step1.auth-only.json, TD-TC-025718.step2.completion.json, TD-TC-025718.step3.timeout-reversal.json<br>TC-025729 → TD-TC-025729.step1.auth-only.json, TD-TC-025729.step2.completion.json, TD-TC-025729.step3.reversal.json<br>TC-025730 → TD-TC-025730.step1.auth-only.json, TD-TC-025730.step2.completion.json, TD-TC-025730.step3.timeout-reversal.json<br>TC-025759 → TD-TC-025759.step1.return.json, TD-TC-025759.step2.void-return.json<br>TC-025760 → TD-TC-025760.json<br>TC-025761 → TD-TC-025761.step1.return.json, TD-TC-025761.step2.void-return.json<br>TC-025762 → TD-TC-025762.step1.return.json, TD-TC-025762.step2.void-return.json<br>TC-025763 → TD-TC-025763.step1.return.json, TD-TC-025763.step2.void-return.json<br>TC-025764 → TD-TC-025764.step1.return.json, TD-TC-025764.step2.void-return.json, TD-TC-025764.step3.void-return.json<br>TC-025765 → TD-TC-025765.step1.return.json, TD-TC-025765.step2.void-return.json, TD-TC-025765.step3.totals.json<br>TC-025766 → TD-TC-025766.step1.return.json, TD-TC-025766.step2.totals.json<br>TC-025769 → TD-TC-025769.json<br>TC-025770 → TD-TC-025770.step1.return.json, TD-TC-025770.step2.void-return.json<br>TC-025771 → TD-TC-025771.step1.return.json, TD-TC-025771.step2.void-return.json<br>TC-025772 → TD-TC-025772.step1.return.json, TD-TC-025772.step2.void-return.json<br>TC-025773 → TD-TC-025773.step1.return.json, TD-TC-025773.step2.void-return.json, TD-TC-025773.step3.void-return.json<br>TC-025774 → TD-TC-025774.step1.return.json, TD-TC-025774.step2.void-return.json, TD-TC-025774.step3.totals.json<br>TC-025775 → TD-TC-025775.step1.return.json, TD-TC-025775.step2.totals.json<br>TC-025778 → TD-TC-025778.json<br>TC-025779 → TD-TC-025779.step1.return.json, TD-TC-025779.step2.void-return.json<br>TC-025780 → TD-TC-025780.step1.return.json, TD-TC-025780.step2.void-return.json<br>TC-025781 → TD-TC-025781.step1.return.json, TD-TC-025781.step2.void-return.json<br>TC-025782 → TD-TC-025782.step1.return.json, TD-TC-025782.step2.void-return.json, TD-TC-025782.step3.void-return.json<br>TC-025783 → TD-TC-025783.step1.return.json, TD-TC-025783.step2.void-return.json, TD-TC-025783.step3.totals.json<br>TC-025784 → TD-TC-025784.step1.return.json, TD-TC-025784.step2.totals.json<br>TC-025787 → TD-TC-025787.json<br>TC-025788 → TD-TC-025788.step1.return.json, TD-TC-025788.step2.void-return.json<br>TC-025789 → TD-TC-025789.step1.return.json, TD-TC-025789.step2.void-return.json<br>TC-025790 → TD-TC-025790.step1.return.json, TD-TC-025790.step2.void-return.json<br>TC-025791 → TD-TC-025791.step1.return.json, TD-TC-025791.step2.void-return.json, TD-TC-025791.step3.void-return.json<br>TC-025792 → TD-TC-025792.step1.return.json, TD-TC-025792.step2.void-return.json, TD-TC-025792.step3.totals.json<br>TC-025793 → TD-TC-025793.step1.return.json, TD-TC-025793.step2.totals.json<br>TC-025796 → TD-TC-025796.json<br>TC-025797 → TD-TC-025797.step1.return.json, TD-TC-025797.step2.void-return.json<br>TC-025798 → TD-TC-025798.step1.return.json, TD-TC-025798.step2.void-return.json<br>TC-025799 → TD-TC-025799.step1.return.json, TD-TC-025799.step2.void-return.json<br>TC-025800 → TD-TC-025800.step1.return.json, TD-TC-025800.step2.void-return.json, TD-TC-025800.step3.void-return.json<br>TC-025801 → TD-TC-025801.step1.return.json, TD-TC-025801.step2.void-return.json, TD-TC-025801.step3.totals.json<br>TC-025802 → TD-TC-025802.step1.return.json, TD-TC-025802.step2.totals.json<br>TC-025804 → TD-TC-025804.json<br>TC-025805 → TD-TC-025805.step1.return.json, TD-TC-025805.step2.void-return.json<br>TC-025806 → TD-TC-025806.step1.return.json, TD-TC-025806.step2.void-return.json<br>TC-025807 → TD-TC-025807.step1.return.json, TD-TC-025807.step2.void-return.json<br>TC-025808 → TD-TC-025808.step1.return.json, TD-TC-025808.step2.void-return.json, TD-TC-025808.step3.void-return.json<br>TC-025809 → TD-TC-025809.step1.return.json, TD-TC-025809.step2.void-return.json, TD-TC-025809.step3.totals.json<br>TC-025810 → TD-TC-025810.step1.return.json, TD-TC-025810.step2.totals.json<br>TC-025813 → TD-TC-025813.json<br>TC-025814 → TD-TC-025814.step1.account-verification.json, TD-TC-025814.step2.totals.json<br>TC-025817 → TD-TC-025817.json<br>TC-025818 → TD-TC-025818.step1.account-verification.json, TD-TC-025818.step2.totals.json<br>TC-025821 → TD-TC-025821.json<br>TC-025822 → TD-TC-025822.step1.account-verification.json, TD-TC-025822.step2.totals.json<br>TC-025825 → TD-TC-025825.json<br>TC-025826 → TD-TC-025826.step1.account-verification.json, TD-TC-025826.step2.totals.json<br>TC-025829 → TD-TC-025829.json<br>TC-025830 → TD-TC-025830.step1.account-verification.json, TD-TC-025830.step2.totals.json<br>TC-025832 → TD-TC-025832.json<br>TC-025833 → TD-TC-025833.step1.account-verification.json, TD-TC-025833.step2.totals.json<br>TC-025842 → TD-TC-025842.step1.purchase.json, TD-TC-025842.step2.reversal.json, TD-TC-025842.step3.reversal.json<br>TC-025845 → TD-TC-025845.step1.purchase.json, TD-TC-025845.step2.reversal.json, TD-TC-025845.step3.reversal.json<br>TC-025848 → TD-TC-025848.step1.purchase.json, TD-TC-025848.step2.reversal.json, TD-TC-025848.step3.reversal.json<br>TC-025851 → TD-TC-025851.step1.purchase.json, TD-TC-025851.step2.reversal.json, TD-TC-025851.step3.reversal.json<br>TC-025854 → TD-TC-025854.step1.purchase.json, TD-TC-025854.step2.reversal.json, TD-TC-025854.step3.reversal.json<br>TC-025866 → TD-TC-025866.json<br>TC-025867 → TD-TC-025867.json<br>TC-025868 → TD-TC-025868.json<br>TC-025869 → TD-TC-025869.json<br>TC-025870 → TD-TC-025870.json<br>TC-025878 → TD-TC-025878.json<br>TC-025884 → TD-TC-025884.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-025447.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025466** (BR32_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-025466.step1.purchase.json`, `TD-TC-025466.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-025466.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5561498962766941`**<br>• **Card Discretionary Block Data** = **`28041016267438888710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254661`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-025466.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `050`<br>• **Account Number** = **`5561498962766941`**<br>• **Card Discretionary Block Data** = **`2804`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254661`**<br>• **Approval Number** = **`0PTRR5`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/sun_oil_proprietary/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**22 TCs** (Main)<br>TC-025448 → TD-TC-025448.json<br>TC-025454 → TD-TC-025454.json<br>TC-025462 → TD-TC-025462.json<br>TC-025480 → TD-TC-025480.json<br>TC-025486 → TD-TC-025486.json<br>TC-025494 → TD-TC-025494.json<br>TC-025510 → TD-TC-025510.json<br>TC-025516 → TD-TC-025516.json<br>TC-025524 → TD-TC-025524.json<br>TC-025540 → TD-TC-025540.json<br>TC-025546 → TD-TC-025546.json<br>TC-025554 → TD-TC-025554.json<br>TC-025570 → TD-TC-025570.json<br>TC-025576 → TD-TC-025576.json<br>TC-025584 → TD-TC-025584.json<br>TC-025600 → TD-TC-025600.json<br>TC-025606 → TD-TC-025606.json<br>TC-025614 → TD-TC-025614.json<br>TC-025871 → TD-TC-025871.json<br>TC-025872 → TD-TC-025872.json<br>TC-025873 → TD-TC-025873.json<br>TC-025874 → TD-TC-025874.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context)<br>`Q-03`

</td>
<td align="left" valign="top">

**ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context.**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025448** (BR32_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025448.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `050`<br>• **Account Number** = **`5568213367824523`**<br>• **Card Discretionary Block Data** = **`32121018366515189110`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`254481`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/sun_oil_proprietary/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-025465`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A4 (30-11): Opened TD-TC-025465.json and its sidecar: Table 082 is declared awaiting_client_value and the test is a single original request, so terminal-wide uniqueness and retention across an IA series cannot be shown (same as the 30-11 MasterCard decision).<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `a7ff1d30`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025465** (BR32_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-025465.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `8063; declared awaiting_client_value in the sidecar` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-025465.json and its sidecar: Table 082 is declared awaiting_client_value and the test is a single original request, so terminal-wide uniqueness and retention across an IA series cannot be shown (same as the 30-11 MasterCard decision). ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-025570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; returned Appendix K table.**<br><br>Worklist main A7 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 18. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `b918a608`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 18. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-025570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; returned Appendix K table.**<br><br>Worklist main A8 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 22. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `d262d0e5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/22; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 22. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-025570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; returned Appendix K table.**<br><br>Worklist main A9 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 26. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `b833c8e1`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 26. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-025570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/25; returned Appendix K table.**<br><br>Worklist main A10 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 25. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `bfe1d2c0`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/25; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 25. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-025570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; returned Appendix K table.**<br><br>Worklist main A11 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 27. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `74776ade`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 27. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-025570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/28; returned Appendix K table.**<br><br>Worklist main A12 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 28. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `3fd27b96`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/28; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 28. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-025570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/30; returned Appendix K table.**<br><br>Worklist main A13 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 30. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `3132e2a5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/30; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-025570.json (Sun Oil Credential on File): Table 049 carries only sub-table 02, not sub-table 30. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-025458`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened TD-TC-025458 and compendium p.269-275 (Appendix C/E): 050 is Valero, and the validator's expected 020 (Credit) does not fit a proprietary card; Appendix E lists 085 Sunoco but no 'Sun Oil' entry (Sun Oil is Appendix C authorizer 34), so the right code needs BUYPASS. The test is a negative Sequence Number test, so a second invalid field would also matter.<br><br>**Action:** BUYPASS-confirmed Appendix E card type for Sun Oil<br><br>**Recorded review:** `5a40eb8b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025458** (BR32_TS1_TC11)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025458.step1.purchase.json`, `TD-TC-025458.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 (card type 050 = Valero Energy Corporation)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened TD-TC-025458 and compendium p.269-275 (Appendix C/E): 050 is Valero, and the validator's expected 020 (Credit) does not fit a proprietary card; Appendix E lists 085 Sunoco but no 'Sun Oil' entry (Sun Oil is Appendix C authorizer 34), so the right code needs BUYPASS. The test is a negative Sequence Number test, so a second invalid field would also matter. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Appendix E card type for Sun Oil

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-025447`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C4 (30-11): Opened TD-TC-025447 and compendium p.269-275 (Appendix C/E): 050 is Valero, and the validator's expected 020 (Credit) does not fit a proprietary card; Appendix E lists 085 Sunoco but no 'Sun Oil' entry (Sun Oil is Appendix C authorizer 34), so the right code needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed Appendix E card type for Sun Oil<br><br>**Recorded review:** `2ce6d035`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025447** (BR32_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025447.step1.purchase.json`, `TD-TC-025447.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0050 (card type 050 = Valero Energy Corporation)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-025447 and compendium p.269-275 (Appendix C/E): 050 is Valero, and the validator's expected 020 (Credit) does not fit a proprietary card; Appendix E lists 085 Sunoco but no 'Sun Oil' entry (Sun Oil is Appendix C authorizer 34), so the right code needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Appendix E card type for Sun Oil

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-025459`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C5 (30-11): Opened both legs: a real different-terminal reversal test whose step 2 terminal is generated. The recorded BA/dev decision treats it as an environment value, so BUYPASS must supply the second terminal.<br><br>**Action:** A second terminal set up at BUYPASS<br><br>**Recorded review:** `78202e98`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025459** (BR32_TS1_TC12)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-025459.step1.purchase.json`, `TD-TC-025459.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened both legs: a real different-terminal reversal test whose step 2 terminal is generated. The recorded BA/dev decision treats it as an environment value, so BUYPASS must supply the second terminal. ⚠️<br><br>**Step 4: Action.** A second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-025739`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C6 (30-11): Opened both legs: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case's own SME_QUESTION says the spec does not state this completion code.<br><br>**Action:** BUYPASS-confirmed Mail/Phone completion Transaction Type<br><br>**Recorded review:** `3a204a8e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025739** (BR32_TS15_TC2)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-025739.step1.moto-auth-only.json`, `TD-TC-025739.step2.completion.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `6050` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened both legs: step 1 is Mail/Phone Authorization Only (B), step 2 completes with Transaction Type 6; the test case's own SME_QUESTION says the spec does not state this completion code. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed Mail/Phone completion Transaction Type

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-025447`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened the definition and both legs: the reversal step has no single asserted Response Code and no stated host setup (30-11 precedent).<br><br>**Action:** One BUYPASS-confirmed reversal Response Code<br><br>**Recorded review:** `237bc33a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025447** (BR32_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-025447.step1.purchase.json`, `TD-TC-025447.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `acceptable codes 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened the definition and both legs: the reversal step has no single asserted Response Code and no stated host setup (30-11 precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed reversal Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-025570`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-025570.json: entry mode 10, not manual entry; no compendium rule in the worklist decides the COF expiry layout.<br><br>**Action:** BUYPASS-confirmed expiry format for stored credentials<br><br>**Recorded review:** `f01c3283`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025570** (BR32_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Credential on File Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-025570.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0628; Table 005 = 101 (stored credential)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-025570.json: entry mode 10, not manual entry; no compendium rule in the worklist decides the COF expiry layout. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-025669`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C9 (30-11): Opened the three legs: only a PR bucket is sent after Authorization Only + completion; ATL105 excludes AO from the grand total but does not settle whether the AO bucket remains.<br><br>**Action:** Clarify AO bucket treatment after completion<br><br>**Recorded review:** `de91dac5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025669** (BR32_TS9_TC10)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-025669.step1.auth-only.json`, `TD-TC-025669.step2.completion.json`, `TD-TC-025669.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only PR bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened the three legs: only a PR bucket is sent after Authorization Only + completion; ATL105 excludes AO from the grand total but does not settle whether the AO bucket remains. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**Main**<br>`TC-025766`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return lowers the amount, but ATL105 defines no sign for totals amounts.<br><br>**Action:** BUYPASS-confirmed encoding of a negative net amount<br><br>**Recorded review:** `9d5c146b`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/sun_oil_proprietary/Sun_Oil_Proprietary_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-025766** (BR32_TS17_TC8)<br>**Name:** *"BUYPASS ATL105 Sun Oil Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-025766.step1.return.json`, `TD-TC-025766.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 105 → totals`<br><br>**Step 2: What the test data sends / setup.** `Count 00001; amount/grand total 00000000; sidecar says the negative representation is not stated` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened both legs and the sidecar: a 1500 Merchandise Return lowers the amount, but ATL105 defines no sign for totals amounts. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed encoding of a negative net amount

</td>
</tr>
</tbody>
</table>
